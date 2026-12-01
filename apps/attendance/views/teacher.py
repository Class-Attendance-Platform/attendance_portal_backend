from django.db import transaction
from django.utils import timezone
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.academic.models import StudentClassroom
from apps.academic.serializers import iso_date, person_name
from apps.academic.services import teacher_course
from apps.attendance.models import AttendanceLog, AttendanceSession
from apps.attendance.records import day_status, log_details, parse_day
from apps.attendance.serializers import CorrectionSerializer, RollCallSerializer
from apps.attendance.services import (
    DateChanged, correct_attendance, finalize_expired_sessions, future_date_response,
    live_session, live_sessions, roll_call, roll_call_list, roll_call_version, session_payload,
)
from apps.users.permissions import IsAdminOrTeacher
from config.errors import error_response, validation_error_response


def outside_semester_response(semester, day):
    start = semester.start_date
    end = semester.end_date if not semester.is_active else None
    if not ((start and day < start) or (end and day > end)):
        return None
    if start and end:
        dates = f'{start:%d %b %Y} to {end:%d %b %Y}'
    elif start:
        dates = f'from {start:%d %b %Y}'
    else:
        dates = f'until {end:%d %b %Y}'
    return error_response(
        f"Pick a date in this course's semester ({dates}).", status=400, code='outside_semester',
    )


def course_membership(ci, profile_id):
    return (
        StudentClassroom.objects.filter(classroom_id=ci.classroom_id, student_id=profile_id)
        .active_accounts().select_related('student__user').first()
    )


def live_session_on(ci, day):
    found = live_sessions(AttendanceSession.objects.filter(course_info=ci, date=day))
    return found[0] if found else None


def session_running_response(session):
    return error_response(
        'A live session is running on this date. Mark students present in the session, or stop it first.',
        status=409, code='session_running', session_id=str(session.id),
    )


class TeacherLiveSessionView(APIView):
    permission_classes = [IsAdminOrTeacher]

    def get(self, request, uuid):
        ci, error = teacher_course(request, uuid)
        if error:
            return error
        session = live_session(ci)
        return Response({'success': True, 'session': session_payload(session) if session else None})


class TeacherAttendanceCorrectionView(APIView):
    permission_classes = [IsAdminOrTeacher]

    def put(self, request, uuid):
        ci, error = teacher_course(request, uuid)
        if error:
            return error
        serializer = CorrectionSerializer(data=request.data)
        if not serializer.is_valid():
            return validation_error_response(serializer.errors)
        data = serializer.validated_data
        day = data['date']
        if day > timezone.localdate():
            return future_date_response()

        finalize_expired_sessions(ci)
        if not AttendanceLog.objects.filter(course_info=ci, date=day).exists():
            return error_response(
                'There was no class on this date. Use roll call to add it.', status=404, code='no_class_on_date',
            )
        membership = course_membership(ci, data['profile_id'])
        if membership is None or not membership.covers(day):
            return error_response(
                'This student was not in the class on that date.', status=400, code='not_enrolled',
            )

        changed = correct_attendance(ci, membership.student, day, data['status'], request.user)
        logs = list(AttendanceLog.objects.filter(
            course_info=ci, student=membership.student, date=day,
        ).select_related('changed_by'))
        status, deciding = day_status(logs)
        return Response({
            'success': True,
            'message': 'Attendance changed.' if changed else 'Nothing to change.',
            'changed': changed,
            'day': {'date': day.isoformat(), 'status': status, **log_details(deciding)},
        })


class TeacherRollCallView(APIView):
    permission_classes = [IsAdminOrTeacher]

    def get(self, request, uuid):
        ci, error = teacher_course(request, uuid)
        if error:
            return error
        day = parse_day(request.query_params.get('date', ''))
        if day is None:
            return validation_error_response({'date': ['Use a YYYY-MM-DD date.']})
        if day > timezone.localdate():
            return future_date_response()
        outside = outside_semester_response(ci.semester, day)
        if outside:
            return outside

        finalize_expired_sessions(ci)
        session = live_session_on(ci, day)
        rows = roll_call_list(ci, day)
        return Response({
            'success': True,
            'date': day.isoformat(),
            'has_class': AttendanceLog.objects.filter(course_info=ci, date=day).exists(),
            'live_session_id': str(session.id) if session else None,
            'version': roll_call_version(rows),
            'students': [
                {
                    'profile_id': str(m.student_id),
                    'student_id': m.student.student_id,
                    'name': person_name(m.student.user),
                    'joined_at': iso_date(m.joined_at),
                    'left_at': iso_date(m.left_at),
                    'status': status,
                }
                for m, status in rows
            ],
        })

    def post(self, request, uuid):
        ci, error = teacher_course(request, uuid)
        if error:
            return error
        serializer = RollCallSerializer(data=request.data)
        if not serializer.is_valid():
            return validation_error_response(serializer.errors)
        data = serializer.validated_data
        day = data['date']
        if day > timezone.localdate():
            return future_date_response()
        outside = outside_semester_response(ci.semester, day)
        if outside:
            return outside

        finalize_expired_sessions(ci)
        session = live_session_on(ci, day)
        if session is not None:
            return session_running_response(session)
        try:
            counts = roll_call(
                ci, day, data['present_profile_ids'], request.user, data.get('version'),
                absent_ids=data.get('absent_profile_ids'),
            )
        except DateChanged:
            return error_response(
                'This date changed since you opened it. Check the list and save again.',
                status=409, code='date_changed',
            )
        return Response({
            'success': True,
            'message': f'Roll call saved for {day:%d %b %Y}.',
            'date': day.isoformat(),
            **counts,
        })


class TeacherDeleteDateView(APIView):
    permission_classes = [IsAdminOrTeacher]

    def delete(self, request, uuid, date):
        ci, error = teacher_course(request, uuid)
        if error:
            return error
        day = parse_day(date)
        if day is None:
            return validation_error_response({'date': ['Use a YYYY-MM-DD date.']})

        finalize_expired_sessions(ci)
        if AttendanceSession.objects.filter(course_info=ci, date=day, is_active=True).exists():
            return error_response(
                'A live session is running on this date. Stop or cancel it first.',
                status=409, code='session_running',
            )
        with transaction.atomic():
            logs = AttendanceLog.objects.filter(course_info=ci, date=day)
            deleted_count = logs.count()
            AttendanceSession.objects.filter(course_info=ci, date=day, is_active=False).delete()
            logs.delete()

        return Response({
            'success': True,
            'message': f'The class on {day:%d %b %Y} was deleted.',
            'deleted': deleted_count,
        })

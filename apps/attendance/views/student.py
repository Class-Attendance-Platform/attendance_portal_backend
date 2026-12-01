from django.db.models import Q
from django.shortcuts import get_object_or_404
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.academic.models import CourseInfo, StudentClassroom
from apps.attendance.models import AttendanceLog, AttendanceSession
from apps.attendance.records import get_student_attendance_summary, student_course_detail
from apps.attendance.services import (
    can_join_live, finalize_ended_sessions, finalize_expired_sessions, live_sessions,
)
from apps.users.models import StudentProfile
from apps.users.permissions import IsStudent
from config.errors import error_response


def own_profile(request):
    return StudentProfile.objects.filter(user=request.user, user__deleted=False).first()


class StudentAttendanceView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, uuid):
        profile = get_object_or_404(StudentProfile, Q(id=uuid) | Q(user_id=uuid))
        if request.user.role == 'TEACHER':
            return error_response(
                "Teachers see a student's attendance in their own courses.", status=403, code='permission_denied',
            )
        if request.user.role == 'STUDENT' and profile.user_id != request.user.id:
            return error_response('You can only view your own attendance.', status=403, code='permission_denied')

        finalize_ended_sessions(AttendanceSession.objects.filter(
            course_info__classroom_id__in=StudentClassroom.objects.filter(student=profile).values('classroom_id'),
        ))
        return Response({'success': True, 'semesters': get_student_attendance_summary(profile)})


class StudentLiveSessionsView(APIView):
    permission_classes = [IsStudent]

    def get(self, request):
        profile = own_profile(request)
        if profile is None:
            return Response({'success': True, 'sessions': []})
        classroom_ids = StudentClassroom.objects.filter(student=profile).current().values('classroom_id')
        sessions = AttendanceSession.objects.filter(
            is_active=True, mode=AttendanceSession.Mode.QR_ONLINE,
            course_info__classroom_id__in=classroom_ids, course_info__deleted=False,
            course_info__course__deleted=False, course_info__semester__deleted=False,
        ).select_related('course_info__course').order_by('started_at')

        rows = []
        for session in live_sessions(sessions):
            if not can_join_live(profile, session):
                continue
            course = session.course_info.course
            is_checked_in = AttendanceLog.objects.filter(
                session=session, student=profile, status=AttendanceLog.Status.PRESENT,
            ).exists()
            rows.append({
                'session_id': str(session.id),
                'course_info_id': str(session.course_info_id),
                'course': {'code': course.code, 'title': course.title},
                'delivery': session.delivery,
                'ends_at': session.ends_at.isoformat(),
                'checked_in': is_checked_in,
            })
        return Response({'success': True, 'sessions': rows})


class StudentCourseDetailView(APIView):
    permission_classes = [IsStudent]

    def get(self, request, uuid):
        ci = get_object_or_404(
            CourseInfo.objects.select_related('course', 'teacher__user', 'semester'),
            id=uuid, deleted=False, course__deleted=False, semester__deleted=False,
        )
        profile = own_profile(request)
        membership = (
            StudentClassroom.objects.filter(student=profile, classroom_id=ci.classroom_id).first()
            if profile else None
        )
        if membership is None:
            return error_response('This is not one of your courses.', status=403, code='not_enrolled')

        finalize_expired_sessions(ci)
        return Response({'success': True, **student_course_detail(ci, membership)})

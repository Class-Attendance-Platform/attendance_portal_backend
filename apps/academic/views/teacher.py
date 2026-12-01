from collections import defaultdict

from django.db.models import Q
from django.shortcuts import get_object_or_404
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.academic.models import CourseInfo, StudentClassroom, sort_semesters
from apps.academic.serializers import iso_date, person_name, semester_brief
from apps.academic.services import teacher_course
from apps.academic.stats import course_numbers, percent
from apps.attendance.models import AttendanceLog, AttendanceSession
from apps.attendance.records import count_days, course_days
from apps.attendance.services import finalize_ended_sessions, finalize_expired_sessions, live_sessions
from apps.faces.models import StudentFace
from apps.users.models import TeacherProfile
from apps.users.permissions import IsAdminOrTeacher
from config.errors import error_response


def course_rows(course_infos):
    course_infos = list(course_infos)
    numbers = course_numbers(course_infos)
    profile_ids = {pid for n in numbers.values() for pid in n.students}
    with_faces = set(
        StudentFace.objects.filter(student_id__in=profile_ids).values_list('student_id', flat=True).distinct()
    )
    live = {}
    for session in live_sessions(AttendanceSession.objects.filter(course_info__in=course_infos)):
        live.setdefault(session.course_info_id, str(session.id))

    rows = {}
    for ci in course_infos:
        n = numbers[ci.id]
        rows[ci.id] = {
            'course_info_id': str(ci.id),
            'code': ci.course.code,
            'title': ci.course.title,
            'credits': ci.course.credits,
            'semester': semester_brief(ci.semester),
            'student_count': n.student_count,
            'classes_held': n.classes_held,
            'average_percent': n.average_percent,
            'below_min_count': n.below_min_count,
            'face_registered_count': sum(pid in with_faces for pid in n.students),
            'live_session_id': live.get(ci.id),
        }
    return rows, numbers, with_faces


class TeacherCoursesView(APIView):
    permission_classes = [IsAdminOrTeacher]

    def get(self, request, uuid):
        teacher = get_object_or_404(TeacherProfile, Q(id=uuid) | Q(user_id=uuid), user__deleted=False)
        if request.user.role == 'TEACHER' and teacher.user_id != request.user.id:
            return error_response('You can only view your own courses.', status=403, code='permission_denied')

        finalize_ended_sessions(AttendanceSession.objects.filter(course_info__teacher=teacher))

        course_infos = list(CourseInfo.objects.filter(
            teacher=teacher, deleted=False, course__deleted=False, semester__deleted=False,
        ).select_related('course', 'semester'))
        order = {s.id: i for i, s in enumerate(sort_semesters({ci.semester for ci in course_infos}))}
        course_infos.sort(key=lambda ci: (order[ci.semester_id], ci.course.code))
        rows, _, _ = course_rows(course_infos)

        return Response({
            'success': True,
            'current': [rows[ci.id] for ci in course_infos if ci.semester.is_active],
            'previous': [rows[ci.id] for ci in course_infos if not ci.semester.is_active],
        })


class TeacherCourseInfoDetailView(APIView):
    permission_classes = [IsAdminOrTeacher]

    def get(self, request, uuid):
        ci, error = teacher_course(request, uuid)
        if error:
            return error

        finalize_expired_sessions(ci)
        rows, numbers, with_faces = course_rows([ci])
        n = numbers[ci.id]

        students = []
        for profile_id, s in n.students.items():
            membership = s.membership
            students.append({
                'profile_id': str(profile_id),
                'student_id': membership.student.student_id,
                'name': person_name(membership.student.user),
                'joined_at': iso_date(membership.joined_at),
                'left_at': iso_date(membership.left_at),
                'attended': s.attended,
                'held': s.held,
                'percent': s.percent,
                'below_min': s.below_min,
                'face_registered': profile_id in with_faces,
            })

        present, total = defaultdict(set), defaultdict(set)
        logs = AttendanceLog.objects.filter(course_info=ci, student__user__deleted=False).order_by()
        for day, student_id, status in logs.values_list('date', 'student_id', 'status'):
            total[day].add(student_id)
            if status == AttendanceLog.Status.PRESENT:
                present[day].add(student_id)
        dates = [
            {'date': day.isoformat(), 'present': len(present[day]), 'total': len(total[day])}
            for day in n.class_dates
        ]

        return Response({'success': True, 'course': rows[ci.id], 'students': students, 'dates': dates})


class TeacherStudentDetailView(APIView):
    permission_classes = [IsAdminOrTeacher]

    def get(self, request, uuid, profile_id):
        ci, error = teacher_course(request, uuid)
        if error:
            return error
        membership = (
            StudentClassroom.objects.filter(classroom_id=ci.classroom_id, student_id=profile_id)
            .active_accounts().select_related('student__user').first()
        )
        if membership is None:
            return error_response('This student is not in this course.', status=404, code='not_found')

        finalize_expired_sessions(ci)
        days = course_days(ci, membership)
        attended, held = count_days(days)
        student = membership.student
        return Response({
            'success': True,
            'student': {
                'profile_id': str(student.id),
                'student_id': student.student_id,
                'name': person_name(student.user),
                'email': student.user.email,
                'joined_at': iso_date(membership.joined_at),
                'left_at': iso_date(membership.left_at),
                'attended': attended,
                'held': held,
                'percent': percent(attended, held),
            },
            'days': days,
        })

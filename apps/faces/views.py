import uuid as uuid_lib

from django.shortcuts import get_object_or_404
from django.utils import timezone
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.academic.models import CourseInfo
from apps.attendance.records import parse_day
from apps.attendance.services import future_date_response, semester_finished_response
from apps.faces import services
from apps.faces.models import StudentFace
from apps.faces.services import run_face_task
from apps.users.models import StudentProfile
from apps.users.permissions import (
    IsAdmin, IsAdminOrTeacher, IsStudent, can_manage_course, not_your_course_response,
)
from apps.users.throttles import FaceRegisterThrottle
from config.errors import error_response


def _course(request):
    try:
        course_id = uuid_lib.UUID(str(request.data.get('course_info_id')))
    except ValueError:
        return None
    return CourseInfo.objects.select_related('semester').filter(
        id=course_id, deleted=False, course__deleted=False, semester__deleted=False,
    ).first()


def _course_error(request, ci):
    if ci is None:
        return error_response('Course not found.', status=404, code='not_found')
    if not can_manage_course(request.user, ci):
        return not_your_course_response()
    if not ci.semester.is_active:
        return semester_finished_response()
    return None


def _profile(request):
    return StudentProfile.objects.filter(user=request.user, user__deleted=False).first()


class MyFaceView(APIView):
    permission_classes = [IsStudent]

    def get_throttles(self):
        return [FaceRegisterThrottle()] if self.request.method == 'POST' else []

    def get(self, request):
        student = _profile(request)
        if not student:
            return error_response('Student not found.', status=404, code='not_found')
        return Response({'success': True, **services.face_status(student)})

    def post(self, request):
        student = _profile(request)
        if not student:
            return error_response('Student not found.', status=404, code='not_found')

        def register():
            uploads = services.parse_face_uploads(request.data, request.FILES)
            return Response({'success': True, **services.register_student_faces(student, uploads)}, status=201)

        return run_face_task(register)

    def delete(self, request):
        student = _profile(request)
        if not student:
            return error_response('Student not found.', status=404, code='not_found')
        StudentFace.objects.filter(student=student).delete()
        return Response({'success': True, 'message': 'Your face data was deleted.'})


class AdminStudentFaceView(APIView):
    permission_classes = [IsAdmin]

    def get(self, request, uuid):
        student = get_object_or_404(StudentProfile, id=uuid)
        faces = student.faces.order_by('pose')
        return Response({
            'success': True,
            **services.face_status(student),
            'crops': [{'pose': f.pose, 'image': services.jpeg_data_url(f.crop_jpeg)} for f in faces],
        })

    def delete(self, request, uuid):
        student = get_object_or_404(StudentProfile, id=uuid)
        deleted, _ = StudentFace.objects.filter(student=student).delete()
        return Response({'success': True, 'message': 'Face data reset.', 'deleted': deleted})


class RecognizeClassView(APIView):
    permission_classes = [IsAdminOrTeacher]

    def post(self, request):
        ci = _course(request)
        error = _course_error(request, ci)
        if error:
            return error
        photos = request.FILES.getlist('photos')
        if not photos:
            return error_response('Send at least 1 class photo.', status=400)
        return run_face_task(lambda: Response({'success': True, **services.recognize_class(ci, photos)}))


class ConfirmFaceAttendanceView(APIView):
    permission_classes = [IsAdminOrTeacher]

    def post(self, request):
        ci = _course(request)
        error = _course_error(request, ci)
        if error:
            return error
        present_ids = request.data.get('present_student_ids', [])
        if not isinstance(present_ids, list):
            return error_response('present_student_ids must be a list.', status=400)
        marked_ids = request.data.get('teacher_marked_ids', [])
        if not isinstance(marked_ids, list):
            return error_response('teacher_marked_ids must be a list.', status=400)
        today = timezone.localdate()
        day = today
        if request.data.get('date'):
            day = parse_day(request.data['date'])
            if day is None:
                return error_response('Use a YYYY-MM-DD date.', status=400)
            if day > today:
                return future_date_response()
            if day != today:
                return error_response(
                    'Class photo attendance is for today only. Use roll call for other dates.',
                    status=400, code='not_today',
                )

        def save():
            session = services.save_face_attendance(
                ci, present_ids, day, user=request.user, teacher_marked_ids=marked_ids,
            )
            return Response({
                'success': True,
                'session_id': str(session.id),
                'date': str(session.date),
                'total_present': session.logs.filter(status='PRESENT', student__user__deleted=False).count(),
                'skipped': session.skipped,
            }, status=201)

        return run_face_task(save)

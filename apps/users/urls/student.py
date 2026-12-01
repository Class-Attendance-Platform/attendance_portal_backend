from django.urls import path

from apps.attendance.views.student import (
    StudentAttendanceView,
    StudentCourseDetailView,
    StudentLiveSessionsView,
)

urlpatterns = [
    path('<uuid:uuid>/semesters/', StudentAttendanceView.as_view(), name='student-semesters'),
    path('live/', StudentLiveSessionsView.as_view(), name='student-live-sessions'),
    path('course-info/<uuid:uuid>/', StudentCourseDetailView.as_view(), name='student-course-info'),
]

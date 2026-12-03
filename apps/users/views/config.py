from django.conf import settings
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.users.constants import (
    APP_NAME,
    DEPARTMENT_NAME,
    DOWNLOAD_URL,
    FACULTY_NAME,
    HSTU_DEPARTMENTS,
    LEVELS,
    SEMESTERS,
)
from apps.users.services import email_reset_enabled


class AppConfigView(APIView):
    permission_classes = [AllowAny]
    authentication_classes = []

    def get(self, request):
        return Response({
            'success': True,
            'app_name': APP_NAME,
            'faculty': FACULTY_NAME,
            'department': DEPARTMENT_NAME,
            'attendance_min_percent': settings.ATTENDANCE_MIN_PERCENT,
            'email_reset_enabled': email_reset_enabled(),
            'min_app_version': settings.MIN_APP_VERSION,
            'latest_app_version': settings.LATEST_APP_VERSION,
            'download_url': DOWNLOAD_URL,
            'levels': LEVELS,
            'semesters': SEMESTERS,
            'departments': [
                {'code': d['code'], 'name': d['name'], 'short': d['short'], 'faculty': d['faculty']}
                for d in HSTU_DEPARTMENTS
            ],
        })

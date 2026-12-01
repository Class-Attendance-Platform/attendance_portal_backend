from django.conf import settings
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny

from apps.users.constants import (
    APP_NAME,
    DEPARTMENT_NAME,
    DEPARTMENTS,
    DOWNLOAD_URL,
    FACULTIES,
    FACULTY_NAME,
    HSTU_DEPARTMENTS,
    LEVELS,
    TERMS,
)
from apps.users.services import email_reset_enabled

CREDIT_ENUM_MAP = {
    '0.75': 'CREDIT_0_75',
    '1.00': 'CREDIT_1_00',
    '1.50': 'CREDIT_1_50',
    '2.00': 'CREDIT_2_00',
    '3.00': 'CREDIT_3_00',
}

class CreditsConfigView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        return Response({
            'success': True,
            'creditEnumMap': CREDIT_ENUM_MAP,
            'revCreditMap': {v: k for k, v in CREDIT_ENUM_MAP.items()},
        })

class FacultiesConfigView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        return Response({'success': True, 'faculties': FACULTIES})

class DepartmentsConfigView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        return Response({'success': True, 'departments': DEPARTMENTS})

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
            'terms': TERMS,
            'departments': [
                {'code': d['code'], 'name': d['name'], 'short': d['short'], 'faculty': d['faculty']}
                for d in HSTU_DEPARTMENTS
            ],
        })

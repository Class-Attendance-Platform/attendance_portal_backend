import re

from rest_framework import serializers

from .models import Course
from apps.users.constants import LEVELS, SEMESTERS

def iso_date(day):
    return day.isoformat() if day else None

def person_name(user) -> str:
    return user.get_full_name() or user.username

def semester_row(semester, classroom=None, student_count=0, course_count=0) -> dict:
    return {
        'id': str(semester.id),
        'level': semester.level,
        'semester': semester.semester,
        'session': semester.session,
        'label': semester.label,
        'start_date': iso_date(semester.start_date),
        'end_date': iso_date(semester.end_date),
        'is_active': semester.is_active,
        'deleted': semester.deleted,
        'classroom_id': str(classroom.id) if classroom else None,
        'student_count': student_count,
        'course_count': course_count,
    }

def semester_brief(semester) -> dict:
    return {
        'id': str(semester.id), 'label': semester.label, 'is_active': semester.is_active,
        'start_date': iso_date(semester.start_date), 'end_date': iso_date(semester.end_date),
    }

def roster_row(membership) -> dict:
    student = membership.student
    return {
        'profile_id': str(student.id),
        'student_id': student.student_id,
        'name': person_name(student.user),
        'email': student.user.email,
        'joined_at': iso_date(membership.joined_at),
        'left_at': iso_date(membership.left_at),
    }

def teacher_brief(teacher):
    if not teacher:
        return None
    return {'id': str(teacher.id), 'name': person_name(teacher.user), 'deleted': teacher.user.deleted}

def semester_course_row(ci) -> dict:
    return {
        'course_info_id': str(ci.id),
        'course': {
            'id': str(ci.course.id),
            'code': ci.course.code,
            'title': ci.course.title,
            'credits': ci.course.credits,
        },
        'teacher': teacher_brief(ci.teacher),
    }

def admin_course_info_row(ci, numbers) -> dict:
    return {
        'id': str(ci.id),
        'course': {'id': str(ci.course.id), 'code': ci.course.code, 'title': ci.course.title},
        'teacher': teacher_brief(ci.teacher),
        'semester': semester_brief(ci.semester),
        'student_count': numbers.student_count,
        'classes_held': numbers.classes_held,
        'average_percent': numbers.average_percent,
    }

SESSION_PATTERN = re.compile(r'^(\d{4})\s*[-/–]\s*(\d{2}|\d{4})$')
SESSION_MESSAGE = 'Session must look like 2025-26.'

def normalize_session(text) -> str:
    match = SESSION_PATTERN.match(str(text).strip())
    if not match:
        raise serializers.ValidationError(SESSION_MESSAGE)
    first, second = int(match[1]), match[2]
    expected = first + 1
    if (len(second) == 4 and int(second) != expected) or (len(second) == 2 and int(second) != expected % 100):
        raise serializers.ValidationError(SESSION_MESSAGE)
    return f'{first}-{expected % 100:02d}'

def _check_dates(start, end):
    if start and end and end < start:
        raise serializers.ValidationError({'end_date': ['End date must be on or after the start date.']})

class SemesterCreateSerializer(serializers.Serializer):
    level = serializers.ChoiceField(
        choices=LEVELS, error_messages={'invalid_choice': 'Level must be First, Second, Third or Fourth.'},
    )
    semester = serializers.ChoiceField(
        choices=SEMESTERS,
        error_messages={'invalid_choice': 'Semester must be I or II.', 'required': 'Semester is required.',
                        'null': 'Semester is required.'},
    )
    session = serializers.CharField(max_length=20)
    start_date = serializers.DateField(required=False, allow_null=True)
    end_date = serializers.DateField(required=False, allow_null=True)

    def validate_session(self, value):
        return normalize_session(value)

    def validate(self, data):
        _check_dates(data.get('start_date'), data.get('end_date'))
        return data

class SemesterUpdateSerializer(serializers.Serializer):
    session = serializers.CharField(max_length=20, required=False)
    start_date = serializers.DateField(required=False, allow_null=True)
    end_date = serializers.DateField(required=False, allow_null=True)

    def validate_session(self, value):
        return normalize_session(value)

    def validate(self, data):
        start = data['start_date'] if 'start_date' in data else self.instance.start_date
        end = data['end_date'] if 'end_date' in data else self.instance.end_date
        _check_dates(start, end)
        return data

    def update(self, instance, validated_data):
        for name, value in validated_data.items():
            setattr(instance, name, value)
        instance.save(update_fields=list(validated_data) or None)
        return instance

class ProfileIdsSerializer(serializers.Serializer):
    profile_ids = serializers.ListField(child=serializers.UUIDField(), allow_empty=False, max_length=2000)

class SemesterCourseSerializer(serializers.Serializer):
    course_id = serializers.UUIDField()
    teacher_id = serializers.UUIDField(required=False, allow_null=True)

class CourseInfoTeacherSerializer(serializers.Serializer):
    teacher_id = serializers.UUIDField(allow_null=True)

class PromoteSerializer(serializers.Serializer):
    target = SemesterCreateSerializer(required=False, allow_null=True)
    target_semester_id = serializers.UUIDField(required=False, allow_null=True)
    profile_ids = serializers.ListField(
        child=serializers.UUIDField(), required=False, allow_empty=False, max_length=2000,
    )

    def validate(self, data):
        has_target, has_id = bool(data.get('target')), bool(data.get('target_semester_id'))
        if has_target == has_id:
            raise serializers.ValidationError(
                'Choose the next semester: either an existing one (target_semester_id) or a new one (target).'
            )
        return data

class CourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = ['id', 'code', 'title', 'content', 'credits', 'faculty', 'department', 'deleted']
        read_only_fields = ['deleted']
        extra_kwargs = {'code': {'validators': []}}

    def validate_code(self, value):
        code = value.strip()
        if not code:
            raise serializers.ValidationError('Code is required.')
        clash = Course.objects.filter(code__iexact=code)
        if self.instance is not None:
            clash = clash.exclude(pk=self.instance.pk)
        clash = clash.first()
        if clash is not None:
            hint = ' It is deleted: restore it instead.' if clash.deleted else ''
            raise serializers.ValidationError(f'A course with the code {clash.code} already exists.{hint}')
        return code

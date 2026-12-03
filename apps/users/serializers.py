import re

from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError as DjangoValidationError
from django.db import transaction
from django.db.models import Q
from rest_framework import serializers

from .constants import (
    DEPARTMENT,
    DEPARTMENT_BY_CODE,
    EMAIL_MAX_LENGTH,
    LEVELS,
    SEMESTERS,
    faculty_for_department,
)
from .models import ApprovalSetting, StudentProfile, TeacherProfile
from .services import iso

User = get_user_model()

def user_data(user) -> dict:
    student_profile = None
    if user.role == User.Role.STUDENT and hasattr(user, 'student_profile'):
        p = user.student_profile
        student_profile = {
            'id': str(p.id),
            'student_id': p.student_id,
            'current_level': p.current_level,
            'current_semester': p.current_semester,
        }
    teacher_profile = None
    if user.role == User.Role.TEACHER and hasattr(user, 'teacher_profile'):
        p = user.teacher_profile
        teacher_profile = {'id': str(p.id), 'employee_id': p.employee_id}
    return {
        'id': str(user.id),
        'userName': user.get_full_name() or user.username,
        'first_name': user.first_name,
        'last_name': user.last_name,
        'email': user.email,
        'role': user.role,
        'faculty': user.faculty,
        'department': user.department,
        'is_verified': user.is_verified,
        'date_joined': iso(user.date_joined),
        'student_profile': student_profile,
        'teacher_profile': teacher_profile,
    }

def _account_fields(user) -> dict:
    return {
        'user_id': str(user.id),
        'email': user.email,
        'first_name': user.first_name,
        'last_name': user.last_name,
        'userName': user.get_full_name() or user.username,
    }

def _status_fields(user) -> dict:
    return {
        'is_verified': user.is_verified,
        'is_active': user.is_active,
        'deleted': user.deleted,
        'last_login': iso(user.last_login),
    }

def student_row(profile, semester=None, face_registered=False) -> dict:
    user = profile.user
    return {
        'id': str(profile.id),
        **_account_fields(user),
        'student_id': profile.student_id,
        'current_level': profile.current_level,
        'current_semester': profile.current_semester,
        **_status_fields(user),
        'face_registered': bool(face_registered),
        'semester': {'id': str(semester.id), 'label': semester.label} if semester else None,
    }

def teacher_row(profile, course_count=0) -> dict:
    user = profile.user
    return {
        'id': str(profile.id),
        **_account_fields(user),
        'employee_id': profile.employee_id,
        **_status_fields(user),
        'course_count': course_count,
    }

def pending_user_row(user) -> dict:
    row = {
        'id': str(user.id),
        'email': user.email,
        'first_name': user.first_name,
        'last_name': user.last_name,
        'role': user.role,
        'date_joined': iso(user.date_joined),
    }
    if hasattr(user, 'student_profile'):
        p = user.student_profile
        row.update(student_id=p.student_id, current_level=p.current_level, current_semester=p.current_semester)
    if hasattr(user, 'teacher_profile'):
        row['employee_id'] = user.teacher_profile.employee_id
    return row

def email_owner(email, exclude_user=None):
    qs = User.objects.filter(Q(email__iexact=email) | Q(username__iexact=email))
    if exclude_user is not None:
        qs = qs.exclude(pk=exclude_user.pk)
    return qs.first()

def student_id_owner(student_id, exclude_profile=None):
    qs = StudentProfile.objects.select_related('user').filter(student_id=student_id)
    if exclude_profile is not None:
        qs = qs.exclude(pk=exclude_profile.pk)
    profile = qs.first()
    return profile.user if profile else None

def employee_id_owner(employee_id, exclude_profile=None):
    qs = TeacherProfile.objects.select_related('user').filter(employee_id__iexact=employee_id)
    if exclude_profile is not None:
        qs = qs.exclude(pk=exclude_profile.pk)
    profile = qs.first()
    return profile.user if profile else None

def deleted_hint(role) -> str:
    page = 'Teachers' if role == User.Role.TEACHER else 'Students'
    return f'It belongs to a deleted account: restore it on the {page} page (Status: Deleted).'

def taken(message, owner, for_admin) -> str:
    return f'{message} {deleted_hint(owner.role)}' if for_admin and owner.deleted else message

LEVEL_ERRORS = {'invalid_choice': 'Level must be First, Second, Third or Fourth.'}
SEMESTER_ERRORS = {'invalid_choice': 'Semester must be I or II.'}

EMAIL_TAKEN = 'An account with this email already exists.'
STUDENT_ID_TAKEN = 'A student with this student ID already exists.'
EMPLOYEE_ID_TAKEN = 'A teacher with this employee ID already exists.'

CONTROL_CHARACTERS = re.compile('[\x00-\x1f\x7f-\x9f]')
NAME_HAS_CONTROL_CHARACTER = 'This name contains a hidden control character. Type it again without it.'

def no_control_characters(value):
    if CONTROL_CHARACTERS.search(value):
        raise serializers.ValidationError(NAME_HAS_CONTROL_CHARACTER)

def password_errors(password, user):
    try:
        validate_password(password, user=user)
    except DjangoValidationError as e:
        return list(e.messages)
    return []

class LoginSerializer(serializers.Serializer):
    email = serializers.CharField(max_length=254)
    password = serializers.CharField(trim_whitespace=False, max_length=128)

class NewAccountSerializer(serializers.Serializer):
    role = serializers.CharField()
    email = serializers.EmailField(max_length=EMAIL_MAX_LENGTH)
    password = serializers.CharField(write_only=True, trim_whitespace=False, max_length=128)
    first_name = serializers.CharField(max_length=150, validators=[no_control_characters])
    last_name = serializers.CharField(
        max_length=150, required=False, allow_blank=True, default='', validators=[no_control_characters],
    )
    student_id = serializers.IntegerField(min_value=1, max_value=2147483647, required=False)
    current_level = serializers.ChoiceField(choices=LEVELS, required=False, error_messages=LEVEL_ERRORS)
    current_semester = serializers.ChoiceField(choices=SEMESTERS, required=False, error_messages=SEMESTER_ERRORS)
    employee_id = serializers.CharField(max_length=50, required=False, allow_blank=True)
    department = serializers.CharField(max_length=100, required=False, allow_blank=True, default=DEPARTMENT)

    def __init__(self, *args, verified=None, **kwargs):
        self.verified = verified
        super().__init__(*args, **kwargs)

    def validate_role(self, value):
        role = str(value).strip().upper()
        if role == User.Role.ADMIN:
            raise serializers.ValidationError('Admin accounts cannot be created by sign-up.')
        if role not in (User.Role.STUDENT, User.Role.TEACHER):
            raise serializers.ValidationError('Choose Student or Teacher.')
        return role

    def validate_email(self, value):
        return value.strip().lower()

    def validate_department(self, value):
        code = (value or '').strip().upper()
        if not code:
            return DEPARTMENT
        if code not in DEPARTMENT_BY_CODE:
            raise serializers.ValidationError('Choose a valid HSTU department.')
        return code

    def validate(self, attrs):
        errors = {}
        role = attrs['role']
        for_admin = bool(self.verified)
        if role == User.Role.STUDENT:
            for name, label in (('student_id', 'Student ID'), ('current_level', 'Level'), ('current_semester', 'Semester')):
                if attrs.get(name) in (None, ''):
                    errors[name] = [f'{label} is required for students.']
            owner = student_id_owner(attrs['student_id']) if attrs.get('student_id') else None
            if owner:
                errors['student_id'] = [taken(STUDENT_ID_TAKEN, owner, for_admin)]
        else:
            attrs['employee_id'] = (attrs.get('employee_id') or '').strip()
            owner = employee_id_owner(attrs['employee_id']) if attrs['employee_id'] else None
            if not attrs['employee_id']:
                errors['employee_id'] = ['Employee ID is required for teachers.']
            elif owner:
                errors['employee_id'] = [taken(EMPLOYEE_ID_TAKEN, owner, for_admin)]

        owner = email_owner(attrs['email'])
        if owner:
            errors['email'] = [taken(EMAIL_TAKEN, owner, for_admin)]

        candidate = User(
            username=attrs['email'], email=attrs['email'],
            first_name=attrs['first_name'], last_name=attrs.get('last_name', ''),
        )
        problems = password_errors(attrs['password'], candidate)
        if problems:
            errors['password'] = problems

        if errors:
            raise serializers.ValidationError(errors)
        return attrs

    def create(self, validated_data):
        email = validated_data['email']
        role = validated_data['role']
        if self.verified is None:
            auto = ApprovalSetting.get_settings()
            is_verified = auto.auto_approve_teacher if role == User.Role.TEACHER else auto.auto_approve_student
        else:
            is_verified = bool(self.verified)

        department = validated_data.get('department') or DEPARTMENT
        with transaction.atomic():
            user = User(
                username=email,
                email=email,
                first_name=validated_data['first_name'].strip(),
                last_name=validated_data.get('last_name', '').strip(),
                role=role,
                faculty=faculty_for_department(department),
                department=department,
                is_verified=is_verified,
            )
            user.set_password(validated_data['password'])
            user.save()
            if user.role == User.Role.STUDENT:
                StudentProfile.objects.create(
                    user=user,
                    student_id=validated_data['student_id'],
                    current_level=validated_data['current_level'],
                    current_semester=validated_data['current_semester'],
                )
            else:
                TeacherProfile.objects.create(user=user, employee_id=validated_data['employee_id'])
        return user

class MeUpdateSerializer(serializers.Serializer):
    first_name = serializers.CharField(max_length=150, required=False, validators=[no_control_characters])
    last_name = serializers.CharField(max_length=150, required=False, allow_blank=True, validators=[no_control_characters])

class PasswordChangeSerializer(serializers.Serializer):
    current_password = serializers.CharField(trim_whitespace=False, max_length=128)
    new_password = serializers.CharField(trim_whitespace=False, max_length=128)

class PasswordForgotSerializer(serializers.Serializer):
    email = serializers.EmailField(max_length=254)

class PasswordResetSerializer(serializers.Serializer):
    uid = serializers.CharField(max_length=200)
    token = serializers.CharField(max_length=200)
    new_password = serializers.CharField(trim_whitespace=False, max_length=128)

class NewPasswordSerializer(serializers.Serializer):
    new_password = serializers.CharField(trim_whitespace=False, max_length=128)

class _ProfileUpdateSerializer(serializers.Serializer):
    email = serializers.EmailField(max_length=EMAIL_MAX_LENGTH, required=False)
    first_name = serializers.CharField(max_length=150, required=False, validators=[no_control_characters])
    last_name = serializers.CharField(max_length=150, required=False, allow_blank=True, validators=[no_control_characters])

    USER_FIELDS = ('email', 'first_name', 'last_name')

    def validate_email(self, value):
        value = value.strip().lower()
        owner = email_owner(value, exclude_user=self.instance.user)
        if owner:
            raise serializers.ValidationError(taken(EMAIL_TAKEN, owner, for_admin=True))
        return value

    def update(self, instance, validated_data):
        user = instance.user
        with transaction.atomic():
            user_changed = []
            for name in self.USER_FIELDS:
                if name in validated_data:
                    setattr(user, name, validated_data[name].strip())
                    user_changed.append(name)
            if 'email' in validated_data:
                user.username = user.email
                user_changed.append('username')
            if user_changed:
                user.save(update_fields=user_changed)
            profile_changed = [name for name in validated_data if name not in self.USER_FIELDS]
            for name in profile_changed:
                setattr(instance, name, validated_data[name])
            if profile_changed:
                instance.save(update_fields=profile_changed)
        return instance

class StudentUpdateSerializer(_ProfileUpdateSerializer):
    student_id = serializers.IntegerField(min_value=1, max_value=2147483647, required=False)
    current_level = serializers.ChoiceField(choices=LEVELS, required=False, error_messages=LEVEL_ERRORS)
    current_semester = serializers.ChoiceField(choices=SEMESTERS, required=False, error_messages=SEMESTER_ERRORS)

    def validate_student_id(self, value):
        owner = student_id_owner(value, exclude_profile=self.instance)
        if owner:
            raise serializers.ValidationError(taken(STUDENT_ID_TAKEN, owner, for_admin=True))
        return value

class TeacherUpdateSerializer(_ProfileUpdateSerializer):
    employee_id = serializers.CharField(max_length=50, required=False)

    def validate_employee_id(self, value):
        value = value.strip()
        if not value:
            raise serializers.ValidationError('Employee ID is required.')
        owner = employee_id_owner(value, exclude_profile=self.instance)
        if owner:
            raise serializers.ValidationError(taken(EMPLOYEE_ID_TAKEN, owner, for_admin=True))
        return value

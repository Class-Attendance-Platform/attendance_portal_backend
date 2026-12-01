from datetime import timedelta
from django.core.management.base import BaseCommand, CommandError
from django.db import connection, transaction
from django.contrib.auth.hashers import make_password
from django.utils import timezone

from apps.academic.hstu_cse_syllabus import (
    SYLLABUS_COURSES,
    course_department,
    course_faculty,
)
from apps.academic.models import Course, CourseInfo, Semester, StudentClassroom
from apps.academic.services import level_has_active_semester, main_classroom
from apps.users.constants import DEPARTMENT, FACULTY
from apps.users.models import AdminProfile, StudentProfile, TeacherProfile, User

DEFAULT_PASSWORD = 'HstuCse@2026'

HSTU_CSE_TEACHERS = [
    ('mamun@hstu.ac.bd', 'Dr. Md. Abdulla Al', 'Mamun', 'Professor & Chairman', 'EMP-CSE-001'),
    ('nitu@hstu.ac.bd', 'Adiba Mahjabin', 'Nitu', 'Professor', 'EMP-CSE-002'),
    ('delowar@hstu.ac.bd', 'Dr. Md. Delowar', 'Hossain', 'Professor', 'EMP-CSE-003'),
    ('ashis@hstu.ac.bd', 'Dr. Ashis Kumar', 'Mandal', 'Professor', 'EMP-CSE-004'),
    ('arshad@hstu.ac.bd', 'Dr. Md. Arshad', 'Ali', 'Professor', 'EMP-CSE-005'),
    ('rabbi@hstu.ac.bd', 'Md. Fazle', 'Rabbi', 'Associate Professor', 'EMP-CSE-006'),
    ('masud@hstu.ac.bd', 'Dr. Masud Ibn', 'Afjal', 'Associate Professor', 'EMP-CSE-007'),
    ('hasi@hstu.ac.bd', 'Hasi', 'Saha', 'Associate Professor', 'EMP-CSE-008'),
    ('palash@hstu.ac.bd', 'Dr. Md. Palash', 'Uddin', 'Associate Professor', 'EMP-CSE-009'),
    ('rashedul@hstu.ac.bd', 'Md. Rashedul', 'Islam', 'Associate Professor', 'EMP-CSE-010'),
    ('nahid@hstu.ac.bd', 'Md. Nahid', 'Sultan', 'Associate Professor', 'EMP-CSE-011'),
    ('sohrawordi@hstu.ac.bd', 'Md.', 'Sohrawordi', 'Associate Professor', 'EMP-CSE-012'),
    ('nadim@hstu.ac.bd', 'Dr. Md.', 'Nadim', 'Associate Professor', 'EMP-CSE-013'),
    ('habib@hstu.ac.bd', 'Ahsan', 'Habib', 'Assistant Professor', 'EMP-CSE-014'),
    ('emran@hstu.ac.bd', 'Emran', 'Ali', 'Assistant Professor', 'EMP-CSE-015'),
    ('ehsan@hstu.ac.bd', 'Dr. U. A. Md. Ehsan', 'Ali', 'Assistant Professor', 'EMP-CSE-016'),
    ('shajalal@hstu.ac.bd', 'Md.', 'Shajalal', 'Assistant Professor', 'EMP-CSE-017'),
    ('marjan@hstu.ac.bd', 'Md. Abu', 'Marjan', 'Assistant Professor', 'EMP-CSE-018'),
    ('sumya@hstu.ac.bd', 'Sumya', 'Akter', 'Assistant Professor', 'EMP-CSE-019'),
    ('pankaj@hstu.ac.bd', 'Pankaj', 'Bhowmik', 'Assistant Professor', 'EMP-CSE-020'),
    ('tazel@hstu.ac.bd', 'Md. Tazel', 'Hossan', 'Lecturer', 'EMP-CSE-021'),
    ('ashraful@hstu.ac.bd', 'Md. Ashraful', 'Islam', 'Lecturer', 'EMP-CSE-022'),
    ('fahmina@hstu.ac.bd', 'Fahmina', 'Akhtar', 'Lecturer', 'EMP-CSE-023'),
    ('hanif@hstu.ac.bd', 'Md. Abu', 'Hanif', 'Lecturer', 'EMP-CSE-024'),
]

# Backward-compatible alias for older imports
CURRICULUM_COURSES = [
    (code, title, credits, level, term, dept)
    for code, title, credits, _hours, level, term, _opt, dept, _content in SYLLABUS_COURSES
]

ALL_SEMESTER_DEFAULTS = [
    ('First', 'I', '2024-25'),
    ('First', 'II', '2024-25'),
    ('Second', 'I', '2025-26'),
    ('Second', 'II', '2025-26'),
    ('Third', 'I', '2022-23'),
    ('Third', 'II', '2022-23'),
    ('Fourth', 'I', '2021-22'),
    ('Fourth', 'II', '2021-22'),
]

FIRST_NAMES = [
    'Afsana', 'Arif', 'Ashiqur', 'Asif', 'Fahim', 'Farhan', 'Farzana', 'Hasibul',
    'Ishrat', 'Mahmudul', 'Mehedi', 'Naimur', 'Nasrin', 'Nazmul', 'Nusrat',
    'Rafiqul', 'Rakibul', 'Rifat', 'Sabbir', 'Sadia', 'Shahriar', 'Sharmin',
    'Sumaiya', 'Tahmid', 'Tanvir', 'Tasnim', 'Touhidul', 'Umme', 'Zahid', 'Zubair'
]

LAST_NAMES = [
    'Ahmed', 'Akter', 'Ali', 'Chowdhury', 'Hasan', 'Hossain', 'Islam', 'Jahan',
    'Karim', 'Khan', 'Miah', 'Parvin', 'Rahman', 'Sarker', 'Siddique', 'Sultana'
]

PENDING_TEACHERS = [
    ('pending.teacher1@hstu.ac.bd', 'Kazi', 'Tanvir Ahmed', 'EMP-CSE-025'),
    ('pending.teacher2@hstu.ac.bd', 'Mahmuda', 'Khatun', 'EMP-CSE-026'),
    ('pending.teacher3@hstu.ac.bd', 'Shubhashis', 'Roy', 'EMP-CSE-027'),
]

PENDING_STUDENTS = [
    ('pending.student2402016@hstu.ac.bd', 2402016, 'Nadia', 'Sultana', 'First', 'I'),
    ('pending.student2402017@hstu.ac.bd', 2402017, 'Samiul', 'Haque', 'First', 'I'),
    ('pending.student2302016@hstu.ac.bd', 2302016, 'Tanjila', 'Akter', 'Second', 'I'),
    ('pending.student2202016@hstu.ac.bd', 2202016, 'Mahfuzur', 'Rahman', 'Third', 'I'),
    ('pending.student2102016@hstu.ac.bd', 2102016, 'Shoriful', 'Islam', 'Fourth', 'I'),
]

SEMESTER_CONFIGS = [
    ('First', 'I', '2024-25', 'Batch 24', 24),
    ('Second', 'I', '2023-24', 'Batch 23', 23),
    ('Third', 'I', '2022-23', 'Batch 22', 22),
    ('Fourth', 'I', '2021-22', 'Batch 21', 21),
]

class Command(BaseCommand):
    help = 'Seed HSTU CSE 2017 syllabus courses, HSTU teachers, and dummy students (dry run unless --apply).'

    def add_arguments(self, parser):
        parser.add_argument('--apply', action='store_true', help='Actually commit changes to the database.')
        parser.add_argument('--allow-remote', action='store_true', help='Acknowledge writing to non-SQLite database.')
        parser.add_argument(
            '--courses-and-semesters',
            action='store_true',
            help='Only update all 107 syllabus courses and ensure all 8 semesters have their curriculum courses assigned.',
        )
        parser.add_argument('--students-per-batch', type=int, default=15, help='Number of dummy students per batch (default 15).')
        parser.add_argument('--password', type=str, default=DEFAULT_PASSWORD, help='Default password for seeded accounts.')

    def handle(self, *args, **options):
        is_apply = options['apply']
        allow_remote = options['allow_remote']
        courses_and_semesters = options['courses_and_semesters']
        students_per_batch = options['students_per_batch']
        password = options['password']

        db_vendor = connection.vendor
        db_name = connection.settings_dict.get('NAME')
        self.stdout.write(f'Target Database: {db_vendor} ({db_name})')

        if is_apply and db_vendor != 'sqlite' and not allow_remote:
            raise CommandError(
                'Safety protection: connecting to non-SQLite database without --allow-remote. '
                'Please supply --allow-remote if you intend to seed this database.'
            )

        self.stdout.write(self.style.MIGRATE_HEADING('HSTU CSE Curriculum Seeding Plan:'))
        self.stdout.write(f'  • Curriculum courses to seed: {len(SYLLABUS_COURSES)}')
        if courses_and_semesters:
            self.stdout.write(f'  • Semesters to sync (L1-L4, Term I & II): {len(ALL_SEMESTER_DEFAULTS)}')
        else:
            self.stdout.write(f'  • HSTU CSE faculty members:   {len(HSTU_CSE_TEACHERS)}')
            self.stdout.write(f'  • Semesters configured:       {len(SEMESTER_CONFIGS)}')
            self.stdout.write(f'  • Dummy students per batch:   {students_per_batch} (Total {students_per_batch * len(SEMESTER_CONFIGS)})')
            self.stdout.write(f'  • Pending approval users:     {len(PENDING_TEACHERS)} teachers, {len(PENDING_STUDENTS)} students')

        if not is_apply:
            self.stdout.write(self.style.WARNING('\n[DRY RUN] No changes were written. Run with --apply to commit.'))
            return

        if courses_and_semesters:
            with transaction.atomic():
                courses_created, courses_updated = self._seed_courses()
                semesters_created, semesters_synced, course_infos_created = self._sync_all_semester_courses()
            self.stdout.write(self.style.SUCCESS('\n✓ Successfully updated HSTU CSE 2017 courses and semesters:'))
            self.stdout.write(f'  - Courses: {courses_created} created, {courses_updated} updated with full syllabus')
            self.stdout.write(f'  - Semesters: {semesters_created} created, {semesters_synced} total synced')
            self.stdout.write(f'  - Course Assignments: {course_infos_created} new CourseInfo rows linked')
            return

        hashed_password = make_password(password)
        with transaction.atomic():
            admin_user = self._seed_admin(hashed_password)
            courses_created, courses_updated = self._seed_courses()
            teachers_created = self._seed_teachers(hashed_password)
            semesters_ready, classrooms_ready, course_infos_created, students_enrolled = self._seed_academic_structure(
                students_per_batch, hashed_password
            )
            pending_teachers, pending_students = self._seed_pending_users(hashed_password)

        self.stdout.write(self.style.SUCCESS('\n✓ Successfully seeded HSTU CSE 2017 Curriculum Data:'))
        self.stdout.write(f'  - Courses: {courses_created} created, {courses_updated} existing verified')
        self.stdout.write(f'  - Faculty Teachers: {teachers_created} active teacher accounts')
        self.stdout.write(f'  - Semesters: {semesters_ready} with classrooms {classrooms_ready}')
        self.stdout.write(f'  - Course Assignments: {course_infos_created} CourseInfo rows linked to teachers')
        self.stdout.write(f'  - Students Enrolled: {students_enrolled} across 4 batches')
        self.stdout.write(f'  - Pending Approvals: {pending_teachers} teachers, {pending_students} students (is_verified=False)')
        self.stdout.write(f'  - Default password for accounts: {password}')

    def _seed_courses(self):
        created_count = 0
        updated_count = 0
        for code, title, credits_val, _hours, _level, _term, _opt, dept_override, content in SYLLABUS_COURSES:
            course, created = Course.objects.update_or_create(
                code=code,
                defaults={
                    'title': title,
                    'content': content,
                    'credits': credits_val,
                    'faculty': course_faculty(dept_override),
                    'department': course_department(dept_override),
                    'deleted': False,
                },
            )
            if created:
                created_count += 1
            else:
                updated_count += 1
        return created_count, updated_count

    def _sync_all_semester_courses(self):
        today = timezone.localdate()
        teachers = list(
            TeacherProfile.objects.filter(
                user__department=DEPARTMENT,
                user__deleted=False,
                user__is_verified=True,
            ).order_by('employee_id', 'user__email')
        )
        semesters_created = 0
        semesters_synced = 0
        course_infos_created = 0

        for level, term, default_session in ALL_SEMESTER_DEFAULTS:
            candidates = list(
                Semester.objects.filter(level=level, semester=term, deleted=False)
                .order_by('-is_active', '-session')
            )
            # Prefer an active semester with a session, then any active semester, then one with a session
            semester = next((s for s in candidates if s.is_active and s.session), None)
            if semester is None:
                semester = next((s for s in candidates if s.is_active), None)
            if semester is None:
                semester = next((s for s in candidates if s.session), None)
            if semester is None and candidates:
                semester = candidates[0]

            if semester is None:
                semester = Semester.objects.create(
                    level=level,
                    semester=term,
                    session=default_session,
                    is_active=not level_has_active_semester(level),
                    start_date=today,
                    deleted=False,
                )
                semesters_created += 1

            room = main_classroom(semester)
            semesters_synced += 1

            semester_courses = [
                c for c in SYLLABUS_COURSES
                if c[4] == level and c[5] == term
            ]
            for idx, (code, *_rest) in enumerate(semester_courses):
                course = Course.objects.get(code=code)
                if CourseInfo.objects.filter(semester=semester, course=course, deleted=False).exists():
                    continue
                assigned_teacher = teachers[idx % len(teachers)] if teachers else None
                earlier = CourseInfo.objects.filter(semester=semester, course=course, deleted=True).first()
                if earlier is not None:
                    earlier.classroom = room
                    if earlier.teacher is None:
                        earlier.teacher = assigned_teacher
                    earlier.deleted = False
                    earlier.save(update_fields=['classroom', 'teacher', 'deleted'])
                else:
                    CourseInfo.objects.create(
                        course=course,
                        semester=semester,
                        classroom=room,
                        teacher=assigned_teacher,
                        deleted=False,
                    )
                course_infos_created += 1

        return semesters_created, semesters_synced, course_infos_created

    def _seed_teachers(self, hashed_password):
        count = 0
        for email, first, last, designation, emp_id in HSTU_CSE_TEACHERS:
            user = User.objects.filter(email=email).first()
            if not user:
                user = User.objects.create(
                    email=email,
                    username=email,
                    password=hashed_password,
                    role=User.Role.TEACHER,
                    first_name=first,
                    last_name=last,
                    faculty=FACULTY,
                    department=DEPARTMENT,
                    is_verified=True,
                )
            tp = TeacherProfile.objects.filter(user=user).first()
            if not tp:
                TeacherProfile.objects.get_or_create(
                    user=user,
                    defaults={'employee_id': emp_id}
                )
            count += 1
        return count

    def _seed_academic_structure(self, students_per_batch, hashed_password):
        today = timezone.localdate()
        teachers = list(TeacherProfile.objects.filter(user__department=DEPARTMENT, user__deleted=False))

        semesters_count = 0
        classrooms_count = 0
        course_infos_count = 0
        students_count = 0

        for level, term, session, batch_label, year_prefix in SEMESTER_CONFIGS:
            semester, sem_created = Semester.objects.get_or_create(
                level=level,
                semester=term,
                session=session,
                defaults={'is_active': True, 'start_date': today - timedelta(days=90), 'deleted': False}
            )
            semesters_count += 1
            room = main_classroom(semester)
            classrooms_count += 1

            semester_courses = [
                c for c in CURRICULUM_COURSES
                if c[3] == level and c[4] == term
            ]
            for idx, (code, title, credits_val, _, _, _) in enumerate(semester_courses):
                course = Course.objects.get(code=code)
                assigned_teacher = teachers[idx % len(teachers)] if teachers else None
                ci, ci_created = CourseInfo.objects.get_or_create(
                    course=course,
                    semester=semester,
                    classroom=room,
                    defaults={'teacher': assigned_teacher, 'deleted': False}
                )
                if ci_created:
                    course_infos_count += 1
                elif ci.teacher != assigned_teacher and assigned_teacher is not None:
                    ci.teacher = assigned_teacher
                    ci.save(update_fields=['teacher'])

            dept_code = '02'
            for roll in range(1, students_per_batch + 1):
                student_id = int(f'{year_prefix}{dept_code}{roll:03d}')
                first = FIRST_NAMES[(year_prefix * 7 + roll) % len(FIRST_NAMES)]
                last = LAST_NAMES[(year_prefix * 5 + roll) % len(LAST_NAMES)]
                email = f'student{student_id}@hstu.ac.bd'

                student_profile = StudentProfile.objects.filter(student_id=student_id).first()
                if not student_profile:
                    s_user = User.objects.filter(email=email).first()
                    if not s_user:
                        s_user = User.objects.create(
                            email=email,
                            username=email,
                            password=hashed_password,
                            role=User.Role.STUDENT,
                            first_name=first,
                            last_name=last,
                            faculty=FACULTY,
                            department=DEPARTMENT,
                            is_verified=True,
                        )
                    student_profile = StudentProfile.objects.filter(user=s_user).first()
                    if not student_profile:
                        student_profile = StudentProfile.objects.create(
                            user=s_user,
                            student_id=student_id,
                            current_level=level,
                            current_semester=term,
                        )

                StudentClassroom.objects.get_or_create(
                    student=student_profile,
                    classroom=room,
                    defaults={'joined_at': today - timedelta(days=90)}
                )
                students_count += 1

        return semesters_count, classrooms_count, course_infos_count, students_count

    def _seed_pending_users(self, hashed_password):
        pending_teachers = 0
        for email, first, last, emp_id in PENDING_TEACHERS:
            user = User.objects.filter(email=email).first()
            if not user:
                user = User.objects.create(
                    email=email,
                    username=email,
                    password=hashed_password,
                    role=User.Role.TEACHER,
                    first_name=first,
                    last_name=last,
                    faculty=FACULTY,
                    department=DEPARTMENT,
                    is_verified=False,
                )
            tp = TeacherProfile.objects.filter(user=user).first()
            if not tp:
                TeacherProfile.objects.get_or_create(
                    user=user,
                    defaults={'employee_id': emp_id}
                )
            pending_teachers += 1

        pending_students = 0
        for email, sid, first, last, level, term in PENDING_STUDENTS:
            student_profile = StudentProfile.objects.filter(student_id=sid).first()
            if not student_profile:
                user = User.objects.filter(email=email).first()
                if not user:
                    user = User.objects.create(
                        email=email,
                        username=email,
                        password=hashed_password,
                        role=User.Role.STUDENT,
                        first_name=first,
                        last_name=last,
                        faculty=FACULTY,
                        department=DEPARTMENT,
                        is_verified=False,
                    )
                student_profile = StudentProfile.objects.filter(user=user).first()
                if not student_profile:
                    student_profile = StudentProfile.objects.create(
                        user=user,
                        student_id=sid,
                        current_level=level,
                        current_semester=term,
                    )
            pending_students += 1

        return pending_teachers, pending_students

    def _seed_admin(self, hashed_password):
        admin_email = 'admin@hstu.ac.bd'
        user = User.objects.filter(email=admin_email).first()
        if not user:
            user = User.objects.create(
                email=admin_email,
                username=admin_email,
                password=hashed_password,
                role=User.Role.ADMIN,
                first_name='System',
                last_name='Administrator',
                faculty=FACULTY,
                department=DEPARTMENT,
                is_staff=True,
                is_superuser=True,
                is_verified=True,
            )
        AdminProfile.objects.get_or_create(user=user)
        return user

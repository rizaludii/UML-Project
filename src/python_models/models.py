from __future__ import annotations
from dataclasses import dataclass, field
from datetime import datetime
from typing import List, Optional
import uuid


def new_id() -> str:
    return str(uuid.uuid4())


@dataclass
class Role:
    name: str
    permissions: List[str] = field(default_factory=list)


@dataclass
class EntityUser:
    id: str = field(default_factory=new_id)
    name: str = ""
    email: str = ""
    password_hash: str = ""
    role: Optional[Role] = None
    created_at: datetime = field(default_factory=datetime.utcnow)
    updated_at: datetime = field(default_factory=datetime.utcnow)

    def login(self, email: str, password: str) -> 'Session':
        # simplistic stub: in real app validate password and issue token
        return Session(user_id=self.id)

    def logout(self, session_id: str) -> bool:
        # stub: revoke session
        return True

    def reset_password(self) -> bool:
        # stub: trigger reset flow
        return True


@dataclass
class Grade:
    grade_id: str = field(default_factory=new_id)
    enrollment_id: Optional[str] = None
    value: Optional[str] = None  # e.g., A, B+, 85
    numeric_value: Optional[float] = None
    recorded_at: datetime = field(default_factory=datetime.utcnow)


@dataclass
class Enrollment:
    enrollment_id: str = field(default_factory=new_id)
    student_id: str = ""
    course_id: str = ""
    semester: str = ""
    grade: Optional[Grade] = None
    status: str = "enrolled"
    enroll_date: datetime = field(default_factory=datetime.utcnow)


@dataclass
class Course:
    course_id: str = field(default_factory=new_id)
    code: str = ""
    name: str = ""
    credits: int = 0
    department_id: Optional[str] = None
    lecturer_id: Optional[str] = None
    enrollments: List[Enrollment] = field(default_factory=list)

    def add_student(self, student_id: str, semester: str = "") -> Enrollment:
        e = Enrollment(student_id=student_id, course_id=self.course_id, semester=semester)
        self.enrollments.append(e)
        return e

    def remove_student(self, student_id: str) -> bool:
        before = len(self.enrollments)
        self.enrollments = [e for e in self.enrollments if e.student_id != student_id]
        return len(self.enrollments) < before


@dataclass
class Department:
    department_id: str = field(default_factory=new_id)
    name: str = ""
    head_id: Optional[str] = None
    courses: List[Course] = field(default_factory=list)


@dataclass
class Notification:
    notification_id: str = field(default_factory=new_id)
    user_id: str = ""
    type: str = ""
    message: str = ""
    sent_at: datetime = field(default_factory=datetime.utcnow)
    read_at: Optional[datetime] = None

    def send(self) -> bool:
        # stub: send notification via channel
        self.sent_at = datetime.utcnow()
        return True

    def mark_read(self) -> bool:
        self.read_at = datetime.utcnow()
        return True


@dataclass
class Session:
    session_id: str = field(default_factory=new_id)
    user_id: str = ""
    token: str = field(default_factory=new_id)
    expires_at: datetime = field(default_factory=lambda: datetime.utcnow())

    def revoke(self) -> bool:
        # stub: mark session revoked
        return True


@dataclass
class Assignment:
    assignment_id: str = field(default_factory=new_id)
    course_id: str = ""
    title: str = ""
    description: str = ""
    due_date: Optional[datetime] = None
    submissions: List['Submission'] = field(default_factory=list)

    def create_submission(self, student_id: str, content_url: str) -> 'Submission':
        s = Submission(assignment_id=self.assignment_id, student_id=student_id, content_url=content_url)
        self.submissions.append(s)
        return s


@dataclass
class Submission:
    submission_id: str = field(default_factory=new_id)
    assignment_id: str = ""
    student_id: str = ""
    submitted_at: datetime = field(default_factory=datetime.utcnow)
    content_url: str = ""
    grade: Optional[Grade] = None


@dataclass
class EntityUserMixin:
    # helper mixin if needed for shared behavior
    pass


@dataclass
class Mahasiswa(EntityUser):
    student_id: str = field(default_factory=lambda: "S-" + new_id())
    enrollment_year: Optional[int] = None
    major_id: Optional[str] = None
    gpa: float = 0.0
    enrollments: List[Enrollment] = field(default_factory=list)
    current_courses: List[Course] = field(default_factory=list)

    def enroll(self, course: Course, semester: str) -> Enrollment:
        e = course.add_student(self.student_id, semester)
        self.enrollments.append(e)
        self.current_courses.append(course)
        return e

    def drop_course(self, course_id: str) -> bool:
        self.current_courses = [c for c in self.current_courses if c.course_id != course_id]
        removed = False
        for e in self.enrollments:
            if e.course_id == course_id and e.status == "enrolled":
                e.status = "dropped"
                removed = True
        return removed

    def view_grades(self) -> List[Grade]:
        return [e.grade for e in self.enrollments if e.grade is not None]


@dataclass
class Dosen(EntityUser):
    staff_id: str = field(default_factory=lambda: "D-" + new_id())
    title: Optional[str] = None
    department_id: Optional[str] = None
    courses_taught: List[Course] = field(default_factory=list)

    def assign_grade(self, enrollment: Enrollment, value: str, numeric: Optional[float] = None) -> Grade:
        g = Grade(enrollment_id=enrollment.enrollment_id, value=value, numeric_value=numeric)
        enrollment.grade = g
        return g

    def create_assignment(self, course: Course, title: str, due_date: Optional[datetime] = None) -> Assignment:
        a = Assignment(course_id=course.course_id, title=title, due_date=due_date)
        return a


@dataclass
class Admin(EntityUser):
    admin_id: str = field(default_factory=lambda: "A-" + new_id())
    permissions: List[str] = field(default_factory=list)

    def create_user(self, user: EntityUser) -> EntityUser:
        # stub: persist user in storage
        return user

    def assign_role(self, user: EntityUser, role: Role) -> bool:
        user.role = role
        return True

    def manage_course(self, course: Course, action: str) -> bool:
        # stub: actions like create/update/delete
        return True

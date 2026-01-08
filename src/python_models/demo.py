"""Simple demo showing usage of the academic models."""
from datetime import datetime, timedelta
from python_models.models import (
    Role, Mahasiswa, Dosen, Admin, Course, Department, Assignment
)


def main():
    # create role
    student_role = Role(name="student", permissions=["view_courses", "submit_assignment"])

    # create users
    m = Mahasiswa(name="Rizal", email="rizal@example.com", role=student_role, enrollment_year=2024)
    d = Dosen(name="Dr. Hana", email="hana@example.com")
    a = Admin(name="System Admin", email="admin@example.com")

    # create department and course
    dept = Department(name="Computer Science")
    course = Course(code="CS101", name="Intro to CS", credits=3)
    dept.courses.append(course)

    # assign lecturer and create assignment
    course.lecturer_id = d.staff_id
    assignment = d.create_assignment(course, "Homework 1", due_date=datetime.utcnow() + timedelta(days=7))

    # student enrolls
    m.enroll(course, semester="2024-1")

    # create submission
    sub = assignment.create_submission(student_id=m.student_id, content_url="/submissions/1")

    print("Demo objects:")
    print(m)
    print(d)
    print(course)
    print(assignment)
    print(sub)


if __name__ == '__main__':
    main()

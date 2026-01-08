from django.db import models
from django.contrib.auth.models import AbstractUser


class Role(models.Model):
    name = models.CharField(max_length=50, unique=True)
    permissions = models.JSONField(default=list, blank=True)

    def __str__(self):
        return self.name


class User(AbstractUser):
    ROLE_CHOICES = [
        ('student', 'Student'),
        ('lecturer', 'Lecturer'),
        ('admin', 'Admin'),
    ]
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='student')
    student_id = models.CharField(max_length=64, blank=True, null=True)
    staff_id = models.CharField(max_length=64, blank=True, null=True)
    admin_id = models.CharField(max_length=64, blank=True, null=True)

    enrollment_year = models.IntegerField(blank=True, null=True)
    gpa = models.FloatField(blank=True, null=True)


class Department(models.Model):
    name = models.CharField(max_length=200)
    head = models.ForeignKey('User', null=True, blank=True, on_delete=models.SET_NULL, related_name='headed_departments')

    def __str__(self):
        return self.name


class Course(models.Model):
    code = models.CharField(max_length=20)
    name = models.CharField(max_length=200)
    credits = models.IntegerField(default=0)
    department = models.ForeignKey(Department, null=True, blank=True, on_delete=models.SET_NULL, related_name='courses')
    lecturer = models.ForeignKey('User', null=True, blank=True, on_delete=models.SET_NULL, related_name='courses_taught')

    def __str__(self):
        return f"{self.code} - {self.name}"


class Enrollment(models.Model):
    STATUS_CHOICES = [
        ('enrolled', 'Enrolled'),
        ('dropped', 'Dropped'),
        ('completed', 'Completed'),
    ]
    student = models.ForeignKey('User', on_delete=models.CASCADE, related_name='enrollments')
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='enrollments')
    semester = models.CharField(max_length=20, blank=True, default='')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='enrolled')
    enroll_date = models.DateTimeField(auto_now_add=True)
    grade_value = models.CharField(max_length=10, blank=True, null=True)
    grade_numeric = models.FloatField(blank=True, null=True)

    class Meta:
        unique_together = ('student', 'course', 'semester')

    def __str__(self):
        return f"{self.student} in {self.course} ({self.semester})"


class Assignment(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='assignments')
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    due_date = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"{self.course.code}: {self.title}"


class Submission(models.Model):
    assignment = models.ForeignKey(Assignment, on_delete=models.CASCADE, related_name='submissions')
    student = models.ForeignKey('User', on_delete=models.CASCADE, related_name='submissions')
    submitted_at = models.DateTimeField(auto_now_add=True)
    content_url = models.CharField(max_length=500, blank=True)
    grade_value = models.CharField(max_length=10, blank=True, null=True)
    grade_numeric = models.FloatField(blank=True, null=True)

    def __str__(self):
        return f"Submission {self.id} by {self.student}"


class Notification(models.Model):
    user = models.ForeignKey('User', on_delete=models.CASCADE, related_name='notifications')
    type = models.CharField(max_length=50, blank=True)
    message = models.TextField(blank=True)
    sent_at = models.DateTimeField(auto_now_add=True)
    read_at = models.DateTimeField(null=True, blank=True)

    def mark_read(self):
        from django.utils import timezone
        self.read_at = timezone.now()
        self.save()

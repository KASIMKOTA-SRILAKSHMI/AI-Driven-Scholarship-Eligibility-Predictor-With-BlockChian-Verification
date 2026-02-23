from django.db import models

# Create your models here.
from django.db import models
from django.contrib.auth.models import User

from django.db import models

class Student(models.Model):
    full_name = models.CharField(max_length=150)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=128)
    mobile = models.CharField(max_length=15)

    student_id = models.CharField(max_length=50)
    qualification = models.CharField(max_length=100)
    college_name = models.CharField(max_length=200)

    annual_income = models.IntegerField()
    no_of_times_login = models.IntegerField(default=0)
    last_login_date = models.DateField(null=True, blank=True)
    last_login_time = models.TimeField(null=True, blank=True)

    otp = models.IntegerField(null=True, blank=True)
    otp_status = models.CharField(
        max_length=20,
        default="pending"
    )

    is_verified = models.BooleanField(default=False)
    status = models.CharField(
        max_length=20,
        default="pending"
    )

    created_at = models.DateTimeField(auto_now_add=True)
    profile_image = models.ImageField(
        upload_to="students/profile_images/",
        null=True,
        blank=True
    )

    def __str__(self):
        return self.full_name

class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.name} - {self.subject}"
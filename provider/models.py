from django.db import models
from django.db.models import Avg, Count
# Create your models here.
from django.db import models
from django.db import models

class ScholarshipProvider(models.Model):

    # ================= BASIC DETAILS =================
    organization_name = models.CharField(max_length=200)

    provider_type = models.CharField(
        max_length=50,
        choices=[
            ("Government", "Government"),
            ("Private Organization", "Private Organization"),
            ("University / College", "University / College"),
            ("NGO / Trust", "NGO / Trust"),
        ]
    )

    # ================= CONTACT DETAILS =================
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    address = models.TextField()

    # ================= LOGIN CREDENTIALS =================
    username = models.CharField(max_length=100, unique=True)
    password = models.CharField(max_length=128)  # store hashed password
    aadhaar_number = models.CharField(max_length=12)
    pan_number = models.CharField(max_length=10)

    govt_id_proof = models.FileField(
    upload_to="providers/id_proofs/"
    )

    organization_proof = models.FileField(
    upload_to="providers/organization_docs/"
    )

    # ================= IMAGE =================
    provider_image = models.ImageField(
        upload_to="providers/logos/",
        null=True,
        blank=True
    )

    # ================= OTP VERIFICATION =================
    otp = models.IntegerField(null=True, blank=True)
    otp_status = models.CharField(
        max_length=20,
        default="pending"   # pending / verified
    )

    # ================= ADMIN APPROVAL =================
    is_verified = models.BooleanField(default=False)
    STATUS_CHOICES = [
        ("pending", "Pending"),
        ("approved", "Approved"),
        ("rejected", "Rejected"),
        ("hold", "On Hold"),
        ("blocked", "Blocked"),
    ]
        # ================= IDENTITY VERIFICATION (AUTO) =================
    verification_status = models.CharField(
        max_length=20,
        choices=[
            ("pending", "Pending"),
            ("verified", "Verified"),
            ("suspicious", "Suspicious"),
        ],
        default="pending"
    )

    verification_reason = models.TextField(
        blank=True,
        null=True
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="pending"
    )

    # ================= META =================
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.organization_name
    def trust_score(self):
        data = self.award_feedbacks.aggregate(
            avg_score=Avg("experience_rating"),
            total=Count("id")
        )

        return {
            "score": round(data["avg_score"], 2) if data["avg_score"] else 0.0,
            "count": data["total"]
        }

from django.db import models
from provider.models import ScholarshipProvider

class ProviderFeedback(models.Model):
    provider = models.ForeignKey(
        ScholarshipProvider,
        on_delete=models.CASCADE
    )

    message = models.TextField()
    rating = models.IntegerField(default=5)

    sentiment = models.CharField(
        max_length=20,
        choices=[
            ("positive", "Positive"),
            ("neutral", "Neutral"),
            ("negative", "Negative"),
        ]
    )
    polarity_score = models.FloatField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.provider.organization_name} - {self.sentiment}"

class Scholarship(models.Model):
    provider = models.ForeignKey(
        ScholarshipProvider,
        on_delete=models.CASCADE,
        related_name="scholarships"
    )

    # BASIC INFO
    title = models.CharField(max_length=255)
    scholarship_code = models.CharField(max_length=50, unique=True)
    description = models.TextField()

    # FINANCIAL DETAILS
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    amount_type = models.CharField(
        max_length=50,
        choices=[
            ("one_time", "One Time"),
            ("monthly", "Monthly"),
            ("yearly", "Yearly"),
        ]
    )

    # ELIGIBILITY
    min_percentage = models.DecimalField(max_digits=5, decimal_places=2)
    max_family_income = models.DecimalField(max_digits=10, decimal_places=2)
    category_allowed = models.CharField(
        max_length=100,
        help_text="General / OBC / SC / ST / Minority / All"
    )
    course_allowed = models.CharField(max_length=200)

    # APPLICATION RULES
    total_slots = models.IntegerField()
    renewable = models.BooleanField(default=False)
    documents_required = models.TextField()

    # DATES
    start_date = models.DateField()
    deadline = models.DateField()

    # STATUS
    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


# providerapp/models.py
from django.db import models
from django.utils import timezone
from mainapp.models import Student

class ScholarshipApplication(models.Model):
    STATUS_CHOICES = [
        ("pending", "Pending"),
        ("approved", "Approved"),
        ("rejected", "Rejected"),
        ("awarded", "Awarded"),
    ]

    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE,
        related_name="applications"
    )

    scholarship = models.ForeignKey(
        Scholarship,
        on_delete=models.CASCADE,
        related_name="applications"
    )

    # ---------- AI RESULT ----------
    ai_score = models.IntegerField()
    ai_verdict = models.CharField(max_length=32)
    ai_explanation = models.TextField()

    # ---------- STATUS ----------
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="pending"
    )

    provider_remark = models.TextField(blank=True, null=True)
    updated_at = models.DateTimeField(auto_now=True)
    applied_at = models.DateTimeField(default=timezone.now)

    class Meta:
        unique_together = ("student", "scholarship")
        ordering = ["-applied_at"]

    def __str__(self):
        return f"{self.student.full_name} → {self.scholarship.title}"

class Notification(models.Model):
    user = models.ForeignKey(Student, on_delete=models.CASCADE)
    application = models.ForeignKey(ScholarshipApplication, on_delete=models.CASCADE)
    title = models.CharField(max_length=255)
    message = models.TextField()
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

# provider/models.py
class AuditLog(models.Model):
    actor = models.ForeignKey(
        ScholarshipProvider,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )
    application = models.ForeignKey(
        ScholarshipApplication,
        on_delete=models.CASCADE
    )
    action = models.CharField(max_length=50)
    reason = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.created_at} | {self.action}"

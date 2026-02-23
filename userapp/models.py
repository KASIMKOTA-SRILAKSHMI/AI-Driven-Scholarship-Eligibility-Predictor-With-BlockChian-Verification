from django.db import models

# Create your models here.
from django.db import models
from mainapp.models import Student
class Feedback(models.Model):
    student = models.ForeignKey(
        "mainapp.Student",  # adjust if your student model name differs
        on_delete=models.CASCADE
    )
    message = models.TextField()
    sentiment = models.CharField(
        max_length=20,
        choices=[
            ("positive", "Positive"),
            ("neutral", "Neutral"),
            ("negative", "Negative"),
        ]
    )
    rating = models.IntegerField(default=5)

    polarity_score = models.FloatField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.student} - {self.sentiment}"

from django.db import models



class StudentAcademicDetails(models.Model):
    student = models.OneToOneField(
        Student,
        on_delete=models.CASCADE,
        related_name="academic"
    )

    tenth_board = models.CharField(max_length=50)
    tenth_percentage = models.DecimalField(max_digits=5, decimal_places=2)

    twelfth_board = models.CharField(max_length=50)
    twelfth_percentage = models.DecimalField(max_digits=5, decimal_places=2)

    course = models.CharField(max_length=100)
    branch = models.CharField(max_length=100)
    year_of_study = models.PositiveIntegerField()

    current_cgpa = models.DecimalField(max_digits=4, decimal_places=2)

    updated_at = models.DateTimeField(auto_now=True)
    
class StudentFinancialDetails(models.Model):
    student = models.OneToOneField(
        Student,
        on_delete=models.CASCADE,
        related_name="financial"
    )

    family_annual_income = models.PositiveIntegerField(null=True, blank=True)
    parent_name = models.CharField(max_length=100, blank=True)
    parent_occupation = models.CharField(max_length=100, blank=True)

    income_source = models.CharField(
        max_length=50,
        choices=[
            ("salary", "Salary"),
            ("business", "Business"),
            ("agriculture", "Agriculture"),
            ("daily_wage", "Daily Wage"),
            ("other", "Other"),
        ],
        blank=True
    )

    category = models.CharField(
        max_length=20,
        choices=[
            ("general", "General"),
            ("obc", "OBC"),
            ("sc", "SC"),
            ("st", "ST"),
            ("minority", "Minority"),
        ],
        blank=True
    )

    is_disabled = models.BooleanField(default=False)
    family_members = models.PositiveIntegerField(null=True, blank=True)
    earning_members = models.PositiveIntegerField(null=True, blank=True)

    updated_at = models.DateTimeField(auto_now=True)


from django.db import models
from django.utils import timezone

from django.db import models
from django.utils import timezone
from mainapp.models import Student


class StudentDocument(models.Model):
    """
    Stores student-uploaded documents,
    anchors them on blockchain, and supports verification.
    """

    # -------------------------
    # Ownership
    # -------------------------
    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE,
        related_name="documents"
    )

    # -------------------------
    # Document Type
    # -------------------------
    DOCUMENT_TYPES = [
        ("tenth_marksheet", "10th Marksheet"),
        ("twelfth_marksheet", "12th Marksheet"),
        ("bonafide", "Bonafide Certificate"),
        ("income_certificate", "Income Certificate"),
        ("parent_income", "Parent Income Proof"),
        ("caste_certificate", "Caste Certificate"),
        ("minority_certificate", "Minority Certificate"),
        ("disability_certificate", "Disability Certificate"),
        ("id_proof", "ID Proof"),
    ]

    document_type = models.CharField(
        max_length=50,
        choices=DOCUMENT_TYPES
    )

    # -------------------------
    # File Info
    # -------------------------
    original_filename = models.CharField(
        max_length=255
    )

    document_file = models.FileField(
        upload_to="student_documents/"
    )

    file_size = models.BigIntegerField()

    uploaded_at = models.DateTimeField(
        default=timezone.now
    )

    metadata_hash = models.CharField(
        max_length=66,
        blank=True,
        null=True,
        help_text="Hash of document metadata (filename, size, timestamp)"
    )

    # -------------------------
    # Hashing & Blockchain
    # -------------------------
    local_hash = models.CharField(
        max_length=66,
        blank=True,
        null=True,
        help_text="SHA-256 hash of uploaded document"
    )

    onchain_hash = models.CharField(
        max_length=66,
        blank=True,
        null=True,
        help_text="Hash stored on blockchain"
    )

    tx_hash = models.CharField(
        max_length=66,
        blank=True,
        null=True,
        help_text="Blockchain transaction hash"
    )

    chain_name = models.CharField(
        max_length=32,
        blank=True,
        null=True,
        help_text="Blockchain network name"
    )

    is_anchored = models.BooleanField(
        default=False,
        help_text="Whether document is anchored on blockchain"
    )

    # -------------------------
    # Blockchain Metrics
    # -------------------------
    block_number = models.BigIntegerField(
        null=True,
        blank=True
    )

    gas_used = models.BigIntegerField(
        null=True,
        blank=True
    )

    gas_limit = models.BigIntegerField(
        null=True,
        blank=True
    )

    # -------------------------
    # Status
    # -------------------------
    is_active = models.BooleanField(
        default=True
    )

    # -------------------------
    # Meta
    # -------------------------
    class Meta:
        unique_together = ("student", "document_type")
        ordering = ["-uploaded_at"]
        indexes = [
            models.Index(fields=["student"]),
            models.Index(fields=["uploaded_at"]),
            models.Index(fields=["is_anchored"]),
        ]

    def __str__(self):
        return f"{self.student.full_name} - {self.get_document_type_display()}"

from cryptography.fernet import Fernet
from django.conf import settings
from provider.models import ScholarshipProvider
class UserAISettings(models.Model):
    student = models.OneToOneField(
        Student,
        null=True, 
        on_delete=models.CASCADE,
        related_name="ai_settings"
    )
    provider = models.ForeignKey(
        ScholarshipProvider,
        null=True,
        blank=True,
        on_delete=models.CASCADE
    )
    status = models.CharField(
        max_length=20,
        default="active",   # active | quota_exceeded | invalid
    )
    encrypted_gemini_key = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def has_key(self):
        return bool(self.encrypted_gemini_key)
    def set_key(self, raw_key: str):
        f = Fernet(settings.AI_KEY_SECRET)
        self.encrypted_gemini_key = f.encrypt(raw_key.encode()).decode()

    def get_key(self) -> str:
        f = Fernet(settings.AI_KEY_SECRET)
        return f.decrypt(self.encrypted_gemini_key.encode()).decode()

    from django.conf import settings
from cryptography.fernet import Fernet

from django.db import models
from provider.models import ScholarshipProvider, ScholarshipApplication
from mainapp.models import Student
from django.db.models import Avg, Count

class ScholarshipAwardFeedback(models.Model):
    """
    Feedback collected from student after scholarship is AWARDED
    """

    application = models.OneToOneField(
        ScholarshipApplication,
        on_delete=models.CASCADE,
        related_name="award_feedback"
    )

    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE
    )

    provider = models.ForeignKey(
        ScholarshipProvider,
        on_delete=models.CASCADE,
        related_name="award_feedbacks"
    )

    # Q1: Did you receive the scholarship amount?
    received_amount = models.BooleanField(
        help_text="Did the student receive the scholarship amount?"
    )

    # Q2: Experience with provider (1–5)
    experience_rating = models.PositiveSmallIntegerField(
        choices=[
            (1, "Very Bad"),
            (2, "Bad"),
            (3, "Average"),
            (4, "Good"),
            (5, "Excellent"),
        ],
        help_text="Student experience rating for the provider"
    )

    # Q3: Optional comments
    comments = models.TextField(
        blank=True,
        null=True,
        help_text="Additional comments from student"
    )

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Scholarship Award Feedback"
        verbose_name_plural = "Scholarship Award Feedbacks"
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.student.full_name} → {self.provider.organization_name}"
   
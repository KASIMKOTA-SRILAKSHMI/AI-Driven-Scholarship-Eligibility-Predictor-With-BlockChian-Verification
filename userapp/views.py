from django.shortcuts import render
from django.shortcuts import render, redirect
from mainapp.models import Student
from django.contrib import messages
# Create your views here.
from mainapp.models import Student

from userapp.models import (
    StudentAcademicDetails,
    StudentFinancialDetails,
    StudentDocument
)

def student_dashboard(request):
    student_id = request.session.get("student_id")
    if not student_id:
        return redirect("student_login")

    student = Student.objects.get(id=student_id)

    completed = {
        "basic": True,
        "academic": StudentAcademicDetails.objects.filter(student=student).exists(),
        "financial": StudentFinancialDetails.objects.filter(student=student).exists(),
        "documents": StudentDocument.objects.filter(student=student).exists(),
    }

    completed_count = sum(1 for v in completed.values() if v)
    completion_percent = completed_count * 25

    return render(request, "user/dashboard.html", {
        "student": student,
        "completed": completed,
        "completion_percent": completion_percent,
    })

def student_profile(request):
    student_id = request.session.get("student_id")
    if not student_id:
        return redirect("student_login")

    student = Student.objects.get(id=student_id)

    if request.method == "POST":
        student.full_name = request.POST.get("full_name")
        student.mobile = request.POST.get("mobile")
        student.qualification = request.POST.get("qualification")
        student.college_name = request.POST.get("college_name")
        student.annual_income = int(request.POST.get("annual_income"))
        if request.FILES.get("profile_image"):
            student.profile_image = request.FILES.get("profile_image")
        student.save()

        messages.success(request, "Profile updated successfully.")
        return redirect("student_profile")

    return render(request, "user/student-profile.html", {
        "student": student
    })
from django.shortcuts import render, redirect
from django.contrib import messages
from userapp.models import Feedback
from userapp.utils.sentiment import analyze_sentiment
from userapp.models import Student  # adjust name if needed

from django.shortcuts import render, redirect
from django.contrib import messages
from userapp.models import Feedback
from userapp.utils.sentiment import analyze_sentiment

def submit_feedback(request):
    student_id = request.session.get("student_id")

    if not student_id:
        return redirect("student_login")
    student = Student.objects.get(id=student_id)

    if request.method == "POST":
        message = request.POST.get("message", "").strip()
        rating = int(request.POST.get("rating", 5))  # ⭐ default = 5

        if not message:
            messages.error(request, "Feedback cannot be empty.")
            return redirect("submit_feedback")

        # Sentiment analysis
        sentiment, score = analyze_sentiment(message)

        # Save feedback
        Feedback.objects.create(
            student_id=student_id,
            message=message,
            rating=rating,
            sentiment=sentiment,
            polarity_score=score
        )

        messages.success(request, "Thank you for your feedback ❤️")
        return redirect("submit_feedback")

    return render(request, "user/feedback.html", {"student": student })


def student_logout(request):
    # Clear all session data
    request.session.flush()

    messages.success(request, "You have been logged out successfully.")
    return redirect("student_login")

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages


from userapp.models import StudentAcademicDetails

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from userapp.models import Student, StudentAcademicDetails

def student_academic_details(request):
    student = get_object_or_404(Student, pk=request.session.get("student_id"))
    record = StudentAcademicDetails.objects.filter(student=student).first()

    # 🔹 controls read-only vs edit mode
    edit_mode = request.GET.get("edit") == "1"

    if request.method == "POST":

        required_fields = [
            "tenth_board",
            "tenth_percentage",
            "twelfth_board",
            "twelfth_percentage",
            "course",
            "branch",
            "year_of_study",
            "current_cgpa",
        ]

        missing = [f for f in required_fields if not request.POST.get(f)]
        if missing:
            messages.warning(
                request,
                "Please complete all academic details before saving."
            )
            return render(
                request,
                "user/academic_details.html",
                {
                    "record": record,
                    "edit_mode": True,  # 🔹 force edit mode on error
                }
            )

        # 🔹 CREATE or UPDATE (SAFE WAY)
        if record is None:
            record = StudentAcademicDetails(student=student)

        record.tenth_board = request.POST.get("tenth_board")
        record.tenth_percentage = request.POST.get("tenth_percentage")
        record.twelfth_board = request.POST.get("twelfth_board")
        record.twelfth_percentage = request.POST.get("twelfth_percentage")
        record.course = request.POST.get("course")
        record.branch = request.POST.get("branch")
        record.year_of_study = request.POST.get("year_of_study")
        record.current_cgpa = request.POST.get("current_cgpa")

        record.save()

        messages.success(request, "Academic details saved successfully")

        # 🔹 after save → show read-only view
        return redirect("student_academic_details")

    # 🔹 GET request
    return render(
        request,
        "user/academic_details.html",
        {
            "record": record,
            "edit_mode": edit_mode, 
            "student": student,
        }
    )

from userapp.models import StudentFinancialDetails

from django.contrib import messages

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from userapp.models import Student, StudentFinancialDetails

def student_financial_details(request):
    student = get_object_or_404(Student, pk=request.session.get("student_id"))
    record = StudentFinancialDetails.objects.filter(student=student).first()

    # 🔹 edit mode via URL ?edit=1
    edit_mode = request.GET.get("edit") == "1"

    if request.method == "POST":

        required_fields = [
            "family_annual_income",
            "parent_name",
            "parent_occupation",
            "income_source",
            "category",
            "family_members",
            "earning_members",
        ]

        missing = [f for f in required_fields if not request.POST.get(f)]

        if missing:
            messages.warning(request, "Please complete all financial details.")
            return render(
                request,
                "user/financial_details.html",
                {
                    "record": record,
                    "edit_mode": True,  # force edit on validation error
                },
            )

        if record is None:
            record = StudentFinancialDetails(student=student)

        # 🔹 save / update
        record.family_annual_income = int(request.POST.get("family_annual_income"))
        record.parent_name = request.POST.get("parent_name")
        record.parent_occupation = request.POST.get("parent_occupation")
        record.income_source = request.POST.get("income_source")
        record.category = request.POST.get("category")
        record.is_disabled = bool(request.POST.get("is_disabled"))
        record.family_members = int(request.POST.get("family_members"))
        record.earning_members = int(request.POST.get("earning_members"))

        record.save()

        messages.success(request, "Financial details saved successfully")

        # 🔹 after save → show read-only view
        return redirect("student_financial_details")

    # 🔹 GET request
    return render(
        request,
        "user/financial_details.html",
        {
            "record": record,
            "edit_mode": edit_mode,
             "student": student,
        },
    )


import hashlib
from django.core.files.storage import default_storage
from userapp.models import StudentDocument
import hashlib
from django.shortcuts import get_object_or_404, redirect, render
from django.contrib import messages
from django.db import transaction

from userapp.models import StudentDocument
from mainapp.models import Student


import hashlib
from django.shortcuts import get_object_or_404, redirect, render
from django.contrib import messages
from mainapp.models import Student
from userapp.models import StudentDocument


def student_documents(request):
    student = get_object_or_404(
        Student,
        pk=request.session.get("student_id")
    )

    if request.method == "POST":
        doc_type = request.POST.get("document_type")
        doc_file = request.FILES.get("document_file")

        if not doc_type or not doc_file:
            messages.error(request, "All fields are required.")
            return redirect("student_documents")

        # -------------------------------------------------
        # 1️⃣ SAVE DOCUMENT FIRST (NEVER LOSE FILE)
        # -------------------------------------------------
        document, _ = StudentDocument.objects.update_or_create(
            student=student,
            document_type=doc_type,
            defaults={
                "document_file": doc_file,
                "original_filename": doc_file.name,
                "file_size": doc_file.size,
            }
        )

        # -------------------------------------------------
        # 2️⃣ COMPUTE FILE HASH (SHA-256)
        # -------------------------------------------------
        h = hashlib.sha256()
        with document.document_file.open("rb") as f:
            for chunk in iter(lambda: f.read(8192), b""):
                h.update(chunk)

        document.local_hash = h.hexdigest()

        # -------------------------------------------------
        # 3️⃣ COMPUTE METADATA HASH
        # -------------------------------------------------
        metadata = {
            "filename": document.original_filename,
            "file_size": document.file_size,
            "uploaded_at": document.uploaded_at.isoformat(),
        }

        document.metadata_hash = hashlib.sha256(
            json.dumps(metadata, sort_keys=True).encode()
        ).hexdigest()

        document.save(
            update_fields=[
                "local_hash",
                "metadata_hash",
            ]
        )

        # -------------------------------------------------
        # 4️⃣ TRY BLOCKCHAIN ANCHORING (FAIL-SAFE)
        # -------------------------------------------------
        try:
            (
                tx_hash,
                onchain_hash,
                chain_name,
                block_number,
                gas_used,
                gas_limit,
            ) = anchor_student_document_onchain(
                document,
                student.id
            )

            document.tx_hash = tx_hash
            document.onchain_hash = onchain_hash
            document.chain_name = chain_name
            document.block_number = block_number
            document.gas_used = gas_used
            document.gas_limit = gas_limit
            document.is_anchored = True

            document.save(
                update_fields=[
                    "tx_hash",
                    "onchain_hash",
                    "chain_name",
                    "block_number",
                    "gas_used",
                    "gas_limit",
                    "is_anchored",
                ]
            )

            messages.success(
                request,
                "Document uploaded and anchored on blockchain successfully."
            )

        except Exception as e:
            print("BLOCKCHAIN ERROR:", e)
            messages.warning(
                request,
                "Document uploaded successfully, but blockchain anchoring failed."
            )

        return redirect("student_documents")

    # -------------------------------------------------
    # 5️⃣ ALWAYS FETCH DOCUMENTS
    # -------------------------------------------------
    documents = StudentDocument.objects.filter(student=student)

    return render(
        request,
        "user/documents.html",
        {
            "student": student,
            "documents": documents,
        }
    )

import hashlib
from userapp.utils.file_hash import compute_uploaded_file_hash
from userapp.utils.web3_helpers import (
    send_add_entry_tx_from_hex,
    extract_vc_hash_from_receipt,
)

import hashlib
from userapp.utils.web3_helpers import (
    send_add_entry_tx_from_hex,
    extract_vc_hash_from_receipt,
)

import hashlib
from userapp.utils.web3_conn import web3, is_connected



def anchor_student_document_onchain(student_document, student_id):
    """
    Anchors student document hash on blockchain.
    Returns:
    tx_hash, onchain_hash, chain_name, block_number, gas_used, gas_limit
    """

    # -------------------------------------------------
    # 1️⃣ ENSURE LOCAL HASH EXISTS
    # -------------------------------------------------
    if not student_document.local_hash:
        h = hashlib.sha256()
        with student_document.document_file.open("rb") as f:
            for chunk in iter(lambda: f.read(8192), b""):
                h.update(chunk)

        student_document.local_hash = h.hexdigest()
        student_document.save(update_fields=["local_hash"])

    # -------------------------------------------------
    # 2️⃣ PRIVACY-PRESERVING STUDENT HASH
    # -------------------------------------------------
    student_hash_hex = hashlib.sha256(
        str(student_id).encode()
    ).hexdigest()

    # -------------------------------------------------
    # 3️⃣ SEND TRANSACTION
    # -------------------------------------------------
    receipt_or_tx = send_add_entry_tx_from_hex(
        student_hash_hex,
        student_document.local_hash,
        wait_receipt=True
    )

    tx_hash = None
    onchain_hash = None
    chain_name = "Ethereum"
    block_number = None
    gas_used = None
    gas_limit = None

    # -------------------------------------------------
    # 4️⃣ NORMALIZE TX / RECEIPT
    # -------------------------------------------------
    if isinstance(receipt_or_tx, dict):
        tx_hash = (
            receipt_or_tx.get("tx_hash")
            or receipt_or_tx.get("transactionHash")
        )
        receipt = receipt_or_tx.get("receipt")
    else:
        receipt = receipt_or_tx
        txh = getattr(receipt_or_tx, "transactionHash", None)
        if txh:
            tx_hash = txh.hex() if hasattr(txh, "hex") else str(txh)

    if tx_hash and not tx_hash.startswith("0x"):
        tx_hash = "0x" + tx_hash

    # -------------------------------------------------
    # 5️⃣ EXTRACT EVENT + BLOCKCHAIN METADATA
    # -------------------------------------------------
    if receipt:
        onchain_hash = extract_vc_hash_from_receipt(receipt)

        try:
            if is_connected():
                block_number = receipt.blockNumber
                gas_used = receipt.gasUsed

                tx = web3.eth.get_transaction(tx_hash)
                gas_limit = tx.gas
        except Exception:
            pass

    return (
        tx_hash,
        onchain_hash,
        chain_name,
        block_number,
        gas_used,
        gas_limit,
    )

from django.shortcuts import render, get_object_or_404
from mainapp.models import Student
from userapp.models import StudentDocument


def student_blockchain_records(request):
    student = get_object_or_404(
        Student,
        pk=request.session.get("student_id")
    )

    documents = StudentDocument.objects.filter(student=student)

    return render(
        request,
        "user/blockchain_records.html",
        {
            "student": student,
            "documents": documents
        }
    )
from django.shortcuts import get_object_or_404, redirect
from django.contrib import messages
from userapp.models import StudentDocument
import os

def delete_student_document(request, doc_id):
    student_id = request.session.get("student_id")
    if not student_id:
        messages.error(request, "Please login first.")
        return redirect("student_login")

    document = get_object_or_404(
        StudentDocument,
        pk=doc_id,
        student_id=student_id
    )

    # delete file from storage
    if document.document_file:
        document.document_file.delete(save=False)

    document.delete()

    messages.success(request, "Document deleted successfully.")
    return redirect("student_documents")


def verify_student_document(document):
    if not document.is_anchored:
        return False, "Document not anchored on blockchain."

    h = hashlib.sha256()
    with document.document_file.open("rb") as f:
        for chunk in iter(lambda: f.read(8192), b""):
            h.update(chunk)

    recomputed_hash = h.hexdigest()

    if recomputed_hash == document.document_hash:
        return True, "Document verified successfully."
    else:
        return False, "Document verification failed (hash mismatch)."


from django.shortcuts import render, get_object_or_404
from django.contrib import messages

from userapp.models import (
    Student,
    StudentAcademicDetails,
    StudentFinancialDetails,
    StudentDocument
)



from django.shortcuts import render, get_object_or_404
from provider.models import Scholarship
from mainapp.models import Student
from userapp.utils.ai_eligibility import check_scholarship_eligibility

from django.db.models import Avg
from userapp.models import ScholarshipAwardFeedback

from django.shortcuts import render, get_object_or_404
from django.db.models import Avg

from provider.models import Scholarship
from mainapp.models import Student
from userapp.models import ScholarshipAwardFeedback
from userapp.utils.ai_eligibility import check_scholarship_eligibility


def student_scholarships(request):
    # 1️⃣ Get logged-in student
    student = get_object_or_404(
        Student,
        pk=request.session.get("student_id")
    )

    # 2️⃣ Get all active scholarships
    scholarships = Scholarship.objects.filter(is_active=True)

    # 3️⃣ Eligibility results (scholarship_id → result)
    eligibility_results = {}

    # 4️⃣ Trust scores per provider (provider_id → FLOAT score)
    trust_scores = {}

    feedback_data = (
        ScholarshipAwardFeedback.objects
        .values("provider_id")
        .annotate(avg_score=Avg("experience_rating"))
    )

    for row in feedback_data:
        avg = row["avg_score"]
        if avg is not None:
            trust_scores[row["provider_id"]] = float(round(avg, 1))
        else:
            trust_scores[row["provider_id"]] = 0.0

    # 5️⃣ Run AI eligibility check per scholarship
    for sch in scholarships:
        eligibility_results[sch.id] = check_scholarship_eligibility(student, sch)

    # 6️⃣ Render page
    return render(
        request,
        "user/scholarships.html",
        {
            "student": student,
            "scholarships": scholarships,
            "eligibility_results": eligibility_results,
            "trust_scores": trust_scores,
        }
    )


from django.shortcuts import render, get_object_or_404
from mainapp.models import Student
from userapp.models import (
    StudentAcademicDetails,
    StudentFinancialDetails,
    StudentDocument
)

def ai_eligibility_info(request):
    student = get_object_or_404(
        Student,
        pk=request.session.get("student_id")
    )

    academic = StudentAcademicDetails.objects.filter(student=student).exists()
    financial = StudentFinancialDetails.objects.filter(student=student).exists()
    documents = StudentDocument.objects.filter(student=student).exists()

    completed = {
        "Basic Profile": True,
        "Academic Details": academic,
        "Financial Details": financial,
        "Documents": documents,
    }

    total_sections = len(completed)
    completed_count = sum(1 for v in completed.values() if v)
    completion_percent = int((completed_count / total_sections) * 100)

    # ✅ STEP INDEX (KEY FIX)
    step_count = completed_count   # 1–4 (perfect for UI)

    # 🎯 Missing section names
    missing_sections = [name for name, done in completed.items() if not done]

    return render(
        request,
        "user/ai_eligibility_info.html",
        {
            "student": student,
            "completed": completed,
            "completion_percent": completion_percent,
            "step_count": step_count,              # ⭐ NEW
            "missing_sections": missing_sections,
        }
    )


def scholarship_detail(request, pk):
    scholarship = get_object_or_404(
        Scholarship,
        pk=pk,
        is_active=True
    )

    return render(
        request,
        "user/scholarship_detail.html",
        {"scholarship": scholarship}
    )
def student_profile_preview(request):
    student = get_object_or_404(
        Student,
        pk=request.session.get("student_id")
    )

    academic = StudentAcademicDetails.objects.filter(student=student).first()
    financial = StudentFinancialDetails.objects.filter(student=student).first()
    documents = StudentDocument.objects.filter(student=student)

    return render(
        request,
        "user/profile_preview.html",
        {
            "student": student,
            "academic": academic,
            "financial": financial,
            "documents": documents,
        }
    )

from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from userapp.models import UserAISettings

from django.shortcuts import render, get_object_or_404
from userapp.models import Student, UserAISettings

def ai_settings_view(request):
    student = get_object_or_404(
        Student,
        pk=request.session.get("student_id")
    )

    ai_settings = UserAISettings.objects.filter(student=student).first()

    status = "not_set"
    if ai_settings and ai_settings.encrypted_gemini_key:
        status = ai_settings.status or "active"

    return render(
        request,
        "user/ai_settings.html",
        {
            "ai_status": status,
            "ai_settings": ai_settings,
            "student": student,
        }
    )
from django.views.decorators.http import require_POST

from django.http import JsonResponse
from userapp.models import UserAISettings


def has_ai_key(request):
    student_id = request.session.get("student_id")
    if not student_id:
        return JsonResponse({"has_key": False})

    has_key = UserAISettings.objects.filter(
        student_id=student_id,
        encrypted_gemini_key__isnull=False
    ).exclude(encrypted_gemini_key="").exists()

    return JsonResponse({"has_key": has_key})


from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.views.decorators.csrf import csrf_exempt
import json

from userapp.models import UserAISettings
@require_POST
def ai_save_key(request):
    student_id = request.session.get("student_id")
    if not student_id:
        return JsonResponse(
            {"success": False, "error": "Not authenticated"},
            status=403
        )

    data = json.loads(request.body)
    api_key = data.get("api_key", "").strip()

    if not api_key:
        return JsonResponse(
            {"success": False, "error": "Empty key"},
            status=400
        )

    student = get_object_or_404(Student, pk=student_id)

    ai_settings, _ = UserAISettings.objects.get_or_create(
        student=student
    )

    ai_settings.set_key(api_key)
    ai_settings.status = "active"
    ai_settings.save()

    return JsonResponse({"success": True})

from cryptography.fernet import Fernet
from django.conf import settings

fernet = Fernet(settings.AI_KEY_SECRET)

def encrypt_value(key: str) -> str:
    return fernet.encrypt(key.encode()).decode()

def decrypt_value(enc: str) -> str:
    return fernet.decrypt(enc.encode()).decode()


# userapp/views.py
from django.shortcuts import get_object_or_404, redirect
from django.contrib import messages
from provider.models import ScholarshipApplication
def apply_for_scholarship(request, scholarship_id):
    student = get_object_or_404(
        Student,
        pk=request.session.get("student_id")
    )

    scholarship = get_object_or_404(
        Scholarship,
        pk=scholarship_id,
        is_active=True
    )

    # Prevent duplicate apply
    if ScholarshipApplication.objects.filter(
        student=student,
        scholarship=scholarship
    ).exists():
        messages.warning(request, "You have already applied.")
        return redirect("scholarship_detail", scholarship_id)

    # Get AI eligibility result (already computed)
    ai_result = check_scholarship_eligibility(student, scholarship)

    if not ai_result["eligible"]:
        messages.error(request, "You are not eligible for this scholarship.")
        return redirect("scholarship_detail", scholarship_id)

    ScholarshipApplication.objects.create(
        student=student,
        scholarship=scholarship,
        ai_score=ai_result["score"],
        ai_verdict=ai_result["verdict"],
        ai_explanation=ai_result["reason"]
    )

    messages.success(request, "Application submitted successfully.")
    return redirect("student_applications")

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from provider.models import ScholarshipApplication
from mainapp.models import Student
from django.db.models import Count, Q

def student_applications(request):
    student_id = request.session.get("student_id")
    if not student_id:
        messages.error(request, "Please login first.")
        return redirect("student_login")

    student = get_object_or_404(Student, pk=student_id)

    applications = (
        ScholarshipApplication.objects
        .filter(student=student)
        .select_related("scholarship", "scholarship__provider")
        .annotate(
            awarded_count=Count(
                "scholarship__applications",
                filter=Q(scholarship__applications__status="awarded")
            )
        )
        .order_by("-applied_at")
    )

    return render(
        request,
        "user/my_applications.html",
        {
            "student": student,
            "applications": applications
        }
    )


from provider.models import Notification
def user_notifications(request):
    student_id = request.session.get("student_id")
    if not student_id:
        return redirect("student_login")

    student = get_object_or_404(Student, id=student_id)

    notifications = Notification.objects.filter(
        user=student
    ).order_by("-created_at")

    return render(
        request,
        "user/notifications.html",
        {"notifications": notifications, "student": student,}
    )
from provider.models import Notification
def user_notification_detail(request, notif_id):
    student_id = request.session.get("student_id")
    if not student_id:
        return redirect("student_login")
    student = get_object_or_404(Student, id=student_id)

    notification = get_object_or_404(
        Notification,
        id=notif_id,
        user_id=student_id
    )

    # mark as read
    if not notification.is_read:
        notification.is_read = True
        notification.save()

    application = notification.application
    scholarship = application.scholarship

    return render(
        request,
        "user/notification_detail.html",
        {
            "notification": notification,
            "application": application,
            "scholarship": scholarship,
            "student": student
        }
    )

# provider/views.py (or appropriate app)

from django.shortcuts import get_object_or_404, redirect
from django.contrib import messages
from provider.models import ScholarshipApplication
from userapp.models import ScholarshipAwardFeedback
from mainapp.models import Student


def submit_award_feedback(request, application_id):
    student_id = request.session.get("student_id")
    if not student_id:
        messages.error(request, "Please login first.")
        return redirect("student_login")

    student = get_object_or_404(Student, id=student_id)

    application = get_object_or_404(
        ScholarshipApplication,
        id=application_id,
        student=student,
        status="awarded"
    )

    if hasattr(application, "award_feedback"):
        messages.info(request, "Feedback already submitted.")
        return redirect("user_notifications")

    if request.method == "POST":
        ScholarshipAwardFeedback.objects.create(
            application=application,
            student=student,
            provider=application.scholarship.provider,
            received_amount=request.POST.get("received_amount") == "yes",
            experience_rating=int(request.POST.get("experience_rating")),
            comments=request.POST.get("comments", "").strip()
        )

        messages.success(request, "Thank you for your feedback!")

    # ✅ FIXED REDIRECT
    return redirect("student_applications")

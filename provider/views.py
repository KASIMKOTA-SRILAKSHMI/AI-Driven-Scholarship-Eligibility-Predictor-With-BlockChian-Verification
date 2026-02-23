from django.shortcuts import render
from django.shortcuts import render, redirect
from .models import ScholarshipProvider

# Create your views here.
from django.shortcuts import render, redirect
from provider.models import ScholarshipProvider, ScholarshipApplication

def provider_dashboard(request):
    provider_id = request.session.get("provider_login")

    if not provider_id:
        return redirect("scholarship_provider_login")

    provider = ScholarshipProvider.objects.get(id=provider_id)

    # ✅ COUNT OF AWARDED STUDENTS
    scholarships_provided = ScholarshipApplication.objects.filter(
        scholarship__provider=provider,
        status="awarded"
    ).count()

    context = {
        "provider": provider,
        "scholarships_provided": scholarships_provided,
    }

    return render(request, "provider/dashboard.html", context)


from django.shortcuts import redirect
from django.contrib import messages

def scholarship_provider_logout(request):
    # Remove provider session
    request.session.pop("provider_login", None)

    messages.success(request, "Logged out successfully.")
    return redirect("scholarship_provider_login")
from django.shortcuts import render, redirect, get_object_or_404
from provider.models import ScholarshipProvider

from django.shortcuts import render, redirect, get_object_or_404
from provider.models import ScholarshipProvider

def provider_profile(request):
    provider_id = request.session.get("provider_login")

    if not provider_id:
        return redirect("scholarship_provider_login")

    provider = get_object_or_404(ScholarshipProvider, id=provider_id)

    # ✅ TRUST SCORE
    trust = provider.trust_score()

    return render(
        request,
        "provider/provider_profile.html",
        {
            "provider": provider,
            "trust": trust
        }
    )


def edit_provider_profile(request):
    provider_id = request.session.get("provider_login")

    if not provider_id:
        return redirect("scholarship_provider_login")

    provider = get_object_or_404(ScholarshipProvider, id=provider_id)

    provider_type_choices = ScholarshipProvider._meta.get_field(
        "provider_type"
    ).choices

    if request.method == "POST":
        provider.organization_name = request.POST.get("organization_name")
        provider.provider_type = request.POST.get("provider_type")
        provider.phone = request.POST.get("phone")
        provider.address = request.POST.get("address")

        if request.FILES.get("provider_image"):
            provider.provider_image = request.FILES["provider_image"]

        provider.save()
        messages.success(request, "Profile updated successfully ✅")
        return redirect("provider_profile")

    return render(
        request,
        "provider/edit_provider_profile.html",
        {
            "provider": provider,
            "provider_type_choices": provider_type_choices,
        }
    )
from django.shortcuts import render, redirect
from django.contrib import messages
from provider.models import ScholarshipProvider, ProviderFeedback
from userapp.utils.sentiment import analyze_sentiment

def provider_submit_feedback(request):
    provider_id = request.session.get("provider_login")

    if not provider_id:
        return redirect("scholarship_provider_login")

    provider = ScholarshipProvider.objects.get(id=provider_id)

    if request.method == "POST":
        message = request.POST.get("message", "").strip()
        rating = int(request.POST.get("rating", 5))

        if not message:
            messages.error(request, "Feedback cannot be empty.")
            return redirect("provider_submit_feedback")

        sentiment, score = analyze_sentiment(message)

        ProviderFeedback.objects.create(
            provider=provider,
            message=message,
            rating=rating,
            sentiment=sentiment,
            polarity_score=score
        )

        messages.success(request, "Thank you for your feedback ❤️")
        return redirect("provider_submit_feedback")

    return render(
        request,
        "provider/feedback.html",
        {"provider": provider}
    )
from django.shortcuts import render, get_object_or_404
from .models import Scholarship, ScholarshipProvider

def provider_scholarships(request):
    provider_id = request.session.get("provider_login")

    provider = get_object_or_404(
        ScholarshipProvider,
        pk=provider_id
    )

    scholarships = Scholarship.objects.filter(provider=provider)

    return render(
        request,
        "provider/scholarships_posted.html",
        {"scholarships": scholarships , "provider": provider}
    )
from django.shortcuts import get_object_or_404, redirect
from django.contrib import messages
from provider.models import Scholarship

def close_scholarship(request, pk):
    provider_id = request.session.get("provider_login")
    scholarship = get_object_or_404(
        Scholarship,
        pk=pk,
        provider_id=provider_id
    )

    scholarship.is_active = False
    scholarship.save(update_fields=["is_active"])

    messages.success(request, "Scholarship closed successfully.")
    return redirect("provider_scholarships")

from django.shortcuts import render, get_object_or_404, redirect
from provider.models import Scholarship

def provider_scholarship_detail(request, pk):
    provider_id = request.session.get("provider_login")
    if not provider_id:
        return redirect("scholarship_provider_login")

    scholarship = get_object_or_404(
        Scholarship,
        pk=pk,
        provider_id=provider_id
    )
    provider = get_object_or_404(
        ScholarshipProvider,
        pk=provider_id
    )
    return render(
        request,
        "provider/scholarship_detail.html",
        {"scholarship": scholarship ,  "provider": provider}
    )

from django.contrib import messages

def edit_scholarship(request, pk):
    provider_id = request.session.get("provider_login")
    if not provider_id:
        return redirect("scholarship_provider_login")

    scholarship = get_object_or_404(
        Scholarship,
        pk=pk,
        provider_id=provider_id
    )

    provider = get_object_or_404(
        ScholarshipProvider,
        pk=provider_id
    )

    if request.method == "POST":
        scholarship.title = request.POST.get("title")
        scholarship.scholarship_code = request.POST.get("scholarship_code")
        scholarship.description = request.POST.get("description")

        scholarship.amount = request.POST.get("amount")
        scholarship.amount_type = request.POST.get("amount_type")

        scholarship.min_percentage = request.POST.get("min_percentage")
        scholarship.max_family_income = request.POST.get("max_family_income")
        scholarship.category_allowed = request.POST.get("category_allowed")
        scholarship.course_allowed = request.POST.get("course_allowed")

        scholarship.total_slots = request.POST.get("total_slots")
        scholarship.renewable = bool(request.POST.get("renewable"))
        scholarship.documents_required = request.POST.get("documents_required")

        scholarship.start_date = request.POST.get("start_date")
        scholarship.deadline = request.POST.get("deadline")

        scholarship.save()

        # ✅ SUCCESS MESSAGE
        messages.success(request, "Scholarship updated successfully")

        return redirect("provider_scholarship_detail", pk=scholarship.id)

    return render(
        request,
        "provider/edit_scholarship.html",
        {
            "scholarship": scholarship,
            "provider": provider
        }
    )


from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Scholarship, ScholarshipProvider

def create_scholarship(request):
    provider_id = request.session.get("provider_login")
    if not provider_id:
        return redirect("scholarship_provider_login")

    provider = get_object_or_404(ScholarshipProvider, id=provider_id)

    if request.method == "POST":
        Scholarship.objects.create(
            provider=provider,
            title=request.POST.get("title"),
            scholarship_code=request.POST.get("scholarship_code"),
            description=request.POST.get("description"),

            amount=request.POST.get("amount"),
            amount_type=request.POST.get("amount_type"),

            min_percentage=request.POST.get("min_percentage"),
            max_family_income=request.POST.get("max_family_income"),
            category_allowed=request.POST.get("category_allowed"),
            course_allowed=request.POST.get("course_allowed"),

            total_slots=request.POST.get("total_slots"),
            renewable=bool(request.POST.get("renewable")),
            documents_required=request.POST.get("documents_required"),

            start_date=request.POST.get("start_date"),
            deadline=request.POST.get("deadline"),
        )

        messages.success(request, "Scholarship published successfully 🎉")
        return redirect("provider_scholarships")

    return render(request, "provider/create_scholarship.html", {"provider": provider})
from provider.models import ScholarshipApplication
# providerapp/views.py
def provider_applications(request):
    provider_id = request.session.get("provider_login")
    if not provider_id:
        return redirect("scholarship_provider_login")

    provider = get_object_or_404(ScholarshipProvider, id=provider_id)

    applications = ScholarshipApplication.objects.filter(
        scholarship__provider=provider
    ).select_related("student", "scholarship")

    return render(
        request,
        "provider/applications.html",
        {"applications": applications, "provider": provider}
    )
from django.db.models import Count, Q

def provider_applications(request):
    provider_id = request.session.get("provider_login")
    if not provider_id:
        return redirect("scholarship_provider_login")

    provider = get_object_or_404(ScholarshipProvider, id=provider_id)

    applications = (
        ScholarshipApplication.objects
        .filter(scholarship__provider=provider)
        .select_related("student", "scholarship")
        .annotate(
            awarded_count=Count(
                "scholarship__applications",
                filter=Q(scholarship__applications__status="awarded")
            )
        )
    )

    return render(
        request,
        "provider/applications.html",
        {
            "applications": applications,
            "provider": provider
        }
    )

from django.shortcuts import render, redirect, get_object_or_404
from provider.models import ScholarshipApplication, ScholarshipProvider
from userapp.models import StudentAcademicDetails, StudentFinancialDetails

from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render

def provider_application_detail(request, app_id):
    provider_id = request.session.get("provider_login")
    if not provider_id:
        return redirect("scholarship_provider_login")

    provider = get_object_or_404(
        ScholarshipProvider,
        id=provider_id
    )

    application = get_object_or_404(
        ScholarshipApplication,
        pk=app_id,
        scholarship__provider=provider
    )

    student = application.student

    # Related data
    academic = StudentAcademicDetails.objects.filter(student=student).first()
    financial = StudentFinancialDetails.objects.filter(student=student).first()
    documents = student.documents.all()

    # 🔥 HANDLE APPROVE / REJECT
    if request.method == "POST":
        action = request.POST.get("action")

        if action == "approve":
            application.status = "approved"

            Notification.objects.create(
                user=application.student,
                application=application,
                title="Scholarship Approved 🎉",
                message=f"Your application for {application.scholarship.title} has been approved."
            )

            messages.success(request, "Application approved successfully")

        elif action == "reject":
            application.status = "rejected"

            Notification.objects.create(
                user=application.student,
                application=application,
                title="Scholarship Rejected",
                message=f"Your application for {application.scholarship.title} has been rejected."
            )

            messages.error(request, "Application rejected")

        application.save()
        return redirect("provider_application_detail", app_id=app_id)

    return render(
        request,
        "provider/application_detail.html",
        {
            "application": application,
            "student": student,
            "academic": academic,
            "financial": financial,
            "documents": documents,
            "provider": provider,
        }
    )

import hashlib
from datetime import datetime
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from web3 import Web3

from provider.models import ScholarshipApplication
from userapp.models import StudentDocument
from userapp.utils.web3_conn import web3, is_connected


import hashlib
from datetime import datetime
from django.shortcuts import get_object_or_404, redirect, render
from django.contrib import messages
from provider.models import ScholarshipApplication
from userapp.models import StudentDocument
from userapp.utils.web3_conn import web3, is_connected


def provider_verify_document(request, app_id, doc_id):
    provider_id = request.session.get("provider_login")
    if not provider_id:
        messages.error(request, "Please login first.")
        return redirect("scholarship_provider_login")

    # 🔐 OWNERSHIP CHECK
    application = get_object_or_404(
        ScholarshipApplication,
        pk=app_id,
        scholarship__provider_id=provider_id
    )

    document = get_object_or_404(
        StudentDocument,
        pk=doc_id,
        student=application.student
    )

    # -----------------------------
    # SNAPSHOT HASHES
    # -----------------------------
    stored_local_hash = document.local_hash
    stored_onchain_hash = document.onchain_hash
    tx_hash = document.tx_hash

    # -----------------------------
    # LIVE FILE HASH (RECOMPUTE)
    # -----------------------------
    h = hashlib.sha256()
    with document.document_file.open("rb") as f:
        for chunk in iter(lambda: f.read(8192), b""):
            h.update(chunk)

    live_hash = h.hexdigest()

    # -----------------------------
    # 🔐 HASH NORMALIZATION (CRITICAL FIX)
    # -----------------------------
    def normalize(h):
        if not h:
            return None
        return h.lower().replace("0x", "").strip()

    live_norm = normalize(live_hash)
    snapshot_norm = normalize(stored_local_hash)
    onchain_norm = normalize(stored_onchain_hash)

    # -----------------------------
    # ✅ VERIFICATION LOGIC (FIXED)
    # -----------------------------
    snapshot_match = live_norm == snapshot_norm
    onchain_match = snapshot_norm == onchain_norm

    verified = snapshot_match and onchain_match
    tampered = not verified

    # -----------------------------
    # BLOCKCHAIN DETAILS (OPTIONAL)
    # -----------------------------
    tx_details = {}

    if tx_hash and is_connected():
        try:
            th = tx_hash if tx_hash.startswith("0x") else "0x" + tx_hash
            tx = web3.eth.get_transaction(th)
            receipt = web3.eth.get_transaction_receipt(th)
            block = web3.eth.get_block(receipt.blockNumber)

            tx_details = {
                "block_number": receipt.blockNumber,
                "block_hash": block.hash.hex(),
                "timestamp": datetime.fromtimestamp(block.timestamp),
                "gas_used": receipt.gasUsed,
                "gas_limit": tx.gas,
                "from_address": tx["from"],
                "to_address": tx["to"],
            }
        except Exception:
            pass

    return render(
        request,
        "provider/document_verification_result.html",
        {
            "application": application,
            "document": document,
            "verified": verified,
            "tampered": tampered,
            "live_hash": live_hash,
            "stored_hash": stored_local_hash,
            "onchain_hash": stored_onchain_hash,
            "tx_hash": tx_hash,
            "tx_details": tx_details,
        }
    )

from provider.models import Notification
def user_notification_detail(request, notif_id):
    student_id = request.session.get("student_id")
    if not student_id:
        return redirect("student_login")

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
            "scholarship": scholarship
        }
    )

from django.db.models import Count, Q, F

def provider_approved_students(request):
    provider_id = request.session.get("provider_login")
    if not provider_id:
        return redirect("scholarship_provider_login")

    provider = get_object_or_404(ScholarshipProvider, id=provider_id)

    # 🔑 Scholarships that still have available slots
    scholarships_with_slots = (
        Scholarship.objects
        .filter(provider=provider)
        .annotate(
            awarded_count=Count(
                "applications",
                filter=Q(applications__status="awarded")
            )
        )
        .filter(awarded_count__lt=F("total_slots"))
    )

    # ✅ Approved applications ONLY for scholarships with slots
    approved_applications = ScholarshipApplication.objects.filter(
        scholarship__in=scholarships_with_slots,
        status="approved"
    ).select_related("student", "scholarship")

    return render(
        request,
        "provider/approved_students.html",
        {
            "applications": approved_applications,
            "scholarships": scholarships_with_slots,
            "provider": provider
        }
    )



import json
from django.http import JsonResponse
from django.shortcuts import render, redirect, get_object_or_404
from userapp.models import UserAISettings
from provider.models import ScholarshipProvider


def provider_ai_settings(request):
    provider_id = request.session.get("provider_login")
    if not provider_id:
        return redirect("scholarship_provider_login")

    provider = get_object_or_404(ScholarshipProvider, id=provider_id)

    ai_settings = UserAISettings.objects.filter(provider=provider).first()

    ai_status = ai_settings.status if ai_settings else "not_set"

    return render(
        request,
        "provider/ai_settings.html",
        {
            "provider": provider,
            "ai_status": ai_status
        }
    )


def provider_has_ai_key(request):
    provider_id = request.session.get("provider_login")
    if not provider_id:
        return JsonResponse({"has_key": False})

    has_key = UserAISettings.objects.filter(
        provider_id=provider_id,
        encrypted_gemini_key__isnull=False
    ).exclude(encrypted_gemini_key="").exists()

    return JsonResponse({"has_key": has_key})
from django.views.decorators.http import require_POST

@require_POST
def provider_ai_save_key(request):
    provider_id = request.session.get("provider_login")
    if not provider_id:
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

    provider = get_object_or_404(
        ScholarshipProvider,
        pk=provider_id
    )

    ai_settings, _ = UserAISettings.objects.get_or_create(
        provider=provider
    )

    ai_settings.set_key(api_key)
    ai_settings.status = "active"
    ai_settings.save()

    return JsonResponse({"success": True})

from django.contrib import messages
from provider.models import Notification   # whatever model you already use
import json
import google.generativeai as genai

import json
import google.generativeai as genai

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages

from provider.models import (
    ScholarshipProvider,
    Scholarship,
    ScholarshipApplication,
    Notification,
    AuditLog
)
from userapp.models import (
    UserAISettings,
    StudentAcademicDetails,
    StudentFinancialDetails
)


import json
import re
import google.generativeai as genai

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages

from provider.models import (
    ScholarshipProvider,
    Scholarship,
    ScholarshipApplication,
    Notification,
    AuditLog
)
from userapp.models import (
    UserAISettings,
    StudentAcademicDetails,
    StudentFinancialDetails
)


def extract_json_from_text(text):
    match = re.search(r'(\[.*\])', text, re.DOTALL)
    if not match:
        raise ValueError("No JSON found in AI response")
    return json.loads(match.group(1))


def provider_ai_ranking(request, scholarship_id):
    # 🔐 AUTH CHECK
    provider_id = request.session.get("provider_login")
    if not provider_id:
        return redirect("scholarship_provider_login")

    provider = get_object_or_404(ScholarshipProvider, id=provider_id)
    scholarship = get_object_or_404(
        Scholarship,
        id=scholarship_id,
        provider=provider
    )

    # ✅ COUNT ALREADY AWARDED STUDENTS (NEW)
    awarded_count = ScholarshipApplication.objects.filter(
        scholarship=scholarship,
        status="awarded"
    ).count()

    # 🚫 STOP IF SLOTS FULL (NEW)
    if awarded_count >= scholarship.total_slots:
        messages.info(
            request,
            "All scholarship slots are already filled."
        )
        return redirect("provider_approved_students")

    # ✅ Approved applications only (UNCHANGED)
    applications = ScholarshipApplication.objects.filter(
        scholarship=scholarship,
        status="approved"
    ).select_related("student")

    if not applications.exists():
        messages.warning(request, "No approved students available")
        return redirect("provider_approved_students")

    # 🔑 AI SETTINGS (UNCHANGED)
    ai_settings = UserAISettings.objects.filter(
        provider=provider,
        status="active"
    ).first()

    if not ai_settings:
        messages.error(request, "AI key not configured")
        return redirect("provider_ai_settings")

    # 🔐 Configure Gemini (UNCHANGED)
    genai.configure(api_key=ai_settings.get_key())
    model = genai.GenerativeModel("models/gemini-2.5-flash")

    # -----------------------------
    # 📦 PREPARE DATA (UNCHANGED)
    # -----------------------------
    student_data = []

    for app in applications:
        academic = StudentAcademicDetails.objects.filter(
            student=app.student
        ).first()

        financial = StudentFinancialDetails.objects.filter(
            student=app.student
        ).first()

        academic_score = 0
        if academic and academic.current_cgpa is not None:
            academic_score = float(academic.current_cgpa) * 10

        student_data.append({
            "application_id": app.id,
            "academic_score": academic_score,
            "family_income": (
                financial.family_annual_income
                if financial else 999999
            ),
        })

    # -----------------------------
    # 🧠 AI PROMPT (SLOT FIX ADDED)
    # -----------------------------
    remaining_slots = scholarship.total_slots - awarded_count

    prompt = f"""
You are an AI system ranking students for a scholarship.

Rules:
- Lower family income gets higher priority
- For similar income, higher academic_score wins
- Available slots: {remaining_slots}

IMPORTANT:
- Output ONLY valid JSON
- No markdown
- No explanation outside JSON

Return JSON exactly like:
[
  {{
    "application_id": 1,
    "final_score": 92.5,
    "reason": "Low income with strong academic performance"
  }}
]

Student data:
{json.dumps(student_data, indent=2)}
"""

    # -----------------------------
    # 🤖 AI CALL (UNCHANGED)
    # -----------------------------
    try:
        response = model.generate_content(prompt)
        ai_results = extract_json_from_text(response.text)
    except Exception as e:
        print("AI ERROR:", e)
        messages.error(request, "AI ranking failed. Please try again.")
        return redirect("provider_approved_students")

    # -----------------------------
    # 🔄 MAP + SORT (UNCHANGED)
    # -----------------------------
    app_map = {app.id: app for app in applications}
    ranked_results = []

    for row in ai_results:
        app = app_map.get(row.get("application_id"))
        if not app:
            continue

        ranked_results.append({
            "application": app,
            "final_score": row.get("final_score", 0),
            "reason": row.get("reason", "AI-based decision")
        })

    ranked_results.sort(
        key=lambda x: x["final_score"],
        reverse=True
    )

    # ✅ ONLY SELECTED CANDIDATES (FIXED)
    selected_results = ranked_results[:remaining_slots]

    # -----------------------------
    # 🎉 AWARD ACTION (ENHANCED)
    # -----------------------------
    if request.method == "POST" and request.POST.get("award") == "yes":

        # 🏆 AWARD SELECTED STUDENTS
        for row in selected_results:
            app = row["application"]
            app.status = "awarded"
            app.save()

            Notification.objects.create(
                user=app.student,
                application=app,
                title="🎉 Scholarship Awarded",
                message=f"You have been awarded the scholarship: {scholarship.title}"
            )

            AuditLog.objects.create(
                actor=provider,
                application=app,
                action="SCHOLARSHIP_AWARDED",
                reason=row["reason"]
            )

        # 🚫 MARK REMAINING APPROVED AS NOT SELECTED (NEW)
        ScholarshipApplication.objects.filter(
            scholarship=scholarship,
            status="approved"
        ).exclude(
            id__in=[r["application"].id for r in selected_results]
        ).update(status="not_selected")

        messages.success(
            request,
            f"Scholarship awarded to {len(selected_results)} students"
        )

        return redirect("provider_approved_students")

    # -----------------------------
    # 📄 RENDER (UNCHANGED)
    # -----------------------------
    return render(
        request,
        "provider/ai_ranking.html",
        {
            "scholarship": scholarship,
            "ranked_results": selected_results,
            "slots": remaining_slots,
            "provider": provider
        }
    )


def provider_ai_single_student_rank(request, app_id):
    # 🔐 AUTH
    provider_id = request.session.get("provider_login")
    if not provider_id:
        return redirect("scholarship_provider_login")

    provider = get_object_or_404(ScholarshipProvider, id=provider_id)

    application = get_object_or_404(
        ScholarshipApplication,
        id=app_id,
        scholarship__provider=provider,
        status="approved"
    )

    scholarship = application.scholarship

    # 🔑 AI SETTINGS
    ai_settings = UserAISettings.objects.filter(
        provider=provider,
        status="active"
    ).first()

    if not ai_settings:
        messages.error(request, "AI key not configured")
        return redirect("provider_ai_settings")

    # 🔐 Configure Gemini
    genai.configure(api_key=ai_settings.get_key())
    model = genai.GenerativeModel("models/gemini-2.5-flash")

    # ✅ ALL approved students (same logic)
    applications = ScholarshipApplication.objects.filter(
        scholarship=scholarship,
        status="approved"
    ).select_related("student")

    student_data = []

    for app in applications:
        academic = StudentAcademicDetails.objects.filter(
            student=app.student
        ).first()

        financial = StudentFinancialDetails.objects.filter(
            student=app.student
        ).first()

        academic_score = float(academic.current_cgpa) * 10 if academic else 0
        income = financial.family_annual_income if financial else 999999

        student_data.append({
            "application_id": app.id,
            "academic_score": academic_score,
            "family_income": income
        })

    # 🧠 PROMPT
    prompt = f"""
You are ranking students for a scholarship.

Rules:
- Lower family income gets higher priority
- For similar income, higher academic_score wins

Return ONLY valid JSON like:
[
  {{
    "application_id": 1,
    "final_score": 92.5,
    "reason": "Low income with strong academics"
  }}
]

Student data:
{json.dumps(student_data, indent=2)}
"""

    try:
        response = model.generate_content(prompt)
        ai_results = extract_json_from_text(response.text)
    except Exception:
        messages.error(request, "AI ranking failed")
        return redirect("provider_approved_students")

    # 🔄 SORT RESULTS
    ai_results.sort(
        key=lambda x: x["final_score"],
        reverse=True
    )

    # 🏆 FIND THIS STUDENT RANK
    rank_position = None
    final_score = None
    reason = None

    for index, row in enumerate(ai_results, start=1):
        if row["application_id"] == application.id:
            rank_position = index
            final_score = row["final_score"]
            reason = row["reason"]
            break

    return render(
        request,
        "provider/ai_single_student_rank.html",
        {
            "application": application,
            "scholarship": scholarship,
            "rank": rank_position,
            "final_score": final_score,
            "reason": reason,
            "provider": provider
        }
    )


# def provider_ai_ranking(request, scholarship_id):
#     # 🔐 AUTH CHECK
#     provider_id = request.session.get("provider_login")
#     if not provider_id:
#         return redirect("scholarship_provider_login")

#     provider = get_object_or_404(
#         ScholarshipProvider,
#         id=provider_id
#     )

#     scholarship = get_object_or_404(
#         Scholarship,
#         id=scholarship_id,
#         provider=provider
#     )

#     # ✅ Only approved applications are ranked
#     applications = ScholarshipApplication.objects.filter(
#         scholarship=scholarship,
#         status="approved"
#     ).select_related("student")

#     # 🔑 AI KEY CHECK
#     ai_settings = UserAISettings.objects.filter(
#         provider=provider,
#         status="active"
#     ).first()

#     if not ai_settings:
#         messages.error(request, "AI key not configured")
#         return redirect("provider_ai_settings")

#     # -----------------------------
#     # 🧠 AI RANKING LOGIC
#     # -----------------------------
#     ranked_results = []

#     for app in applications:
#         score = (
#             app.ai_score * 0.6 +
#             (100 - (app.student.financial.family_annual_income / 100000)) * 0.4
#         )

#         ranked_results.append({
#             "application": app,
#             "final_score": round(score, 2),
#             "reason": "High academic score with low family income"
#         })

#     ranked_results.sort(
#         key=lambda x: x["final_score"],
#         reverse=True
#     )

#     # -----------------------------
#     # 🎉 AWARD ACTION (ONLY PLACE FOR AUDIT LOG)
#     # -----------------------------
#     if request.method == "POST" and request.POST.get("award") == "yes":
#         winners = ranked_results[:scholarship.total_slots]

#         for row in winners:
#             app = row["application"]

#             # 1️⃣ UPDATE STATUS
#             app.status = "awarded"
#             app.save()

#             # 2️⃣ STUDENT NOTIFICATION
#             Notification.objects.create(
#                 user=app.student,
#                 application=app,
#                 title="🎉 Scholarship Awarded",
#                 message=f"You have been awarded the scholarship: {scholarship.title}"
#             )

#             # 3️⃣ AUDIT LOG (ADMIN ONLY)
#             AuditLog.objects.create(
#                 actor=provider,
#                 application=app,
#                 action="SCHOLARSHIP_AWARDED",
#                 reason="AI ranking final result"
#             )

#         messages.success(
#             request,
#             f"Scholarship awarded to top {scholarship.total_slots} candidates"
#         )

#         return redirect("provider_approved_students")

#     # -----------------------------
#     # 📄 PAGE RENDER
#     # -----------------------------
#     return render(
#         request,
#         "provider/ai_ranking.html",
#         {
#             "scholarship": scholarship,
#             "ranked_results": ranked_results,
#             "slots": scholarship.total_slots,
#             "provider": provider
#         }
#     )

def provider_awarded_students(request):
    provider_id = request.session.get("provider_login")
    if not provider_id:
        return redirect("scholarship_provider_login")

    provider = get_object_or_404(ScholarshipProvider, id=provider_id)

    awarded_apps = ScholarshipApplication.objects.filter(
        scholarship__provider=provider,
        status="awarded"
    ).select_related("student", "scholarship")

    return render(
        request,
        "provider/awarded_students.html",
        {
            "applications": awarded_apps,
            "provider": provider
        }
    )

from provider.models import AuditLog

def admin_audit_logs(request):
    logs = AuditLog.objects.select_related(
        "actor",
        "application",
        "application__student",
        "application__scholarship"
    ).order_by("-created_at")

    return render(
        request,
        "admin/audit_logs.html",
        {"logs": logs}
    )

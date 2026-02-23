from django.shortcuts import render
from django.shortcuts import render, redirect, get_object_or_404

from django.contrib import messages
# ----------------------------
# Admin Dashboard
# ----------------------------
from django.shortcuts import render
from mainapp.models import Student


def admin_dashboard(request):

    # ================= STUDENTS =================
    total_students = Student.objects.count()
    pending_students = Student.objects.filter(status="pending").count()

    # ================= SCHOLARSHIP PROVIDERS =================
    total_providers = ScholarshipProvider.objects.count()
    pending_providers = ScholarshipProvider.objects.filter(status="pending").count()
    recent_students = Student.objects.order_by("-created_at")[:5]
    recent_providers = ScholarshipProvider.objects.order_by("-created_at")[:5]

    context = {
        "total_students": total_students,
        "pending_students": pending_students,
        "total_providers": total_providers,
        "pending_providers": pending_providers,
        "recent_students": recent_students,
        "recent_providers": recent_providers,
    }

    return render(request, "admin/admin_dashboard.html", context)



def adminlogout(request):
    messages.info(request, "You are logged out.")
    return redirect("admin_login")

from mainapp.models import Student

def admin_students(request):
    students = Student.objects.all().order_by("-id")
    return render(request, "admin/students.html", {
        "students": students
    })



def admin_pending_students(request):
    students = Student.objects.filter(status="pending")
    return render(request, "admin/pending_students.html", {
        "students": students
    })


def approve_student(request, student_id):
    student = get_object_or_404(Student, id=student_id)
    student.status = "approved"
    student.save()
    messages.success(request, f"{student.full_name} approved successfully.")
    return redirect("admin_pending_students")


def reject_student(request, student_id):
    student = get_object_or_404(Student, id=student_id)
    student.status = "rejected"
    student.save()
    messages.error(request, f"{student.full_name} rejected.")
    return redirect("admin_pending_students")
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from provider.models import ScholarshipProvider  # adjust import if needed


def admin_scholarship_providers(request):
    providers = ScholarshipProvider.objects.all().order_by("-created_at")
    return render(
        request,
        "admin/scholarship-providers.html",
        {"providers": providers}
    )


def approve_scholarship_provider(request, provider_id):
    provider = get_object_or_404(ScholarshipProvider, id=provider_id)
    provider.status = "approved"
    provider.is_verified = True
    provider.save()

    messages.success(request, "Scholarship Provider approved successfully.")
    return redirect("admin_scholarship_providers")


def reject_scholarship_provider(request, provider_id):
    provider = get_object_or_404(ScholarshipProvider, id=provider_id)
    provider.status = "rejected"
    provider.is_verified = False
    provider.save()

    messages.warning(request, "Scholarship Provider rejected.")
    return redirect("admin_scholarship_providers")
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
\


def admin_pending_scholarship_providers(request):
    providers = ScholarshipProvider.objects.filter(
        status="pending"
    ).order_by("-created_at")

    return render(
        request,
        "admin/pending-scholarship-providers.html",
        {"providers": providers}
    )


from django.shortcuts import render
from userapp.models import Feedback

def admin_js_feedback(request):
    feedbacks = Feedback.objects.select_related("student").order_by("-created_at")

    return render(request, "admin/student-feedback.html", {
        "feedbacks": feedbacks
    })

from provider.models import ProviderFeedback

def admin_emp_feedback(request):
    feedbacks = ProviderFeedback.objects.select_related("provider").order_by("-created_at")

    return render(request, "admin/provider_feedback.html", {
        "feedbacks": feedbacks
    })

from django.shortcuts import render, get_object_or_404
from userapp.models import Student
from provider.models import ScholarshipProvider, Scholarship, ScholarshipApplication


# 👤 STUDENT PROFILE
def admin_student_detail(request, student_id):
    student = get_object_or_404(Student, id=student_id)
    return render(
        request,
        "admin/student_detail.html",
        {"student": student}
    )


# 🏢 PROVIDER PROFILE
from django.db.models import Count
from provider.models import ScholarshipApplication

from django.db.models import Count
from provider.models import ScholarshipApplication

def admin_provider_details(request, provider_id):
    provider = get_object_or_404(ScholarshipProvider, id=provider_id)

    applications = ScholarshipApplication.objects.filter(
        scholarship__provider=provider
    )

    context = {
        "provider": provider,
        "total_applications": applications.count(),
        "approved_count": applications.filter(status="approved").count(),
        "rejected_count": applications.filter(status="rejected").count(),
        "awarded_count": applications.filter(status="awarded").count(),
        "active_scholarships": provider.scholarships.filter(is_active=True).count(),
    }

    return render(
        request,
        "admin/provider_detail.html",
        context
    )


# 📄 APPLICATION DETAIL
from django.shortcuts import get_object_or_404, render

from provider.models import ScholarshipApplication, AuditLog
from userapp.models import StudentAcademicDetails, StudentFinancialDetails, StudentDocument


def admin_application_detail(request, app_id):
    application = get_object_or_404(
        ScholarshipApplication,
        id=app_id
    )

    student = application.student

    academic = StudentAcademicDetails.objects.filter(student=student).first()
    financial = StudentFinancialDetails.objects.filter(student=student).first()
    documents = StudentDocument.objects.filter(student=student, is_active=True)

    audit_logs = AuditLog.objects.filter(application=application).order_by("-created_at")

    return render(
        request,
        "admin/application_detail.html",
        {
            "application": application,
            "student": student,
            "academic": academic,
            "financial": financial,
            "documents": documents,
            "audit_logs": audit_logs,
        }
    )

# 🎓 SCHOLARSHIP DETAIL
def admin_scholarship_detail(request, scholarship_id):
    scholarship = get_object_or_404(Scholarship, id=scholarship_id)
    return render(
        request,
        "admin/scholarship_detail.html",
        {"scholarship": scholarship}
    )

from django.db.models import Count
from provider.models import Scholarship, ScholarshipApplication
from provider.models import ScholarshipProvider, Scholarship
from provider.models import ScholarshipApplication
from userapp.models import ScholarshipAwardFeedback
from django.shortcuts import get_object_or_404, render

def admin_provider_detail(request, provider_id):
    provider = get_object_or_404(ScholarshipProvider, id=provider_id)

    scholarships = Scholarship.objects.filter(provider=provider)

    applications = ScholarshipApplication.objects.filter(
        scholarship__provider=provider
    ).select_related("student", "scholarship")

    # ✅ TRUST SCORE
    trust = provider.trust_score()

    # ✅ ALL FEEDBACKS (Admin visibility)
    feedbacks = ScholarshipAwardFeedback.objects.filter(
        provider=provider
    ).select_related(
        "student", "application", "application__scholarship"
    )

    context = {
        "provider": provider,

        # TRUST
        "trust": trust,
        "feedbacks": feedbacks,

        # COUNTS
        "total_scholarships": scholarships.count(),
        "total_applications": applications.count(),
        "approved_count": applications.filter(status="approved").count(),
        "rejected_count": applications.filter(status="rejected").count(),
        "awarded_count": applications.filter(status="awarded").count(),

        # LISTS
        "scholarships": scholarships,
        "applications": applications,
    }

    return render(
        request,
        "admin/provider_detail_action.html",
        context
    )

def hold_scholarship_provider(request, provider_id):
    provider = get_object_or_404(ScholarshipProvider, id=provider_id)
    provider.status = "hold"          # ✅ FIX
    provider.is_verified = False
    provider.save()

    messages.info(request, "Scholarship Provider put on hold.")
    return redirect("admin_scholarship_providers")



def block_scholarship_provider(request, provider_id):
    provider = get_object_or_404(ScholarshipProvider, id=provider_id)
    provider.status = "blocked"       # ✅ FIX
    provider.is_active = False
    provider.is_verified = False
    provider.save()

    messages.error(request, "Scholarship Provider blocked.")
    return redirect("admin_scholarship_providers")


def admin_review_provider(request, provider_id):
    provider = get_object_or_404(ScholarshipProvider, id=provider_id)

    return render(
        request,
        "admin/provider_detail_view.html",
        {
            "provider": provider,
        }
    )

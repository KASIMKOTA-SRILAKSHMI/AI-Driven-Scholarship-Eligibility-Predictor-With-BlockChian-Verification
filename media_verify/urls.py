"""media_verify URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/3.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from mainapp import views as mainapp_views
from adminapp import views as admin_views
from userapp import views as user_views
from provider import views as provider_views
from django.conf import settings
from django.conf.urls.static import static
urlpatterns = [
    path('admin/', admin.site.urls),
    
    path('', mainapp_views.index, name="index"),
    path('index', mainapp_views.index, name="index"),
    path('about/', mainapp_views.about, name='about'),
    path("contact/", mainapp_views.contact_view, name="contact"),
    path('admin-login', mainapp_views.admin_login, name="admin_login"),
    path("student/register/", mainapp_views.student_register, name="student_register"),
    path("student/otp/", mainapp_views.student_otp_verify, name="student_otp"),

    path("student/login/", mainapp_views.student_login, name="student_login"),
     path("scholarship-provider/register/",mainapp_views.scholarship_provider_register,name="scholarship_provider_register"),
     path("provider/login/",mainapp_views.scholarship_provider_login,name="scholarship_provider_login"),
      path("admin-dashboard/", admin_views.admin_dashboard, name="admin_dashboard"),
      path('admin-logout', admin_views.adminlogout, name='adminlogout'),
     path("admin/students/", admin_views.admin_students, name="admin_students"),
      path("admin/students/pending/", admin_views.admin_pending_students, name="admin_pending_students"),
    path("admin/students/approve/<int:student_id>/", admin_views.approve_student, name="approve_student"),
    path("admin/students/reject/<int:student_id>/", admin_views.reject_student, name="reject_student"),
    path("admin/feedback/students/", admin_views.admin_js_feedback, name="admin_js_feedback"),
path("admin/feedback/providers/", admin_views.admin_emp_feedback, name="admin_emp_feedback"),
path("students/<int:student_id>/", admin_views.admin_student_detail, name="admin_student_detail"),

    path("providers/<int:provider_id>/", admin_views.admin_provider_detail, name="admin_provider_detail"),
    
    path("admin_providers/<int:provider_id>/", admin_views.admin_provider_details, name="admin_provider_details"),
    path("applications/<int:app_id>/", admin_views.admin_application_detail, name="admin_application_detail"),
    path("admin/scholarships/<int:scholarship_id>/", admin_views.admin_scholarship_detail, name="admin_scholarship_detail"),
path(
        "admin/provider-review/<int:provider_id>/",
        admin_views.admin_review_provider,
        name="admin_review_provider"
    ),
    path(
    "admin/providers/<int:provider_id>/",
    admin_views.admin_provider_detail,
    name="admin_provider_detail"
),
path(
    "admin/providers/<int:provider_id>/hold/", admin_views.hold_scholarship_provider,name="hold_scholarship_provider"),

path(
    "admin/providers/<int:provider_id>/block/",admin_views.block_scholarship_provider,name="block_scholarship_provider"),


    path("student/dashboard/", user_views.student_dashboard, name="student_dashboard"),
    path("student/profile/", user_views.student_profile, name="student_profile"),
    path("student/logout/", user_views.student_logout, name="student_logout"),
    path("student/feedback/", user_views.submit_feedback, name="submit_feedback"),
    path(
    "student/blockchain-records/",
    user_views.student_blockchain_records,
    name="student_blockchain_records"
),
path(
    "award-feedback/<int:application_id>/",
    user_views.submit_award_feedback,
    name="submit_award_feedback"
),

   path(
    "student/academic-details/",
    user_views.student_academic_details,
    name="student_academic_details"
),

path(
    "student/financial-details/",
    user_views.student_financial_details,
    name="student_financial_details"
),
path(
    "student/documents/",
    user_views.student_documents,
    name="student_documents"
),

path("scholarships/", user_views.student_scholarships, name="student_scholarships"),
 path("settings/", user_views.ai_settings_view, name="ai_settings"),
 path("ai/has-key/", user_views.has_ai_key, name="has_ai_key"),
    path("ai/save-key/", user_views.ai_save_key, name="ai_save_key"),
path("ai/eligibility/", user_views.ai_eligibility_info, name="ai_eligibility_info"),
# urls.py
path(
    "student/profile/preview/",
    user_views.student_profile_preview,
    name="student_profile_preview"
),
path(
    "student/documents/delete/<int:doc_id>/",
    user_views.delete_student_document,
    name="delete_student_document"
),
path(
        "scholarships/<int:scholarship_id>/apply/",
        user_views.apply_for_scholarship,
        name="apply_for_scholarship"
    ),
 path(
        "my-applications/",
        user_views.student_applications,
        name="student_applications"
    ),
path(
        "scholarships/<int:pk>/",
        user_views.scholarship_detail,
        name="scholarship_detail"
    ),
    path("feedback/", provider_views.provider_submit_feedback, name="provider_submit_feedback"),
    # ✅ PROVIDER SIDE
path(
    "provider/scholarships/",
    provider_views.provider_scholarships,
    name="provider_scholarships"
),
path(
    "applications/<int:app_id>/documents/<int:doc_id>/verify/",
    provider_views.provider_verify_document,
    name="provider_verify_document"
),
path(
    "notifications/",
    user_views.user_notifications,
    name="user_notifications"
),
path(
    "notifications/<int:notif_id>/",
    user_views.user_notification_detail,
    name="user_notification_detail"
),

path(
    "provider/scholarships/create/",
    provider_views.create_scholarship,
    name="create_scholarship"
),
path(
    "provider/scholarships/<int:pk>/",
    provider_views.provider_scholarship_detail,
    name="provider_scholarship_detail"
),
path(
    "approved-students/",
    provider_views.provider_approved_students,
    name="provider_approved_students"
),

path(
    "provider/scholarships/<int:pk>/edit/",
    provider_views.edit_scholarship,
    name="edit_scholarship"
),

path(
    "provider/scholarships/<int:pk>/close/",
    provider_views.close_scholarship,
    name="close_scholarship"
),


   path(
        "provider/otp/",mainapp_views.provider_otp_verify,name="provider_otp_verify"),
    path(
    "admin/scholarship-providers/",
    admin_views.admin_scholarship_providers,
    name="admin_scholarship_providers"
),
path(
    "admin/scholarship-providers/approve/<int:provider_id>/",
    admin_views.approve_scholarship_provider,
    name="approve_scholarship_provider"
),
path(
    "admin/scholarship-providers/reject/<int:provider_id>/",
    admin_views.reject_scholarship_provider,
    name="reject_scholarship_provider"
),
path(
    "admin/pending-scholarship-providers/",
    admin_views.admin_pending_scholarship_providers,
    name="admin_pending_scholarship_providers"
),
path("provider/dashboard/", provider_views.provider_dashboard, name="provider_dashboard"),
path("logout/", provider_views.scholarship_provider_logout, name="scholarship_provider_logout"),
path("profile/", provider_views.provider_profile, name="provider_profile"),
path("profile/edit/", provider_views.edit_provider_profile, name="edit_provider_profile"),
 path(
        "provider/applications/",
        provider_views.provider_applications,
        name="provider_applications"
    ),

    path(
        "provider/applications/<int:app_id>/",
        provider_views.provider_application_detail,
        name="provider_application_detail"
    ),
# ✅ PROVIDER AI
path(
    "provider/ai/save-key/",
    provider_views.provider_ai_save_key,
    name="provider_ai_save_key"
),
path(
    "provider/awarded-students/",
    provider_views.provider_awarded_students,
    name="provider_awarded_students"
),

path(
    "provider/ai/has-key/",
    provider_views.provider_has_ai_key,
    name="provider_has_ai_key"
),
path(
    "provider/scholarships/<int:scholarship_id>/ai-ranking/",
    provider_views.provider_ai_ranking,
    name="provider_ai_ranking"
),
path(
    "applications/<int:app_id>/ai-rank/",
    provider_views.provider_ai_single_student_rank,
    name="provider_ai_single_student_rank"
),

path("audit-logs/", provider_views.admin_audit_logs, name="admin_audit_logs"),

path("ai-settings/", provider_views.provider_ai_settings, name="provider_ai_settings"),
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
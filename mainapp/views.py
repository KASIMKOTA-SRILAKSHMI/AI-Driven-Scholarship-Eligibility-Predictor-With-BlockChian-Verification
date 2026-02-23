from django.shortcuts import render
from django.contrib import messages
from django.shortcuts import render, redirect
from mainapp.models import ContactMessage
# Create your views here.
def index(request):
    return render(request, 'main/index.html')
def about(request):
    return render(request, "main/about.html")
def contact_view(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        subject = request.POST.get("subject")
        message = request.POST.get("message")

        ContactMessage.objects.create(
            name=name,
            email=email,
            subject=subject,
            message=message
        )

        messages.success(
            request,
            "Thank you for contacting us. We will get back to you shortly."
        )

        return redirect("contact")  # make sure URL name = contact

    return render(request, "main/contact.html")
def admin_login(req):
    admin_name = "admin"
    admin_pwd = "admin"
    if req.method == "POST":
        admin_n = req.POST.get("username")
        admin_p = req.POST.get("password")
        if not admin_n or not admin_p:
            messages.warning(req, "Enter all the fields to continue")
            return render(req, 'admin-login.html')
        if admin_n == admin_name and admin_p == admin_pwd:
            
            messages.success(req, "You are logged in..")
            return redirect("admin_dashboard")
        else:
            messages.error(req, "You are trying to login with wrong details..")
            return redirect("admin_login")
    
 
    return render(req,"main/admin-login.html")

import random
from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Student   # your custom Student model  # or SMS function if you use SMS

import ssl
import urllib.request
import urllib.parse

import random
from django.contrib import messages
from django.shortcuts import render, redirect
from .models import Student
 # adjust import if needed

from decimal import Decimal
import random
from django.shortcuts import render, redirect
from django.contrib import messages
from decimal import Decimal, InvalidOperation
import random

def student_register(request):
    if request.method == "POST":
        full_name = request.POST.get("full_name")
        email = request.POST.get("email")
        password = request.POST.get("password")
        mobile = request.POST.get("mobile")
        student_id = request.POST.get("student_id")
        qualification = request.POST.get("qualification")
        college_name = request.POST.get("college_name")
        profile_image=request.FILES.get("profile_image")

        income_raw = request.POST.get("annual_income")

        # ✅ SAFE Decimal conversion
        try:
            annual_income = Decimal(income_raw)
        except (InvalidOperation, TypeError):
            messages.error(request, "Please enter a valid annual income")
            return redirect("student_register")

        if Student.objects.filter(email=email).exists():
            messages.error(request, "Email already registered!")
            return redirect("student_register")

        otp_number = random.randint(1000, 9999)

        sendSMS(full_name, otp_number, mobile)

        Student.objects.create(
            full_name=full_name,
            email=email,
            password=password,  # ⚠ hash later
            mobile=mobile,
            student_id=student_id,
            qualification=qualification,
            profile_image=profile_image, 
            college_name=college_name,
            annual_income=annual_income,
            otp=otp_number,
            otp_status="pending",
            status="pending"
        )

        request.session["student_email"] = email
        messages.success(request, "OTP sent to your mobile number")
        return redirect("student_otp")

    return render(request, "main/student-register.html")

def student_otp_verify(request):
    email = request.session.get("student_email")

    if not email:
        messages.error(request, "Session expired. Please register again.")
        return redirect("student_register")

    try:
        student = Student.objects.get(email=email)
    except Student.DoesNotExist:
        messages.error(request, "Student not found.")
        return redirect("student_register")

    if request.method == "POST":
        entered_otp = request.POST.get("otp")

        if str(student.otp) == entered_otp:
            student.is_verified = True
            student.otp_status = "verified"
            student.otp = None
            student.save()

            messages.success(request, "OTP verified successfully! Awaiting admin approval.")
            return redirect("student_login")
        else:
            messages.error(request, "Invalid OTP. Try again.")

    return render(request, "main/student-otp.html")

def sendSMS(user_name, otp, mobile):
    """
    Sends OTP via SMS to the given mobile number.
    Works for both Job Seekers and Employers.

    Args:
        user_name (str): Name of the user (Job Seeker or Employer)
        otp (int): OTP number
        mobile (str): Mobile number to send OTP
    """
    if not mobile:
        # Skip sending if mobile not provided
        return False

    message = (
        f"Hello {user_name}, your OTP for account activation is {otp}. "
        "This message is generated from https://www.codebook.in server. Thank you"
    )

    data = urllib.parse.urlencode({
        "username": "Codebook",
        "apikey": "6876b58478ee6ece5fad",
        "mobile": mobile,
        "message": message,
        "senderid": "CODEBK",
    })
    data = data.encode("utf-8")

    # Disable SSL verification
    context = ssl._create_unverified_context()
    request_obj = urllib.request.Request("https://smslogin.co/v3/api.php?")
    try:
        response = urllib.request.urlopen(request_obj, data, context=context)
        return response.read()
    except Exception as e:
        print("SMS sending failed:", e)
        return False
from django.shortcuts import render, redirect
from django.contrib import messages
from django.utils import timezone
from mainapp.models import Student


def student_login(request):
    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")

        try:
            student = Student.objects.get(email=email, password=password)
        except Student.DoesNotExist:
            messages.error(request, "Invalid email or password.")
            return redirect("student_login")

        # 🔐 OTP verification check
        if student.otp_status != "verified":
            messages.warning(request, "Please verify your OTP first.")
            return redirect("student_login")

        # 🛡 Admin approval check
        if student.status != "approved":
            messages.warning(request, "Your account is pending admin approval.")
            return redirect("student_login")

        # 📊 Update login stats
        student.no_of_times_login = (student.no_of_times_login or 0) + 1
        student.last_login_date = timezone.now().date()
        student.last_login_time = timezone.now().time()
        student.save()

        # 🧠 Store session info
        request.session["student_id"] = student.id
        request.session["student_email"] = student.email
        request.session["just_logged_in"] = True

        messages.success(request, "Logged in as Student.")
        return redirect("student_dashboard")  # or index if you want

    return render(request, "main/student-login.html")

   
import random
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.hashers import make_password

from provider.models import ScholarshipProvider


import random
import re

from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.hashers import make_password

from provider.models import ScholarshipProvider
 # adjust import if needed
from provider.utils import detect_provider_identity


def scholarship_provider_register(request):
    if request.method == "POST":

        # ================= BASIC DETAILS =================
        organization_name = request.POST.get("organization_name")
        provider_type = request.POST.get("provider_type")
        email = request.POST.get("email")
        phone = request.POST.get("phone")
        address = request.POST.get("address")
        username = request.POST.get("username")
        password = request.POST.get("password")

        # ================= FILES =================
        provider_image = request.FILES.get("provider_image")
        govt_id_proof = request.FILES.get("govt_id_proof")
        organization_proof = request.FILES.get("organization_proof")

        # ================= VERIFICATION IDS =================
        aadhaar_number = request.POST.get("aadhaar_number")
        pan_number = request.POST.get("pan_number")

        # ================= DUPLICATE CHECKS =================
        if ScholarshipProvider.objects.filter(email=email).exists():
            messages.error(request, "Email already registered!")
            return redirect("scholarship_provider_register")

        if ScholarshipProvider.objects.filter(username=username).exists():
            messages.error(request, "Username already exists!")
            return redirect("scholarship_provider_register")

        # ================= BASIC VALIDATION =================
        if aadhaar_number and len(aadhaar_number) != 12:
            messages.error(request, "Aadhaar number must be 12 digits.")
            return redirect("scholarship_provider_register")

        if pan_number and not re.match(r"^[A-Z]{5}[0-9]{4}[A-Z]$", pan_number):
            messages.error(request, "Invalid PAN number format.")
            return redirect("scholarship_provider_register")

        # ================= OTP =================
        otp_number = random.randint(1000, 9999)
        sendSMS(organization_name, otp_number, phone)

        # ================= SAVE PROVIDER =================
        provider = ScholarshipProvider.objects.create(
            organization_name=organization_name,
            provider_type=provider_type,
            email=email,
            phone=phone,
            address=address,
            username=username,
            password=make_password(password),

            # IMAGES & PROOFS
            provider_image=provider_image,
            govt_id_proof=govt_id_proof,
            organization_proof=organization_proof,

            # GOVT IDS
            aadhaar_number=aadhaar_number,
            pan_number=pan_number,

            # OTP & STATUS
            otp=otp_number,
            otp_status="pending",
            status="pending",
            is_verified=False
        )
        detect_provider_identity(provider)
        # ================= SESSION =================
        request.session["provider_email"] = email

        messages.success(request, "OTP sent to your registered mobile number.")
        return redirect("provider_otp_verify")

    return render(request, "main/scholarship-provider-register.html")

def provider_otp_verify(request):
    email = request.session.get("provider_email")

    if not email:
        messages.error(request, "Session expired. Please register again.")
        return redirect("scholarship_provider_register")

    try:
        provider = ScholarshipProvider.objects.get(email=email)
    except ScholarshipProvider.DoesNotExist:
        messages.error(request, "Provider not found.")
        return redirect("scholarship_provider_register")

    if request.method == "POST":
        entered_otp = request.POST.get("otp")

        if str(provider.otp) == entered_otp:
            provider.otp_status = "verified"
            provider.is_verified = True
            provider.otp = None
            provider.save()

            messages.success(
                request,
                "OTP verified successfully! Awaiting admin approval."
            )
            return redirect("scholarship_provider_login")

        else:
            messages.error(request, "Invalid OTP. Try again.")

    return render(request, "main/provider-otp.html")

from django.contrib.auth.hashers import check_password

# def scholarship_provider_login(request):
#     if request.method == "POST":
#         email = request.POST.get("email")
#         password = request.POST.get("password")

#         try:
#             provider = ScholarshipProvider.objects.get(email=email)
#         except ScholarshipProvider.DoesNotExist:
#             messages.error(request, "Invalid credentials.")
#             return redirect("scholarship_provider_login")

#         if provider.otp_status != "verified":
#             messages.warning(request, "Please verify OTP first.")
#             return redirect("scholarship_provider_login")

#         if provider.status != "approved" or not provider.is_verified:
#             messages.warning(
#                 request,
#                 "Your account is not approved by admin yet."
#             )
#             return redirect("scholarship_provider_login")

#         if check_password(password, provider.password):
#             request.session["provider_login"] = provider.id
#             return redirect("provider_dashboard")

#         messages.error(request, "Invalid credentials.")
#         print("Entered password:", password)
#         print("Stored hash:", provider.password)
#         print("Check password:", check_password(password, provider.password))


#     return render(request, "main/scholarship_provider_login.html")

from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.hashers import check_password
from provider.models import ScholarshipProvider


def scholarship_provider_login(request):
    if request.method == "POST":
        email = request.POST.get("email", "").strip()
        password = request.POST.get("password", "").strip()

        try:
            provider = ScholarshipProvider.objects.get(email=email)
        except ScholarshipProvider.DoesNotExist:
            messages.error(request, "Invalid email or password.")
            return redirect("scholarship_provider_login")

        # 🔐 PASSWORD CHECK FIRST (security best practice)
        if not check_password(password, provider.password):
            messages.error(request, "Invalid email or password.")
            return redirect("scholarship_provider_login")

        # 📲 OTP CHECK
        if provider.otp_status != "verified":
            messages.warning(
                request,
                "Your OTP is not verified. Please complete OTP verification."
            )
            return redirect("scholarship_provider_login")

        # 🧠 STATUS-BASED ACCESS CONTROL
        if provider.status == "pending":
            messages.info(
                request,
                "Your account is under admin review. Please wait for approval."
            )
            return redirect("scholarship_provider_login")

        if provider.status == "hold":
            messages.warning(
                request,
                "Your account is temporarily on hold. Please contact admin."
            )
            return redirect("scholarship_provider_login")

        if provider.status == "rejected":
            messages.error(
                request,
                "Your account has been rejected. Contact admin for details."
            )
            return redirect("scholarship_provider_login")

        if provider.status == "blocked":
            messages.error(
                request,
                "Your account has been blocked due to policy violations."
            )
            return redirect("scholarship_provider_login")

        # ✅ FINAL ALLOW CONDITION
        if provider.status == "approved" and provider.is_verified:
            request.session["provider_login"] = provider.id
            messages.success(request, "Login successful. Welcome back!")
            return redirect("provider_dashboard")

        # ❌ FALLBACK (should never hit, but safe)
        messages.error(request, "Unable to login. Please contact support.")
        return redirect("scholarship_provider_login")

    return render(request, "main/scholarship_provider_login.html")

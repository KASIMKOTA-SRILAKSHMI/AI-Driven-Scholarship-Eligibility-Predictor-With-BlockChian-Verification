from django.conf import settings
import logging

from userapp.utils.ai_key import get_effective_gemini_key
from userapp.utils.gemini_client import call_gemini_generate
from userapp.utils.ai_json import safe_json_extract

logger = logging.getLogger(__name__)


def check_scholarship_eligibility(student, scholarship):
    # 🔑 STEP 1: GET USER'S GEMINI KEY
    user_api_key = get_effective_gemini_key(user_id=student.id)

    if not user_api_key:
        return _not_eligible(["AI key not configured or inactive"])

    # 🔹 STEP 2: BUILD STUDENT DATA
    academic = getattr(student, "academic", None)
    financial = getattr(student, "financial", None)

    academic_text = (
        f"CGPA: {academic.current_cgpa}, "
        f"Course: {academic.course}, "
        f"Year: {academic.year_of_study}"
        if academic else "Not provided"
    )

    financial_text = (
        f"Annual Income: {financial.family_annual_income}, "
        f"Category: {financial.category}, "
        f"Disabled: {financial.is_disabled}"
        if financial else "Not provided"
    )

    uploaded_docs = list(
        student.documents.values_list("document_type", flat=True)
    )
    uploaded_docs_text = ", ".join(uploaded_docs) if uploaded_docs else "None"

    scholarship_text = f"""
Minimum CGPA: {scholarship.min_percentage}
Maximum Family Income: {scholarship.max_family_income}
Allowed Category: {scholarship.category_allowed or "Any"}
Allowed Course: {scholarship.course_allowed or "Any"}
Required Documents: {scholarship.documents_required or "None"}
"""

    # 🔹 STEP 3: PROMPT
    prompt = f"""
You are an AI system that evaluates scholarship eligibility.

TASK:
Determine whether the student is eligible for the scholarship.

RULES:
- Evaluate academic performance
- Evaluate financial background
- Verify required documents
- Be fair and unbiased
- If information is missing, mark Not Eligible

RETURN JSON ONLY:

{{
  "eligible": true | false,
  "eligibility_score": <0-100>,
  "verdict": "Eligible | Not Eligible | Conditionally Eligible",
  "reasons": ["..."],
  "missing_requirements": ["..."],
  "explanation": "Short explanation"
}}

STUDENT ACADEMIC DETAILS:
{academic_text}

STUDENT FINANCIAL DETAILS:
{financial_text}

UPLOADED DOCUMENTS:
{uploaded_docs_text}

SCHOLARSHIP CRITERIA:
{scholarship_text}
"""

    # 🔹 STEP 4: CALL GEMINI
    try:
        ai_text = call_gemini_generate(
            prompt,
            user_api_key,
            settings.GEMINI_MODEL
        )

        parsed = safe_json_extract(ai_text)

        return {
            "eligible": parsed.get("eligible", False),
            "score": parsed.get("eligibility_score", 0),
            "verdict": parsed.get("verdict", "Not Eligible"),
            "reason": parsed.get("explanation", "")
        }

    except Exception as e:
        logger.exception("❌ Gemini failed for scholarship eligibility: %s", e)
        return _not_eligible(["AI evaluation failed"])


def _not_eligible(reasons):
    return {
        "eligible": False,
        "score": 0,
        "verdict": "Not Eligible",
        "reason": "; ".join(reasons) if reasons else ""
    }

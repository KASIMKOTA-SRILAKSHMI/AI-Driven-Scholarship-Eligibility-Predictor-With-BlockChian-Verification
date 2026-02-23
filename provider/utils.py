from provider.models import ScholarshipProvider

def detect_provider_identity(provider):
    """
    Rule 1: Duplicate Aadhaar
    Rule 2: Duplicate PAN
    """

    reasons = []

    # 🔍 Aadhaar duplicate check
    if ScholarshipProvider.objects.filter(
        aadhaar_number=provider.aadhaar_number
    ).exclude(id=provider.id).exists():
        reasons.append("Aadhaar number already exists in another registered provider.")

    # 🔍 PAN duplicate check
    if ScholarshipProvider.objects.filter(
        pan_number=provider.pan_number
    ).exclude(id=provider.id).exists():
        reasons.append("PAN number already exists in another registered provider.")

    # 🚨 If any issue found
    if reasons:
        provider.verification_status = "suspicious"
        provider.verification_reason = " | ".join(reasons)
    else:
        provider.verification_status = "verified"
        provider.verification_reason = None

    provider.save(update_fields=["verification_status", "verification_reason"])

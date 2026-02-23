import logging
from userapp.models import UserAISettings
from userapp.utils.crypto import decrypt_value

logger = logging.getLogger(__name__)

def get_effective_gemini_key(*, user_id=None):
    """
    Returns decrypted Gemini API key ONLY if:
    - UserAISettings exists
    - encrypted key exists
    - status == 'active'
    """

    if not user_id:
        return None

    settings_row = UserAISettings.objects.filter(
        student_id=user_id,
        status="active"
    ).first()

    if not settings_row:
        return None

    if not settings_row.encrypted_gemini_key:
        return None

    try:
        return decrypt_value(settings_row.encrypted_gemini_key)
    except Exception:
        logger.exception("Failed to decrypt Gemini key for user_id=%s", user_id)
        return None

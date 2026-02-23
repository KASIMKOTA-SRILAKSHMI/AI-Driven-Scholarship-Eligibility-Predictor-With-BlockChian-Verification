from cryptography.fernet import Fernet
from django.conf import settings

fernet = Fernet(settings.AI_KEY_SECRET)


def encrypt_value(key: str) -> str:
    return fernet.encrypt(key.encode()).decode()


def decrypt_value(enc: str) -> str:
    return fernet.decrypt(enc.encode()).decode()

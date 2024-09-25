import re
from fastapi import HTTPException


def validate_email(email: str) -> bool:
    EMAIL_REGEX = r'^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$'
    return bool(re.match(EMAIL_REGEX, email))
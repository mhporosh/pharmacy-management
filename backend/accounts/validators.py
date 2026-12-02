import re
from django.core.exceptions import ValidationError

def validate_password_rule(value):
    errors = []
    if len(value) < 6 or len(value) > 30:
        errors.append("Password must be 6 to 30 characters long.")
    if not re.search(r"[a-z]", value):
        errors.append("Password needs at least 1 small letter.")
    if not re.search(r"[A-Z]", value):
        errors.append("Password needs at least 1 capital letter.")
    if not re.search(r"\d", value):
        errors.append("Password needs at least 1 digit.")
    if errors:
        raise ValidationError(errors)

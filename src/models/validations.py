import re

def validate_password(password):
    return re.match(r"(?=.*[a-zA-Z])(?=.*\d)", password) and len(password) >= 8

def validate_email(email):
    return re.match(r"^[\w.]+@[\w-]+\.\w{2,}$", email)
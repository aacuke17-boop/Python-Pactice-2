import re


def validate_password(password):
    return re.match(r"(?=.*[a-zA-Z])(?=.*\d)", password) and len(password) >= 8


def validate_email(email):
    return re.match(r"^[\w.]+@[\w-]+\.\w{2,}$", email)


def validate_save_form(form):
    if not form.content.controls[1:-1]:
        return "You can't save form without questions."
    elif [] in [answ.content.controls[1:-2] for answ in form.content.controls[1:-1]]:
        return "Each question must contain at least one answer."
    else:
        return None
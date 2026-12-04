"""Input validation shared across forms."""
import re

def validate_student(data):
    errors=[]
    if not data.get("name", "").strip(): errors.append("Name is required.")
    if data.get("age") is None or not 5 <= int(data["age"]) <= 100: errors.append("Age must be between 5 and 100.")
    if data.get("email") and not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", data["email"].strip()): errors.append("Enter a valid email address.")
    if data.get("phone") and not re.fullmatch(r"[+\d()\-\s]{7,20}", data["phone"]): errors.append("Enter a valid phone number.")
    return errors

def validate_marks(total, obtained):
    if total <= 0: return "Total marks must be greater than zero."
    if obtained < 0 or obtained > total: return "Obtained marks must be between zero and total marks."
    return None

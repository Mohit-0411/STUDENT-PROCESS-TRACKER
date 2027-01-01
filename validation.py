"""Form rules. No UI code here."""


def validate(data, db, selected=None):
    """Returns (title, message) for the first problem found, or None if the data is fine.
    selected = the row being edited (None when adding)."""
    name, phone, email, university = (data[k] for k in ("name", "phone", "email", "university"))

    if not name:
        return "Error", "Name cannot be empty!"
    if not university:
        return "Error", "University cannot be empty! Each record is one application."
    if phone:
        digits = phone.replace(" ", "").replace("-", "").replace("+", "")
        if not (digits.isdigit() and 7 <= len(digits) <= 15):
            return "Error", "Phone must contain 7 to 15 digits."
    if email and ("@" not in email or "." not in email):
        return "Error", "Please enter a valid email address."

    if selected is None:
        student_id = db.find_student(name, phone, email)
        if student_id is not None and db.application_exists(student_id, university):
            return ("Duplicate",
                    f"{name} (Student ID {student_id}) already has an application to {university}.\n"
                    "To add another application, change the University.")
    else:
        application_id, student_id = selected[0], selected[1]
        other = db.find_student(name, phone, email, exclude_id=student_id)
        if other is not None:
            return "Duplicate", f"This phone/email already belongs to another student (ID {other})."
        if db.application_exists(student_id, university, application_id):
            return "Duplicate", f"This student already has an application to {university}."
    return None

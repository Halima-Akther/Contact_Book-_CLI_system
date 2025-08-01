def validate_name(name):
    if name.strip().isalpha():
        return True
    else:
        print("Error: The contact’s name must be a string (letters only).")
        return False


def validate_phone(phone):
    if phone.isdigit() and len(phone) == 11:
        return True
    else:
        print("Error: Phone number must be 11 digits and contain digits only.")
        return False


def validate_email(email):
    if "@" in email and "." in email:
        return True
    else:
        print("Error: Invalid email format.")
        return False

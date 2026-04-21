def validate_username(username):
    errors = []
    
    # Rule 1: Must be filled
    if username == "":
        errors.append("Username is required.")
    
    # Rule 2: Only alphabets allowed
    elif not username.isalpha():
        errors.append("Username must contain only alphabets.")
    
    # If no errors
    if not errors:
        errors.append("Username is valid.")
    
    return errors


def validate_password(password):
    errors = []
    
    # Rule 1: Must be filled
    if password == "":
        errors.append("Password is required.")
    else:
        # Rule 2: Must be alphanumeric
        if not password.isalnum():
            errors.append("Password must contain only letters and digits.")
        
        # Rule 3: Must contain at least one digit
        has_digit = any(char.isdigit() for char in password)
        if not has_digit:
            errors.append("Password must contain at least one digit.")
    
    # If no errors
    if not errors:
        errors.append("Password is valid.")
    
    return errors


# ---- Taking Input ----
username = input("Enter Username: ")
password = input("Enter Password: ")

# ---- Validation ----
username_errors = validate_username(username)
password_errors = validate_password(password)

# ---- Display Errors ----
print("\nUsername Validation:")
for msg in username_errors:
    print("-", msg)

print("\nPassword Validation:")
for msg in password_errors:
    print("-", msg)
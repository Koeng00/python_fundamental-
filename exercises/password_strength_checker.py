has_uppercase = False
has_lowercase = False
has_digit = False

password = input("Enter password: ").strip()

if len(password) >= 8:
    for char in password:
        if char.islower():
            has_lowercase = True
        elif char.isupper():
            has_uppercase = True
        elif char.isdigit():
            has_digit = True

    if not has_uppercase:
        print("ERROR: Password must contain at least one uppercase letter.")
    elif not has_lowercase:
        print("ERROR: Password must contain at least one lowercase letter.")
    elif not has_digit:
        print("ERROR: Password must contain at least one digit.")
    else:
        print("Password is Strong.")
else:
    print("Your password is too short at least 8 characters.")
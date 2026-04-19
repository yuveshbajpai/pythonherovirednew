import string

def check_password_strength(password):
  
    if len(password) < 8:
        return False

    has_upper = False
    has_lower = False
    has_digit = False
    has_special = False

    for char in password:
        if char.isupper():
            has_upper = True
        elif char.islower():
            has_lower = True
        elif char.isdigit():
            has_digit = True
        elif char in string.punctuation:
            has_special = True

    if has_upper and has_lower and has_digit and has_special:
        return True
    else:
        return False



password = input("Enter your password: ")


if check_password_strength(password):
    print("Strong password")
else:
    print("Weak password")
    print("Password must have:")
    print("- At least 8 characters")
    print("- Uppercase and lowercase letters")
    print("- At least one digit")
    print("- At least one special character (!, @, #, etc.)")

    #  output

#     Enter your password: Qwerty1234@@
# Strong password


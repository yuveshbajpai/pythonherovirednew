def authenticate(username, password):

    # Username length
    if len(username) < 5:
        print("Error: Username must be at least 5 characters")
        return False

    # Password length
    if len(password) < 8:
        print("Error: Password must be at least 8 characters")
        return False

    # Password must contain at least one digit
    has_digit = False
    for char in password:
        if char.isdigit():
            has_digit = True
            break

    if not has_digit:
        print("Error: Password must contain at least one digit")
        return False

  
    print("Login successful")
    return True



username = input("Enter username: ")
password = input("Enter password: ")

result = authenticate(username, password)
print("Return:", result)

# output

# Enter username: yuveshbajpai
# Enter password: Qwerty1234
# Login successful
# Return: True
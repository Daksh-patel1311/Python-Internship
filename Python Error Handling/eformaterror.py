import re

def validate_email(email):
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'

    if not re.match(pattern, email):
        raise ValueError("Invalid email format!")

    print("Email is valid.")

try:
    email = input("Enter your email: ")
    validate_email(email)

except ValueError as e:
    print("Error:", e)
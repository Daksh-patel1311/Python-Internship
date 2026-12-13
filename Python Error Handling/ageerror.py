class InvalidAgeError(Exception):
    pass

try:
    age = int(input("Enter your age: "))
    if age < 18:
        raise InvalidAgeError("Age must be at least 18.")
    print("Age is valid.")
except InvalidAgeError as e:
    print("Error:", e)
except ValueError:
    print("Error: Please enter a valid integer.")
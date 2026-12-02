print("Credential Verification")
print("Enter your username: ")
username = input()
print("Enter your password: ")
password = input()

def verify_credentials(username, password):
   
    if username == "admin" and password == "password":
        return True
    else:
        return False

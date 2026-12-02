print("Number Check")
print("Enter a number: ")
num = float(input())

def check_number(num):
    if num > 0:
        return "Positive"
    elif num < 0:
        return "Negative"
    else:
        return "Zero"
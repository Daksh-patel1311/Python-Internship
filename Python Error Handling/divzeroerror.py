def divide_numbers(num1, num2):
    try:
        result = num1 / num2
    except ZeroDivisionError:
        return "Error: Division by zero is not allowed."
    return result   

num1 = int(input("Enter first number for division : "))
num2 = int(input("Enter second number for division : "))
result = divide_numbers(num1, num2)

print(result)  
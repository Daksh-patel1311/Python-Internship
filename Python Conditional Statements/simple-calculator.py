print("Simple Calculator")
print("Enter the operation (add, subtract, multiply, divide): ")
operation = input()
print("Enter the first number: ")
x = float(input())
print("Enter the second number: ")
y = float(input())

def calculate(operation, x, y):
    if operation == "add":
        return x + y
    elif operation == "subtract":
        return x - y
    elif operation == "multiply":
        return x * y
    elif operation == "divide":
        if y != 0:
            return x / y
        else:
            return "Error: Division by zero is not allowed."

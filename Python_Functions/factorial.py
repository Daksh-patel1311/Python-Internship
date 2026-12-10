Function to find factorial.
def factorial(n):
    if n == 0:
        return 1
    else:
        return n * factorial(n-1)

input_number = int(input("Enter a number to find its factorial: "))
if input_number < 0:
    print("Factorial is not defined for negative numbers.") 
else:
    result = factorial(input_number)
    print(f"The factorial of {input_number} is: {result}")  
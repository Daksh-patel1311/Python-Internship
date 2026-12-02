print("Triangle Type Checker")
print("Enter the length of the first side: ")
a = float(input())
print("Enter the length of the second side: ")
b = float(input())
print("Enter the length of the third side: ")
c = float(input())

def check_triangle_type(a, b, c):
    if a == b == c:
        return "Equilateral"
    elif a == b or b == c or a == c:
        return "Isosceles"
    else:
        return "Scalene"

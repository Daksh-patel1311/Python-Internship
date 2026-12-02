print("Range Check")
print("Enter a number: ")
num = float(input())
print("Enter the start of the range: ")
start = float(input())
print("Enter the end of the range: ")
end = float(input())

def is_in_range(num, start, end):
    if start <= num <= end:
        return True
    else:
        return False

print("Grade Calculator")
print("Enter your marks (0-100): ")
marks = int(input())    

def calculate_grade(marks):
    if marks >= 90:
        return 'A'
    elif marks >= 80:
        return 'B'
    else:
        return 'C'  
    

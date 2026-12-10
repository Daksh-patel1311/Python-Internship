def is_armstrong_number(num):   
    num_str = str(num)    
    num_digits = len(num_str)    
    sum_of_powers = sum(int(digit) ** num_digits for digit in num_str)    
    return sum_of_powers == num

input_number = int(input("Enter a number to check if it's an Armstrong number: "))
if is_armstrong_number(input_number):       
    print(f"{input_number} is an Armstrong number.")
else:
    print(f"{input_number} is not an Armstrong number.")


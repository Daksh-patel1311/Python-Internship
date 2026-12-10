def r_string(s):
    return s[::-1]  

input_string = input("Enter a string to reverse: ")
rev_string = r_string(input_string)  
print(f"The reversed string is: {rev_string}")


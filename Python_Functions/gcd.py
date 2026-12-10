def gcd(a, b):
    while b:
        a, b = b, a % b
    return a    
    input_a = int(input("Enter the first number: "))
    input_b = int(input("Enter the second number: "))       
    result = gcd(input_a, input_b)
    print(f"The GCD of {input_a} and {input_b} is: {result}")

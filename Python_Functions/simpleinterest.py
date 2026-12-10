def simple_interest(principal, rate, time):
    interest = (principal * rate * time) / 100
    return interest

principal = float(input("Enter the principal amount: "))
rate = float(input("Enter the annual interest rate (in percentage): "))
time = float(input("Enter the time in years: "))

interest = simple_interest(principal, rate, time)
print(f"The simple interest is: {interest}")    
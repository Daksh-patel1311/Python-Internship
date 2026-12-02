print("Bank Withdrawal Check")
print("Enter your account balance: ")   
balance = float(input())
print("Enter the amount you want to withdraw: ")
amount = float(input())

def can_withdraw(balance, amount):
    if balance >= amount:
        return True
    else:
        return False    
    

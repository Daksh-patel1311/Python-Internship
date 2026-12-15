class BankAccount:
    def __init__(self, account_number, balance):
        self.__account_number = account_number
        self.__balance = balance

    def get_account_number(self):
        return self.__account_number

    def get_balance(self):
        return self.__balance

    def deposit(self, amount):
        self.__balance += amount

    def withdraw(self, amount):
        if self.__balance >= amount:
            self.__balance -= amount
        else:
            print("Insufficient funds")

class SavingsAccount(BankAccount):
    def __init__(self, account_number, balance, interest_rate):
        super().__init__(account_number, balance)
        self.__interest_rate = interest_rate

    def add_interest(self):
        interest = self.get_balance() * self.__interest_rate
        self.deposit(interest)

class CurrentAccount(BankAccount):
    def __init__(self, account_number, balance, overdraft_limit):
        super().__init__(account_number, balance)
        self.__overdraft_limit = overdraft_limit

    def withdraw(self, amount):
        if self.get_balance() + self.__overdraft_limit >= amount:
            super().withdraw(amount)
        else:
            print("Withdrawal amount exceeds overdraft limit")

if __name__ == "__main__":
    savings_account = SavingsAccount("SA123", 1000, 0.05)
    current_account = CurrentAccount("CA456", 500, 200)

    print(f"Savings Account Balance: {savings_account.get_balance()}")
    savings_account.add_interest()
    print(f"Savings Account Balance after interest: {savings_account.get_balance()}")

    print(f"Current Account Balance: {current_account.get_balance()}")
    current_account.withdraw(600)
    print(f"Current Account Balance after withdrawal: {current_account.get_balance()}")



class BankAccount:
    def __init__(self, name, account_number, balance=0):
        self.name = name
        self.account_number = account_number
        self._balance = balance

    def deposit(self, amount):
        if amount > 0:
            self._balance += amount
            print(f"Deposit successful! New balance: {self._balance}")
        else:
            print("Invalid deposit amount!")

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid withdrawal amount!")
        elif amount > self._balance:
            print("Insufficient balance! Withdrawal denied.")
        else:
            self._balance -= amount
            print(f"Withdrawal successful! Remaining balance: {self._balance}")

    def show_balance(self):
        print(f"Account Holder: {self.name}")
        print(f"Account Number: {self.account_number}")
        print(f"Current Balance: {self._balance}")


account1 = BankAccount("Muhammad Muneeb Azfar", "PK45BAHL", 5000)
account1.show_balance()
account1.deposit(2000)
account1.withdraw(1000)
account1.withdraw(1000)

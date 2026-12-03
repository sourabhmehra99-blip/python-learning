# Q1. Bank Account (Class and Object)
# Create a BankAccount class with account_no, holder_name and balance.
# Methods: deposit(), withdraw(), check_balance(), __str__0.
# - Block negative deposits and overdrafts.
# - Add transfer(other_account, amount).
# Create 3 accounts, do some transactions and transfers, and print all balances.

class BankAccount():
    def __init__(self,account_no,holder_name,balance):
        
        self.account_no = account_no
        self.holder_no = holder_name
        self.balance = balance

    def info(self):
        print(f"the account number: {self.account_no}")
        print(f"the account Holder name: {self.holder_no}")
        print(f"the Current balance: {self.balance}")

    def deposit(self,amount):
        if amount > 0:
            self.balance += amount
            print(f"Amount deposited: {amount}\nThe current amount: {self.balance}")
        else:
            print("Invalid deposit amount")

    def withdraw(self,amount):
        
        if amount <= 0:
            print("Invalid withdraw amountf")
        elif amount < self.balance:
            self.balance -= amount
            print(f"Amount Withdraw {amount}\nThe Current amount: {self.balance}")
        else:
            print("Insuffent amount...")

    def check_balance(self):
        print(f"Your check balance: {self.balance}")

    def transfer(self):
        self.holder_no = input("Enter new account holder: ")
        print("the new account holder: ",self.holder_no)

    def __str__(self):
        return f"Account number: {self.account_no}\nAccount holder name: {self.holder_no}\nCurrent balance: {self.balance}"
    
b1 = BankAccount("5115","raj",500)
b2 = BankAccount("5116","sourabh",1000)
b3  = BankAccount("5117","Rudra",1500)
b1.info()
print("---------------------------------------------------")
b2.info()
print("---------------------------------------------------")
b3.info()

print("---------------------------------------------------")
b1.deposit(500)
b1.withdraw(100)
b1.check_balance()
b1.transfer()
b1.info()

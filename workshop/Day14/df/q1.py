# class Student:
#     course = "B.Tech"

#     def __init__(self,name,Roll_no,marks):
#         self.name = name
#         self.roll_number = Roll_no
#         self.marks = marks

#     def Info(self):
#         print(f"Name : {self.name}")
#         print(f"Roll no : {self.roll_number}")
#         print(f"Marks : {self.marks}")

#     def add_marks(self):
#         total = 0
#         for i in self.marks:
#             total = total + i

#         print(f"the total marks {total}")
#     def get_grade(self):
#      total = 0
#      for i in self.marks:
#             total = total + i
         
#      print(f"Percentage: {total/5}")
#      if total >= 90:
#             print("Grade: A")
#      elif total >= 80:
#             print("Grade: B")
#      elif total >= 70:
#             print("Grade: C")
#      elif total >= 60:
#             print("Grade: D")
#      else:
#             print("Grade: Fail")

# s1 = Student("sourabh","251146",[99,88,66,77,88])
# s2 = Student("Gourav","251146",[11,11,11,11,11])
# s3 = Student("radha","251147",[89,97,78,88,96])
# s1.Info()
# print(f"student {s1.name} is in course {s1.course}")
# s2.Info()
# print(f"student {s2.name}is in course {s2.course}")
# s3.Info()
# print(f"student {s3.name}is in course {s3.course}")

# print("-----------------------------------")
# s1.add_marks()
# s1.get_grade()
# s2.add_marks()
# s2.get_grade()

# s3.add_marks()
# s3.get_grade()










class BankAccount():
    def __init__(self,account_no,holder_name,balance):
        
        self.account_no = account_no
        self.holder_name = holder_name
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
        self.holder_name = input("Enter new account holder: ")
        print("the new account holder: ",self.holder_name)

   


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











# class Product:
#     def __init__(self,name,price,stock):
#         self.name = name
#         self.price = price
#         self.stock = stock

# class cart:
#     def __init__(self):
#         self.item = {}

#     def add_item(self,product,quantity):
#         if quantity <=0:
#             print("Invalid Quantity") 
#         elif quantity < product.stock:
#             print("not enough stock ")
#         else:
#           self.product = product
#           self.quantity = quantity
















# notification system 

# class Notification:
#     def __init__(self):
#         print("hello you recipient")
#         print("you message is here")

#     def send(self):
#         print("here notification")

# class EmailNotification(Notification):
#     def __init__(self):
#         super().__init__()
#         print("you Emial notification")
#     def send(self):
#         print("here the Email noti")


# class SmsNotification(Notification):
#     def __init__(self):
#         super().__init__()
#         print("9098014210")

#     def send(self):
#         print("your sms notification")

# s1 = Notification()
# E1 = EmailNotification()
# p1 = SmsNotification()

# E1.send()
# p1.send()
# # print(EmailNotification.mro())

# class InsufficientFundsError(Exception):
#     pass
# class InvalidPinError(Exception):
#     pass
# class DailyLimitExceededError(Exception):
#     pass
# attempts = 3

# while attempts > 0:
#   try:
#     pin = input("Enter your pin: ")
#     if pin != "1234":
#         raise InvalidPinError("Invalid Pin")
    
#     amount = float(input("Enter the amount to withdraw: "))
#     if amount > 1000:
#         raise DailyLimitExceededError("Daily limit exceeded")
    
#     balance = 500
#     if amount > balance:
#         raise InsufficientFundsError("Insufficient funds")
    
#     balance -= amount
#     print(f"Withdrawal successful. Remaining balance: {balance}")


#   except InvalidPinError as e:
#     print(f"Error: {e}")

#   except DailyLimitExceededError as e:
#     print(f"Error: {e}")

#   except InsufficientFundsError as e:
#     print(f"Error: {e}")


#   finally:
#      print("session closed. please take your card")
    
#   attempts -=1


# Diamond problem (MRO)







# Exception handling 

# try:
#     with open("hello.txt","r+") as file:
#         print(file.read)

# except FileNotFoundError as e:
#     print("no such file" ,e)

# except ValueError as v:
#     print("raise ",v)

# finally :
#     print("you run it ")


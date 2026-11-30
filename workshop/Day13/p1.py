# print("hello world")

# num = int(input("Enter the number: "))

# while num !=0:
#     for i in range(5):
#         rem = num //10
#         if i ==1:
#             a = rem
#         elif i == 3:
#             b = rem
#         else:
#             pass
#     num = num/10


# if a >b:
#     print("a is greater ",a)
# else:
#     print("b is grater ",b)



    

# try:
#     a = int(input("Enter 1st number: "))
#     b = int(input("Enter 2nd number: "))
#     c = a/b
#     print("the division is : ",c)
# except:
#     print("cannot divide by zero")

# print("Program ends here....")


# try:
#     a = int(input("Enter 1st number: "))
#     b = int(input("Enter 2nd number: "))
#     c = a/b
    
# except ZeroDivisionError:
#     print("cannot divide by zero")
# except ValueError:
#     print("Invalid input")

# else:
#    print("the division is : ",c)

# finally:
#     print("finally always executes")

# try:
#     age=int(input("Enter your age: "))
#     if age < 18:
#         raise ValueError("Age must be greater than 18")
#     else:
#         print("You are eligible to vote")
# except ValueError as e:
#     print("Error:", e)

class invalidException(Exception):
    pass

try:
    age=int(input("Enter your age: "))
    if age < 18:
        raise invalidException("Age must be greater than 18")
    else:
        print("You are eligible to vote")
except invalidException as e:
    print("Error:", e)

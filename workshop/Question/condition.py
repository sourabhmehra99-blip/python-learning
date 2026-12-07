# 1.Find the largest of three numbers.

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

if (a>b) and (a>c):
    print(f"{a} is the largest number")
elif (b>a) and (b>c):
    print(f"{b} is the largest number")
else:
    print(f"{c} is the largest number")

# 2.Check whether a year is a leap year.

year = int(input("Enter the year: "))

if (year % 400 == 0) or (year % 4 ==0 and year % 100 !=0):
    print("the year is leap year")
else:
    print('the year is not leap year')

# # 3.Build a grade calculator (marks to A, B, C, D, F).

sub = int(input("Enter no of subjects"))
marks = map(int,input("Enter 5 Subject marks: ").split())
total = 0
for i in marks:
    total += i 

per = (total/sub)

if per >=90 and per <=100:
    print("Grade A")
elif per >=80 :
    print("Grade B")
elif per >=70:
    print("Grade C")
elif per >=60:
    print("Grade D ")
elif per >=50:
    print("Grade E")
elif per >=40:
    print("Grade F")
else:
    print("Fail ")

# # 4. Build a simple calculator using match (+, -, *, /).

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
op = input("Enter the operator (+, -, *, /): ")

match op:
    case '+':
        print(f"{num1} + {num2} = {num1 + num2}")
    case '-':
        print(f"{num1} - {num2} = {num1 - num2}")
    case '*':
        print(f"{num1} * {num2} = {num1 * num2}")
    case '/':
        if num2 != 0:
            print(f"{num1} / {num2} = {num1 / num2}")
        else:
            print("Error: Division by zero is not allowed.")

# # 5. Check whether a character is a vowel or a consonant.

word = input("Enter a character: ")

if len(word) == 1 and word.isalpha():
    if word.lower() in 'aeiou':
        print(f"{word} is a vowel.")
    else:
        print(f"{word} is a consonant.")
else:
    print("Please enter a single alphabetic character.")

# # 6. Build an ATM menu (balance, deposit, withdraw, exit).

balance = 1000 

while True:
    print("\nATM Menu:")
    print("1. Check Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")

    if choice == '1':
        print(f"Your current balance is: ${balance}")
    elif choice == '2':
        deposit_amount = float(input("Enter amount to deposit: "))
        if deposit_amount > 0:
            balance += deposit_amount
            print(f"${deposit_amount} deposited successfully.")
        else:
            print("Please enter a valid amount.")
    elif choice == '3':
        withdraw_amount = float(input("Enter amount to withdraw: "))
        if 0 < withdraw_amount <= balance:
            balance -= withdraw_amount
            print(f"${withdraw_amount} withdrawn successfully.")
        else:
            print("Insufficient balance or invalid amount.")
    elif choice == '4':
        print("Thank you for using the ATM. Goodbye!")
        break
    else:
        print("Invalid choice. Please try again.")

# # 7. Check whether a triangle is equilateral, isosceles or scalene.

side1 = float(input("Enter length of first side: "))
side2 = float(input("Enter length of second side: "))
side3 = float(input("Enter length of third side: "))

if side1 == side2 == side3:
    print("The triangle is equilateral.")
elif side1 == side2 or side2 == side3 or side1 == side3:
    print("The triangle is isosceles.")
else:
    print("The triangle is scalene.")

# 8. Calculate electricity bill amount using slab rates.

units = float(input("Enter the number of units consumed: "))

if units <= 100:
    bill_amount = units * 5
elif units > 200:
    bill_amount = (100 * 5) + ((units-100) * 7) 
elif units >300:
     bill_amount = (100 *5) + (100 * 7) + ((units -200) * 10)
elif units >400:
    bill_amount = (100 *5) + (100 * 7) + (100 * 10) + ((units -300) * 15)
else:
    print("Invalid number of units.")

print(f"Your electricity bill amount is: Rs{bill_amount}")

# 9. Check whether a number is positive, negative or zero using a nested if.

num = int(input("Enter a number: "))

if num >= 0:
    if num == 0:
        print("The number is zero.")
    else:
        print("The number is positive.")
else:
    print("The number is negative.")

# 10. Given a day number (1-7), print the day name using match

day = int(input("Enter number (1-7): "))

match day :
    case 1:
        print("Monday")
    case 2:
        print("Tuesday")
    case 3:
        print("Wedsenday")
    case 4:
        print("Thusday")
    case 5:
        print("Friday")
    case 6:
        print("Saturday")
    case 7:
        print("Sunday")
    case _:
        print("Invalid statement...")
        
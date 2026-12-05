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
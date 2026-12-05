# Swap two variables without using a third variable

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
print("====Before swapping====")
print(f"The first number: {a}")
print(f"The second number: {b}")
a = a+b
b = a-b
a = a-b
print("====After swapping====")
print(f"The first number: {a}")
print(f"The second number: {b}")

# Take two numbers as input and 
# print their sum, difference,product and division.


A = int(input("Enter first number: "))
B = int(input("Enter second number: "))

print(f"The sum of numbers: {A+B}")
print(f"The difference of number: {A-B}")
print(f"The product of numbers: {A*B}")
if ( B!= 0):
   print(f"The division of numbers: {A/B}")
else:
   print("Demonenater can't be Zero")

# 3.Convert Celsius to Fahrenheit and Fahrenheit to Celsius.
cel = float(input("Enter Celsius to convert in fahrenheit : "))
print(f"temprature in Fahrenheit {(cel * 1.8)+32}")

fah = float(input("Enter fahrenheit to convert in celsius : "))
print(f"temprature in Celsius {(fah -32 )*(5/9)}*F")

# 4.Find the type of 5/2 , 5//2 , 5%2 and 5**2 . Print the Outputs.

print(5/2, type(5/2))
print(5//2, type(5//2))
print(5%2, type(5%2))
print(5**2, type(5**2))

# 5.Take a 3-digit number and print the sum of its digits (without loops).

num = int(input("enter three digit number: "))

hundred = num //100
ten = (num //10) %10
once = num %10
print(f"the sum of {num} is {hundred + ten + once}")

# 6.Calculate simple interest and compound interest.

principle = float(input("Enter principal amount: "))
rate = float(input("Enter intrest rate : "))
time = int(input("Enter time : "))
sim_intrest = ((principle * rate*time)/100)
print(f"The simple intrest {sim_intrest}")
print(f"The SI total amount is {principle + sim_intrest}")

amount = (principle*(1+(rate/100))**time)
com_intrest = amount - principle
print(f"the compound intrest {com_intrest}")
print(f"the CI amount {principle + com_intrest}")

# 7.Convert seconds into hours, minutes and seconds.

sec = int(input("Enter seconds: "))

print(f"In Hours: {sec/3600:.3f}")
print(f"In Minutes: {sec/60}")
print(f"In second: {sec}")

# 8.Check whether a number is even or odd without using %

num = int(input("Enter number: "))

if ((num//2)*2 == num):
    print("the number is even")
else:
    print("the number is odd")

# 9. What is the output of int("10") + float("2.5") and str(10) + "5" ? Explain type casting.

print(int("10") + float("2.5"))
print(str(10) + "5")

# Int("10") == 10 
# float("2.5") == 2.5
# str(10) == "10"
# "5" is string 

# 10.Calculate the area and perimeter of a circle and a rectangle from user input.

Radius= float(input("Enter the radius of circle: "))
print(f"the area of circle : {(3.14*Radius**2):.2f} cm^2")
print(f"The circumfrence of circle is {2*3.14*Radius:.2f} cm")

len = float(input("Enter the length of rectangle: "))
bre = float(input("Enter the breadth of rectangle: "))
print(f"The area of rectangle is {len*bre}")
print(f"The perimeter of rectangle is {2*(len+bre):.2f}")
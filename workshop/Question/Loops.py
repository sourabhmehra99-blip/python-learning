# 1. Print the multiplication table of any number.

num = int(input("Enter the number : "))

for i in range(1,11):
    print(f"{num} X {i} = {num*i}")

print("The Table completed")

# 2. Find the factorial of a number.

num = int(input("Enter number: "))
# fac = 1
# while num !=0:
#     fac *= num
#     print(fac)
#     num -=1

# print("the factorial is ",fac)

fac = 1
for i in range(1,num+1):
    fac *=i

print("the factorial is ",fac)

# 3. Reverse a number using a while loop.

num = int(input("Enter number: "))

rev =0
while num !=0:
    rem = num % 10
    rev = (rev *10) +rem
    num = num//10

print("the reverse number",rev)

# 4. Check whether a number is an Armstrong number.

num = int(input("Enter number: "))
temp = num
rev = 0
while temp !=0:
    rem = temp %10
    rev = (rev *10) +rem
    temp = temp//10

if rev == num:
    print("The number is Armstrong number..")
else:
    print("The number is not Armstrong number..")


# 5. Print the sum of digits of a number.

num = int(input("Enter number: "))
sum =0
while num !=0:
    rem = num %10
    sum +=rem
    num = num//10

print(f"the sum of numbers {sum}")

# 6. Print the first N Fibonacci numbers.

num = int(input("Enter the number: "))

a =0
b =1

for i in range(num):
    print(a,end=" ") 
    c = a+b 
    a = b 
    b = c 
    
# 7. Find all prime numbers between 1 and 100.

for num in range(2, 101):
    count = 0

    for i in range(1, num + 1):
        if num % i == 0:
            count += 1

    if count == 2:
        print(num, end=" ")

# 8. Print the pyramid and inverted pyramid patterns using * .
print("the pyramid pattern ")
for i in range(1, 6):
    print(" " * (5 - i) + "*" * (2 * i - 1))

print("the inverted pyramid pattern ")

for i in range(5, 0, -1):
    print(" " * (5 - i) + "*" * (2 * i - 1))

# 9. Number guessing game with break after a correct guess.

num = 42

while True:
    guess = int(input("Guess the number between 1 and 100: "))
    
    if guess < num:
        print("Too low! Try again.")
    elif guess > num:
        print("Too high! Try again.")
    else:
        print("Congratulations! You've guessed the correct number.")
        break

# # 10. Find the GCD and LCM of two numbers.

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))


gcd = 1
for i in range(1, min(num1, num2) + 1):
    if num1 % i == 0 and num2 % i == 0:
        gcd = i

print("The GCD is", gcd)

# Find LCM
lcm = (num1 * num2) // gcd
print("The LCM is", lcm)
## 1. Write a function to check whether a number is prime.

# def prime(num):
#     count = 0
#     for i in range(1,num+1):
#         if num % i ==0:
#             count +=1

#     if count == 2:
#         print("prime")
#     else:
#         print("not prime")

# num = int(input("Enter number: "))
# (prime(num))


# def prime(num):
#     if num <=1:
#         return False

#     is_prime = True

#     for i in range(2,num):
#         if num % i == 0:
#             is_prime = False
#             break

#     return is_prime

# num = int(input("Enter number: "))

# if prime(num):
#     print("prime")
# else:
#     print("no prime")

## 2. Write a function that returns both the sum and the product of a list.

# def fun(list):
#     sum = 0
#     product = 1

#     for i in list:
#         sum += i
#         product *=i

#     return sum,product


# list = [1,2,3,4,5,6,7,8,9]

# sum,product = fun(list)

# print(f"the sum : {sum}")
# print(f"The product : {product}")

## 3. Write a function with default arguments (greeting with a default name).

# def greet(name = "Bro"):

#     return "hello " + name

# print(greet())
# print(greet("sourabh"))

##4. Write a function using keyword arguments to build a student profile.

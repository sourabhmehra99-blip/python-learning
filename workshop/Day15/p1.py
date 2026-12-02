# def greet(x):
#     print("hello sourabh")

# greet()

# # TypeError: greet() missing 1 required positional argument: 'x'

# employe = {"emp001": "Rajesh",
#            "emp002": "Raj",
#            "emp003": "Ram",
#            "emp004": "Mohan"}

# try:
#     emp_id = input("Enter employe id to find : ")
#     show = employe[emp_id]
#     print(f"employe found {show}")

# except KeyError as k:
#     print('Key not found: ',k)

# finally:
#     print("run always")

# read the file of txt using with open raise error if filenotfound

# whe
try:
    with open("sourabh.txt","r") as file:
      print(file.read())

except FileNotFoundError as f :
    print("file not found",f)



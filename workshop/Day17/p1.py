# class Employee:
#     def __init__(self): # self is uses for refrence
#         self.name = input("Enter name: ")  # object or instance based attributes

# obj1 = Employee()

# print(obj1.name) 

# # print(Employee.name) 

# class play:
#     def __init__(self):
#         self.name = input("Enter your name: ")
#         print(f"Hello {self.name}")
#         print("how are you....")

# son1 = play() # here it auto call constructure
# print(son1.name) # here we call by object

class Student:
    college = "SAIT" # here it is class attrubutes
    # A class attribute is a variable declared directly
    # inside a class but outside its methods
    def show(self):
        print(self.college)


s1 = Student()
s2 = Student()

print(Student.college) # it gives class attributes
s2.college = "IIST"

s1.show()
s2.show()



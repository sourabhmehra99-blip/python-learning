class Employee:
    def __init__(self): # self is uses for refrence
        self.name = input("Enter name: ")  # object or instance based attributes

obj1 = Employee()

print(obj1.name) 

# print(Employee.name) 
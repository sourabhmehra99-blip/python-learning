# Single inheritance:

# class Employee:
#     def __init__(self,name,email,empid):
#         self.name = name
#         self.email = email
#         self.empid = empid

    

# class HOD(Employee):
#     def info(self):
#         print("Employee Name:",self.name)
#         print("Employee Email:",self.email)
#         print("Employee ID:",self.empid)

# core = HOD("mr.X","Mrs@gamil.com",12345)
# core.info()

class Aminal:
    name = "dog"
    def __init__(self,name):
        self.name = name

class Dog(Aminal):
    def info(self):
        print(self.name)
        print("Dog is a pet animal")

d1 = Dog("MR Dogesh")
d1.info()
print(d1.name) 
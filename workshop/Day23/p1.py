class Student:
    def __init__(self,first_name,last_name):
        self.first_name = first_name
        self.last_name = last_name

    def __str__(self):
        return f"the first name {self.first_name} and lastname {self.last_name}"

    def intro(self):
        print("hey my collage is sait")
    def __del__(self):
        print("your object is deleted")

s1 = Student("sourabh","mehra")

print(s1)
s1.intro()

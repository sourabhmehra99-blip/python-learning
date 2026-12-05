# Decorator is an function
class Studnet:
    def __init__(self,name,marks):
        self.name = name
        self.marks = marks
    @property
    def get_result(self):
        if self.marks > 44:
            return "pass"
        else:
            return "Fail"

s1 = Studnet("Akash",77)

print(s1.get_result)
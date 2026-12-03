class Student:
    course = "B.Tech"

    def __init__(self,name,Roll_no,marks):
        self.name = name
        self.roll_number = Roll_no
        self.marks = marks

    def Info(self):
        print(f"Name : {self.name}")
        print(f"Roll no : {self.roll_number}")
        print(f"Marks : {self.marks}")

    def add_marks(self):
        total = 0
        for i in self.marks:
            total = total + i

        print(f"the total marks {total}")
    def get_grade(self):
     total = 0
     for i in self.marks:
            total = total + i
         
     print(f"Percentage: {total/5}")
     if total >= 90:
            print("Grade: A")
     elif total >= 80:
            print("Grade: B")
     elif total >= 70:
            print("Grade: C")
     elif total >= 60:
            print("Grade: D")
     else:
            print("Grade: Fail")

s1 = Student("sourabh","251146",[99,88,66,77,88])
s2 = Student("Gourav","251146",[11,11,11,11,11])
s3 = Student("radha","251147",[89,97,78,88,96])
s1.Info()
print(f"student {s1.name} is in course {s1.course}")
s2.Info()
print(f"student {s2.name}is in course {s2.course}")
s3.Info()
print(f"student {s3.name}is in course {s3.course}")

print("-----------------------------------")
s1.add_marks()
s1.get_grade()
s2.add_marks()
s2.get_grade()

s3.add_marks()
s3.get_grade()

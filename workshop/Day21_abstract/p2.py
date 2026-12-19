# import datetime
# class Demo:
#     def __init__(self,birth_year,birthmonth,birthday):
#         self.brith_year = birth_year
#         self.birthmonth = birthmonth
#         self.birthday = birthday


#     @classmethod
#     def split_dob(cls,dob):
#         dob = datetime.datetime.strptime(dob,"%d-%m-%Y")
#         return cls(dob.year,dob.month,dob.day)


# D1 = Demo.split_dob("5-11-2007")

# print(D1.birthmonth)

# a static method is essentially a regular standalone function the happens to live
# imside a classes namespace for orgasitinal purpose

import datetime

class Employee:
    def __init__(self,name,age):
        self.name = name
        self.age = age

    @ classmethod 
    def from_birth_year(cls,name,birth_year):
        current_age = datetime.date.today().year - birth_year
        return cls(name,current_age)
    @staticmethod
    def is_adult(age):
        return age >18



    
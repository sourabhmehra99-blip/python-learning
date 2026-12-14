# online Doctor appointment system

import random as rm
from datetime import datetime,timedelta


class Patient_Registration :
    def __init__(self):
        self.name = input("Enter you full name: ")
        self.age = int(input("Enter you age: "))
        self.moblie = int(input("Enter Moblie number: "))
        self.password = input("Enter your password: ")

        self.patient_id = rm.randint(10000000,999999999)
         


class Appointment():
    def __init__(self,patient):
        self.patient = patient

    def doctor(self):
        print("===== Doctor Details ====")
        print("Availble Doctor's are ")
        print("Dr's Arvin jain")

    def booking(self):
        print("======Appointemt Avaliable======")
        today = datetime.today()

        dates = []
        for i in range(5):
            random_days = rm.randint(1,30)
            date = today + timedelta(days=random_days)
            dates.append(date.strftime("%d-%m-%Y"))

        dates = (sorted(dates))

        for i in range(len(dates)):
            print(f"{i+1}.{dates[i]}")

        def select(dates):
            choice = int(input("Enter you selected date: "))
            for i in range(len(dates)):
                if choice == i+1:
                    print("you selected date is ",dates[i])
                    return dates[i]   
                else:
                    print("Please Enter valid choice..")
                    select(dates)

        select(dates)
       

        

p1 = Appointment("sourabh")
p1.doctor()
p1.booking()
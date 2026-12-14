import random
from datetime import datetime,timedelta 

class PatientRegestration :
    def __init__(self):
        self.name = input("Enter patient name: ")
        self.age = int(input("Enter patient age: "))
        self.moblie = input("Enter moblie number: ")
        self.password = input("Enter password: ")

        # patient Id 
        self.patient_id = random.randint(10000000,99999999)
        return self.patient_id

    def display_details(self):
        print(f"Patient name : {self.name}\nPatient age : {self.age}\nPatient_Id : {self.patient_id}")

class Doctor :
    def __init__(self):
        self.doctors = {
            1: {
                "name": "Dr. Arvin Jain",
                "degree": "MBBS",
                "experience": "4 Years",
                "specialization": "Cardiologist"
            },

            2: {
                "name": "Dr. Raj Mishra",
                "degree": "MBBS",
                "experience": "3 Years",
                "specialization": "General Physician"
            },

            3: {
                "name": "Dr. Jayraj Saksana",
                "degree": "PhD in Neuro",
                "experience": "4 Years",
                "specialization": "Neurologist"
            }
        }
    def selected_doctor(self):

        print("\n===== AVAILABLE DOCTORS =====")

        for key, value in self.doctors.items():
            print(f"{key}: {value['name']}")

        while True:
            try:
                choice = int(input("Enter you choice: "))

                if choice in self.doctors:

                    doctor = self.doctors[choice]

                    print("====Doctor Details====")
                    print(f"Doctor's Name : {doctor['name']}")
                    print(f"Doctor Degree : {doctor['degree']}")
                    print(f"Doctor Experience : {doctor['experience']}")
                    print(f"Sepecialization In : {doctor["specialization"]}")

                    return doctor
                
                else:
                    print("Select Valid statement...")
            except ValueError:
                print("Please Enter a number..")



class Appointment :
    def __init__(self,doctor):
        # self.patient = patient_id
        self.doctor = doctor
        self.date = None
        

    def appointment(self):
        print("======Appointemt Avaliable======")
        today = datetime.today()

        dates = []
        for i in range(5):
            random_days = random.randint(1,30)
            date = today + timedelta(days=random_days)
            dates.append(date.strftime("%d-%m-%Y"))
        dates = sorted(dates)

        for i in range(len(dates)):
            print(f"{i+1}.{dates[i]}")

        while True: 
            try:
                choice = int(input("Enter you choice: "))
            
                for i in range(len(dates)):
                    if choice == i+1:
                     date = dates[i]
                     print(f"you selected dates is {dates[i]}")
                     return date
                     
                else:
                     print("Please enter optional dates number..")
            except:
                print("please Enter number...")

    def display(self):
        # print(f"patient_id : {self.patient}")
        print(f"Doctor name : {self.doctor}")
        print(f"The appointment date : {self.date}")

# p1 = PatientRegestration()

d1 = Doctor()
d1.selected_doctor()

a1 = Appointment(d1)
a1.appointment()
a1.display()

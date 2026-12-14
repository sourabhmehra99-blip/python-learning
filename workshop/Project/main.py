import random
import json
from datetime import datetime,timedelta 
class Patient_Registration:
    def __init__(self):
        self.name = input("Enter Patient name: ")
        self.age = int(input("Enter you age: "))
        self.moblie = (input("Enter Moblie number: "))
        self.password = input("Enter your password: ")

     
        self.patient_id = random.randint(10000000,999999999)
        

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

     choice = int(input("Enter selected doctor(1-3): "))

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
     

class Appointment:
   def __init__(self):
       pass
   def appointment(self):
            print("======Appointemt Avaliable======")
            today = datetime.today()

            random_days = random.sample(range(1,30),5)
            dates = []

            for days in random_days:
                date = today + timedelta(days=days)
                dates.append(date)

            dates.sort()
    
            for i, date in enumerate(dates, start=1):
              print(f"{i}. {date.strftime('%d-%m-%Y')}")
    
            while True: 
                try:
                    choice = int(input("Enter you choice: "))
                
                    for i in range(len(dates)):
                        if choice == i+1:
                         selected_date = dates[i]
                         date = dates[i]
                         print(f"you selected dates is {dates[i]}")
                         return selected_date
                    else:
                         print("Please enter optional dates number..")
                except:
                    print("please Enter number...")
   def time(self):
    time_slots = [
    "10:00 AM",
    "12:00 PM",
    "02:00 PM",
    "04:00 PM",
    "06:00 PM"
]

    print("====select relevent time====")
    for i, time in enumerate(time_slots, start=1):
        
        print(f"{i}. {time}")
    while True:
        try:
            choice = int(input("Select your time: "))

            if 1 <= choice <= len(time_slots):
                selected_time = time_slots[choice - 1]
                print("Your selected time:", selected_time)
                return selected_time
            else:
                print("Invalid selection")
        except ValueError:
            print("Invalid choice!!")
        except:
            print("Error")
class display():
    def __init__(self,patient,doctor,date,time):

        self.patient = patient
        self.doctor = doctor
        self.date = date
        self.time = time
    def show_details(self):    
      print(f"Your patient id is {self.patient.patient_id}")
      print(f"you conselent doctor is {self.doctor['name']}")
      print(f"you appointment date is {self.date} at {self.time}")


class data():
    def __init__(self,patient,date,time):
        
        self.date = date
        self.time = time
        self.patient = patient
        self.patient_id = {
      
     "patient_name": self.patient.name,
     "patient_age": self.patient.age,
     "mobile": self.patient.moblie,
     "Appointment date": date.strftime("%d-%m-%Y"),
     "Time": time
        }
        with open("patient_details.json", "w") as file:
             json.dump(self.patient_id,file,indent=4)

# with open("patient_details.json", "r") as file:
#     data = json.load(file)

# print(data)
# print(data["patient_name"])
p1 = Patient_Registration()
d1 = Doctor()
selected_doctor = d1.selected_doctor()

a1 = Appointment()
date = a1.appointment()
time = a1.time()

d1 = display(p1,selected_doctor,date,time)
d1.show_details()

date = data(p1,date,time)
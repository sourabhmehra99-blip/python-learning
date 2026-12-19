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
     

class Appointment():
   def __init__(self):
        patient_id = input("Enter your patient id: ")
        if patient_id == str(p1.patient_id):
            print("Patient id is valid")
            
        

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



class Booking():
    def __init__(self,patient,doctor,date,time):

        self.appointment_id = random.randint(10000000, 999999999)
        self.date = date
        self.time = time
        self.patient = patient
        self.doctor = doctor
        self.booking = {
            self.appointment_id: {
                "patient_id": patient.patient_id,
                "patient_name": patient.name,
                "patient_age": patient.age,
                "mobile": patient.moblie,
                "doctor_name": self.doctor,
                "appointment_date": date.strftime("%d-%m-%Y"),
                "appointment_time": time
            }
        }
        with open("patient_details.json", "w") as file:
             json.dump(self.booking,file,indent=4)

        print("Appointment booked successfully!")
        print("Your Appointment ID:", self.appointment_id)

class View_details:
    def __init__(self):
        self.appointment_id = input("Enter appointment id: ")
        record = Booking[self.appointment_id]

        with open("patient_details.json", "r") as file:
            Booking = json.load(file)

        if self.appointment_id in Booking:
            print("Patient Name:", record["patient_name"])
            print("Patient Age:", self.appointment_id["patient_age"])
            print("Doctor:", record["doctor_name"])
            print("Appointment Date:", record["appointment_date"])
            print("Appointment Time:", record["appointment_time"])

        else:
            print("Appointment ID not found!")

while True:
    print("====Doctor Appointment Booking System====")
    print("Please select an option:")
    print("1.Register Patient Details")
    print("2.See Doctor Details")
    print("3.Book Appointment")
    print("4.See Appointment Details")
    print("5.Exit")

    choice = input("Enter your choice (1-5): ")

    if choice == "1":
        # Call the function to book an appointment
        p1 = Patient_Registration()
    elif choice == "2":
        d1 = Doctor()
        selected_doctor = d1.selected_doctor()
        # print(selected_doctor)
    elif choice == "3":
        a1 = Appointment()
        date = a1.appointment()
        time = a1.time()
        Booking(patient=p1,doctor=selected_doctor,date=date,time=time)
    elif choice == "4":
        View_details()
    elif choice == "5":
        print("Exit")
        break


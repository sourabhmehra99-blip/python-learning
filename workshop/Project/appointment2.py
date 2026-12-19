#  menu appointment for doctor booking system
import main as m
while True:
    print("====Doctor Appointment Booking System====")
    print("Please select an option:")
    print("1.Register Patient Details")
    print("2.See Doctor Details")
    print("3.Book Appointment")
    print("4.See Appointment Details")
    print("5.Exit")

    choice = input("Enter your choice (1 or 2): ")

    if choice == "1":
        # Call the function to book an appointment
        p1 = m.Patient_Registration()
    elif choice == "2":
        selected_doctor = m.Doctor()
        selected_doctor.selected_doctor()
    elif choice == "3":
        a1 = m.Appointment()
        date = a1.appointment()
        time = a1.time()
        m.data(patient=p1,doctor=selected_doctor,date=date,time=time)
    elif choice == "4":
        m.data(patient=p1,doctor=selected_doctor,date=date,time=time)
    elif choice == "5":
        print("Exit")
        break
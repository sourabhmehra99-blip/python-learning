
import streamlit as st

def main_page():
    st.title("Appointment Booking System")
    st.write("Welcome to the Appointment Booking System. Please select an option from the sidebar.")

    # Sidebar options
    option = st.sidebar.selectbox(
        "Choose an option",
        ("Book an Appointment", "View Appointments", "Cancel Appointment")
    )

    # if option == "Book an Appointment":
    #     book_appointment()
    # elif option == "View Appointments":
    #     view_appointments()
    # elif option == "Cancel Appointment":
    #     cancel_appointment()

main_page()
# # a car rented company wants to manage vehicle and calculate rented chagres
# # requirements -- create a class named car,initilize
# # car number ,brand name ,model,fule type ,rent per day ,abblity status
# # create a method to dispaly mehtod to display car details
# # create mehtod calculate total rent based on number of days add 18%  gst and 10 % FLAT discount
# # update the abblity of cars after booking if no cars ablible the it return car is not ablable

class Car:
    counter = 0 
    def __init__(self):
        self.car_no = input("Enter car number: ")
        self.brand_name = input("Enter brand name: ")
        self.model = input("Enter model: ")
        self.fuel_type = input("Enter fuel type: ")
        self.per_day_rent = float(input("Enter rent per day: "))

    def display_details(self):
        print(f"Car Number: {self.car_no}")
        print(f"Brand Name: {self.brand_name}")
        print(f"Model: {self.model}")
        print(f"Fuel Type: {self.fuel_type}")

    def calculate(self,days):
        rent = self.per_day_rent * days
        gst = rent * 0.18   
        dis = (rent *10)/100
        return rent + gst - dis

thar = Car()
thar.display_details()
num = int(input("Enter number of days to rent: "))
print(f"Total Rent: {thar.calculate(num)}")

# car number ,brand name ,model,fule type ,rent per day


class Car:
    def __init__(self):
        self.car_number = input("Enter car number: ")
        self.brand_name = input("Enter Car brand: ")
        self.model_no = input("Enter model number: ")
        self.fuel_type = input("Enter fuel type: ")
        self.rent_per_day = int(input("Enter rent of per day: "))

    def display_details(self):
        print(f"CAR NUMBER : {self.car_number}")
        print(f"Car brand name : {self.brand_name}")
        print(f"Model number : {self.model_no}")
        print(f"Fuel Type : {self.fuel_type}")

    def calculate(self,days):
        rent = self.rent_per_day * days
        gst = (rent *0.18) 
        dis = (rent * 10)/100
        return rent +gst - dis

C1 = Car()
days = int(input("Enter number of days to rent: "))
C1.display_details()
days = int(input("Enter number of days to rent: "))
print(f"Total Rent: {C1.calculate(days)}")
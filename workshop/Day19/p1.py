class Product:
    def __init__(self,name,price):
        self.name = name
        self.price = price
    def Get_final_price(self):
        return self.price

class DiscountProduct(Product):
    def discount_percentage(self,percentage):
        price = super().Get_final_price()
        discount = (price * percentage)/100
        self.price = self.price - discount
        return self.price

class ImportProduct(DiscountProduct):
    def customer_duty(self,percentage_duty,Discount):
        price = super().Disount_percentage(Discount)
        duty = (price * percentage_duty)/100
        self.price = self.price + duty
        return self.price

phone = ImportProduct("Iphone",1000)
phone.customer_duty(5,10)
print(phone.Get_final_price())

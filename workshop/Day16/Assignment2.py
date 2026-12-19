class Product:
    def __init__(self,name,price,stock):
        self.name = name
        self.price = price
        self.stock = stock

class cart:
    def __init__(self):
        self.item = {}

    def add_item(self,product,quantity):
        if quantity <=0:
            print("Invalid Quantity") 
        elif quantity < product.stock:
            print("not enough stock ")
        else:
          self.product = product
          self.quantity = quantity

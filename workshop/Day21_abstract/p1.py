# abstract class 
from abc import ABC,abstractmethod # abstract base class
class Rectangle(ABC):
    # @abstractmethod
    def area(self,length,breadth):
        return length *breadth

class Derivedcls(Rectangle):
    def area(self,length,breadth):
        return super().area(length,breadth)

# D1 = Derivedcls()
# print(D1.area(10,20))
R1 = Rectangle()
print(R1.area(10,20))

# static method and class method


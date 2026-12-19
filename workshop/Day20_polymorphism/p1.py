# what is polymorphism 


# # function 

# class Base:
#     def fun(self):
#         print("Base class function")

# class Derived(Base):
#     def fun(self):
#         print("Derived class function") 

# b= Base()
# b.fun()
# d = Derived()
# d.fun()

# dowload mutlipledispatch from extention
# from multipledispatch import dispatch
# # python -m pip install multipledispatch

# class Base:
#     @dispatch(int)
#     def Add(self, a):
#         print(" hello jjjj:")

#     @dispatch(int,int)
#     def Add(self, a, b):
#         print("the sum of x and y:", a+b)
#     @ dispatch(int,int,int)
#     def Add(self, a,b,c):
#         print(" the sum of x,y,z", a+b+c)

# b = Base()
# b.Add(10,20,30)


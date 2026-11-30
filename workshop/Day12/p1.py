import sys
a = 0
print(sys.getsizeof(a)) # 28

b = 1
print(sys.getsizeof(b)) # 28

c= 23
print(sys.getsizeof(c)) #28

d = 25
print(sys.getsizeof(d)) # 28

e = 100
print(e.__sizeof__()) # 28

s = 10000000000
print(s.__sizeof__()) # 32.After 10 digits it will increase by 4 bytes. 

f = "hello"
print(f.__sizeof__()) # 48 depends on length of string. 48 + 1*1 = 49 bytes

g = True
print(g.__sizeof__()) # 28 bytes. True and False are singleton objects in python.

l = [] #  empty list memory is 40 , 
       # increse as 8 bytes for each element added to the list
print(l.__sizeof__())

t = (1,) #  empty tuple memory is 32 , 
        # increse as 8 bytes for each element added to the tuple
print(t.__sizeof__())

dict = {"a": "s"}
print(dict.__sizeof__()) #  empty dict memory is 48 ,
                        # increase key value pair by 120 bytes dependends on value but not keys

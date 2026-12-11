# MRO 

class A:
    def __init__(self):
            print("A")
    def funA(self):
        print("Apple")

class B(A):
    def __init__(self):
        print("B")
    def funB(self):
        print("Boy")

class C(A):
    def __init__(self):
            print("C")
    def funC(self):
        print("Cat")

class D(B,C):
    pass

obj = D()
obj.funA()

class A:
    def __init__(self):
        print("A")
class B:
    def __init__(self):
        print("B")    
class C(A,B):
    def __init__(self):
        print("C")

obj = C()
print(C.mro())
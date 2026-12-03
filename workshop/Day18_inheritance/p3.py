# MRO = Method of Resolution order
# (class.mro())  

import random
class Otp:
    def __init__(self):
        self.otp = random.randint(1000,9999)
        print("OTP is: ",self.otp)
    def returnotp(self):
        print(self.otp)

class SendOtp(Otp):
    def __init__(self,username):
        super().__init__()
        self.username = username
        print("Username is: ",self.username)
        print("OTP is: ",self.otp)


        
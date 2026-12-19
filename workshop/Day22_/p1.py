import smtplib
from email.message import EmailMessage
import random
class OtpGenrater :
    def __init__(self,firstname,lastname,email):
        self.firstname = firstname
        self.lastname = lastname
        self.email = email

    def generate_otp(self):
        otp = random.randint(100000,999999)
        return otp


class SendMail(OtpGenrater):
    def __init__(self, firstname, lastname, email):
        super().__init__(firstname, lastname, email)

    def sendMail(self):
        try:
        
            # object of email message class which is class if email module
            msg = EmailMessage()
            msg['To'] = self.email
            msg['from'] = "sourabh999mehra@gmail.com"
            msg["subject"] = "Your Verification code"
            msg.set_content(f"Dear {self.firstname},\n your otp is {super().generate_otp()}\n best regards my team")
            server = smtplib.SMTP_SSL("smtp.gmail.com",465)
            server.login("sourabh999mehra@gmail.com","acms fgdg ojar ovgu")
            server.send_message(msg)
            print("Message send")
        except:
            print("Connection not estabilished")

s1 = SendMail("Sourabh","Mehra","sourabh.mehra2025@sail.ac.in")

s1.sendMail()

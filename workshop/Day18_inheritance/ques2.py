# notification system 

class Notification:
    def __init__(self):
        print("hello you recipient")
        print("you message is here")

    def send(self):
        print("here notification")

class EmailNotification(Notification):
    def __init__(self):
        super().__init__()
        print("you Emial notification")
    def send(self):
        print("here the Email noti")


class SmsNotification(Notification):
    def __init__(self):
        super().__init__()
        print("9098014210")

    def send(self):
        print("your sms notification")

s1 = Notification()
E1 = EmailNotification()
p1 = SmsNotification()

E1.send()
p1.send()
# print(EmailNotification.mro())
class Device:
    def __init__(self,**kwargs):
        print("Class - Device ")
        super().__init__()
    def power_on(self):
        print("device is starting")

class Camera(Device):
    def __init__(self, **kwargs):
            print("Class - Camera ")
            super().__init__()
    def power_on(self):
            print("Camera is starting")
            super().power_on()

class Phone(Device):
    def __init__(self, **kwargs):
             print("Class - Phone ")
             super().__init__()
    def power_on(self):
        print("Phone is starting")
        super().power_on()

class SmartPhone(Camera,Phone):
    def __init__(self, **kwargs):
        print("Class - Smart Phone ")
        super().__init__()
    def power_on(self):
        print("Smartphone is starting")
        super().power_on()

phone = SmartPhone()
phone.power_on()
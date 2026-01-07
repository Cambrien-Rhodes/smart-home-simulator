from devices.base import Device


class Light(Device):
    def __init__(self,name, brightness=100, color ="white"):
        super().__init__(name)
        self.brightness = brightness
        self.color = color

    def adjust_brightness(self, brightness):
        if 0 <= brightness <= 100:
            self.brightness = brightness
        else:
            print("Brightness must be between 0 and 100.")

    def change_color(self, color):
        self.color = color

    def __str__(self):
        return f"{self.name} is {self.status}, Brightness: {self.brightness}%, Color: {self.color}"
    

    
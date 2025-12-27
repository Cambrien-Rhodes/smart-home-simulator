
class Device:
    def __init__(self, name):
        self.name = name
        self.status = "off"

    def turn_on(self):
        self.status = "on"

    def turn_off(self):
        self.status = "off"

    def __str__(self):
        return f"{self.name} is {self.status}"


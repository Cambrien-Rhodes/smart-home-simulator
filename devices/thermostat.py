from devices.base import Device

class Thermostat(Device):
    def __init__(self, name, temperature=72):
        super().__init__(name)
        self.temperature = temperature
        self.mode = "manual"

    def change_temp(self, new_temp):
        if self.mode == "manual":
            self.temperature = new_temp
        else:
            print("Cannot change temperature in automatic mode.")
        while self.mode == "manual":
            if 0 <= new_temp <= 100:
                self.temperature = new_temp
                print(f"Temperature set to {new_temp}°F")
                break

    def set_mode(self, mode):
        mode = mode.lower()
        if mode in ["manual", "automatic"]:
            self.mode = mode
        else:
            print("Mode must be 'manual' or 'automatic'.")

    def set_auto(self, temp):
        self.mode = "automatic"
        self.auto_temp = temp

    def update(self):
        if self.mode =="automatic" and self.auto_temp is not None:
            self.temperature = self.auto_temp

    def __str__(self):
        return f"{self.name} is {self.status}, Temperature: {self.temperature}°F, Mode: {self.mode}"
    
    



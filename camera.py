from device import Device

class Camera(Device):
    def __init__ (self, name):
        super().__init__(name)
        self.recording = False

    def start_recording(self):
        self.recording = True

    def stop_recording(self):
        self.recording = False

    def __str__(self):
        return f"{self.name} is {self.status}, Recording: {'Yes' if self.recording else 'No'}"
    
    
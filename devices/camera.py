from devices.base import Device
from core.logger import logger




class Camera(Device):
    def __init__ (self, name):
        super().__init__(name)
        self.recording = False

    def start_recording(self):
        self.recording = True
        logger.info(f"{self.name} started recording.")

    def motion_detected(self):
        logger.info(f"Motion detected by {self.name}!")

    def stop_recording(self):
        self.recording = False
        logger.info(f"{self.name} stopped recording.")

    def __str__(self):
        return f"{self.name} is {self.status}, Recording: {'Yes' if self.recording else 'No'}"
    
    
Canon = Camera("Canon Cam")
Canon.turn_on()

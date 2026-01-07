from core.logger import logger
from core.events import EventBus, Event

class SmartHomeHub:
    def __init__(self):
        self.devices = []

    def add_device(self, device):
        self.devices.append(device)
        logger.info(f"Device {device} added to the hub.")

    def remove_device(self, device):
        self.devices.remove(device)
        logger.info(f"Device {device} removed from the hub.")
    
    def list_devices(self):
        if not self.devices:
            logger.info("No devices connected to the hub.")
        else:
            for device in self.devices:
                logger.info(f"Connected device: {device}")
            
    def get_device(self, device_name):
        for device in self.devices:
            if device.name == device_name:
                return device
            else:
                logger.warning(f"Device not found.")
    

    def on_door_unlocked(self, event):
        logger.info(f"Hub detected that {event.source.name} was unlocked.")


    def on_motion_detected(self, event):
        logger.info(f"Hub detected motion from {event.source.name}.")


    
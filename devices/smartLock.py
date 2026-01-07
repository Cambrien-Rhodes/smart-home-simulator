from devices.base import Device
from core.logger import logger
from core.events import EventBus, Event

class SmartLock(Device):
    def __init__(self, name):
        super().__init__(name)
        self.locked == False
        logger.info(f'{self.name} is on and unlocked.')
        if EventBus:
            EventBus().publish(Event('device_initialized', {'device': self}))


    def locked(self):
        self.locked == True
        logger.info(f'{self.name} is locked.')
        if EventBus:
            EventBus().publish(Event('door_locked', {'device': self}))  

    def unlocked(self):
        self.locked == False
        logger.info(f'{self.name} is unlocked.')
        if EventBus:
            EventBus().publish(Event('door_unlocked', {'device': self}))

    def low_battery(self):
        logger.warning(f'{self.name} battery is low!')

    def __str__(self):
        return f"{self.name} is {self.status}, Locked: {'Yes' if self.locked else 'No'}"
    

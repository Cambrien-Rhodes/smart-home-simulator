from devices.base import Device
from core.logger import logger

class SmartSpeaker(Device):
    def __init__(self, name):
        super().__init__(name)
        self.volume = 50
        logger.info(f'{self.name} is on with volume at {self.volume}%.')

    def set_volume(self, volume):
        self.volume = volume
        volume = max(0, min(100, volume))
        logger.info(f'{self.name} volume set to {self.volume}%.' )

    def play_music(self, song):
        logger.info(f'{self.name} is playing: {song}.')

    def stop_music(self):
        logger.info(f'{self.name} has stopped playing music.')

    def __str__(self):
        return f"{self.name} is {self.status}, Volume: {self.volume}%"
    

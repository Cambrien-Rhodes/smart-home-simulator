from core.logger import logger


class Device:
    def __init__(self, name):
        self.name = name
        self.status = "off"

    def turn_on(self):
        self.status = "on"
        logger.info(f"{self.name} turned on.")
      

    def turn_off(self):
        self.status = "off"
        logger.info(f"{self.name} turned off.")

    def __str__(self):
        return f"{self.name} is {self.status}"


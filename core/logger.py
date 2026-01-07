import logging

#Create a logger object
logger = logging.getLogger("Smart Home")
logger.setLevel(logging.DEBUG)

#Create console handler and set level to debug
console_handler = logging.StreamHandler()
console_handler.setLevel(logging.DEBUG)

#Formatter
formatter= logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
console_handler.setFormatter(formatter)

#Handler to Logger
logger.addHandler(console_handler)


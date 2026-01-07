from core.logger import logger
from core.events import EventBus, Event
from devices import SmartSpeaker
from core.hub import SmartHomeHub
from devices.smartLock import SmartLock

#Nikon = Camera("Nikon Security Cam")
#Nikon.turn_on()
#Nikon.start_recording()
#Nikon.motion_detected()
#Nikon.stop_recording()
#Nikon.turn_off()    

#Test_Lock = SmartLock("Front Door Lock")
#Test_Lock.turn_on()
#Test_Lock.locked()
#Test_Lock.unlocked()
#Test_Lock.low_battery()
#Test_Lock.turn_off()

#test_speaker = SmartSpeaker("Living Room Speaker")
#test_speaker.turn_on()
#test_speaker.set_volume(75)
#test_speaker.play_music("Imagine - John Lennon")
#test_speaker.stop_music()
#test_speaker.turn_off()

def main():
    hub = SmartHomeHub()
    event_bus = EventBus()  

    lock = SmartLock("Front Door Lock")
    hub.add_device(lock)

    event_bus.subscribe('door_unlocked', hub.on_door_unlocked)

    lock.unlocked()


if __name__ == "__main__":
    main()


    


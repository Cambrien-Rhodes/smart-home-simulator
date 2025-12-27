from device import Device
from light import Light
from thermostat import Thermostat
from camera import Camera
from hub import SmartHomeHub


def test():
    lamp = Device("Test Lamp")
    print(lamp)
    lamp.turn_on()
    print(lamp)


#test()

def test_light():
    shade = Light("Bedroom Shade")
    print(shade)
    shade.turn_on()
    shade.adjust_brightness(32)
    shade.change_color("yellow")
    print(shade)
    shade.turn_off()
    print(shade)

#test_light()


def test_thermostat():
    home_thermostat = Thermostat("Home Thermostat")
    print(home_thermostat)
    home_thermostat.turn_on()
    home_thermostat.change_temp(68)
    print(home_thermostat)
    home_thermostat.set_mode("automatic")
    home_thermostat.set_auto(75)
    home_thermostat.update()
    print(home_thermostat)
    home_thermostat.turn_off()
    print(home_thermostat)          


#test_thermostat()


def test_camera():
    front_door_camera = Camera("Front Door Camera")
    print(front_door_camera)
    front_door_camera.turn_on()
    front_door_camera.start_recording()
    print(front_door_camera)
    front_door_camera.stop_recording()
    front_door_camera.turn_off()
    print(front_door_camera)

test_camera()

def test_hub():
    hub = SmartHomeHub()
    living_room_light = Light("Living Room Light", brightness=80, color="blue")
    bedroom_thermostat = Thermostat("Bedroom Thermostat", temperature=70)
    porch_camera = Camera("Porch Camera")

    hub.add_device(living_room_light)
    hub.add_device(bedroom_thermostat)
    hub.add_device(porch_camera)

    hub.list_devices()

    device = hub.get_device("Bedroom Thermostat")
    if device:
        device.turn_on()
        device.change_temp(72)
        print(device)

    hub.remove_device(porch_camera)
    hub.list_devices()


test_hub()


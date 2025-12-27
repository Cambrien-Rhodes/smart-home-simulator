class SmartHomeHub:
    def __init__(self):
        self.devices = []

    def add_device(self, device):
        self.devices.append(device)

    def remove_device(self, device):
        self.devices.remove(device)

    def list_devices(self):
        if not self.devices:
            print("No devices connected.")
        else:
            for device in self.devices:
                print(device)
            
    def get_device(self, device_name):
        for device in self.devices:
            if device.name == device_name:
                return device
        return None
    
    
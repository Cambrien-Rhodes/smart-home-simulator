

class Event:
    def __init__(self, name, data=None):
        self.name = name
        self.data = data or {}

    
class EventBus:
    def __init__(self):
        self.subscribers = {}

    def subscribe(self, event_name, handler):
        if event_name not in self.subscribers:
            self.subscribers[event_name] = []
        self.subscribers[event_name].append(handler)

    def publish(self, event):
        if event.name in self.subscribers:
            for handler in self.subscribers[event.name]:
                handler(event)      
class Dispatcher:

    def __init__(self):

        self.listeners = {}

    def subscribe(self, event_type, callback):

        self.listeners.setdefault(event_type, [])

        self.listeners[event_type].append(callback)

    def dispatch(self, event):

        callbacks = self.listeners.get(event.event_type, [])

        for callback in callbacks:

            callback(event)
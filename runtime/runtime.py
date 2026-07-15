from runtime.dispatcher import Dispatcher


class Runtime:

    def __init__(self):

        self.dispatcher = Dispatcher()

        self.services = {}

    def register_service(self, name, service):

        self.services[name] = service

    def get_service(self, name):

        return self.services.get(name)

    def publish(self, event):

        self.dispatcher.dispatch(event)
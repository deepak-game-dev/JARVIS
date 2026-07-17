class Registry:
    """
    Simple service registry for JARVIS.
    Stores shared services that other modules can access.
    """

    def __init__(self):
        self._services = {}

    def register(self, name: str, service):
        self._services[name] = service

    def get(self, name: str):
        return self._services.get(name)

    def has(self, name: str):
        return name in self._services

    def remove(self, name: str):
        self._services.pop(name, None)

    def list_services(self):
        return list(self._services.keys())
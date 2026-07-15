from capabilities.registry import CapabilityRegistry


class CapabilityManager:

    def __init__(self):

        self.registry = CapabilityRegistry()

    def available(self):

        return self.registry.providers

    def select(self, understanding):

        # Version 1:
        # simply return everything available.
        # Later this becomes intelligent.

        return self.available()
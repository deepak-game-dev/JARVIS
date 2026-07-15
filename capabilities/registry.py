class CapabilityRegistry:

    def __init__(self):

        self.providers = {}

    def register(self, provider):

        self.providers.setdefault(

            provider.capability,

            []

        ).append(provider)

    def get(self, capability):

        return self.providers.get(

            capability,

            []

        )
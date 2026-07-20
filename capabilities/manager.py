from capabilities.registry import CapabilityRegistry
from skills.research.research import ResearchSkill


class CapabilityManager:

    def __init__(self):

        self.registry = CapabilityRegistry()

        # Register all available capabilities
        self.registry.register(
            ResearchSkill()
        )

    def select(self, understanding):

        return [

            {
                "name": "research",
                "description": (
                    "Find information, answer questions, "
                    "use internal knowledge and the internet "
                    "when needed."
                )
            }

        ]

    def execute(self, capability, **kwargs):

        providers = self.registry.get(
            capability
        )

        if not providers:
            return {
                "success": False,
                "message": f"No provider for '{capability}'."
            }

        return providers[0].execute(
            **kwargs
        )
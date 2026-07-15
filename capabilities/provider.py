from dataclasses import dataclass


@dataclass
class CapabilityProvider:

    name: str

    capability: str

    version: str

    installed: bool = True
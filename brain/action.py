from dataclasses import dataclass


@dataclass
class Action:

    type: str

    confidence: float

    reasoning: str

    capability: str = None

    parameters: dict = None
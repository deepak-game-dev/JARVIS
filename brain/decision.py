from dataclasses import dataclass


@dataclass
class Decision:

    goal: str

    capability: str | None = None

    confidence: float = 0.0

    candidates: list | None = None
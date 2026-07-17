from dataclasses import dataclass


@dataclass
class Decision:

    def __init__(

        self,

        goal,

        capability,

        confidence,

        reasoning,

        candidates

    ):

        self.goal = goal

        self.capability = capability

        self.confidence = confidence

        self.reasoning = reasoning

        self.candidates = candidates
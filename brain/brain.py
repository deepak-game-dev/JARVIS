from brain.reasoning import ReasoningEngine
from brain.decision_engine import DecisionEngine


class Brain:

    def __init__(self):

        self.name = "brain"

        self.reasoning = ReasoningEngine()

        self.decision = DecisionEngine()

    def start(self):

        print("Brain started.")

    def think(self, mission):

        understanding = self.reasoning.understand(mission)

        decision = self.decision.decide(understanding)

        return decision
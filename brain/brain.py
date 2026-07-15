from brain.reasoning import ReasoningEngine
from brain.decision_engine import DecisionEngine
from brain.goal_analyzer import GoalAnalyzer
from brain.cognitive_engine import CognitiveEngine
class Brain:

    def __init__(self):

        self.name = "brain"

        self.goal_analyzer = GoalAnalyzer()

        self.reasoning = ReasoningEngine(
            self.goal_analyzer
        )

        self.decision = DecisionEngine()

        self.cognition = CognitiveEngine()
    def start(self):

        print("Brain started.")

    def think(self, mission):

        understanding = self.reasoning.understand(mission)

        decision = self.decision.decide(understanding)

        return decision
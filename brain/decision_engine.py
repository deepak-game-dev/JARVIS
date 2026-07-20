from brain.decision import Decision
from services.ai_service import AIService


class DecisionEngine:

    def __init__(self):
        self.ai = AIService()

    def decide(self, understanding, capabilities=None):

        

        result = self.ai.choose_capability(
            goal=understanding.goal.description,
            capabilities=capabilities
        )

      

        decision = Decision(
            goal=understanding.goal.description,
            capability=result["capability"],
            confidence=result["confidence"],
            reasoning=result["reasoning"],
            candidates=capabilities
        )

       

        return decision
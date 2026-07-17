from brain.decision import Decision


class DecisionEngine:

    def decide(self, understanding, capabilities=None):

        capability = None

        if capabilities:

            if "research" in capabilities:
                capability = "research"

        return Decision(
            goal=understanding.goal.description,
            capability=capability,
            confidence=1.0 if capability else 0.0,
            candidates=capabilities or []
        )
class ReasoningEngine:

    def understand(self, mission):

        return {
            "mission": mission,
            "goal": mission.goal,
            "intent": None,
            "context": {}
        }
from brain.understanding import Understanding


class ReasoningEngine:

    def __init__(self, goal_analyzer):

        self.goal_analyzer = goal_analyzer

    def understand(self, mission):

        goal = self.goal_analyzer.analyze(
            mission
        )

        return Understanding(
            goal=goal,
            entities={},
            context={}
        )
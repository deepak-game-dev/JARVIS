from brain.decision import Decision


class DecisionEngine:

    def decide(self, understanding, capabilities=None):

        return Decision(

            goal=understanding.goal.description,

            candidates=capabilities

        )
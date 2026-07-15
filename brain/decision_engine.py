from brain.decision import Decision


class DecisionEngine:

    def decide(self, understanding):

        return Decision(

            goal=understanding["goal"]

        )
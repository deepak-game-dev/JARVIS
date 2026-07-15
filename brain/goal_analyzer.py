from brain.goal import Goal

from brain.analyzers.action_analyzer import ActionAnalyzer
from brain.analyzers.target_analyzer import TargetAnalyzer
from brain.analyzers.entity_analyzer import EntityAnalyzer
from brain.analyzers.priority_analyzer import PriorityAnalyzer


class GoalAnalyzer:

    def __init__(self):

        self.action = ActionAnalyzer()
        self.target = TargetAnalyzer()
        self.entities = EntityAnalyzer()
        self.priority = PriorityAnalyzer()

    def analyze(self, mission):

        goal = Goal()

        goal.description = mission.goal

        goal.action = self.action.analyze(mission)

        goal.target = self.target.analyze(mission)

        goal.entities = self.entities.analyze(mission)

        goal.priority = self.priority.analyze(mission)

        return goal
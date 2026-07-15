from planner.goal import Goal
from planner.plan import Plan
from planner.task import Task
from planner.validator import PlanValidator


class Planner:

    def __init__(self):

        self.validator = PlanValidator()

    def create_plan(self, goal_text):

        goal = Goal(goal_text)

        plan = Plan(goal)

        plan.add_task(Task("Understand Goal"))

        plan.add_task(Task("Select Skill"))

        plan.add_task(Task("Execute"))

        return plan
    def create_plan_from_decision(self, decision):

        plan = Plan(decision.goal)

        plan.add_task(Task("Analyze Mission"))

        plan.add_task(Task("Select Capability"))

        plan.add_task(Task("Execute Mission"))

        return plan
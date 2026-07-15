class PlanValidator:

    def validate(self, plan):

        if len(plan.tasks) == 0:

            return False

        return True
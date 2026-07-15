from skills.base_skill import BaseSkill


class ResearchSkill(BaseSkill):

    def __init__(self):
        super().__init__("research")

    def execute(self, *args, **kwargs):

        mission = kwargs.get("mission")

        if mission:
            return {
                "status": "ready",
                "goal": mission.goal
            }

        return {
            "status": "ready"
        }
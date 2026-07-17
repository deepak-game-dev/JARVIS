from skills.base_skill import BaseSkill
from services.research_service import ResearchService


class ResearchSkill(BaseSkill):

    def __init__(self):
        super().__init__("research")
        self.research_service = ResearchService()

    def execute(self, *args, **kwargs):

        mission = kwargs.get("mission")

        if not mission:
            return {
                "success": False,
                "message": "No mission provided."
            }

        result = self.research_service.research(mission.goal)

        return result
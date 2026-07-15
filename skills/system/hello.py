from skills.base_skill import BaseSkill


class HelloSkill(BaseSkill):

    def __init__(self):

        super().__init__("hello")

    def execute(self):

        return "Hello Chief. JARVIS is ready."
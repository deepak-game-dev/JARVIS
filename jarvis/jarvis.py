from config.settings import PROJECT_NAME, VERSION

from identity.identity import Identity
from brain.brain import Brain

from kernel.kernel import Kernel
from skills.manager import SkillManager
from skills.system.hello import HelloSkill

class Jarvis:

    def __init__(self):

        self.name = PROJECT_NAME

        self.version = VERSION

        self.identity = Identity()

        self.kernel = Kernel()

        self.brain = Brain()

        self.kernel.modules.register(self.brain)

        self.skills = SkillManager()

        self.skills.register(HelloSkill())

    def start(self):

        print("=" * 50)

        print(f"{self.name} {self.version}")

        print(f"ID : {self.identity.id}")

        self.kernel.boot()

        print(self.brain.think())

        print(self.skills.get("hello").execute())

        print("=" * 50)
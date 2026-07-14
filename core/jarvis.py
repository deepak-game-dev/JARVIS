from config.settings import PROJECT_NAME, VERSION

from core.identity import Identity
from core.brain import Brain

from kernel.kernel import Kernel


class Jarvis:

    def __init__(self):

        self.name = PROJECT_NAME

        self.version = VERSION

        self.identity = Identity()

        self.kernel = Kernel()

        self.brain = Brain()

        self.kernel.modules.register(self.brain)

    def start(self):

        print("=" * 50)

        print(f"{self.name} {self.version}")

        print(f"ID : {self.identity.id}")

        self.kernel.boot()

        print(self.brain.think())

        print("=" * 50)
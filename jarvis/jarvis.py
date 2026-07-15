from config.settings import PROJECT_NAME, VERSION
from identity.identity import Identity
from brain.brain import Brain
from kernel.kernel import Kernel
from skills.manager import SkillManager
from skills.system.hello import HelloSkill
from planner.planner import Planner
from capabilities.manager import CapabilityManager
from memory.memory_manager import MemoryManager
from missions.mission import Mission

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
  
        self.planner = Planner()

        self.capabilities = CapabilityManager()

        self.kernel.registry.register(
            "capabilities",
            self.capabilities
        )

        self.memory = MemoryManager()

        self.kernel.registry.register(
            "memory",
            self.memory
        )
    def start(self):

        print("=" * 50)

        print(f"{self.name} {self.version}")

        print(f"ID : {self.identity.id}")

        self.kernel.boot()

        startup_mission = Mission(
            goal="Boot JARVIS"
        )

        decision = self.brain.think(startup_mission)

        plan = self.planner.create_plan_from_decision(
            decision
        )

        print("Brain Decision")
        print(decision)

        print(self.skills.get("hello").execute())

        self.memory.remember(
            "last_boot",
            "JARVIS Started"
        )

        print(
            "Memory:",
            self.memory.recall("last_boot")
        )

        print("\nMission Plan")

        for task in plan.tasks:

            print(f"- {task.name}")
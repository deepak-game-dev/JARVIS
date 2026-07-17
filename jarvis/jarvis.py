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
from pipeline.pipeline import MissionPipeline
from skills.research.research import ResearchSkill
from missions.mission_factory import MissionFactory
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
  
        self.skills.register(ResearchSkill())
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
        
        self.pipeline = MissionPipeline(
            self.brain,
            self.planner,
            self.capabilities
        )
        self.mission_factory = MissionFactory()
    def start(self):

        print("=" * 50)

        print(f"{self.name} {self.version}")

        print(f"ID : {self.identity.id}")

        self.kernel.boot()

        startup_mission = self.mission_factory.create(

            "Remember that tomorrow I have an interview."

        )

        context = self.pipeline.process(
            startup_mission
        )

        print("\n========== BRAIN ==========")

        print("Reasoning:")
        print(context.decision.reasoning)

        print("\nCapability:")
        print(context.decision.capability)

        print("\nConfidence:")
        print(context.decision.confidence)

        print("\nBrain Decision")
        print(context.decision)

        print(self.skills.get("hello").execute())

        print("\nResult:")
        print(context.result)
        self.memory.remember(
            "last_boot",
            "JARVIS Started"
        )

        print(
            "Memory:",
            self.memory.recall(
                "last_boot"
            )
        )

        print("\nMission Plan")

        for task in context.plan.tasks:

            print(f"- {task.name}")
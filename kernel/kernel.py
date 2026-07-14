from kernel.manager import ModuleManager
from kernel.events import EventBus
from services.registry import Registry
from services.logger import Logger
from lifecycle.manager import LifecycleManager
class Kernel:

    def __init__(self):

        self.modules = ModuleManager()

        self.events = EventBus()

        self.registry = Registry()

        self.registry.register("logger", Logger())

        self.lifecycle = LifecycleManager()

    def boot(self):

        self.lifecycle.startup()

        logger = self.registry.get("logger")

        logger.info("Kernel booting...")

        self.modules.start_all()

    def shutdown(self):

        self.modules.stop_all()

        logger = self.registry.get("logger")

        logger.info("Kernel stopped.")

        self.lifecycle.shutdown()
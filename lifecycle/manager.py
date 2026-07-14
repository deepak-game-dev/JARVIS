from enum import Enum


class SystemState(Enum):

    OFFLINE = "OFFLINE"

    STARTING = "STARTING"

    ONLINE = "ONLINE"

    SHUTTING_DOWN = "SHUTTING_DOWN"


class LifecycleManager:

    def __init__(self):

        self.state = SystemState.OFFLINE

    def startup(self):

        self.state = SystemState.STARTING

        print(f"Lifecycle : {self.state.value}")

        self.state = SystemState.ONLINE

        print(f"Lifecycle : {self.state.value}")

    def shutdown(self):

        self.state = SystemState.SHUTTING_DOWN

        print(f"Lifecycle : {self.state.value}")

        self.state = SystemState.OFFLINE

        print(f"Lifecycle : {self.state.value}")
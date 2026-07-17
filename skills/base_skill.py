from abc import ABC, abstractmethod


class BaseSkill(ABC):

    def __init__(self, name, capability=None):

        self.name = name
        self.capability = capability or name

    @abstractmethod
    def execute(self, *args, **kwargs):
        pass
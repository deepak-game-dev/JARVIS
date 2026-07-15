from abc import ABC, abstractmethod


class BaseSkill(ABC):

    def __init__(self, name):

        self.name = name

    @abstractmethod
    def execute(self, *args, **kwargs):
        pass
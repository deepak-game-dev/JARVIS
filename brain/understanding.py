from dataclasses import dataclass

from brain.goal import Goal


@dataclass
class Understanding:

    goal: Goal

    entities: dict

    context: dict
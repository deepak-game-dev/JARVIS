from dataclasses import dataclass, field


@dataclass
class Goal:

    description: str = ""

    action: str | None = None

    target: str | None = None

    priority: int = 5

    deadline: str | None = None

    entities: dict = field(default_factory=dict)
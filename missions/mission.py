from dataclasses import dataclass, field
from datetime import datetime
from uuid import uuid4


@dataclass
class Mission:

    goal: str

    creator: str = "Chief"

    source: str = "chat"

    priority: int = 5

    created_at: datetime = field(default_factory=datetime.now)

    mission_id: str = ""

    def __post_init__(self):

        if not self.mission_id:
            self.mission_id = str(uuid4())
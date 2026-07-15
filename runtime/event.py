from dataclasses import dataclass
from datetime import datetime
from uuid import uuid4


@dataclass
class Event:

    event_type: str

    source: str

    data: dict

    timestamp: datetime = datetime.now()

    event_id: str = ""
    
    def __post_init__(self):

        if not self.event_id:

            self.event_id = str(uuid4())
from dataclasses import dataclass
from datetime import datetime


@dataclass
class MemoryFact:

    id: str

    category: str

    key: str

    value: str

    created_at: datetime

    updated_at: datetime
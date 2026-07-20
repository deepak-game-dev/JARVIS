from datetime import datetime
from uuid import uuid4

from memory.storage import MemoryStorage
from memory.models import MemoryFact


class Memory:

    def __init__(self):

        self.storage = MemoryStorage()

    def remember(self, category, key, value):

        memories = self.storage.load()

        # Update existing memory
        for memory in memories:

            if memory["key"] == key:

                memory["value"] = value

                memory["updated_at"] = (
                    datetime.utcnow().isoformat()
                )

                self.storage.save(memories)

                return memory

        # Create new memory
        fact = MemoryFact(

            id=str(uuid4()),

            category=category,

            key=key,

            value=value,

            created_at=datetime.utcnow(),

            updated_at=datetime.utcnow()
        )

        memories.append({

            "id": fact.id,

            "category": fact.category,

            "key": fact.key,

            "value": fact.value,

            "created_at": fact.created_at.isoformat(),

            "updated_at": fact.updated_at.isoformat()
        })

        self.storage.save(memories)

        return fact

    def recall(self, key):

        memories = self.storage.load()

        for memory in memories:

            if memory["key"] == key:

                return memory

        return None

    def all(self):

        return self.storage.load()

    def forget(self, key):

        memories = self.storage.load()

        memories = [

            memory

            for memory in memories

            if memory["key"] != key
        ]

        self.storage.save(memories)
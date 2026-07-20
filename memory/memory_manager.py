from memory.memory import Memory


class MemoryManager:

    def __init__(self):

        self.memory = Memory()

    def remember(self, category, key, value):

        return self.memory.remember(
            category,
            key,
            value
        )

    def recall(self, key):

        return self.memory.recall(
            key
        )

    def forget(self, key):

        return self.memory.forget(
            key
        )

    def all(self):

        return self.memory.all()
import json
from pathlib import Path


class MemoryManager:

    def __init__(self):

        self.memory_file = Path("data/memory.json")

        self.memory_file.parent.mkdir(exist_ok=True)

        if not self.memory_file.exists():

            self.memory_file.write_text("{}")

        self.memory = self.load()

    def load(self):

        with open(self.memory_file, "r", encoding="utf-8") as file:

            return json.load(file)

    def save(self):

        with open(self.memory_file, "w", encoding="utf-8") as file:

            json.dump(

                self.memory,

                file,

                indent=4

            )

    def remember(self, key, value):

        self.memory[key] = value

        self.save()

    def recall(self, key):

        return self.memory.get(key)
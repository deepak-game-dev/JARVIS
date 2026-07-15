import uuid
from pathlib import Path

from config.settings import DATA_DIR


class Identity:

    def __init__(self):

        self.identity_file = DATA_DIR / "jarvis.id"

        self.id = self.load_or_create()

    def load_or_create(self):

        if self.identity_file.exists():

            return self.identity_file.read_text().strip()

        new_id = str(uuid.uuid4())

        self.identity_file.write_text(new_id)

        return new_id
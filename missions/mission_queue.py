class MissionQueue:

    def __init__(self):

        self.queue = []

    def enqueue(self, mission):

        self.queue.append(mission)

    def next(self):

        if self.queue:

            return self.queue.pop(0)

        return None
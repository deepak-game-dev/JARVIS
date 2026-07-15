class MissionManager:

    def __init__(self):

        self.active = []

    def add(self, mission):

        self.active.append(mission)

    def get_all(self):

        return self.active
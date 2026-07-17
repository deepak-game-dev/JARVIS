from missions.mission import Mission


class MissionFactory:

    def create(
        self,
        goal: str,
        creator: str = "Chief",
        source: str = "chat",
        priority: int = 5
    ):

        return Mission(
            goal=goal.strip(),
            creator=creator,
            source=source,
            priority=priority
        )
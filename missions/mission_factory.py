from missions.mission import Mission


class MissionFactory:

    def create(self, text: str):

        return Mission(
            goal=text.strip()
        )
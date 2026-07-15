from dataclasses import dataclass

from missions.mission import Mission


@dataclass
class PipelineContext:

    mission: Mission

    understanding = None

    decision = None

    plan = None

    result = None
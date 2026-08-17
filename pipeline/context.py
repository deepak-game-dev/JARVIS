from dataclasses import dataclass, field

from missions.mission import Mission


@dataclass
class PipelineContext:

    mission: Mission

    understanding: object = None

    action: object = None

    decision: object = None

    plan: object = None

    result: object = None

    # Memory retrieved before execution
    memories: list = field(default_factory=list)

    # New facts learned during execution
    new_memories: list = field(default_factory=list)
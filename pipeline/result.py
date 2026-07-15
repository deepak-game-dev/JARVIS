from dataclasses import dataclass


@dataclass
class PipelineResult:

    success: bool = True

    message: str = ""
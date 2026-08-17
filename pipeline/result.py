from dataclasses import dataclass, field


@dataclass
class ExecutionResult:

    success: bool

    action: str

    message: str = ""

    data: dict = field(default_factory=dict)

    sources: list = field(default_factory=list)
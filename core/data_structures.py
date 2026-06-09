from dataclasses import dataclass
from typing import Any


@dataclass
class OptimizationResult:
    problem_type: str
    objective_value: float | int
    solution_edges: list[tuple]
    metadata: dict[str, Any]
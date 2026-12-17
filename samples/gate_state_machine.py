"""SYNTHETIC / NON-PRODUCTION toy example of a gated stage machine."""
from dataclasses import dataclass, field

STAGES = ["validate", "research", "manuscript", "qa", "production", "publish_prep"]
APPROVAL_REQUIRED = {"research", "publish_prep"}  # illustrative only


class GateError(Exception):
    pass


@dataclass
class Project:
    stage: str = "validate"
    approvals: set = field(default_factory=set)
    gate_passed: set = field(default_factory=set)

    def pass_gate(self, stage: str) -> None:
        self.gate_passed.add(stage)

    def approve(self, stage: str) -> None:
        self.approvals.add(stage)

    def advance(self) -> str:
        if self.stage not in self.gate_passed:
            raise GateError(f"gate not passed for {self.stage}")
        nxt = STAGES[STAGES.index(self.stage) + 1]
        if nxt in APPROVAL_REQUIRED and nxt not in self.approvals:
            raise GateError(f"human approval required to enter {nxt}")
        self.stage = nxt
        return nxt

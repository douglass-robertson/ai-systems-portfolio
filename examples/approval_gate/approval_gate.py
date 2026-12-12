"""Sanitized example: draft-first approval gate.

Pattern from production agent systems: agents may draft and stage freely,
but publishing/sending/spending requires an explicit human approval for
that exact item. Approving one item never approves another, and a general
"keep going" is not an approval.
"""

from dataclasses import dataclass, field
from enum import Enum


class Status(Enum):
    DRAFT = "draft"
    IN_REVIEW = "in_review"
    APPROVED = "approved"
    REJECTED = "rejected"
    PUBLISHED = "published"


class GateError(RuntimeError):
    pass


@dataclass
class WorkItem:
    title: str
    payload: str
    status: Status = Status.DRAFT
    history: list = field(default_factory=list)

    def _move(self, new: Status, note: str) -> None:
        self.history.append(f"{self.status.value} -> {new.value}: {note}")
        self.status = new

    def submit_for_review(self) -> None:
        if self.status not in (Status.DRAFT, Status.REJECTED):
            raise GateError(f"cannot submit from {self.status.value}")
        self._move(Status.IN_REVIEW, "staged for human decision")

    def approve(self, approver: str) -> None:
        if self.status is not Status.IN_REVIEW:
            raise GateError("only an item in review can be approved")
        if not approver.strip():
            raise GateError("approval must name the approver")
        self._move(Status.APPROVED, f"approved by {approver}")

    def reject(self, approver: str, reason: str) -> None:
        if self.status is not Status.IN_REVIEW:
            raise GateError("only an item in review can be rejected")
        self._move(Status.REJECTED, f"rejected by {approver}: {reason}")

    def publish(self) -> str:
        """The consequential step. Refuses anything not explicitly approved."""
        if self.status is not Status.APPROVED:
            raise GateError(
                f"refusing to publish '{self.title}': status is "
                f"{self.status.value}, not approved"
            )
        self._move(Status.PUBLISHED, "published after approval")
        return self.payload

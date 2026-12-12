"""Sanitized example: moderated multi-agent task board.

Pattern from production: agents submit structured proposals; only the
moderator can promote a proposal to a board post (shared truth). Every
post carries provenance — who proposed it, who validated it, and when.
"""

from dataclasses import dataclass, field
from datetime import datetime, timezone


class BoardError(RuntimeError):
    pass


@dataclass
class Proposal:
    author: str
    topic: str
    body: str
    validated_by: str | None = None
    validated_at: str | None = None


@dataclass
class Board:
    moderator: str
    posts: list = field(default_factory=list)
    pending: list = field(default_factory=list)

    def propose(self, author: str, topic: str, body: str) -> Proposal:
        if not author.strip() or not topic.strip() or not body.strip():
            raise BoardError("author, topic, and body are all required")
        proposal = Proposal(author=author, topic=topic, body=body)
        self.pending.append(proposal)
        return proposal

    def validate(self, proposal: Proposal, by: str) -> Proposal:
        """Promote a pending proposal to a board post. Moderator only."""
        if by != self.moderator:
            raise BoardError(f"only the moderator ({self.moderator}) can validate")
        if proposal not in self.pending:
            raise BoardError("proposal is not pending (already validated?)")
        self.pending.remove(proposal)
        proposal.validated_by = by
        proposal.validated_at = datetime.now(timezone.utc).isoformat()
        self.posts.append(proposal)
        return proposal

    def topics(self) -> list:
        return [p.topic for p in self.posts]

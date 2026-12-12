import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(__file__))
from agent_board import Board, BoardError


class AgentBoardTest(unittest.TestCase):
    def test_proposal_is_not_shared_truth_until_validated(self):
        board = Board(moderator="moderator")
        board.propose("agent-a", "plan", "do the thing")
        self.assertEqual(board.topics(), [])
        board.validate(board.pending[0], by="moderator")
        self.assertEqual(board.topics(), ["plan"])

    def test_only_moderator_can_validate(self):
        board = Board(moderator="moderator")
        proposal = board.propose("agent-a", "plan", "do the thing")
        with self.assertRaises(BoardError):
            board.validate(proposal, by="agent-a")

    def test_validated_post_carries_provenance(self):
        board = Board(moderator="moderator")
        proposal = board.propose("agent-b", "finding", "verified live")
        post = board.validate(proposal, by="moderator")
        self.assertEqual(post.author, "agent-b")
        self.assertEqual(post.validated_by, "moderator")
        self.assertIsNotNone(post.validated_at)

    def test_empty_fields_rejected(self):
        board = Board(moderator="moderator")
        with self.assertRaises(BoardError):
            board.propose("agent-a", "", "body")


if __name__ == "__main__":
    unittest.main()

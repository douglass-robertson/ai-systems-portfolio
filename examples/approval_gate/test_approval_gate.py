import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(__file__))
from approval_gate import GateError, Status, WorkItem


class ApprovalGateTest(unittest.TestCase):
    def test_unapproved_work_cannot_publish(self):
        item = WorkItem("Launch post", "hello")
        with self.assertRaises(GateError):
            item.publish()
        item.submit_for_review()
        with self.assertRaises(GateError):
            item.publish()

    def test_approved_work_publishes_once(self):
        item = WorkItem("Launch post", "hello")
        item.submit_for_review()
        item.approve("Douglass")
        self.assertEqual(item.publish(), "hello")
        self.assertIs(item.status, Status.PUBLISHED)
        with self.assertRaises(GateError):
            item.publish()

    def test_rejected_work_can_be_revised_and_resubmitted(self):
        item = WorkItem("Draft", "v1")
        item.submit_for_review()
        item.reject("Douglass", "price is wrong")
        item.payload = "v2"
        item.submit_for_review()
        item.approve("Douglass")
        self.assertEqual(item.publish(), "v2")

    def test_approval_must_name_approver(self):
        item = WorkItem("Draft", "v1")
        item.submit_for_review()
        with self.assertRaises(GateError):
            item.approve("  ")


if __name__ == "__main__":
    unittest.main()

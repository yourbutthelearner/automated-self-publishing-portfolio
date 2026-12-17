import unittest
from gate_state_machine import Project, GateError


class GateTests(unittest.TestCase):
    def test_cannot_advance_without_gate(self):
        with self.assertRaises(GateError):
            Project().advance()

    def test_human_approval_enforced(self):
        p = Project()
        p.pass_gate("validate")
        with self.assertRaises(GateError):
            p.advance()
        p.approve("research")
        self.assertEqual(p.advance(), "research")


if __name__ == "__main__":
    unittest.main()

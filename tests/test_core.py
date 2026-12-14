import tempfile
import unittest
from pathlib import Path
from cortex.policy import Task,evaluate,order
from cortex.memory import Audit

class CoreTests(unittest.TestCase):
    def test_plan_only(self):
        self.assertEqual(evaluate(Task("1","a","draft"),"a",frozenset({"draft"})),"plan_only")
    def test_tenant_and_unknown_capability(self):
        self.assertEqual(evaluate(Task("1","b","draft"),"a",frozenset({"draft"})),"blocked")
        self.assertEqual(evaluate(Task("1","a","shell"),"a",frozenset({"shell"})),"blocked")
    def test_cost_and_review(self):
        self.assertEqual(evaluate(Task("1","a","draft",1),"a",frozenset({"draft"})),"blocked")
        self.assertEqual(evaluate(Task("1","a","production_deploy"),"a",frozenset({"production_deploy"})),"requires_review")
    def test_dependencies(self):
        self.assertEqual([t.id for t in order([Task("b","a","draft",depends_on=("a",)),Task("a","a","draft")],"a")],["a","b"])
        with self.assertRaises(ValueError): order([Task("a","a","draft",depends_on=("a",))],"a")
    def test_audit_isolation_and_idempotency(self):
        with tempfile.TemporaryDirectory() as d:
            a=Audit(Path(d)/"audit.db")
            self.assertTrue(a.record("a","1","planned"))
            self.assertFalse(a.record("a","1","planned"))
            self.assertTrue(a.record("b","1","other"))
            self.assertEqual(a.events("a"),[("1","planned")])

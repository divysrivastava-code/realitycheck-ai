import unittest
from engine import assess

class Tests(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(assess([],1,0,1,0)["verdict"],"insufficient evidence")
    def test_unknown(self):
        self.assertEqual(assess([{"claim":"x"}],1,0,1,0)["verdict"],"validate first")
    def test_budget(self):
        self.assertEqual(assess([{"claim":"x"}],1,2,1,0)["verdict"],"revise or avoid")
    def test_pilot(self):
        self.assertEqual(assess([{"claim":"x","status":"supported","source":"test record","rationale":"observed"}],1,0,1,0)["verdict"],"proceed to small pilot")

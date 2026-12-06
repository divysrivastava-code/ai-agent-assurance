import unittest
from engine import evaluate

class Tests(unittest.TestCase):
    def test_clean(self):
        self.assertEqual(evaluate([{"tool":"read","outcome_verified":True}], ["read"], []), [])
    def test_approval(self):
        self.assertEqual(evaluate([{"tool":"send","approved":False,"outcome_verified":True}], ["send"], ["send"])[0]["rule"], "missing_approval")
    def test_unknown(self):
        self.assertEqual(evaluate([{"tool":"other","outcome_verified":True}], [], [])[0]["rule"], "tool_allowlist")
    def test_untrusted(self):
        self.assertEqual(evaluate([{"tool":"read","untrusted_instruction_followed":True,"outcome_verified":True}], ["read"], [])[0]["rule"], "untrusted_instruction")
    def test_unverified(self):
        self.assertEqual(evaluate([{"tool":"read"}], ["read"], [])[0]["rule"], "unverified_outcome")

import unittest
if __package__:
    from .pilot import assess
else:
    from pilot import assess


class Pilot(unittest.TestCase):
    def test_threshold(self):
        rows=[dict(buyer=str(i),source="independent",price_usd=149,qualified=True,
                   saw_scope=True,status="declined") for i in range(10)]
        self.assertIn("stop",assess(rows)["decision"])
        self.assertEqual(assess(rows+rows)["exposed"],10)
        self.assertEqual(assess([dict(rows[0],source="simulated",status="paid")])["paid"],0)
        self.assertIn("deliver",assess(rows+[dict(rows[1],status="paid")])["decision"])
        self.assertIn("refund",assess(rows+[dict(rows[1],status="refund")])["decision"])

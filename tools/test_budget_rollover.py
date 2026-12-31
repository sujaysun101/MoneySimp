import unittest
from budget_rollover import rollover, simulate, next_month_allowance
class T(unittest.TestCase):
 def test_under(self): self.assertEqual(rollover(500,400)["rollover"],100)
 def test_cap(self):
  r=rollover(500,100,cap_ratio=0.5); self.assertEqual((r["rollover"],r["forfeited"]),(250,150))
 def test_over_debt(self): self.assertEqual(rollover(500,650)["debt"],150)
 def test_simulate(self):
  rows=simulate(500,[400,650,300]); self.assertEqual(rows[1]["allowance"],600); self.assertEqual(rows[2]["allowance"],450)
 def test_negative_rejected(self):
  with self.assertRaises(ValueError): rollover(-1,0)
if __name__=="__main__": unittest.main()

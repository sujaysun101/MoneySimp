import unittest
from recurring_detector import detect, normalize
class T(unittest.TestCase):
 def test_monthly(self):
  tx=[{"date":f"2026-{m:02d}-01","description":"NETFLIX.COM 123","amount":-15.49} for m in (9,10,11,12)]
  r=detect(tx); self.assertEqual(r[0]["cadence"],"monthly"); self.assertAlmostEqual(r[0]["annual_cost"],185.88)
 def test_variable_amount_excluded(self):
  tx=[{"date":f"2026-{m:02d}-01","description":"GROCERY","amount":-a} for m,a in [(9,50),(10,90),(11,30)]]
  self.assertEqual(detect(tx),[])
 def test_too_few(self): self.assertEqual(detect([{"date":"2026-01-01","description":"X","amount":-1}]),[])
 def test_normalize(self): self.assertEqual(normalize("AMZN Mktp*123"),"amzn mktp")
if __name__=="__main__": unittest.main()

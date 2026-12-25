
import unittest,sys; sys.path.insert(0,"tools")
from bills import Bill, upcoming_bills, import_charges
class T(unittest.TestCase):
 def test_soonest_first(self):
  bs=[Bill("rent",1500,"2027-01-01"),Bill("power",90,"2026-12-28")]
  self.assertEqual([b.name for b in upcoming_bills(bs)],["power","rent"])
 def test_import_skips_dupes(self):
  ex=[{"amount":10.0,"date":"2026-12-01","merchant":"Cafe"}]
  inc=[{"amount":10.0,"date":"2026-12-01","merchant":"Cafe"},{"amount":4.0,"date":"2026-12-02","merchant":"Mart"}]
  merged,skipped=import_charges(ex,inc); self.assertEqual(skipped,1); self.assertEqual(len(merged),2)
if __name__=="__main__": unittest.main()

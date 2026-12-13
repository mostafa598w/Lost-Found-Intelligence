import tempfile,unittest
from pathlib import Path
from unittest.mock import patch
from database import db

class DatabaseTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(); self.p=patch.object(db,"DB_PATH",Path(self.tmp.name)/"test.sqlite"); self.p.start(); db.init_db()
    def tearDown(self): self.p.stop(); self.tmp.cleanup()
    def sample(self): return dict(item_name="Blue phone",category="Mobile Phone",color="Blue",brand="Acme",description="blue phone with a mark",location="Library",report_date="2026-11-20",contact="x@example.com")
    def test_create_read_update_delete(self):
        rid=db.create_report("lost",self.sample()); self.assertEqual(db.get_report("lost",rid)["item_name"],"Blue phone")
        changed=self.sample(); changed["status"]="Closed"; db.update_report("lost",rid,changed); self.assertEqual(db.get_report("lost",rid)["status"],"Closed")
        db.delete_report("lost",rid); self.assertIsNone(db.get_report("lost",rid))
    def test_required_validation(self):
        with self.assertRaises(ValueError): db.create_report("lost",{})
    def test_duplicate_report_rejected(self):
        data=self.sample(); db.create_report("lost",data)
        with self.assertRaises(ValueError): db.create_report("lost",data)
    def test_claim_admin_only(self):
        fid=db.create_report("found",self.sample()); cid=db.create_claim(fid,"A","a@example.com","secret detail")
        self.assertEqual(db.list_claims()[0]["status"],"Pending")
        with self.assertRaises(PermissionError): db.update_claim_status(cid,"Approved",admin=False)
        db.update_claim_status(cid,"Approved",admin=True); self.assertEqual(db.list_claims()[0]["status"],"Approved")

if __name__=="__main__": unittest.main()

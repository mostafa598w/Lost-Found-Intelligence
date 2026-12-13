"""Actual Pellet integration tests; Java 11+ is required."""
import unittest
from core.ontology_manager import load_ontology
from core.reasoning_engine import add_lost_item,run_reasoner,get_inferred_classes

class ReasoningTests(unittest.TestCase):
    def report(self,category): return dict(id=731,item_name="Test item",category=category,color="Blue",brand="Acme",description="test item",location="Library",report_date="2026-11-20")
    def test_pellet_infers_phone_and_superclass_then_category_change_changes_type(self):
        onto=load_ontology(); r=add_lost_item(onto,self.report("Mobile Phone")); run_reasoner(onto)
        item=r.describesItem[0]; types=get_inferred_classes(item)
        self.assertIn("MobilePhone",types); self.assertIn("ElectronicItem",types); self.assertIn("Item",types)
        onto=load_ontology(); r=add_lost_item(onto,self.report("Wallet")); run_reasoner(onto)
        types=get_inferred_classes(r.describesItem[0]); self.assertIn("Wallet",types); self.assertNotIn("MobilePhone",types)

if __name__=="__main__": unittest.main()

import unittest
from core.matching_engine import score_candidate,rank_candidates

class MatchingTests(unittest.TestCase):
    def test_high_similarity_is_ranked(self):
        lost=dict(category="Mobile Phone",color="Blue",brand="Apple",location="Library",description="clear case star",report_date="2026-11-20")
        found={**lost,"item_name":"Phone"}
        self.assertGreaterEqual(score_candidate(lost,found)["score"],90)
    def test_no_match(self):
        lost=dict(category="Wallet",color="Brown",brand="A",location="North",description="leather",report_date="2026-01-01")
        found=dict(category="Laptop",color="Silver",brand="B",location="South",description="metal",report_date="2025-01-01")
        self.assertLess(score_candidate(lost,found)["score"],50)
    def test_ranking_order(self):
        l=dict(category="Bag",color="Green",brand="X",location="Library",description="flower",report_date="2026-01-01")
        a={**l,"id":1}; b={**l,"id":2,"category":"Wallet"}
        self.assertEqual(rank_candidates(l,[b,a])[0]["id"],1)
    def test_empty_candidates(self):
        self.assertEqual(rank_candidates({},[]),[])

if __name__=="__main__": unittest.main()

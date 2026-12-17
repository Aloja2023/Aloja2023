import unittest
from demo import summarize


class DashboardExample(unittest.TestCase):
    def missing(self, events):
        return summarize([], [], range(1, 11), events)["no_logged_followup"]

    def test_baseline(self):
        self.assertEqual(self.missing([1,2,3,4]), [5,6,7,8,9,10])

    def test_duplicate_event(self):
        self.assertEqual(self.missing([1,2,3,4,2]), [5,6,7,8,9,10])

    def test_new_event(self):
        self.assertEqual(self.missing([1,2,3,4,5]), [6,7,8,9,10])

    def test_match_and_unknown(self):
        result = summarize([(1,"Example North")], [(1,"example-NORTH","40.00"),
                           (2,"Example West","10.00")], [], [])
        self.assertEqual(result["matched_orders"], 1)
        self.assertEqual(result["matched_total"], "40.00")
        self.assertEqual(result["review_order_ids"], [2])

    def test_ambiguous_name(self):
        result = summarize([(1,"Sample"),(2,"SAMPLE")], [(1,"Sample","5")], [], [])
        self.assertEqual(result["review_order_ids"], [1])

    def test_duplicate_order(self):
        with self.assertRaises(ValueError):
            summarize([], [(1,"A","1"),(1,"B","2")], [], [])

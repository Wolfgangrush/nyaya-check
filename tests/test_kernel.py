"""Tests for the CPC / BNSS / BSA kernel."""
import datetime as dt
import unittest

from nyaya_check import Verdict
from nyaya_check._util import add_months, parse_date
from nyaya_check.core import bnss, bsa, cpc


class TestUtil(unittest.TestCase):
    def test_add_months_clamps_end_of_month(self):
        self.assertEqual(add_months(dt.date(2026, 1, 31), 1), dt.date(2026, 2, 28))
        self.assertEqual(add_months(dt.date(2024, 1, 31), 1), dt.date(2024, 2, 29))  # leap

    def test_add_months_simple(self):
        self.assertEqual(add_months(dt.date(2026, 1, 10), 3), dt.date(2026, 4, 10))

    def test_parse_date_normalizes_datetime_to_date(self):
        parsed = parse_date(dt.datetime(2026, 3, 1, 14, 30))
        self.assertEqual(parsed, dt.date(2026, 3, 1))
        self.assertIs(type(parsed), dt.date)


class TestCPC(unittest.TestCase):
    def test_no_cause_of_action_rejected(self):
        f = cpc.OrderVIIRule11Facts(discloses_cause_of_action=False, barred_by_any_law=False,
                                    relief_properly_valued=True, court_fee_paid=True)
        r = cpc.check_order_7_rule_11(f)
        self.assertEqual(r.verdict, Verdict.NOT_MADE_OUT)

    def test_all_good_made_out(self):
        f = cpc.OrderVIIRule11Facts(discloses_cause_of_action=True, barred_by_any_law=False,
                                    relief_properly_valued=True, court_fee_paid=True)
        self.assertEqual(cpc.check_order_7_rule_11(f).verdict, Verdict.MADE_OUT)

    def test_barred_by_law_rejected(self):
        f = cpc.OrderVIIRule11Facts(discloses_cause_of_action=True, barred_by_any_law=True,
                                    bar_description="limitation on the face of the plaint",
                                    relief_properly_valued=True, court_fee_paid=True)
        self.assertEqual(cpc.check_order_7_rule_11(f).verdict, Verdict.NOT_MADE_OUT)


class TestBNSS(unittest.TestCase):
    def test_premature(self):
        ing = bnss.complaint_limitation_ingredient(
            cause_of_action_date=dt.date(2026, 3, 11), filing_date=dt.date(2026, 3, 1))
        self.assertTrue(ing.failed)
        self.assertIn("PREMATURE", ing.reason)

    def test_in_time(self):
        ing = bnss.complaint_limitation_ingredient(
            cause_of_action_date=dt.date(2026, 3, 11), filing_date=dt.date(2026, 3, 20))
        self.assertFalse(ing.failed)

    def test_time_barred(self):
        ing = bnss.complaint_limitation_ingredient(
            cause_of_action_date=dt.date(2026, 3, 11), filing_date=dt.date(2026, 5, 1))
        self.assertTrue(ing.failed)
        self.assertIn("s.142(1)(b)", ing.cure or "")
        self.assertIn("s.519 BNSS", ing.cure or "")
        self.assertNotIn("s.514 BNSS", ing.cure or "")

    def test_locus_fail(self):
        ing = bnss.complainant_locus_ingredient(False)
        self.assertTrue(ing.failed)
        self.assertIn("s.142(1)(a)", ing.statute)


class TestBSA(unittest.TestCase):
    def test_s63_missing_certificate_fails(self):
        ing = bsa.electronic_record_certificate_ingredient(
            relies_on_electronic_record=True, certificate_present=False)
        self.assertTrue(ing.failed)
        self.assertIn("s.63", ing.statute)
        self.assertIn("person in charge", ing.cure or "")
        self.assertIn("expert", ing.cure or "")
        self.assertIn("third party", ing.cure or "")
        self.assertNotIn("prescribed authority", ing.cure or "")

    def test_s63_not_electronic_passes(self):
        ing = bsa.electronic_record_certificate_ingredient(relies_on_electronic_record=False)
        self.assertFalse(ing.failed)

    def test_service_returned_unclaimed_presumed_served(self):
        ing = bsa.notice_service_presumption_ingredient(
            notice_sent=True, notice_served_date=None, notice_returned_unclaimed=True)
        self.assertFalse(ing.failed)
        self.assertIn("Alavi Haji", ing.authority or "")


if __name__ == "__main__":
    unittest.main()

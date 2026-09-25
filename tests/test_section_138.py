"""Tests for the Section 138 NI Act module. Stdlib unittest — zero install."""
import unittest

from nyaya_check import Section138Facts, Verdict, check_section_138


def good_facts() -> dict:
    """A fact-set where every ingredient passes -> MADE_OUT."""
    return {
        "legally_enforceable_debt": True,
        "cheque_drawn_by_accused": True,
        "cheque_for_discharge_of_debt": True,
        "cheque_amount": 500000,
        "cheque_date": "2026-01-10",
        "presentation_date": "2026-02-05",
        "dishonoured": True,
        "dishonour_reason": "insufficient_funds",
        "dishonour_info_date": "2026-02-06",
        "notice_sent": True,
        "notice_date": "2026-02-20",
        "notice_in_writing": True,
        "notice_demanded_cheque_amount": True,
        "notice_served_date": "2026-02-23",
        "amount_paid_within_15_days": False,
        "complainant_is_payee_or_holder": True,
        "complaint_filing_date": "2026-03-20",
    }


def run(overrides=None):
    d = good_facts()
    if overrides:
        d.update(overrides)
    return check_section_138(Section138Facts.from_dict(d))


def ingredient(result, key):
    return next(i for i in result.ingredients if i.key == key)


class TestHappyPath(unittest.TestCase):
    def test_all_good_made_out(self):
        r = run()
        self.assertEqual(r.verdict, Verdict.MADE_OUT, [i for i in r.ingredients if not (i.status.value == "PASS")])


class TestNotice(unittest.TestCase):
    def test_late_notice_fails_with_msr_leathers_cure(self):
        r = run({"notice_date": "2026-03-20"})  # 42 days after intimation
        self.assertEqual(r.verdict, Verdict.NOT_MADE_OUT)
        n = ingredient(r, "notice")
        self.assertTrue(n.failed)
        self.assertIn("MSR Leathers", n.cure or "")

    def test_notice_boundary_30_days_passes(self):
        r = run({"notice_date": "2026-03-08"})  # exactly 30 days from 2026-02-06
        self.assertFalse(ingredient(r, "notice").failed)

    def test_notice_31_days_fails(self):
        r = run({"notice_date": "2026-03-09"})  # 31 days
        self.assertTrue(ingredient(r, "notice").failed)

    def test_no_notice_fails(self):
        r = run({"notice_sent": False})
        self.assertTrue(ingredient(r, "notice").failed)


class TestSubstantiveIngredients(unittest.TestCase):
    def test_stale_presentation_fails(self):
        r = run({"presentation_date": "2026-05-01"})  # after 3-month validity
        self.assertTrue(ingredient(r, "presentation").failed)

    def test_cheque_honoured_fails(self):
        r = run({"dishonoured": False})
        self.assertTrue(ingredient(r, "dishonour").failed)

    def test_account_closed_passes_with_caselaw(self):
        r = run({"dishonour_reason": "account_closed"})
        ing = ingredient(r, "dishonour")
        self.assertFalse(ing.failed)
        self.assertIn("Laxmi Dyechem", ing.authority or "")

    def test_paid_within_15_days_fails(self):
        r = run({"amount_paid_within_15_days": True})
        self.assertTrue(ingredient(r, "nonpayment").failed)

    def test_no_enforceable_debt_fails(self):
        r = run({"legally_enforceable_debt": False})
        self.assertEqual(r.verdict, Verdict.NOT_MADE_OUT)
        self.assertTrue(ingredient(r, "debt").failed)


class TestProcedure(unittest.TestCase):
    def test_premature_complaint_fails(self):
        r = run({"complaint_filing_date": "2026-03-05"})  # before cause of action (2026-03-11)
        lim = ingredient(r, "limitation")
        self.assertTrue(lim.failed)
        self.assertIn("PREMATURE", lim.reason)

    def test_time_barred_complaint_fails_with_condonation_cure(self):
        r = run({"complaint_filing_date": "2026-05-01"})  # beyond 1-month window
        lim = ingredient(r, "limitation")
        self.assertTrue(lim.failed)
        self.assertIn("condonation", lim.cure or "")

    def test_not_payee_fails(self):
        r = run({"complainant_is_payee_or_holder": False})
        self.assertTrue(ingredient(r, "locus").failed)


class TestUnknowns(unittest.TestCase):
    def test_missing_debt_needs_info(self):
        d = good_facts()
        del d["legally_enforceable_debt"]
        r = check_section_138(Section138Facts.from_dict(d))
        self.assertEqual(r.verdict, Verdict.NEEDS_INFO)
        self.assertTrue(ingredient(r, "debt").unknown)


if __name__ == "__main__":
    unittest.main()

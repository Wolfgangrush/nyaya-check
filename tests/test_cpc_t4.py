"""Tests for the CPC tranche-4 provisions (s.100, s.115, Order 23 R.3, s.144)."""
import unittest

from nyaya_check import Verdict, cpc


class TestSection100SecondAppeal(unittest.TestCase):
    def test_sql_lies(self):
        r = cpc.check_section_100_second_appeal(substantial_question_of_law_involved=True)
        self.assertEqual(r.verdict, Verdict.MADE_OUT)

    def test_concurrent_fact_findings_refused(self):
        r = cpc.check_section_100_second_appeal(
            substantial_question_of_law_involved=False,
            challenge_is_only_to_concurrent_findings_of_fact=True)
        self.assertEqual(r.verdict, Verdict.NOT_MADE_OUT)

    def test_no_sql_refused(self):
        r = cpc.check_section_100_second_appeal(substantial_question_of_law_involved=False)
        self.assertEqual(r.verdict, Verdict.NOT_MADE_OUT)

    def test_unknown(self):
        r = cpc.check_section_100_second_appeal(None)
        self.assertEqual(r.verdict, Verdict.NEEDS_INFO)


class TestSection115Revision(unittest.TestCase):
    def test_final_disposal_and_jurisdictional_error_maintainable(self):
        r = cpc.check_section_115_revision(
            order_would_finally_dispose_the_proceeding=True,
            jurisdictional_error_of_the_three_kinds=True)
        self.assertEqual(r.verdict, Verdict.MADE_OUT)

    def test_interim_order_not_maintainable(self):
        # Shiv Shakti: interim/non-final orders are not revisable post-2002.
        r = cpc.check_section_115_revision(order_would_finally_dispose_the_proceeding=False)
        self.assertEqual(r.verdict, Verdict.NOT_MADE_OUT)

    def test_final_but_no_jurisdictional_error_refused(self):
        r = cpc.check_section_115_revision(
            order_would_finally_dispose_the_proceeding=True,
            jurisdictional_error_of_the_three_kinds=False)
        self.assertEqual(r.verdict, Verdict.NOT_MADE_OUT)

    def test_final_jurisdiction_unknown_needs_info(self):
        r = cpc.check_section_115_revision(order_would_finally_dispose_the_proceeding=True)
        self.assertEqual(r.verdict, Verdict.NEEDS_INFO)


class TestOrder23Rule3Compromise(unittest.TestCase):
    def test_lawful_written_recordable(self):
        r = cpc.check_order_23_rule_3_compromise(
            agreement_lawful_not_void_or_voidable=True, in_writing_and_signed_by_parties=True)
        self.assertEqual(r.verdict, Verdict.MADE_OUT)

    def test_void_agreement_not_recordable(self):
        r = cpc.check_order_23_rule_3_compromise(agreement_lawful_not_void_or_voidable=False)
        self.assertEqual(r.verdict, Verdict.NOT_MADE_OUT)

    def test_lawful_but_not_in_writing_refused(self):
        r = cpc.check_order_23_rule_3_compromise(
            agreement_lawful_not_void_or_voidable=True, in_writing_and_signed_by_parties=False)
        self.assertEqual(r.verdict, Verdict.NOT_MADE_OUT)

    def test_unknown(self):
        r = cpc.check_order_23_rule_3_compromise(None)
        self.assertEqual(r.verdict, Verdict.NEEDS_INFO)

    def test_lawful_writing_unknown_needs_info(self):
        r = cpc.check_order_23_rule_3_compromise(True)
        self.assertEqual(r.verdict, Verdict.NEEDS_INFO)


class TestSection144Restitution(unittest.TestCase):
    def test_reversed_with_benefit_available(self):
        r = cpc.check_section_144_restitution(
            earlier_order_or_decree_varied_or_reversed=True,
            party_received_benefit_under_that_order=True)
        self.assertEqual(r.verdict, Verdict.MADE_OUT)

    def test_not_reversed_not_attracted(self):
        r = cpc.check_section_144_restitution(earlier_order_or_decree_varied_or_reversed=False)
        self.assertEqual(r.verdict, Verdict.NOT_MADE_OUT)

    def test_reversed_no_benefit_not_attracted(self):
        r = cpc.check_section_144_restitution(
            earlier_order_or_decree_varied_or_reversed=True,
            party_received_benefit_under_that_order=False)
        self.assertEqual(r.verdict, Verdict.NOT_MADE_OUT)

    def test_unknown(self):
        r = cpc.check_section_144_restitution(None)
        self.assertEqual(r.verdict, Verdict.NEEDS_INFO)

    def test_reversed_benefit_unknown_needs_info(self):
        r = cpc.check_section_144_restitution(True)
        self.assertEqual(r.verdict, Verdict.NEEDS_INFO)


class TestTranche4Coverage(unittest.TestCase):
    def test_tranche4_marked_encoded(self):
        for key in ("s.100 (second appeal — substantial question of law)",
                    "s.115 (revision — post-2002 scope)", "O.23 R.3 (compromise of suit)",
                    "s.144 (restitution)"):
            self.assertEqual(cpc.COVERAGE[key], "encoded", key)

    def test_at_least_twentyone_provisions_encoded(self):
        # tranches 1-4 = 21; later tranches only add.
        encoded = sum(1 for v in cpc.COVERAGE.values() if v == "encoded")
        self.assertGreaterEqual(encoded, 21)


if __name__ == "__main__":
    unittest.main()

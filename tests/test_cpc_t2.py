"""Tests for the CPC tranche-2 provisions (Order 6 R.17, Order 1 R.10, Order 2 R.2,
Order 8 R.1, s.96/Order 41, s.151)."""
import unittest

from nyaya_check import Verdict, cpc


class TestOrder6Rule17Amendment(unittest.TestCase):
    def test_clean_amendment_allowed(self):
        r = cpc.check_order_6_rule_17_amendment(
            imperative_for_adjudication=True, bona_fide=True, changes_nature_of_suit=False,
            prejudice_compensable_in_costs=True, fresh_suit_would_be_time_barred=False)
        self.assertEqual(r.verdict, Verdict.MADE_OUT)

    def test_changes_nature_refused(self):
        r = cpc.check_order_6_rule_17_amendment(
            imperative_for_adjudication=True, bona_fide=True, changes_nature_of_suit=True)
        self.assertEqual(r.verdict, Verdict.NOT_MADE_OUT)

    def test_mala_fide_refused(self):
        r = cpc.check_order_6_rule_17_amendment(
            imperative_for_adjudication=True, bona_fide=False, changes_nature_of_suit=False)
        self.assertEqual(r.verdict, Verdict.NOT_MADE_OUT)

    def test_time_barred_fresh_suit_refused(self):
        r = cpc.check_order_6_rule_17_amendment(
            imperative_for_adjudication=True, bona_fide=True, changes_nature_of_suit=False,
            fresh_suit_would_be_time_barred=True)
        self.assertEqual(r.verdict, Verdict.NOT_MADE_OUT)

    def test_post_commencement_without_due_diligence_refused(self):
        r = cpc.check_order_6_rule_17_amendment(
            imperative_for_adjudication=True, bona_fide=True, changes_nature_of_suit=False,
            prejudice_compensable_in_costs=True, fresh_suit_would_be_time_barred=False,
            trial_already_commenced=True, due_diligence_shown=False)
        self.assertEqual(r.verdict, Verdict.NOT_MADE_OUT)

    def test_post_commencement_with_due_diligence_allowed(self):
        r = cpc.check_order_6_rule_17_amendment(
            imperative_for_adjudication=True, bona_fide=True, changes_nature_of_suit=False,
            prejudice_compensable_in_costs=True, fresh_suit_would_be_time_barred=False,
            trial_already_commenced=True, due_diligence_shown=True)
        self.assertEqual(r.verdict, Verdict.MADE_OUT)

    def test_missing_core_facts_needs_info(self):
        r = cpc.check_order_6_rule_17_amendment(None, None, None)
        self.assertEqual(r.verdict, Verdict.NEEDS_INFO)


class TestOrder1Rule10Party(unittest.TestCase):
    def test_necessary_party_joined(self):
        r = cpc.check_order_1_rule_10_party(is_necessary_party=True)
        self.assertEqual(r.verdict, Verdict.MADE_OUT)

    def test_proper_party_joined(self):
        r = cpc.check_order_1_rule_10_party(is_necessary_party=False, is_proper_party=True)
        self.assertEqual(r.verdict, Verdict.MADE_OUT)

    def test_neither_refused(self):
        # The MIAL holding: a contingent future interest is neither necessary nor proper.
        r = cpc.check_order_1_rule_10_party(is_necessary_party=False, is_proper_party=False)
        self.assertEqual(r.verdict, Verdict.NOT_MADE_OUT)

    def test_unknown(self):
        r = cpc.check_order_1_rule_10_party(None, None)
        self.assertEqual(r.verdict, Verdict.NEEDS_INFO)

    def test_not_necessary_proper_unknown_needs_info(self):
        self.assertEqual(cpc.check_order_1_rule_10_party(False).verdict, Verdict.NEEDS_INFO)


class TestOrder2Rule2Splitting(unittest.TestCase):
    def test_same_coa_omitted_no_leave_barred(self):
        r = cpc.check_order_2_rule_2_splitting(
            later_suit_same_cause_of_action=True, relief_omitted_in_former=True,
            leave_of_court_obtained=False)
        self.assertEqual(r.verdict, Verdict.NOT_MADE_OUT)

    def test_same_coa_with_leave_not_barred(self):
        r = cpc.check_order_2_rule_2_splitting(
            later_suit_same_cause_of_action=True, relief_omitted_in_former=True,
            leave_of_court_obtained=True)
        self.assertEqual(r.verdict, Verdict.MADE_OUT)

    def test_different_coa_not_barred(self):
        r = cpc.check_order_2_rule_2_splitting(later_suit_same_cause_of_action=False)
        self.assertEqual(r.verdict, Verdict.MADE_OUT)

    def test_unknown(self):
        r = cpc.check_order_2_rule_2_splitting(None)
        self.assertEqual(r.verdict, Verdict.NEEDS_INFO)

    def test_same_coa_missing_secondary_facts_needs_info(self):
        self.assertEqual(cpc.check_order_2_rule_2_splitting(True).verdict, Verdict.NEEDS_INFO)
        self.assertEqual(cpc.check_order_2_rule_2_splitting(True, True).verdict, Verdict.NEEDS_INFO)

    def test_same_coa_no_relief_omitted_not_barred(self):
        self.assertEqual(cpc.check_order_2_rule_2_splitting(True, False).verdict, Verdict.MADE_OUT)


class TestOrder8Rule1WrittenStatement(unittest.TestCase):
    def test_commercial_over_120_forfeited(self):
        r = cpc.check_order_8_rule_1_written_statement(is_commercial_suit=True, days_since_summons_service=130)
        self.assertEqual(r.verdict, Verdict.NOT_MADE_OUT)
        self.assertIn("mandatory", r.ingredients[0].reason.lower())

    def test_commercial_within_120_allowed(self):
        r = cpc.check_order_8_rule_1_written_statement(is_commercial_suit=True, days_since_summons_service=100)
        self.assertEqual(r.verdict, Verdict.MADE_OUT)

    def test_ordinary_over_90_with_exceptional_grounds_allowed(self):
        # The decisive split: ordinary 90-day limit is directory (Kailash v. Nanhku).
        r = cpc.check_order_8_rule_1_written_statement(
            is_commercial_suit=False, days_since_summons_service=130, exceptional_grounds_for_delay=True)
        self.assertEqual(r.verdict, Verdict.MADE_OUT)

    def test_ordinary_over_90_no_grounds_refused(self):
        r = cpc.check_order_8_rule_1_written_statement(
            is_commercial_suit=False, days_since_summons_service=130, exceptional_grounds_for_delay=False)
        self.assertEqual(r.verdict, Verdict.NOT_MADE_OUT)

    def test_ordinary_over_90_unknown_grounds_needs_info(self):
        r = cpc.check_order_8_rule_1_written_statement(
            is_commercial_suit=False, days_since_summons_service=130)
        self.assertEqual(r.verdict, Verdict.NEEDS_INFO)

    def test_commercial_130_vs_ordinary_130_diverge(self):
        # Same 130 days, opposite outcomes — the whole point of the check.
        comm = cpc.check_order_8_rule_1_written_statement(True, 130)
        ordn = cpc.check_order_8_rule_1_written_statement(False, 130, exceptional_grounds_for_delay=True)
        self.assertEqual(comm.verdict, Verdict.NOT_MADE_OUT)
        self.assertEqual(ordn.verdict, Verdict.MADE_OUT)


class TestFirstAppealSection96(unittest.TestCase):
    def test_appealable_decree_lies(self):
        r = cpc.check_first_appeal_section_96(decree_is_appealable=True)
        self.assertEqual(r.verdict, Verdict.MADE_OUT)

    def test_consent_decree_barred(self):
        r = cpc.check_first_appeal_section_96(decree_is_appealable=True, is_consent_decree=True)
        self.assertEqual(r.verdict, Verdict.NOT_MADE_OUT)

    def test_small_cause_below_limit_barred(self):
        r = cpc.check_first_appeal_section_96(
            decree_is_appealable=True, below_small_cause_pecuniary_limit=True,
            question_of_law=False)
        self.assertEqual(r.verdict, Verdict.NOT_MADE_OUT)

    def test_small_cause_below_limit_question_of_law_unknown_needs_info(self):
        r = cpc.check_first_appeal_section_96(
            decree_is_appealable=True, below_small_cause_pecuniary_limit=True)
        self.assertEqual(r.verdict, Verdict.NEEDS_INFO)

    def test_small_cause_below_limit_question_of_law_lies(self):
        r = cpc.check_first_appeal_section_96(
            decree_is_appealable=True, below_small_cause_pecuniary_limit=True,
            question_of_law=True)
        self.assertEqual(r.verdict, Verdict.MADE_OUT)

    def test_no_decree_barred(self):
        r = cpc.check_first_appeal_section_96(decree_is_appealable=False)
        self.assertEqual(r.verdict, Verdict.NOT_MADE_OUT)


class TestSection151InherentPowers(unittest.TestCase):
    def test_express_provision_blocks(self):
        # K.K. Velusamy / SCG: inherent power cannot override an express provision.
        r = cpc.check_section_151_inherent_powers(express_provision_covers_the_matter=True)
        self.assertEqual(r.verdict, Verdict.NOT_MADE_OUT)

    def test_gap_and_ends_of_justice_available(self):
        r = cpc.check_section_151_inherent_powers(
            express_provision_covers_the_matter=False,
            needed_for_ends_of_justice_or_to_prevent_abuse=True, bona_fide_not_routine=True)
        self.assertEqual(r.verdict, Verdict.MADE_OUT)

    def test_routine_invocation_refused(self):
        r = cpc.check_section_151_inherent_powers(
            express_provision_covers_the_matter=False,
            needed_for_ends_of_justice_or_to_prevent_abuse=True, bona_fide_not_routine=False)
        self.assertEqual(r.verdict, Verdict.NOT_MADE_OUT)

    def test_unknown(self):
        r = cpc.check_section_151_inherent_powers(None)
        self.assertEqual(r.verdict, Verdict.NEEDS_INFO)

    def test_bona_fide_unknown_needs_info(self):
        r = cpc.check_section_151_inherent_powers(False, True)
        self.assertEqual(r.verdict, Verdict.NEEDS_INFO)


class TestCoverageLedgerUpdated(unittest.TestCase):
    def test_tranche2_marked_encoded(self):
        for key in ("O.6 R.17 (amendment of pleadings)", "O.1 R.10 (parties)",
                    "O.2 R.2 (splitting claims)", "O.8 R.1 (written statement; commercial vs ordinary)",
                    "s.96 / O.41 (first appeal)", "s.151 (inherent powers)"):
            self.assertEqual(cpc.COVERAGE[key], "encoded", key)

    def test_at_least_thirteen_provisions_encoded(self):
        # tranche 1 (7) + tranche 2 (6) = 13; later tranches only add.
        encoded = sum(1 for v in cpc.COVERAGE.values() if v == "encoded")
        self.assertGreaterEqual(encoded, 13)


if __name__ == "__main__":
    unittest.main()

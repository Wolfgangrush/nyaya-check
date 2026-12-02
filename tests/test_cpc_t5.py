"""Tests for the CPC tranche-5 provisions (Order 40 R.1, Order 41 R.27, Order 6 R.2, s.34)."""
import unittest

from nyaya_check import Verdict, cpc


class TestOrder40Rule1Receiver(unittest.TestCase):
    def test_five_ps_aligned_appointed(self):
        r = cpc.check_order_40_rule_1_receiver(
            just_and_convenient=True, strong_prima_facie_case=True, real_danger_to_property=True,
            no_less_drastic_remedy_adequate=True, applicant_conduct_fair=True)
        self.assertEqual(r.verdict, Verdict.MADE_OUT)

    def test_no_danger_refused(self):
        r = cpc.check_order_40_rule_1_receiver(
            just_and_convenient=True, strong_prima_facie_case=True, real_danger_to_property=False)
        self.assertEqual(r.verdict, Verdict.NOT_MADE_OUT)

    def test_weak_case_refused(self):
        r = cpc.check_order_40_rule_1_receiver(
            just_and_convenient=True, strong_prima_facie_case=False, real_danger_to_property=True)
        self.assertEqual(r.verdict, Verdict.NOT_MADE_OUT)

    def test_less_drastic_remedy_refused(self):
        r = cpc.check_order_40_rule_1_receiver(
            just_and_convenient=True, strong_prima_facie_case=True, real_danger_to_property=True,
            no_less_drastic_remedy_adequate=False)
        self.assertEqual(r.verdict, Verdict.NOT_MADE_OUT)

    def test_unclean_hands_refused(self):
        r = cpc.check_order_40_rule_1_receiver(
            just_and_convenient=True, strong_prima_facie_case=True, real_danger_to_property=True,
            no_less_drastic_remedy_adequate=True, applicant_conduct_fair=False)
        self.assertEqual(r.verdict, Verdict.NOT_MADE_OUT)

    def test_unknown(self):
        r = cpc.check_order_40_rule_1_receiver(None, None, None)
        self.assertEqual(r.verdict, Verdict.NEEDS_INFO)

    def test_first_three_true_last_two_unknown_needs_info(self):
        r = cpc.check_order_40_rule_1_receiver(True, True, True)
        self.assertEqual(r.verdict, Verdict.NEEDS_INFO)

    def test_core_unknown_with_one_false_refused(self):
        r = cpc.check_order_40_rule_1_receiver(None, False, True)
        self.assertEqual(r.verdict, Verdict.NOT_MADE_OUT)


class TestOrder41Rule27AdditionalEvidence(unittest.TestCase):
    def test_court_requires_admissible(self):
        r = cpc.check_order_41_rule_27_additional_evidence(
            appellate_court_requires_it_to_pronounce_judgment=True)
        self.assertEqual(r.verdict, Verdict.MADE_OUT)

    def test_due_diligence_ground_admissible(self):
        r = cpc.check_order_41_rule_27_additional_evidence(
            could_not_be_produced_despite_due_diligence=True)
        self.assertEqual(r.verdict, Verdict.MADE_OUT)

    def test_fill_lacuna_refused(self):
        r = cpc.check_order_41_rule_27_additional_evidence(
            lower_court_wrongly_refused_the_evidence=False,
            could_not_be_produced_despite_due_diligence=False,
            appellate_court_requires_it_to_pronounce_judgment=False)
        self.assertEqual(r.verdict, Verdict.NOT_MADE_OUT)

    def test_unknown(self):
        r = cpc.check_order_41_rule_27_additional_evidence()
        self.assertEqual(r.verdict, Verdict.NEEDS_INFO)

    def test_one_false_others_unknown_needs_info(self):
        r = cpc.check_order_41_rule_27_additional_evidence(False)
        self.assertEqual(r.verdict, Verdict.NEEDS_INFO)


class TestOrder6Rule2MaterialFacts(unittest.TestCase):
    def test_material_facts_present_sufficient(self):
        r = cpc.check_order_6_rule_2_material_facts(all_material_facts_pleaded=True)
        self.assertEqual(r.verdict, Verdict.MADE_OUT)

    def test_only_particulars_missing_still_sufficient(self):
        r = cpc.check_order_6_rule_2_material_facts(
            all_material_facts_pleaded=True, only_particulars_are_missing=True)
        self.assertEqual(r.verdict, Verdict.MADE_OUT)

    def test_material_fact_omitted_fatal(self):
        r = cpc.check_order_6_rule_2_material_facts(all_material_facts_pleaded=False)
        self.assertEqual(r.verdict, Verdict.NOT_MADE_OUT)

    def test_unknown(self):
        r = cpc.check_order_6_rule_2_material_facts(None)
        self.assertEqual(r.verdict, Verdict.NEEDS_INFO)


class TestSection34Interest(unittest.TestCase):
    def test_money_decree_within_cap_awardable(self):
        r = cpc.check_section_34_interest(principal_sum_adjudged=True)
        self.assertEqual(r.verdict, Verdict.MADE_OUT)

    def test_no_principal_sum_not_attracted(self):
        r = cpc.check_section_34_interest(principal_sum_adjudged=False)
        self.assertEqual(r.verdict, Verdict.NOT_MADE_OUT)

    def test_future_rate_over_6pct_noncommercial_capped(self):
        r = cpc.check_section_34_interest(
            principal_sum_adjudged=True, future_interest_rate_exceeds_6pct=True,
            is_commercial_transaction=False)
        self.assertEqual(r.verdict, Verdict.NOT_MADE_OUT)

    def test_future_rate_over_6pct_commercial_ok(self):
        r = cpc.check_section_34_interest(
            principal_sum_adjudged=True, future_interest_rate_exceeds_6pct=True,
            is_commercial_transaction=True)
        self.assertEqual(r.verdict, Verdict.MADE_OUT)

    def test_unknown(self):
        r = cpc.check_section_34_interest(None)
        self.assertEqual(r.verdict, Verdict.NEEDS_INFO)

    def test_over_6pct_commercial_unknown_needs_info(self):
        r = cpc.check_section_34_interest(True, True)
        self.assertEqual(r.verdict, Verdict.NEEDS_INFO)


class TestTranche5Coverage(unittest.TestCase):
    def test_tranche5_marked_encoded(self):
        for key in ("O.40 R.1 (receiver — five Ps)", "O.41 R.27 (additional evidence in appeal)",
                    "O.6 R.2 (material facts vs particulars)", "s.34 (interest)"):
            self.assertEqual(cpc.COVERAGE[key], "encoded", key)

    def test_at_least_twentyfive_provisions_encoded(self):
        # tranches 1-5 = 25; later tranches only add.
        encoded = sum(1 for v in cpc.COVERAGE.values() if v == "encoded")
        self.assertGreaterEqual(encoded, 25)


if __name__ == "__main__":
    unittest.main()

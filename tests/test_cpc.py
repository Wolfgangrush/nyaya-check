"""Tests for the CPC tranche-1 provisions + structure map."""
import unittest

from nyaya_check import Verdict, cpc


class TestSection9(unittest.TestCase):
    def test_civil_and_not_barred_clears(self):
        self.assertEqual(cpc.check_section_9_jurisdiction(True, False).verdict, Verdict.MADE_OUT)

    def test_barred_blocks(self):
        self.assertEqual(cpc.check_section_9_jurisdiction(True, True).verdict, Verdict.NOT_MADE_OUT)

    def test_not_civil_blocks(self):
        self.assertEqual(cpc.check_section_9_jurisdiction(False).verdict, Verdict.NOT_MADE_OUT)

    def test_unknown(self):
        self.assertEqual(cpc.check_section_9_jurisdiction(None).verdict, Verdict.NEEDS_INFO)

    def test_barred_unknown_needs_info(self):
        self.assertEqual(cpc.check_section_9_jurisdiction(True).verdict, Verdict.NEEDS_INFO)


class TestSection10(unittest.TestCase):
    def test_all_three_stays_trial(self):
        r = cpc.check_section_10_res_subjudice(True, True, True)
        self.assertEqual(r.verdict, Verdict.NOT_MADE_OUT)

    def test_order37_leave_stage_not_barred(self):
        r = cpc.check_section_10_res_subjudice(True, True, True, is_order37_leave_stage=True)
        self.assertEqual(r.verdict, Verdict.MADE_OUT)

    def test_conditions_not_all_met(self):
        r = cpc.check_section_10_res_subjudice(True, False, True)
        self.assertEqual(r.verdict, Verdict.MADE_OUT)


class TestSection11(unittest.TestCase):
    def test_direct_res_judicata_bars(self):
        r = cpc.check_section_11_res_judicata(True, True, True)
        self.assertEqual(r.verdict, Verdict.NOT_MADE_OUT)

    def test_constructive_res_judicata_bars(self):
        r = cpc.check_section_11_res_judicata(True, False, True, might_and_ought_to_have_been_raised=True)
        self.assertEqual(r.verdict, Verdict.NOT_MADE_OUT)

    def test_not_attracted(self):
        r = cpc.check_section_11_res_judicata(True, False, True, might_and_ought_to_have_been_raised=False)
        self.assertEqual(r.verdict, Verdict.MADE_OUT)

    def test_issue_and_might_and_ought_unknown_needs_info(self):
        self.assertEqual(cpc.check_section_11_res_judicata(True, None, True, None).verdict, Verdict.NEEDS_INFO)
        self.assertEqual(cpc.check_section_11_res_judicata(True, False, True, None).verdict, Verdict.NEEDS_INFO)

    def test_different_parties_not_barred(self):
        self.assertEqual(cpc.check_section_11_res_judicata(False, None, True, None).verdict, Verdict.MADE_OUT)


class TestPlaceOfSuing(unittest.TestCase):
    def test_immovable_wrong_court_blocks(self):
        r = cpc.check_place_of_suing(True, filed_where_property_situate=False)
        self.assertEqual(r.verdict, Verdict.NOT_MADE_OUT)

    def test_immovable_right_court_clears(self):
        r = cpc.check_place_of_suing(True, filed_where_property_situate=True)
        self.assertEqual(r.verdict, Verdict.MADE_OUT)


class TestSection80(unittest.TestCase):
    def test_govt_no_notice_no_leave_blocks(self):
        r = cpc.check_section_80_notice(True, valid_notice_served=False, leave_for_urgent_relief_obtained=False)
        self.assertEqual(r.verdict, Verdict.NOT_MADE_OUT)
        self.assertIn("condonation" if False else "notice", r.ingredients[0].cure or "")

    def test_govt_with_notice_clears(self):
        r = cpc.check_section_80_notice(True, valid_notice_served=True)
        self.assertEqual(r.verdict, Verdict.MADE_OUT)

    def test_not_against_govt_clears(self):
        r = cpc.check_section_80_notice(False)
        self.assertEqual(r.verdict, Verdict.MADE_OUT)

    def test_govt_notice_unknown_needs_info(self):
        self.assertEqual(cpc.check_section_80_notice(True).verdict, Verdict.NEEDS_INFO)
        self.assertEqual(cpc.check_section_80_notice(True, valid_notice_served=False).verdict, Verdict.NEEDS_INFO)


class TestOrder39(unittest.TestCase):
    def test_all_three_grants(self):
        r = cpc.check_order_39_injunction(True, True, True)
        self.assertEqual(r.verdict, Verdict.MADE_OUT)

    def test_missing_irreparable_refuses(self):
        r = cpc.check_order_39_injunction(True, False, True)
        self.assertEqual(r.verdict, Verdict.NOT_MADE_OUT)


class TestStructure(unittest.TestCase):
    def test_orders_complete(self):
        # 51 base Orders I–LI are present (lettered insertions are extra)
        base = [k for k in cpc.ORDERS if "-" not in k]
        self.assertEqual(len(base), 51)

    def test_body_runs_to_158(self):
        self.assertEqual(cpc.PARTS[-1][2], 158)

    def test_coverage_summary_string(self):
        self.assertIn("encoded", cpc.coverage_summary())


if __name__ == "__main__":
    unittest.main()

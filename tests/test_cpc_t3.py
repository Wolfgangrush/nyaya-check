"""Tests for the CPC tranche-3 provisions (Order 9 R.13, Order 37, Order 38 R.5, s.47)."""
import typing
import unittest

from nyaya_check import Verdict, cpc
from nyaya_check.cpc import provisions_t3, provisions_t4, provisions_t5


class TestOrder9Rule13SetAside(unittest.TestCase):
    def test_not_served_set_aside(self):
        r = cpc.check_order_9_rule_13_set_aside_ex_parte(summons_duly_served=False)
        self.assertEqual(r.verdict, Verdict.MADE_OUT)

    def test_served_with_sufficient_cause_set_aside(self):
        r = cpc.check_order_9_rule_13_set_aside_ex_parte(
            summons_duly_served=True, prevented_by_sufficient_cause=True)
        self.assertEqual(r.verdict, Verdict.MADE_OUT)

    def test_served_no_cause_stands(self):
        r = cpc.check_order_9_rule_13_set_aside_ex_parte(
            summons_duly_served=True, prevented_by_sufficient_cause=False)
        self.assertEqual(r.verdict, Verdict.NOT_MADE_OUT)

    def test_mere_irregularity_with_notice_proviso_blocks(self):
        # Proviso: no set-aside on mere irregularity where defendant had notice + time and no cause.
        r = cpc.check_order_9_rule_13_set_aside_ex_parte(
            summons_duly_served=False, prevented_by_sufficient_cause=False,
            had_notice_and_time_despite_irregularity=True)
        self.assertEqual(r.verdict, Verdict.NOT_MADE_OUT)

    def test_unknown(self):
        r = cpc.check_order_9_rule_13_set_aside_ex_parte(None)
        self.assertEqual(r.verdict, Verdict.NEEDS_INFO)

    def test_served_unknown_no_cause_needs_info(self):
        self.assertEqual(cpc.check_order_9_rule_13_set_aside_ex_parte(None, False).verdict, Verdict.NEEDS_INFO)

    def test_irregular_with_notice_cause_unknown_needs_info(self):
        self.assertEqual(cpc.check_order_9_rule_13_set_aside_ex_parte(False, None, True).verdict, Verdict.NEEDS_INFO)

    def test_served_unknown_with_sufficient_cause_set_aside(self):
        self.assertEqual(cpc.check_order_9_rule_13_set_aside_ex_parte(None, True).verdict, Verdict.MADE_OUT)


class TestOrder37LeaveToDefend(unittest.TestCase):
    def test_triable_issue_unconditional_leave(self):
        r = cpc.check_order_37_leave_to_defend(discloses_real_or_triable_defence=True)
        self.assertEqual(r.verdict, Verdict.MADE_OUT)

    def test_frivolous_refused(self):
        r = cpc.check_order_37_leave_to_defend(
            discloses_real_or_triable_defence=False, defence_frivolous_or_sham=True)
        self.assertEqual(r.verdict, Verdict.NOT_MADE_OUT)

    def test_plausible_but_improbable_conditional_leave(self):
        r = cpc.check_order_37_leave_to_defend(
            discloses_real_or_triable_defence=False, defence_frivolous_or_sham=False,
            defence_plausible_but_improbable=True)
        self.assertEqual(r.verdict, Verdict.MADE_OUT)
        self.assertIn("CONDITIONAL", r.ingredients[0].reason)

    def test_no_defence_refused(self):
        r = cpc.check_order_37_leave_to_defend(
            discloses_real_or_triable_defence=False, defence_frivolous_or_sham=False,
            defence_plausible_but_improbable=False)
        self.assertEqual(r.verdict, Verdict.NOT_MADE_OUT)

    def test_unknown(self):
        r = cpc.check_order_37_leave_to_defend(None)
        self.assertEqual(r.verdict, Verdict.NEEDS_INFO)

    def test_partial_none_needs_info(self):
        self.assertEqual(cpc.check_order_37_leave_to_defend(None, False).verdict, Verdict.NEEDS_INFO)
        self.assertEqual(cpc.check_order_37_leave_to_defend(False, False).verdict, Verdict.NEEDS_INFO)


class TestOrder38Rule5Attachment(unittest.TestCase):
    def test_intent_and_act_attachment(self):
        r = cpc.check_order_38_rule_5_attachment_before_judgment(
            intent_to_obstruct_or_delay_execution=True, about_to_dispose_of_or_remove_property=True)
        self.assertEqual(r.verdict, Verdict.MADE_OUT)

    def test_no_intent_refused(self):
        # Raman Tech: mere shifting of business is not a ground.
        r = cpc.check_order_38_rule_5_attachment_before_judgment(
            intent_to_obstruct_or_delay_execution=False)
        self.assertEqual(r.verdict, Verdict.NOT_MADE_OUT)

    def test_intent_but_no_act_refused(self):
        r = cpc.check_order_38_rule_5_attachment_before_judgment(
            intent_to_obstruct_or_delay_execution=True, about_to_dispose_of_or_remove_property=False)
        self.assertEqual(r.verdict, Verdict.NOT_MADE_OUT)

    def test_unknown(self):
        r = cpc.check_order_38_rule_5_attachment_before_judgment(None)
        self.assertEqual(r.verdict, Verdict.NEEDS_INFO)

    def test_intent_true_act_unknown_needs_info(self):
        r = cpc.check_order_38_rule_5_attachment_before_judgment(True)
        self.assertEqual(r.verdict, Verdict.NEEDS_INFO)


class TestSection47ExecutionObjection(unittest.TestCase):
    def test_nullity_on_face_entertainable(self):
        r = cpc.check_section_47_execution_objection(
            decree_is_a_nullity=True, nullity_appears_on_face_of_record=True)
        self.assertEqual(r.verdict, Verdict.MADE_OUT)

    def test_merely_erroneous_not_entertainable(self):
        # Executing court cannot go behind a decree merely erroneous in law/fact.
        r = cpc.check_section_47_execution_objection(decree_is_a_nullity=False)
        self.assertEqual(r.verdict, Verdict.NOT_MADE_OUT)

    def test_nullity_not_on_face_not_entertainable(self):
        r = cpc.check_section_47_execution_objection(
            decree_is_a_nullity=True, nullity_appears_on_face_of_record=False)
        self.assertEqual(r.verdict, Verdict.NOT_MADE_OUT)

    def test_unknown(self):
        r = cpc.check_section_47_execution_objection(None)
        self.assertEqual(r.verdict, Verdict.NEEDS_INFO)

    def test_nullity_true_face_unknown_needs_info(self):
        r = cpc.check_section_47_execution_objection(True)
        self.assertEqual(r.verdict, Verdict.NEEDS_INFO)


class TestTranche3Coverage(unittest.TestCase):
    def test_tranche3_marked_encoded(self):
        for key in ("O.9 R.13 (set aside ex-parte decree)", "s.47 (execution; decree-nullity objection)",
                    "O.37 (summary suits; leave to defend)", "O.38 R.5 (attachment before judgment)"):
            self.assertEqual(cpc.COVERAGE[key], "encoded", key)

    def test_at_least_seventeen_provisions_encoded(self):
        # tranches 1-3 = 17; later tranches only add.
        encoded = sum(1 for v in cpc.COVERAGE.values() if v == "encoded")
        self.assertGreaterEqual(encoded, 17)

    def test_type_hints_resolve_at_runtime(self):
        funcs = [
            provisions_t3.check_order_9_rule_13_set_aside_ex_parte,
            provisions_t3.check_order_37_leave_to_defend,
            provisions_t3.check_order_38_rule_5_attachment_before_judgment,
            provisions_t3.check_section_47_execution_objection,
            provisions_t4.check_section_100_second_appeal,
            provisions_t4.check_section_115_revision,
            provisions_t4.check_order_23_rule_3_compromise,
            provisions_t4.check_section_144_restitution,
            provisions_t5.check_order_40_rule_1_receiver,
            provisions_t5.check_order_41_rule_27_additional_evidence,
            provisions_t5.check_order_6_rule_2_material_facts,
            provisions_t5.check_section_34_interest,
        ]
        for fn in funcs:
            hints = typing.get_type_hints(fn)
            self.assertIn("return", hints)


if __name__ == "__main__":
    unittest.main()

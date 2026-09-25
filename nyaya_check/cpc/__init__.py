"""CPC 1908 — the full-Code checker package (built out incrementally, landmark-grounded).

Single entry point for every encoded CPC check. Order 7 Rule 11 lives in the kernel
(core.cpc) and is re-exported here so `nyaya_check.cpc` is the one place for all CPC.
See structure.py for the coverage ledger across all 158 sections + 51 Orders.
"""
from ..core.cpc import OrderVIIRule11Facts, check_order_7_rule_11
from .provisions import (
    check_order_39_injunction,
    check_place_of_suing,
    check_section_9_jurisdiction,
    check_section_10_res_subjudice,
    check_section_11_res_judicata,
    check_section_80_notice,
)
from .provisions_t2 import (
    check_first_appeal_section_96,
    check_order_1_rule_10_party,
    check_order_2_rule_2_splitting,
    check_order_6_rule_17_amendment,
    check_order_8_rule_1_written_statement,
    check_section_151_inherent_powers,
)
from .provisions_t3 import (
    check_order_9_rule_13_set_aside_ex_parte,
    check_order_37_leave_to_defend,
    check_order_38_rule_5_attachment_before_judgment,
    check_section_47_execution_objection,
)
from .provisions_t4 import (
    check_order_23_rule_3_compromise,
    check_section_100_second_appeal,
    check_section_115_revision,
    check_section_144_restitution,
)
from .provisions_t5 import (
    check_order_6_rule_2_material_facts,
    check_order_40_rule_1_receiver,
    check_order_41_rule_27_additional_evidence,
    check_section_34_interest,
)
from .structure import COVERAGE, ORDERS, PARTS, coverage_summary

__all__ = [
    "OrderVIIRule11Facts", "check_order_7_rule_11",
    "check_section_9_jurisdiction", "check_section_10_res_subjudice",
    "check_section_11_res_judicata", "check_place_of_suing",
    "check_section_80_notice", "check_order_39_injunction",
    # tranche 2
    "check_order_6_rule_17_amendment", "check_order_1_rule_10_party",
    "check_order_2_rule_2_splitting", "check_order_8_rule_1_written_statement",
    "check_first_appeal_section_96", "check_section_151_inherent_powers",
    # tranche 3
    "check_order_9_rule_13_set_aside_ex_parte", "check_order_37_leave_to_defend",
    "check_order_38_rule_5_attachment_before_judgment", "check_section_47_execution_objection",
    # tranche 4
    "check_section_100_second_appeal", "check_section_115_revision",
    "check_order_23_rule_3_compromise", "check_section_144_restitution",
    # tranche 5
    "check_order_40_rule_1_receiver", "check_order_41_rule_27_additional_evidence",
    "check_order_6_rule_2_material_facts", "check_section_34_interest",
    "PARTS", "ORDERS", "COVERAGE", "coverage_summary",
]

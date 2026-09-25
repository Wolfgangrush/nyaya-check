"""CPC kernel — the civil gate.

Order 7 Rule 11 CPC is what a judge applies to reject a plaint at the threshold.
Encoding its limbs lets an advocate test a civil plaint BEFORE filing, and lets a
court/registry screen one. This is the deterministic core of the "will my plaint
survive?" check for any CIVIL cause of action (money suit, eviction, etc.).

Criminal complaints (s.138 NI Act, BNS offences) do NOT come here — they use the
bnss + bsa kernels.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Optional

from ..types import Burden, IngredientResult, SectionResult, Status, Verdict


@dataclass
class OrderVIIRule11Facts:
    # (a) plaint discloses a cause of action
    discloses_cause_of_action: Optional[bool] = None
    # (b) relief valuation correct (or corrected when given time)
    relief_properly_valued: Optional[bool] = None
    # (c) plaint sufficiently stamped (court fee paid, or corrected when given time)
    court_fee_paid: Optional[bool] = None
    # (d) suit barred by any law (limitation on the face, res judicata, statutory bar, etc.)
    barred_by_any_law: Optional[bool] = None
    bar_description: Optional[str] = None


def _limb(key, title, status, reason, cure=None) -> IngredientResult:
    return IngredientResult(
        key=key, title=title, status=status,
        statute="Order 7 Rule 11, CPC 1908",
        burden=Burden.COURT, reason=reason,
        authority="Liverpool & London S.P. & I Assn. v. M.V. Sea Success I, (2004) 9 SCC 512; "
                  "T. Arivandandam v. T.V. Satyapal, (1977) 4 SCC 467; "
                  "Dahiben v. Arvindbhai Kalyanji Bhanusali, (2020) 7 SCC 366 (R.11(d) limitation bar)",
        cure=cure,
    )


def check_order_7_rule_11(facts: OrderVIIRule11Facts) -> SectionResult:
    ings = []

    # (a) cause of action
    if facts.discloses_cause_of_action is None:
        ings.append(_limb("o7r11_a", "Plaint discloses a cause of action [11(a)]",
                          Status.UNKNOWN, "Not stated whether the plaint discloses a cause of action."))
    elif facts.discloses_cause_of_action:
        ings.append(_limb("o7r11_a", "Plaint discloses a cause of action [11(a)]",
                          Status.PASS, "The plaint discloses a cause of action."))
    else:
        ings.append(_limb("o7r11_a", "Plaint discloses a cause of action [11(a)]",
                          Status.FAIL,
                          "The plaint discloses no cause of action — liable to rejection under 11(a). "
                          "A meaningful reading of the averments must show a right and its infringement.",
                          cure="Re-plead the material facts so each ingredient of the right and its breach is "
                               "averred; a clever drafting of vexatious averments will not survive "
                               "(T. Arivandandam)."))

    # (d) barred by law
    if facts.barred_by_any_law is None:
        ings.append(_limb("o7r11_d", "Suit not barred by any law [11(d)]",
                          Status.UNKNOWN, "Not stated whether the suit is barred by any law."))
    elif facts.barred_by_any_law:
        desc = facts.bar_description or "a statutory bar / limitation / res judicata"
        ings.append(_limb("o7r11_d", "Suit not barred by any law [11(d)]",
                          Status.FAIL,
                          f"The suit appears barred by law ({desc}) — liable to rejection under 11(d).",
                          cure="If the bar is limitation appearing on the face of the plaint, plead the "
                               "saving section / acknowledgement / condonation ground; if it is a statutory "
                               "bar, plead the exception or the alternate forum."))
    else:
        ings.append(_limb("o7r11_d", "Suit not barred by any law [11(d)]",
                          Status.PASS, "The suit is not barred by any law on the averments."))

    # (b) valuation
    if facts.relief_properly_valued is None:
        ings.append(_limb("o7r11_b", "Relief properly valued [11(b)]",
                          Status.UNKNOWN, "Not stated whether the relief is properly valued."))
    elif facts.relief_properly_valued:
        ings.append(_limb("o7r11_b", "Relief properly valued [11(b)]",
                          Status.PASS, "The relief is properly valued."))
    else:
        ings.append(_limb("o7r11_b", "Relief properly valued [11(b)]",
                          Status.FAIL,
                          "Relief undervalued — rejection under 11(b) follows only if the plaintiff fails to "
                          "correct the valuation within the time the court allows.",
                          cure="Seek leave to amend and correct the valuation within the time fixed; rejection "
                               "is not automatic until that time lapses."))

    # (c) court fee
    if facts.court_fee_paid is None:
        ings.append(_limb("o7r11_c", "Court fee sufficient [11(c)]",
                          Status.UNKNOWN, "Not stated whether sufficient court fee is paid."))
    elif facts.court_fee_paid:
        ings.append(_limb("o7r11_c", "Court fee sufficient [11(c)]",
                          Status.PASS, "Sufficient court fee is paid."))
    else:
        ings.append(_limb("o7r11_c", "Court fee sufficient [11(c)]",
                          Status.FAIL,
                          "Insufficient court fee — rejection under 11(c) follows only if the deficit is not "
                          "made good within the time the court allows.",
                          cure="Make good the deficit stamp within the time fixed by the court."))

    if any(i.failed for i in ings):
        verdict = Verdict.NOT_MADE_OUT
    elif any(i.unknown for i in ings):
        verdict = Verdict.NEEDS_INFO
    else:
        verdict = Verdict.MADE_OUT

    notes = [
        "Order 7 Rule 11 is decided on the plaint's averments alone; the written statement / defence is not "
        "looked into (Sopan Sukhdeo Sable v. Asstt. Charity Commr., (2004) 3 SCC 137).",
        "Rejection under 11(b)/11(c) is not automatic — it bites only on failure to correct within the time "
        "the court grants.",
    ]
    return SectionResult(section="Order 7 Rule 11, CPC 1908", verdict=verdict, ingredients=ings, notes=notes)

"""CPC tranche-3 provisions — ex-parte setting-aside, summary suits, attachment before
judgment, execution objections.

Each check is deterministic and carries the VERIFIED Supreme Court landmark that governs
its interpretation (researched + citation-verified 2026-06-27, research-verify-then-encode).

Convention mirrors tranches 1-2: a check returns a SectionResult. For a GATE, MADE_OUT means
"the relief/step is available / not barred"; NOT_MADE_OUT means "barred / refused / defective".
"""
from __future__ import annotations

from typing import Optional

from ..types import Burden, SectionResult, Status
from .provisions import _gate, _ing


# ---------------------------------------------------------------------------
# Order 9 Rule 13 — setting aside an ex-parte decree
# ---------------------------------------------------------------------------
def check_order_9_rule_13_set_aside_ex_parte(
    summons_duly_served: Optional[bool],
    prevented_by_sufficient_cause: Optional[bool] = None,
    had_notice_and_time_despite_irregularity: Optional[bool] = None,
) -> SectionResult:
    """MADE_OUT = the ex-parte decree ought to be set aside. Two limbs: (a) summons not duly
    served, or (b) sufficient cause for non-appearance; subject to the proviso that mere
    irregularity of service is not enough where the defendant had notice and time."""
    auth = "Parimal v. Veena @ Bharti, (2011) 3 SCC 545"
    statute = "Order 9 Rule 13, CPC 1908"
    title = "Ex-parte decree liable to be set aside"

    if summons_duly_served is False:
        # Not duly served — but the proviso blocks set-aside on MERE irregularity if the
        # defendant had notice and sufficient time to appear.
        if had_notice_and_time_despite_irregularity:
            if prevented_by_sufficient_cause is None:
                ing = _ing("o9r13", title, Status.UNKNOWN, statute, Burden.COMPLAINANT,
                           "Service was irregular though defendant had notice and time — need: was the defendant prevented by sufficient cause from appearing?", auth)
            elif prevented_by_sufficient_cause:
                ing = _ing("o9r13", title, Status.PASS, statute, Burden.COMPLAINANT,
                           "Though service was irregular, the decree is set aside because the defendant was also prevented by sufficient cause from appearing.", auth)
            else:
                ing = _ing("o9r13", title, Status.FAIL, statute, Burden.COMPLAINANT,
                           "Proviso to Order 9 Rule 13 — an ex-parte decree shall not be set aside merely on an irregularity in service where the defendant had notice of the hearing and sufficient time to appear.", auth,
                           cure="Show either that service was not effected at all (not a mere irregularity) or an independent sufficient cause for non-appearance.")
        else:
            ing = _ing("o9r13", title, Status.PASS, statute, Burden.COMPLAINANT,
                       "Summons was not duly served — the ex-parte decree is liable to be set aside on the first limb of Order 9 Rule 13.", auth)
    elif summons_duly_served is None:
        if prevented_by_sufficient_cause:
            ing = _ing("o9r13", title, Status.PASS, statute, Burden.COMPLAINANT,
                       "Sufficient cause shown — the ex-parte decree may be set aside on the second limb of Order 9 Rule 13.", auth)
        else:
            ing = _ing("o9r13", title, Status.UNKNOWN, statute, Burden.COMPLAINANT,
                       "Need: was the summons duly served, and/or was the defendant prevented by sufficient cause from appearing?", auth)
    else:
        # Duly served — the only route is sufficient cause for non-appearance.
        if prevented_by_sufficient_cause is None:
            ing = _ing("o9r13", title, Status.UNKNOWN, statute, Burden.COMPLAINANT,
                       "Summons was duly served — need: was the defendant prevented by sufficient cause from appearing?", auth)
        elif prevented_by_sufficient_cause:
            ing = _ing("o9r13", title, Status.PASS, statute, Burden.COMPLAINANT,
                       "Sufficient cause shown — the test is whether the defendant honestly and sincerely intended to be present and did his best to do so; the decree is set aside to do substantial justice.", auth)
        else:
            ing = _ing("o9r13", title, Status.FAIL, statute, Burden.COMPLAINANT,
                       "Summons was duly served and no sufficient cause for non-appearance is shown — the ex-parte decree stands.", auth,
                       cure="Establish 'sufficient cause': a genuine, honest intention to appear frustrated by circumstances beyond control (Parimal v. Veena).")
    notes = [
        "Two independent limbs: summons not duly served, OR sufficient cause for non-appearance (Parimal v. Veena).",
        "'Sufficient cause' is judged by whether the defendant honestly and sincerely intended to be present; technicalities should not defeat substantial justice — but mere irregularity of service, where the defendant had notice and time, will not do (proviso).",
    ]
    return _gate("Order 9 Rule 13, CPC 1908", [ing], notes)


# ---------------------------------------------------------------------------
# Order 37 — summary suit: leave to defend
# ---------------------------------------------------------------------------
def check_order_37_leave_to_defend(
    discloses_real_or_triable_defence: Optional[bool],
    defence_frivolous_or_sham: Optional[bool] = None,
    defence_plausible_but_improbable: Optional[bool] = None,
) -> SectionResult:
    """MADE_OUT = the defendant is entitled to leave to defend (unconditional or conditional);
    NOT_MADE_OUT = leave refused and the plaintiff is entitled to judgment. The conditional vs
    unconditional distinction is surfaced in the reason (IDBI Trusteeship v. Hubtown)."""
    auth = "IDBI Trusteeship Services Ltd v. Hubtown Ltd, (2017) 1 SCC 568 (restating Mechelec Engineers, (1976) 4 SCC 687)"
    statute = "Order 37 Rule 3, CPC 1908"
    title = "Leave to defend the summary suit"

    if defence_frivolous_or_sham:
        ing = _ing("o37", title, Status.FAIL, statute, Burden.ACCUSED,
                   "Leave refused — where the defence is frivolous, vexatious or a sham (no real defence; facts effectively admitted), the plaintiff is entitled to judgment.", auth,
                   cure="A frivolous/sham defence gets no leave; surface a genuine triable issue to obtain (at least conditional) leave.")
    elif discloses_real_or_triable_defence:
        ing = _ing("o37", title, Status.PASS, statute, Burden.ACCUSED,
                   "Leave granted (unconditional) — the defence raises a triable issue / a substantial defence likely to succeed; the defendant is entitled to unconditional leave to defend.", auth)
    elif defence_plausible_but_improbable:
        ing = _ing("o37", title, Status.PASS, statute, Burden.ACCUSED,
                   "Leave granted (CONDITIONAL) — the defence is plausible but improbable; the court may grant leave on condition (e.g. deposit of the claim amount or part of it) under the Hubtown tier.", auth,
                   cure="Be prepared for a condition (deposit/security); a plausible-but-improbable defence earns conditional, not unconditional, leave.")
    elif (discloses_real_or_triable_defence is False
          and defence_frivolous_or_sham is False
          and defence_plausible_but_improbable is False):
        ing = _ing("o37", title, Status.FAIL, statute, Burden.ACCUSED,
                   "Leave refused — no real or triable defence is disclosed, and the defence is not even plausible-but-improbable; the plaintiff is entitled to judgment.", auth,
                   cure="Demonstrate a triable issue or at least a plausible defence; otherwise the summary suit proceeds to decree.")
    else:
        ing = _ing("o37", title, Status.UNKNOWN, statute, Burden.ACCUSED,
                   "Need: does the defence disclose a real/triable issue, or is it frivolous/sham, or merely plausible-but-improbable?", auth)
    notes = [
        "The Hubtown tiers: substantial defence -> unconditional leave; plausible-but-improbable -> conditional leave (deposit); frivolous/sham or facts admitted -> leave refused and judgment for the plaintiff.",
        "Leave is the rule and refusal the exception; a triable issue must be genuinely shown, not merely asserted.",
    ]
    return _gate("Order 37 Rule 3, CPC 1908", [ing], notes)


# ---------------------------------------------------------------------------
# Order 38 Rule 5 — attachment before judgment
# ---------------------------------------------------------------------------
def check_order_38_rule_5_attachment_before_judgment(
    intent_to_obstruct_or_delay_execution: Optional[bool],
    about_to_dispose_of_or_remove_property: Optional[bool] = None,
) -> SectionResult:
    """MADE_OUT = attachment before judgment is justified. A drastic, extraordinary power used
    sparingly; mere shifting of business / removal of machinery is not enough (Raman Tech)."""
    auth = "Raman Tech & Process Engg Co v. Solanki Traders, (2008) 2 SCC 302"
    statute = "Order 38 Rule 5, CPC 1908"
    title = "Attachment before judgment warranted"

    if intent_to_obstruct_or_delay_execution is False:
        ing = _ing("o38r5", title, Status.FAIL, statute, Burden.COMPLAINANT,
                   "Not made out — Order 38 Rule 5 is a drastic, extraordinary power requiring proof that the defendant is acting WITH INTENT to obstruct/delay execution; mere shifting of business premises or removal of machinery is not, by itself, a ground.", auth,
                   cure="Plead and substantiate the defendant's intent to defeat/delay any decree (not mere ordinary dealing with property); the power is exercised sparingly and strictly within the Rule.")
    elif about_to_dispose_of_or_remove_property is False:
        ing = _ing("o38r5", title, Status.FAIL, statute, Burden.COMPLAINANT,
                   "Not made out — intent is alleged but there is no act of disposing of / removing property from the court's jurisdiction; both limbs are required.", auth,
                   cure="Show the concrete act (disposal/removal of property) coupled with the obstructive intent.")
    elif intent_to_obstruct_or_delay_execution is None or about_to_dispose_of_or_remove_property is None:
        ing = _ing("o38r5", title, Status.UNKNOWN, statute, Burden.COMPLAINANT,
                   "Need: is the defendant, with intent to obstruct or delay execution of any decree, about to dispose of or remove property?", auth)
    else:
        ing = _ing("o38r5", title, Status.PASS, statute, Burden.COMPLAINANT,
                   "Made out — the defendant is about to dispose of / remove property WITH intent to obstruct or delay execution of a decree; attachment before judgment may issue (the defendant may furnish security in lieu).", auth)
    notes = [
        "A drastic and extraordinary power, to be used sparingly and strictly in accordance with the Rule (Raman Tech).",
        "The object is to prevent the defendant from defeating a decree, not to convert an unsecured claim into a secured one; intent to obstruct/delay must be shown.",
    ]
    return _gate("Order 38 Rule 5, CPC 1908", [ing], notes)


# ---------------------------------------------------------------------------
# Section 47 / execution — objection that the decree is a nullity
# ---------------------------------------------------------------------------
def check_section_47_execution_objection(
    decree_is_a_nullity: Optional[bool],
    nullity_appears_on_face_of_record: Optional[bool] = None,
) -> SectionResult:
    """MADE_OUT = the executing court may entertain the s.47 objection and refuse to execute.
    The executing court cannot go behind a decree; only a nullity, apparent on the face of the
    record, can be resisted at execution (Vasudev Dhanjibhai Modi)."""
    auth = "Vasudev Dhanjibhai Modi v. Rajabhai Abdul Rehman, (1970) 1 SCC 670; AIR 1970 SC 1475"
    statute = "s.47, CPC 1908 (execution)"
    title = "Execution objection entertainable"

    if decree_is_a_nullity is None:
        ing = _ing("s47", title, Status.UNKNOWN, statute, Burden.ACCUSED,
                   "Need: is the decree a nullity (passed by a court lacking inherent jurisdiction), as opposed to merely erroneous in law or fact?", auth)
    elif not decree_is_a_nullity:
        ing = _ing("s47", title, Status.FAIL, statute, Burden.ACCUSED,
                   "Not entertainable — the executing court cannot go behind the decree. A decree merely erroneous in law or on facts must be executed; the remedy is appeal/revision, not a s.47 objection.", auth,
                   cure="An execution objection lies only against a nullity, not an erroneous decree; pursue the appellate/revisional remedy instead.")
    elif nullity_appears_on_face_of_record is None:
        ing = _ing("s47", title, Status.UNKNOWN, statute, Burden.ACCUSED,
                   "Nullity is alleged — need: does the want of inherent jurisdiction appear on the face of the record?", auth)
    elif nullity_appears_on_face_of_record:
        ing = _ing("s47", title, Status.PASS, statute, Burden.ACCUSED,
                   "Entertainable — where the decree is a nullity for want of inherent jurisdiction and the defect appears on the face of the record, the executing court may refuse to execute it.", auth)
    else:
        ing = _ing("s47", title, Status.FAIL, statute, Burden.ACCUSED,
                   "Not entertainable at execution — although nullity is alleged, the want of jurisdiction does NOT appear on the face of the record and would require re-examining questions decided at trial; the executing court has no jurisdiction to entertain it.", auth,
                   cure="If the jurisdictional defect needs a trial-level inquiry, the objection cannot be taken in execution; raise it in appeal/revision against the decree.")
    notes = [
        "The executing court must take the decree as it stands and cannot go behind it (Vasudev Dhanjibhai Modi).",
        "Exception: a decree that is a nullity (court without inherent jurisdiction) may be resisted at execution — but only where the defect is apparent on the face of the record, not where it requires re-opening the trial.",
    ]
    return _gate("Section 47, CPC 1908", [ing], notes)

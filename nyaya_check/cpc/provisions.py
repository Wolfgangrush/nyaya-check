"""CPC threshold / jurisdiction / interim checks — tranche 1.

Each check is deterministic and carries the VERIFIED Supreme Court landmark that
governs its interpretation (researched + citation-verified 2026-06-24). The law,
and the precedent that interprets it, live in code — not in a model.

Convention: a check returns a SectionResult. For a GATE, MADE_OUT = "the suit
clears this gate"; NOT_MADE_OUT = "blocked / barred / defective". For the s.11 and
s.10 bars, NOT_MADE_OUT therefore means the bar APPLIES (suit barred / trial stayed).
"""
from __future__ import annotations

from typing import List, Optional

from ..types import Burden, IngredientResult, SectionResult, Status, Verdict


def _ing(key, title, status, statute, burden, reason, authority=None, cure=None) -> IngredientResult:
    return IngredientResult(key, title, status, statute, burden, reason, authority, cure)


def _gate(section: str, ings: List[IngredientResult], notes: Optional[List[str]] = None) -> SectionResult:
    if any(i.failed for i in ings):
        v = Verdict.NOT_MADE_OUT
    elif any(i.unknown for i in ings):
        v = Verdict.NEEDS_INFO
    else:
        v = Verdict.MADE_OUT
    return SectionResult(section=section, verdict=v, ingredients=ings, notes=notes or [])


# ---------------------------------------------------------------------------
# Section 9 — jurisdiction of civil courts
# ---------------------------------------------------------------------------
def check_section_9_jurisdiction(
    suit_of_civil_nature: Optional[bool],
    cognizance_expressly_or_impliedly_barred: Optional[bool] = None,
) -> SectionResult:
    auth = ("Dhulabhai v. State of M.P., AIR 1969 SC 78; "
            "Most Rev. P.M.A. Metropolitan v. Moran Mar Marthoma, 1995 Supp (4) SCC 286")
    statute = "s.9, CPC 1908"
    if suit_of_civil_nature is None:
        ing = _ing("s9", "Civil court has jurisdiction (s.9)", Status.UNKNOWN, statute, Burden.COURT,
                   "Not stated whether the suit is of a civil nature.", auth)
    elif not suit_of_civil_nature:
        ing = _ing("s9", "Civil court has jurisdiction (s.9)", Status.FAIL, statute, Burden.COURT,
                   "s.9 confers jurisdiction only over suits of a civil nature; this is not one.", auth)
    elif cognizance_expressly_or_impliedly_barred is None:
        ing = _ing("s9", "Civil court has jurisdiction (s.9)", Status.UNKNOWN, statute, Burden.COURT,
                   "Suit is of a civil nature — need: is cognizance expressly or impliedly barred?", auth)
    elif cognizance_expressly_or_impliedly_barred:
        ing = _ing("s9", "Civil court has jurisdiction (s.9)", Status.FAIL, statute, Burden.COURT,
                   "Cognizance is expressly/impliedly barred — but ouster is never readily inferred, and the "
                   "burden of proving exclusion lies on the party asserting it.", auth,
                   cure="Plead the Dhulabhai exceptions: a civil court retains jurisdiction where the tribunal "
                        "acted ultra vires, breached fundamental judicial procedure, or the bar is unconstitutional.")
    else:
        ing = _ing("s9", "Civil court has jurisdiction (s.9)", Status.PASS, statute, Burden.COURT,
                   "A suit of civil nature is cognizable unless expressly or impliedly barred; exclusion is not "
                   "readily inferred.", auth)
    return _gate("Section 9, CPC 1908", [ing])


# ---------------------------------------------------------------------------
# Section 10 — res sub judice (stay of later suit)
# ---------------------------------------------------------------------------
def check_section_10_res_subjudice(
    prior_suit_pending: Optional[bool],
    same_matter_directly_and_substantially_in_issue: Optional[bool],
    same_parties: Optional[bool],
    is_order37_leave_stage: bool = False,
) -> SectionResult:
    auth = "Indian Bank v. Maharashtra State Coop. Marketing Federation Ltd, (1998) 5 SCC 69"
    statute = "s.10, CPC 1908"
    title = "No bar of res sub judice (s.10)"
    core = [prior_suit_pending, same_matter_directly_and_substantially_in_issue, same_parties]
    if any(c is None for c in core):
        ing = _ing("s10", title, Status.UNKNOWN, statute, Burden.COURT,
                   "Need: prior suit pending? same matter directly & substantially in issue? same parties?", auth)
    elif all(core):
        if is_order37_leave_stage:
            ing = _ing("s10", title, Status.PASS, statute, Burden.COURT,
                       "s.10 does not bar the leave stage of an Order 37 summary suit.", auth)
        else:
            ing = _ing("s10", title, Status.FAIL, statute, Burden.COURT,
                       "Trial of the later suit is barred (stayed) under s.10. NOTE: s.10 bars the TRIAL only — "
                       "not institution or interim orders.", auth,
                       cure="Seek stay/consolidation; institution and interim relief are not barred — only trial.")
    else:
        ing = _ing("s10", title, Status.PASS, statute, Burden.COURT,
                   "s.10 not attracted — the prior-suit / same-matter / same-parties conditions are not all met.",
                   auth)
    return _gate("Section 10, CPC 1908", [ing])


# ---------------------------------------------------------------------------
# Section 11 — res judicata (incl. constructive)
# ---------------------------------------------------------------------------
def check_section_11_res_judicata(
    former_suit_same_parties: Optional[bool],
    matter_directly_and_substantially_in_issue_in_former: Optional[bool],
    finally_decided_by_competent_court: Optional[bool],
    might_and_ought_to_have_been_raised: Optional[bool] = None,
) -> SectionResult:
    auth = ("Satyadhyan Ghosal v. Deorajin Debi, AIR 1960 SC 941; "
            "Direct Recruit Class II Engg. Officers' Assn v. State of Maharashtra, (1990) 2 SCC 715")
    statute = "s.11, CPC 1908"
    title = "No bar of res judicata (s.11)"
    if former_suit_same_parties is False or finally_decided_by_competent_court is False:
        ing = _ing("s11", title, Status.PASS, statute, Burden.COURT,
                   "s.11 not attracted on the facts given.", auth)
    elif former_suit_same_parties is None or finally_decided_by_competent_court is None:
        ing = _ing("s11", title, Status.UNKNOWN, statute, Burden.COURT,
                   "Need: same parties? finally decided by a competent court? matter in issue / might-and-ought?",
                   auth)
    elif matter_directly_and_substantially_in_issue_in_former:
        ing = _ing("s11", title, Status.FAIL, statute, Burden.COURT,
                   "Barred by res judicata — the matter was directly and substantially in issue and finally "
                   "decided between the same parties by a competent court; it cannot be re-agitated.", auth)
    elif might_and_ought_to_have_been_raised:
        ing = _ing("s11", title, Status.FAIL, statute, Burden.COURT,
                   "Barred by CONSTRUCTIVE res judicata — a matter that might and ought to have been raised in the "
                   "former proceeding is deemed to have been decided (Explanation IV).", auth)
    elif (matter_directly_and_substantially_in_issue_in_former is None
          or might_and_ought_to_have_been_raised is None):
        ing = _ing("s11", title, Status.UNKNOWN, statute, Burden.COURT,
                   "Need: was the matter directly and substantially in issue in the former suit, and/or might "
                   "and ought it to have been raised (Explanation IV)?", auth)
    else:
        ing = _ing("s11", title, Status.PASS, statute, Burden.COURT,
                   "s.11 not attracted on the facts given.", auth)
    return _gate("Section 11, CPC 1908", [ing])


# ---------------------------------------------------------------------------
# Sections 15–20 — place of suing
# ---------------------------------------------------------------------------
def check_place_of_suing(
    relates_to_immovable_property: Optional[bool],
    filed_where_property_situate: Optional[bool] = None,
) -> SectionResult:
    auth = "Harshad Chiman Lal Modi v. DLF Universal Ltd, (2005) 7 SCC 791"
    statute = "ss.15-20, CPC 1908 (s.16 for immovable property)"
    title = "Proper place of suing"
    if relates_to_immovable_property is None:
        ing = _ing("place", title, Status.UNKNOWN, statute, Burden.COURT,
                   "Not stated whether the suit relates to immovable property.", auth)
    elif relates_to_immovable_property:
        if filed_where_property_situate is None:
            ing = _ing("place", title, Status.UNKNOWN, statute, Burden.COURT,
                       "Need: is the suit filed where the property is situate?", auth)
        elif filed_where_property_situate:
            ing = _ing("place", title, Status.PASS, statute, Burden.COURT,
                       "Suit for immovable property filed where the property is situate (s.16).", auth)
        else:
            ing = _ing("place", title, Status.FAIL, statute, Burden.COURT,
                       "A suit relating to immovable property must be instituted where the property is situate "
                       "(s.16); such territorial jurisdiction cannot be conferred by consent.", auth,
                       cure="Institute in the court within whose local limits the property is situate; parties "
                            "cannot waive or confer s.16 jurisdiction by agreement.")
    else:
        ing = _ing("place", title, Status.PASS, statute, Burden.COURT,
                   "Not immovable-property — s.20 governs (defendant's residence / where the cause of action "
                   "arose); a jurisdiction clause only chooses among courts otherwise competent.", auth)
    return _gate("Place of suing (ss.15-20), CPC 1908", [ing])


# ---------------------------------------------------------------------------
# Section 80 — notice to government / public officer
# ---------------------------------------------------------------------------
def check_section_80_notice(
    suit_against_govt_or_public_officer: Optional[bool],
    valid_notice_served: Optional[bool] = None,
    leave_for_urgent_relief_obtained: Optional[bool] = None,
) -> SectionResult:
    auth = "State of A.P. v. Pioneer Builders, A.P., (2006) 12 SCC 119"
    statute = "s.80, CPC 1908"
    title = "s.80 notice satisfied"
    if suit_against_govt_or_public_officer is None:
        ing = _ing("s80", title, Status.UNKNOWN, statute, Burden.COMPLAINANT,
                   "Not stated whether the suit is against Government / a public officer.", auth)
    elif not suit_against_govt_or_public_officer:
        ing = _ing("s80", title, Status.PASS, statute, Burden.COMPLAINANT,
                   "s.80 not attracted — not a suit against Government / a public officer.", auth)
    elif valid_notice_served:
        ing = _ing("s80", title, Status.PASS, statute, Burden.COMPLAINANT,
                   "Valid s.80(1) notice served — the condition precedent is satisfied.", auth)
    elif leave_for_urgent_relief_obtained:
        ing = _ing("s80", title, Status.PASS, statute, Burden.COURT,
                   "Proceeding under the s.80(2) urgent-relief exception with leave of court. Note: no relief may "
                   "be granted without giving the Government a reasonable opportunity (proviso to s.80(2)).", auth)
    elif valid_notice_served is False and leave_for_urgent_relief_obtained is False:
        ing = _ing("s80", title, Status.FAIL, statute, Burden.COMPLAINANT,
                   "s.80(1) notice is a MANDATORY condition precedent to a suit against the Government / a public "
                   "officer; absent valid notice the suit is not maintainable.", auth,
                   cure="Serve a s.80(1) notice and wait two months, OR seek leave under s.80(2) for urgent relief.")
    else:
        ing = _ing("s80", title, Status.UNKNOWN, statute, Burden.COMPLAINANT,
                   "Suit is against Government / a public officer — need: was a valid s.80(1) notice served, or "
                   "was leave for urgent relief under s.80(2) obtained?", auth)
    return _gate("Section 80, CPC 1908", [ing])


# ---------------------------------------------------------------------------
# Order 39 Rules 1-2 — temporary injunction (the three-fold test)
# ---------------------------------------------------------------------------
def check_order_39_injunction(
    prima_facie_case: Optional[bool],
    irreparable_injury: Optional[bool],
    balance_of_convenience: Optional[bool],
) -> SectionResult:
    """All three are cumulative (Dalpat Kumar). MADE_OUT = injunction warranted."""
    auth = "Dalpat Kumar v. Prahlad Singh, (1992) 1 SCC 719"
    statute = "Order 39 Rules 1-2, CPC 1908"

    def limb(key, title, value, fail_reason):
        if value is None:
            return _ing(key, title, Status.UNKNOWN, statute, Burden.COMPLAINANT, f"Not stated: {title.lower()}.", auth)
        if value:
            return _ing(key, title, Status.PASS, statute, Burden.COMPLAINANT, f"{title} is established.", auth)
        return _ing(key, title, Status.FAIL, statute, Burden.COMPLAINANT, fail_reason, auth,
                    cure="All three limbs are cumulative; a prima facie case alone is insufficient.")

    ings = [
        limb("pf", "Prima facie case", prima_facie_case,
             "No prima facie (bona fide triable) case — injunction refused."),
        limb("ii", "Irreparable injury", irreparable_injury,
             "Injury is compensable in money — not 'irreparable'; injunction refused."),
        limb("bc", "Balance of convenience", balance_of_convenience,
             "Balance of convenience does not favour the applicant — injunction refused."),
    ]
    notes = [
        "The three conditions are cumulative; a prima facie case alone will not do (Dalpat Kumar).",
        "On appeal, the discretion is not re-exercised merely because another view is possible — interference "
        "only if the order is arbitrary / capricious / perverse (Wander Ltd v. Antox India (P) Ltd, 1990 Supp SCC 727).",
    ]
    return _gate("Order 39 Rules 1-2, CPC 1908", ings, notes)

"""CPC tranche-4 provisions — second appeal, revision, compromise, restitution.

Each check is deterministic and carries the VERIFIED Supreme Court landmark that governs
its interpretation (researched + citation-verified 2026-06-27, research-verify-then-encode).

Convention mirrors tranches 1-3: a check returns a SectionResult. For a GATE, MADE_OUT means
"the relief/step is available / not barred"; NOT_MADE_OUT means "barred / refused / defective".
"""
from __future__ import annotations

from typing import Optional

from ..types import Burden, SectionResult, Status
from .provisions import _gate, _ing


# ---------------------------------------------------------------------------
# Section 100 — second appeal (substantial question of law)
# ---------------------------------------------------------------------------
def check_section_100_second_appeal(
    substantial_question_of_law_involved: Optional[bool],
    challenge_is_only_to_concurrent_findings_of_fact: Optional[bool] = None,
) -> SectionResult:
    """MADE_OUT = a second appeal lies. A second appeal under s.100 lies ONLY on a substantial
    question of law; the High Court cannot reappreciate evidence or disturb concurrent findings
    of fact unless they are perverse / based on no evidence (Hero Vinoth)."""
    auth = "Hero Vinoth (Minor) v. Seshammal, (2006) 5 SCC 545"
    statute = "s.100, CPC 1908"
    title = "Second appeal lies (substantial question of law)"

    if substantial_question_of_law_involved is None:
        ing = _ing("s100", title, Status.UNKNOWN, statute, Burden.COMPLAINANT,
                   "Need: does the case involve a substantial question of law? (A second appeal lies on that ground alone.)", auth)
    elif substantial_question_of_law_involved:
        ing = _ing("s100", title, Status.PASS, statute, Burden.COMPLAINANT,
                   "A substantial question of law is involved — the second appeal is maintainable; the High Court must formulate that question and decide the appeal on it.", auth)
    elif challenge_is_only_to_concurrent_findings_of_fact:
        ing = _ing("s100", title, Status.FAIL, statute, Burden.COMPLAINANT,
                   "No second appeal — a challenge confined to concurrent findings of fact does not raise a substantial question of law; the High Court cannot reappreciate the evidence in a s.100 appeal.", auth,
                   cure="A finding of fact is open in second appeal only if it is perverse, based on no evidence, or arrived at by ignoring material evidence — frame the question in those terms, or no SQL arises.")
    else:
        ing = _ing("s100", title, Status.FAIL, statute, Burden.COMPLAINANT,
                   "No second appeal — no substantial question of law is made out; s.100 does not permit a second appeal on questions of fact.", auth,
                   cure="Identify a substantial question of law (one debatable, not previously settled, materially affecting the decision); 'substantial' need not mean 'of general importance' (Hero Vinoth).")
    notes = [
        "'Substantial' means having substance, real, of sound worth, important — but need not be a question of general importance (Hero Vinoth).",
        "Concurrent findings of fact are not to be disturbed in second appeal save where perverse / on no evidence; the High Court must formulate the substantial question of law (s.100(4)-(5)).",
    ]
    return _gate("Section 100, CPC 1908", [ing], notes)


# ---------------------------------------------------------------------------
# Section 115 — revision (post-2002 scope)
# ---------------------------------------------------------------------------
def check_section_115_revision(
    order_would_finally_dispose_the_proceeding: Optional[bool],
    jurisdictional_error_of_the_three_kinds: Optional[bool] = None,
) -> SectionResult:
    """MADE_OUT = a revision is maintainable. Post the 1999/2002 amendment, a revision lies only
    where the order, if it had been made in favour of the applicant, would have finally disposed
    of the suit or proceeding — interim orders are not revisable (Shiv Shakti)."""
    auth = "Shiv Shakti Coop. Housing Society v. Swaraj Developers, (2003) 6 SCC 659"
    statute = "s.115, CPC 1908 (as amended w.e.f. 1-7-2002)"
    title = "Revision maintainable under s.115"

    if order_would_finally_dispose_the_proceeding is None:
        ing = _ing("s115", title, Status.UNKNOWN, statute, Burden.COMPLAINANT,
                   "Need: would the order, if made in favour of the applicant, have finally disposed of the suit/proceeding?", auth)
    elif not order_would_finally_dispose_the_proceeding:
        ing = _ing("s115", title, Status.FAIL, statute, Burden.COMPLAINANT,
                   "Not maintainable — after the 2002 amendment a revision lies only if the order, made in the applicant's favour, would finally dispose of the suit/proceeding; an interim / non-final order is not revisable.", auth,
                   cure="Challenge an interim order through the appeal against the eventual decree (s.105), or, in a case of grave jurisdictional error, by a petition under Article 227 — not by s.115 revision.")
    elif jurisdictional_error_of_the_three_kinds is None:
        ing = _ing("s115", title, Status.UNKNOWN, statute, Burden.COMPLAINANT,
                   "The order would finally dispose of the proceeding — need: did the subordinate court exercise a jurisdiction not vested in it, fail to exercise one so vested, or act illegally / with material irregularity in the exercise of its jurisdiction?", auth)
    elif jurisdictional_error_of_the_three_kinds:
        ing = _ing("s115", title, Status.PASS, statute, Burden.COMPLAINANT,
                   "Maintainable — the order would finally dispose of the proceeding and the subordinate court committed a jurisdictional error of one of the three kinds in s.115(1)(a)-(c).", auth)
    else:
        ing = _ing("s115", title, Status.FAIL, statute, Burden.COMPLAINANT,
                   "Not maintainable — even a finally-disposing order is revisable only for a jurisdictional error; s.115 does not lie merely because the order is erroneous in law or fact.", auth,
                   cure="Show a jurisdictional error (not a mere error of law/fact); otherwise the remedy is appeal, not revision.")
    notes = [
        "The 2002 amendment narrowed s.115: the order must be one that would finally dispose of the suit/proceeding (Shiv Shakti).",
        "Revision corrects errors of jurisdiction, not errors of law or fact within jurisdiction; Article 227 supervisory jurisdiction is a distinct, residual route.",
    ]
    return _gate("Section 115, CPC 1908", [ing], notes)


# ---------------------------------------------------------------------------
# Order 23 Rule 3 — compromise of suit
# ---------------------------------------------------------------------------
def check_order_23_rule_3_compromise(
    agreement_lawful_not_void_or_voidable: Optional[bool],
    in_writing_and_signed_by_parties: Optional[bool] = None,
) -> SectionResult:
    """MADE_OUT = the compromise can be recorded and the suit disposed of accordingly. The court
    must be satisfied the agreement is 'lawful' (not void/voidable under the Contract Act) and,
    post-1976, in writing and signed by the parties (Banwari Lal)."""
    auth = "Banwari Lal v. Chando Devi, (1993) 1 SCC 581"
    statute = "Order 23 Rule 3, CPC 1908"
    title = "Compromise may be recorded"

    if agreement_lawful_not_void_or_voidable is False:
        ing = _ing("o23r3", title, Status.FAIL, statute, Burden.COURT,
                   "Not recordable — by the Explanation to Order 23 Rule 3, an agreement that is void or voidable under the Contract Act is NOT 'lawful'; the court must decide that question and decline to record it.", auth,
                   cure="Cure the vitiating factor (fraud, coercion, misrepresentation, mistake, unlawful object) or the compromise cannot be recorded; the court must apply its judicial mind to lawfulness, not record mechanically.")
    elif in_writing_and_signed_by_parties is False:
        ing = _ing("o23r3", title, Status.FAIL, statute, Burden.COURT,
                   "Not recordable — after the 1976 amendment the lawful agreement/compromise must be in writing and signed by the parties before it can be recorded under Order 23 Rule 3.", auth,
                   cure="Reduce the compromise to writing signed by the parties (or their authorised pleaders) before seeking to have it recorded.")
    elif agreement_lawful_not_void_or_voidable is None:
        ing = _ing("o23r3", title, Status.UNKNOWN, statute, Burden.COURT,
                   "Need: is the agreement/compromise lawful — i.e. NOT void or voidable under the Indian Contract Act?", auth)
    elif in_writing_and_signed_by_parties is None:
        ing = _ing("o23r3", title, Status.UNKNOWN, statute, Burden.COURT,
                   "The agreement is lawful — need: is it in writing and signed by the parties?", auth)
    else:
        ing = _ing("o23r3", title, Status.PASS, statute, Burden.COURT,
                   "Recordable — the agreement is lawful (not void/voidable) and in writing signed by the parties; the court may record the compromise and pass a decree in accordance with it.", auth)
    notes = [
        "The proviso + Explanation (1976 amendment) require the court to decide whether a lawful agreement has been arrived at; a void/voidable agreement is not 'lawful' (Banwari Lal).",
        "A party questioning the validity of the recorded compromise must do so before the same court (Order 23 Rule 3-A bars a separate suit).",
    ]
    return _gate("Order 23 Rule 3, CPC 1908", [ing], notes)


# ---------------------------------------------------------------------------
# Section 144 — restitution
# ---------------------------------------------------------------------------
def check_section_144_restitution(
    earlier_order_or_decree_varied_or_reversed: Optional[bool],
    party_received_benefit_under_that_order: Optional[bool] = None,
) -> SectionResult:
    """MADE_OUT = restitution is available. On the variation/reversal of a decree or order, the
    court places the parties in the position they would have occupied but for that order — a
    party who gained under an interim order must restore the benefit (South Eastern Coalfields)."""
    auth = "South Eastern Coalfields Ltd v. State of M.P., (2003) 8 SCC 648"
    statute = "s.144, CPC 1908"
    title = "Restitution available"

    if earlier_order_or_decree_varied_or_reversed is False:
        ing = _ing("s144", title, Status.FAIL, statute, Burden.COMPLAINANT,
                   "Not attracted — s.144 restitution presupposes a decree or order that has been varied or reversed; absent that, there is nothing to restore.", auth,
                   cure="Restitution lies once (and only once) the order conferring the benefit is set aside or modified.")
    elif party_received_benefit_under_that_order is False:
        ing = _ing("s144", title, Status.FAIL, statute, Burden.COMPLAINANT,
                   "Not attracted — the order has been reversed, but no benefit was received under it that calls for restoration.", auth,
                   cure="Identify the benefit (money, possession, mesne profits, interest) actually obtained under the reversed order.")
    elif earlier_order_or_decree_varied_or_reversed is None:
        ing = _ing("s144", title, Status.UNKNOWN, statute, Burden.COMPLAINANT,
                   "Need: has a decree or order, under which a benefit was received, since been varied or reversed?", auth)
    elif party_received_benefit_under_that_order is None:
        ing = _ing("s144", title, Status.UNKNOWN, statute, Burden.COMPLAINANT,
                   "The earlier order/decree was varied or reversed — need: did the party receive a benefit under that order?", auth)
    else:
        ing = _ing("s144", title, Status.PASS, statute, Burden.COMPLAINANT,
                   "Available — on the reversal/variation of the order the court shall, so far as may be, place the parties in the position they would have occupied but for it; the party who benefited must make restitution. Actus curiae neminem gravabit — no one shall suffer for an act of the court.", auth)
    notes = [
        "Restitution is the obligation to restore what one party gained under an order later set aside, with interest/mesne profits as appropriate (South Eastern Coalfields).",
        "It rests on the maxim actus curiae neminem gravabit and on the principle that no party may retain an unjust benefit derived from an interim order.",
    ]
    return _gate("Section 144, CPC 1908", [ing], notes)

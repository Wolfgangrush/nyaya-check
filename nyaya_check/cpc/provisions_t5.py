"""CPC tranche-5 provisions — receiver, additional evidence in appeal, material facts, interest.

Each check is deterministic and carries the VERIFIED governing authority for its interpretation
(researched + citation-verified 2026-06-27, research-verify-then-encode).

NOTE on authority hygiene: the receiver test (Order 40 Rule 1) is governed by the Madras High
Court's locus classicus (Krishnaswamy Chetty, the 'five Ps') — accurately attributed as a HIGH
COURT decision, not dressed up as a Supreme Court cite; the rest rest on SC landmarks.

Convention mirrors tranches 1-4: a check returns a SectionResult. For a GATE, MADE_OUT means
"the relief/step is available / not barred"; NOT_MADE_OUT means "barred / refused / defective".
"""
from __future__ import annotations

from typing import List, Optional

from ..types import Burden, IngredientResult, Status
from .provisions import _gate, _ing


# ---------------------------------------------------------------------------
# Order 40 Rule 1 — appointment of a receiver (the 'five Ps')
# ---------------------------------------------------------------------------
def check_order_40_rule_1_receiver(
    just_and_convenient: Optional[bool],
    strong_prima_facie_case: Optional[bool],
    real_danger_to_property: Optional[bool],
    no_less_drastic_remedy_adequate: Optional[bool] = None,
    applicant_conduct_fair: Optional[bool] = None,
) -> SectionResult:
    """MADE_OUT = a receiver may be appointed. Receivership is 'one of the harshest remedies' —
    the 'five Ps' (just-and-convenient, strong prima facie case, real danger, last resort, clean
    hands) must align (Krishnaswamy Chetty; Order 40 Rule 1's 'just and convenient' standard)."""
    auth = "Order 40 Rule 1, CPC 1908 ('just and convenient'); T. Krishnaswamy Chetty v. C. Thangavelu Chetty, AIR 1955 Mad 430 (the 'five Ps')"
    statute = "Order 40 Rule 1, CPC 1908"
    ings: List[IngredientResult] = []

    if just_and_convenient is None or strong_prima_facie_case is None or real_danger_to_property is None:
        ings.append(_ing("recv", "Receiver — five-Ps satisfied", Status.UNKNOWN, statute, Burden.COMPLAINANT,
                         "Need the core limbs: is it just and convenient; is there a strong prima facie case; is there real danger to the property?", auth))
        return _gate("Order 40 Rule 1, CPC 1908", ings)

    def limb(key, title, value, fail_reason, cure):
        if value:
            return _ing(key, title, Status.PASS, statute, Burden.COMPLAINANT, f"{title} — satisfied.", auth)
        return _ing(key, title, Status.FAIL, statute, Burden.COMPLAINANT, fail_reason, auth, cure=cure)

    ings.append(limb("just", "Just and convenient", just_and_convenient,
                     "Appointment is not shown to be 'just and convenient' — the statutory threshold of Order 40 Rule 1 is not met.",
                     "A receiver is appointed only where it is just and convenient; plead the equity that makes it so."))
    ings.append(limb("pf", "Strong prima facie case", strong_prima_facie_case,
                     "No strong prima facie case with a good chance of success — a receiver does not issue to prop up a weak or doubtful claim.",
                     "Establish a strong prima facie case (an excellent chance of succeeding), not a merely arguable one."))
    ings.append(limb("danger", "Real danger to the property", real_danger_to_property,
                     "No real danger / emergency demanding immediate action — receivership is not granted merely because possession is disputed.",
                     "Show concrete danger of waste, alienation or loss requiring immediate protection of the property."))
    if no_less_drastic_remedy_adequate is False:
        ings.append(_ing("lastresort", "No less drastic remedy adequate", Status.FAIL, statute, Burden.COMPLAINANT,
                         "A less drastic remedy (injunction, security, attachment) would adequately protect the property — receivership, the harshest remedy, is not warranted.", auth,
                         cure="Receivership is a last resort; if an injunction or security suffices, seek that instead."))
    elif no_less_drastic_remedy_adequate is True:
        ings.append(_ing("lastresort", "No less drastic remedy adequate", Status.PASS, statute, Burden.COMPLAINANT,
                         "No less drastic remedy would adequately protect the property.", auth))
    if applicant_conduct_fair is False:
        ings.append(_ing("clean", "Applicant's conduct fair (clean hands)", Status.FAIL, statute, Burden.COMPLAINANT,
                         "The applicant does not come with clean hands / has not acted fairly — an equitable, discretionary remedy is refused.", auth,
                         cure="Receivership is equitable; approach with clean hands and without delay or suppression."))
    elif applicant_conduct_fair is True:
        ings.append(_ing("clean", "Applicant's conduct fair (clean hands)", Status.PASS, statute, Burden.COMPLAINANT,
                         "The applicant has acted fairly and comes with clean hands.", auth))
    notes = [
        "Receivership is one of the harshest remedies and rests in the sound judicial discretion of the court (Krishnaswamy Chetty).",
        "The 'five Ps': appointment must be just and convenient; a strong prima facie case; real danger to the property; no less drastic remedy adequate; and the applicant's own fair conduct.",
    ]
    return _gate("Order 40 Rule 1, CPC 1908", ings, notes)


# ---------------------------------------------------------------------------
# Order 41 Rule 27 — additional evidence in appeal
# ---------------------------------------------------------------------------
def check_order_41_rule_27_additional_evidence(
    lower_court_wrongly_refused_the_evidence: Optional[bool] = None,
    could_not_be_produced_despite_due_diligence: Optional[bool] = None,
    appellate_court_requires_it_to_pronounce_judgment: Optional[bool] = None,
) -> SectionResult:
    """MADE_OUT = additional evidence may be admitted in appeal. Not a matter of right; allowed
    only within the Rule 27 grounds, sparingly, never to fill a party's own lacuna (Ibrahim Uddin)."""
    auth = "Union of India v. Ibrahim Uddin, (2012) 8 SCC 148"
    statute = "Order 41 Rule 27, CPC 1908"
    title = "Additional evidence admissible in appeal"
    grounds = [lower_court_wrongly_refused_the_evidence,
               could_not_be_produced_despite_due_diligence,
               appellate_court_requires_it_to_pronounce_judgment]

    if all(g is None for g in grounds):
        ing = _ing("o41r27", title, Status.UNKNOWN, statute, Burden.COMPLAINANT,
                   "Need a Rule 27 ground: (a) the lower court wrongly refused the evidence; (aa) it could not be produced despite due diligence; or (b) the appellate court itself requires it to pronounce judgment.", auth)
    elif any(g is True for g in grounds):
        ing = _ing("o41r27", title, Status.PASS, statute, Burden.COMPLAINANT,
                   "Admissible — a ground under Order 41 Rule 27 is made out (wrongful refusal below / due-diligence impossibility / the appellate court's own need to pronounce judgment). The discretion is judicial and exercised sparingly.", auth)
    else:
        ing = _ing("o41r27", title, Status.FAIL, statute, Burden.COMPLAINANT,
                   "Not admissible — none of the Rule 27 grounds is met. Parties have no right to lead additional evidence in appeal; it cannot be used to fill a lacuna or patch up a weak case, and does not apply where the record already permits a satisfactory judgment.", auth,
                   cure="Bring the application squarely within a Rule 27 ground; mere usefulness or oversight at trial is not enough.")
    notes = [
        "The appellate court should not ordinarily travel outside the record; Order 41 Rule 27 is an exception confined to its own grounds (Ibrahim Uddin).",
        "Additional evidence is not a matter of right, is used sparingly, and may not be allowed merely to enable a party to fill up a lacuna or improve a weak case.",
    ]
    return _gate("Order 41 Rule 27, CPC 1908", [ing], notes)


# ---------------------------------------------------------------------------
# Order 6 Rule 2 — material facts (vs particulars)
# ---------------------------------------------------------------------------
def check_order_6_rule_2_material_facts(
    all_material_facts_pleaded: Optional[bool],
    only_particulars_are_missing: Optional[bool] = None,
) -> SectionResult:
    """MADE_OUT = the pleading is sufficient in law (all material facts are stated). Omission of a
    material FACT is fatal and cannot be cured by particulars; missing particulars alone can be
    supplied (Udhav Singh)."""
    auth = "Udhav Singh v. Madhav Rao Scindia, (1977) 1 SCC 511"
    statute = "Order 6 Rule 2, CPC 1908"
    title = "Material facts sufficiently pleaded"

    if all_material_facts_pleaded is None:
        ing = _ing("o6r2", title, Status.UNKNOWN, statute, Burden.COMPLAINANT,
                   "Need: are all the material facts — the primary facts that must be proved to establish the cause of action / defence — pleaded?", auth)
    elif all_material_facts_pleaded:
        if only_particulars_are_missing:
            ing = _ing("o6r2", title, Status.PASS, statute, Burden.COMPLAINANT,
                       "Sufficient — the material facts are pleaded; only particulars (the details elaborating those facts) are wanting, and particulars can be supplied / ordered later.", auth)
        else:
            ing = _ing("o6r2", title, Status.PASS, statute, Burden.COMPLAINANT,
                       "Sufficient — every material fact necessary to establish the cause of action / defence is pleaded.", auth)
    else:
        ing = _ing("o6r2", title, Status.FAIL, statute, Burden.COMPLAINANT,
                   "Defective — a material fact is omitted. The omission of a single material fact leads to an incomplete cause of action and cannot be cured by supplying particulars (material facts and material particulars are distinct).", auth,
                   cure="Plead the missing material fact itself (by amendment if permissible); particulars cannot substitute for an un-pleaded material fact.")
    notes = [
        "Material facts = all the primary facts which must be proved at trial to establish a cause of action or defence; particulars merely elaborate them (Udhav Singh).",
        "Omission of a material fact is fatal; omission of a particular is curable — the distinction is decisive.",
    ]
    return _gate("Order 6 Rule 2, CPC 1908", [ing], notes)


# ---------------------------------------------------------------------------
# Section 34 — interest
# ---------------------------------------------------------------------------
def check_section_34_interest(
    principal_sum_adjudged: Optional[bool],
    future_interest_rate_exceeds_6pct: Optional[bool] = None,
    is_commercial_transaction: Optional[bool] = None,
) -> SectionResult:
    """MADE_OUT = interest may be awarded under s.34. Interest runs on the 'principal sum
    adjudged'; pendente-lite and future interest are discretionary, de hors the contract; future
    (post-decree) interest is capped at 6% p.a. except on commercial transactions (Central Bank
    of India v. Ravindra)."""
    auth = "Central Bank of India v. Ravindra, (2002) 1 SCC 367 (Constitution Bench)"
    statute = "s.34, CPC 1908"
    title = "Interest awardable under s.34"

    if principal_sum_adjudged is None:
        ing = _ing("s34", title, Status.UNKNOWN, statute, Burden.COURT,
                   "Need: is there a 'principal sum adjudged' (a money decree) on which s.34 interest can run?", auth)
    elif not principal_sum_adjudged:
        ing = _ing("s34", title, Status.FAIL, statute, Burden.COURT,
                   "Not attracted — s.34 interest runs only on the 'principal sum adjudged'; absent a money decree there is no s.34 basis for interest.", auth,
                   cure="s.34 applies to money decrees; for other claims, interest (if any) rests on the contract or the substantive law, not s.34.")
    elif future_interest_rate_exceeds_6pct and not is_commercial_transaction:
        ing = _ing("s34", title, Status.FAIL, statute, Burden.COURT,
                   "Future (post-decree) interest exceeds the statutory ceiling — for a non-commercial transaction, interest from the date of decree to payment may not exceed 6% p.a. under the proviso to s.34(1).", auth,
                   cure="Reduce future interest to the 6% p.a. ceiling, or establish that the liability arises out of a commercial transaction (to which the higher contractual/market rate proviso applies).")
    else:
        ing = _ing("s34", title, Status.PASS, statute, Burden.COURT,
                   "Awardable — interest may be granted on the principal sum adjudged. Pendente-lite and future interest are in the court's discretion (de hors the contract); future interest is within the 6% p.a. ceiling (or higher, on a commercial transaction).", auth)
    notes = [
        "s.34 recognises three interest periods: pre-suit (substantive law / contract), pendente lite, and post-decree/future — the last two are discretionary and de hors the contract (Central Bank of India v. Ravindra).",
        "Post-decree (future) interest is capped at 6% p.a., save where the liability arises out of a commercial transaction; penal interest cannot be capitalised.",
    ]
    return _gate("Section 34, CPC 1908", [ing], notes)

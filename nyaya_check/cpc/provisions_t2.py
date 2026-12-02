"""CPC tranche-2 provisions — pleadings, parties, written statement, first appeal, inherent powers.

Each check is deterministic and carries the VERIFIED Supreme Court landmark that governs
its interpretation (researched + citation-verified 2026-06-27, research-verify-then-encode).
The law, and the precedent that interprets it, live in code — not in a model.

Convention mirrors tranche 1: a check returns a SectionResult. For a GATE, MADE_OUT means
"the relief/step is available / not barred"; NOT_MADE_OUT means "barred / refused / defective".
"""
from __future__ import annotations

from typing import List, Optional

from ..types import Burden, IngredientResult, SectionResult, Status
from .provisions import _gate, _ing


# ---------------------------------------------------------------------------
# Order 6 Rule 17 — amendment of pleadings (the Revajeetu six-factor exercise)
# ---------------------------------------------------------------------------
def check_order_6_rule_17_amendment(
    imperative_for_adjudication: Optional[bool],
    bona_fide: Optional[bool],
    changes_nature_of_suit: Optional[bool],
    prejudice_compensable_in_costs: Optional[bool] = None,
    fresh_suit_would_be_time_barred: Optional[bool] = None,
    trial_already_commenced: bool = False,
    due_diligence_shown: Optional[bool] = None,
) -> SectionResult:
    """MADE_OUT = amendment ought to be allowed. The proviso (post-commencement) bites only
    when trial_already_commenced is True."""
    auth = "Revajeetu Builders & Developers v. Narayanaswamy & Sons, (2009) 10 SCC 84"
    statute = "Order 6 Rule 17, CPC 1908"
    ings: List[IngredientResult] = []

    # Factor 1 — imperative for proper & effective adjudication
    if imperative_for_adjudication is None:
        ings.append(_ing("imperative", "Amendment imperative for effective adjudication", Status.UNKNOWN,
                         statute, Burden.COMPLAINANT, "Not stated whether the amendment is necessary to decide the real controversy.", auth))
    elif imperative_for_adjudication:
        ings.append(_ing("imperative", "Amendment imperative for effective adjudication", Status.PASS,
                         statute, Burden.COMPLAINANT, "The amendment is necessary for the proper and effective adjudication of the real controversy.", auth))
    else:
        ings.append(_ing("imperative", "Amendment imperative for effective adjudication", Status.FAIL,
                         statute, Burden.COMPLAINANT, "Amendment is not necessary to determine the real question in controversy.", auth,
                         cure="Show the amendment is needed to decide the real matters in dispute (Revajeetu factor 1)."))

    # Factor 2 — bona fides
    if bona_fide is None:
        ings.append(_ing("bonafide", "Application is bona fide", Status.UNKNOWN, statute, Burden.COMPLAINANT,
                         "Not stated whether the amendment application is bona fide.", auth))
    elif bona_fide:
        ings.append(_ing("bonafide", "Application is bona fide", Status.PASS, statute, Burden.COMPLAINANT,
                         "The application is made in good faith.", auth))
    else:
        ings.append(_ing("bonafide", "Application is bona fide", Status.FAIL, statute, Burden.COMPLAINANT,
                         "A mala fide / dilatory amendment is refused.", auth,
                         cure="Amendment must be bona fide, not a device to delay or to overreach (Revajeetu factor 2)."))

    # Factor 3 — does NOT fundamentally change the nature/character of the suit
    if changes_nature_of_suit is None:
        ings.append(_ing("nature", "Does not change the nature of the suit", Status.UNKNOWN, statute, Burden.COURT,
                         "Not stated whether the amendment changes the fundamental character of the case.", auth))
    elif changes_nature_of_suit:
        ings.append(_ing("nature", "Does not change the nature of the suit", Status.FAIL, statute, Burden.COURT,
                         "An amendment that constitutionally/fundamentally changes the nature and character of the case is to be refused.", auth,
                         cure="Confine the amendment so it does not substitute a new cause of action or convert the suit into one of a different character (Revajeetu factor 5)."))
    else:
        ings.append(_ing("nature", "Does not change the nature of the suit", Status.PASS, statute, Burden.COURT,
                         "The amendment does not alter the fundamental nature and character of the suit.", auth))

    # Factor 4 — prejudice compensable in costs (optional limb; only fails if expressly non-compensable)
    if prejudice_compensable_in_costs is False:
        ings.append(_ing("prejudice", "Prejudice can be compensated in costs", Status.FAIL, statute, Burden.COURT,
                         "The amendment causes prejudice to the other side that cannot be adequately compensated in money.", auth,
                         cure="Where prejudice is compensable, courts lean toward allowing on terms as to costs; if not compensable, amendment is refused (Revajeetu factor 3)."))
    elif prejudice_compensable_in_costs is True:
        ings.append(_ing("prejudice", "Prejudice can be compensated in costs", Status.PASS, statute, Burden.COURT,
                         "Any prejudice to the opposite party is compensable in costs.", auth))

    # Factor 5 — limitation: as a general rule refuse if a fresh suit on the amended claim would be time-barred
    if fresh_suit_would_be_time_barred is True:
        ings.append(_ing("limitation", "Amended claim not time-barred", Status.FAIL, statute, Burden.COURT,
                         "As a general rule the court declines an amendment if a fresh suit on the amended claim would be barred by limitation on the date of the application.", auth,
                         cure="This is a general rule, not absolute — relation-back and the justice of the case may still permit it; plead why limitation should not defeat the amendment (Revajeetu factor 6)."))
    elif fresh_suit_would_be_time_barred is False:
        ings.append(_ing("limitation", "Amended claim not time-barred", Status.PASS, statute, Burden.COURT,
                         "A fresh suit on the amended claim would not be time-barred.", auth))

    # Proviso — post-commencement amendments require due diligence
    if trial_already_commenced:
        if due_diligence_shown is None:
            ings.append(_ing("proviso", "Proviso due-diligence (post-commencement)", Status.UNKNOWN, statute, Burden.COMPLAINANT,
                             "Trial has commenced — need: could the matter not have been raised before trial began despite due diligence?", auth))
        elif due_diligence_shown:
            ings.append(_ing("proviso", "Proviso due-diligence (post-commencement)", Status.PASS, statute, Burden.COMPLAINANT,
                             "After the commencement of trial the amendment is permitted only on a finding that, in spite of due diligence, the party could not have raised the matter before trial began — that finding is available here.", auth))
        else:
            ings.append(_ing("proviso", "Proviso due-diligence (post-commencement)", Status.FAIL, statute, Burden.COMPLAINANT,
                             "The Order 6 Rule 17 proviso bars amendment after trial has commenced unless the party shows that, with due diligence, the matter could not have been raised earlier.", auth,
                             cure="Plead and prove the due-diligence bar of the proviso; without it, a post-commencement amendment is not allowed."))

    notes = [
        "Deciding an Order 6 Rule 17 application is a serious judicial exercise; the power is wide but guided by the Revajeetu factors.",
        "The proviso (inserted by the 2002 Amendment) bars amendments after trial has commenced absent a due-diligence finding — point-in-time aware (ties to KAAL-VIDHI).",
    ]
    return _gate("Order 6 Rule 17, CPC 1908", ings, notes)


# ---------------------------------------------------------------------------
# Order 1 Rule 10 — necessary / proper party
# ---------------------------------------------------------------------------
def check_order_1_rule_10_party(
    is_necessary_party: Optional[bool],
    is_proper_party: Optional[bool] = None,
) -> SectionResult:
    """MADE_OUT = the person is rightly joined (necessary OR proper). A person who may acquire a
    right only after the suit is decided is neither (MIAL)."""
    auth = "Mumbai International Airport (P) Ltd v. Regency Convention Centre & Hotels (P) Ltd, (2010) 7 SCC 417"
    statute = "Order 1 Rule 10(2), CPC 1908"
    title = "Necessary or proper party"
    if is_necessary_party:
        ing = _ing("party", title, Status.PASS, statute, Burden.COURT,
                   "Necessary party — there must be a right to some relief against the person, and no effective decree can be passed in their absence; impleadment is required.", auth)
    elif is_proper_party:
        ing = _ing("party", title, Status.PASS, statute, Burden.COURT,
                   "Proper party — though no relief is claimed against them, their presence is necessary to completely and effectually adjudicate the questions in the suit; impleadment is permissible.", auth)
    elif is_necessary_party is False and is_proper_party is False:
        ing = _ing("party", title, Status.FAIL, statute, Burden.COURT,
                   "Neither a necessary nor a proper party — a person who is likely to secure a right/interest only after the suit is decided against the plaintiff is not entitled to be impleaded.", auth,
                   cure="Show either a right to relief against the person (necessary) or that their presence is needed to completely adjudicate the existing controversy (proper); a mere commercial/contingent interest is not enough.")
    else:
        ing = _ing("party", title, Status.UNKNOWN, statute, Burden.COURT,
                   "Need: is the person a necessary party (no effective decree without them) or a proper party (presence needed to completely and effectually adjudicate)?", auth)
    notes = [
        "A plaintiff is dominus litis and cannot be compelled to add a party against whom no relief is sought, save where the person is a necessary party (MIAL).",
    ]
    return _gate("Order 1 Rule 10, CPC 1908", [ing], notes)


# ---------------------------------------------------------------------------
# Order 2 Rule 2 — splitting of claims / omission to sue for a relief
# ---------------------------------------------------------------------------
def check_order_2_rule_2_splitting(
    later_suit_same_cause_of_action: Optional[bool],
    relief_omitted_in_former: Optional[bool] = None,
    leave_of_court_obtained: Optional[bool] = None,
) -> SectionResult:
    """MADE_OUT = the later suit is NOT barred by Order 2 Rule 2."""
    auth = ("Virgo Industries (Eng.) (P) Ltd v. Venturetech Solutions (P) Ltd, (2013) 1 SCC 625; "
            "Gurbux Singh v. Bhooralal, AIR 1964 SC 1810")
    statute = "Order 2 Rule 2, CPC 1908"
    title = "Not barred by Order 2 Rule 2"
    if later_suit_same_cause_of_action is None:
        ing = _ing("o2r2", title, Status.UNKNOWN, statute, Burden.ACCUSED,
                   "Need: is the cause of action in the later suit the same as in the former suit?", auth)
    elif not later_suit_same_cause_of_action:
        ing = _ing("o2r2", title, Status.PASS, statute, Burden.ACCUSED,
                   "The cardinal requirement of Order 2 Rule 2 — same cause of action in both suits — is not met; the bar does not apply.", auth)
    elif relief_omitted_in_former is None:
        ing = _ing("o2r2", title, Status.UNKNOWN, statute, Burden.ACCUSED,
                   "Same cause of action — need: was the relief now sued upon omitted in the former suit?", auth)
    elif not relief_omitted_in_former:
        ing = _ing("o2r2", title, Status.PASS, statute, Burden.ACCUSED,
                   "Not barred — no relief was omitted in the former suit.", auth)
    elif leave_of_court_obtained is None:
        ing = _ing("o2r2", title, Status.UNKNOWN, statute, Burden.ACCUSED,
                   "Relief was omitted in the former suit on the same cause of action — need: was leave of the court under Order 2 Rule 2(3) obtained?", auth)
    elif leave_of_court_obtained:
        ing = _ing("o2r2", title, Status.PASS, statute, Burden.ACCUSED,
                   "Not barred — leave of the court under Order 2 Rule 2(3) was obtained for the relief now sued upon.", auth)
    else:
        ing = _ing("o2r2", title, Status.FAIL, statute, Burden.ACCUSED,
                   "Barred — a person entitled to several reliefs on the same cause of action who omits (without the leave of the court) to sue for a relief shall not afterwards sue for the relief so omitted.", auth,
                   cure="The bar is absolute once same-cause-of-action + omission-without-leave are shown; relief lies only if leave under Order 2 Rule 2(3) had been obtained in the former suit. (A defendant pleading the bar must produce the former plaint — Gurbux Singh.)")
    notes = [
        "Order 2 Rule 2 prevents multiplicity of suits on the same cause of action; the burden of proving the bar is on the defendant, who must also produce the former plaint (Gurbux Singh).",
    ]
    return _gate("Order 2 Rule 2, CPC 1908", [ing], notes)


# ---------------------------------------------------------------------------
# Order 8 Rule 1 — written statement timeline (commercial vs ordinary split)
# ---------------------------------------------------------------------------
def check_order_8_rule_1_written_statement(
    is_commercial_suit: Optional[bool],
    days_since_summons_service: Optional[int],
    exceptional_grounds_for_delay: Optional[bool] = None,
) -> SectionResult:
    """MADE_OUT = the written statement can be taken on record. The commercial/ordinary split is
    the heart of this check (SCG Contracts vs Kailash v. Nanhku)."""
    statute = "Order 8 Rule 1 (with Order 8 Rule 10), CPC 1908"
    title = "Written statement may be taken on record"
    auth_comm = "SCG Contracts (India) (P) Ltd v. K.S. Chamankar Infrastructure (P) Ltd, (2019) 12 SCC 210"
    auth_ord = "Kailash v. Nanhku, (2005) 4 SCC 480; Salem Advocate Bar Assn (II) v. Union of India, (2005) 6 SCC 344"

    if is_commercial_suit is None or days_since_summons_service is None:
        ing = _ing("o8r1", title, Status.UNKNOWN, statute, Burden.ACCUSED,
                   "Need: is this a commercial suit (Commercial Courts Act 2015), and how many days since service of summons?",
                   f"{auth_comm} / {auth_ord}")
    elif is_commercial_suit:
        # Commercial: 120 days is mandatory and non-extendable; beyond it the right is forfeited.
        if days_since_summons_service > 120:
            ing = _ing("o8r1", title, Status.FAIL, statute, Burden.ACCUSED,
                       f"Commercial suit, {days_since_summons_service} days since service — beyond 120 days the defendant forfeits the right to file the written statement and the court shall not take it on record. The 120-day limit is mandatory and non-extendable; s.151 cannot be used to override it.",
                       auth_comm,
                       cure="No cure — the commercial 120-day bar is mandatory (SCG Contracts). The defence is confined to what can be done without a written statement (e.g. cross-examination / arguments on the plaintiff's own case).")
        elif days_since_summons_service > 30:
            ing = _ing("o8r1", title, Status.PASS, statute, Burden.ACCUSED,
                       f"Commercial suit, {days_since_summons_service} days — within the 120-day outer limit but beyond 30 days, so the written statement may be filed only on recording reasons and (where the court so directs) costs.",
                       auth_comm)
        else:
            ing = _ing("o8r1", title, Status.PASS, statute, Burden.ACCUSED,
                       f"Commercial suit, {days_since_summons_service} days — within 30 days; the written statement is in time.", auth_comm)
    else:
        # Ordinary: 90 days is directory; delay condonable in exceptional cases.
        if days_since_summons_service > 90:
            if exceptional_grounds_for_delay:
                ing = _ing("o8r1", title, Status.PASS, statute, Burden.ACCUSED,
                           f"Ordinary suit, {days_since_summons_service} days — the 90-day period is directory, not mandatory; on exceptional grounds the delay may be condoned and the written statement taken on record (on terms/costs).",
                           auth_ord)
            elif exceptional_grounds_for_delay is None:
                ing = _ing("o8r1", title, Status.UNKNOWN, statute, Burden.ACCUSED,
                           f"Ordinary suit, {days_since_summons_service} days — beyond 90 days. The limit is directory; need: are there exceptional grounds (delay beyond the defendant's control, grave injustice if refused) to condone?",
                           auth_ord)
            else:
                ing = _ing("o8r1", title, Status.FAIL, statute, Burden.ACCUSED,
                           f"Ordinary suit, {days_since_summons_service} days — though the 90-day limit is directory, extension is not granted routinely or merely for the asking; absent recorded exceptional reasons the written statement is not taken on record.",
                           auth_ord,
                           cure="Place on record the exceptional cause for delay (beyond the defendant's control) and the injustice that refusal would cause; the court must record reasons (Kailash v. Nanhku).")
        else:
            ing = _ing("o8r1", title, Status.PASS, statute, Burden.ACCUSED,
                       f"Ordinary suit, {days_since_summons_service} days — within 90 days; the written statement is in time.", auth_ord)
    notes = [
        "The split is decisive: in COMMERCIAL suits the 120-day limit is MANDATORY and non-extendable (SCG Contracts); in ORDINARY suits the 90-day limit is DIRECTORY and condonable in exceptional cases (Kailash v. Nanhku).",
        "Point-in-time aware: the mandatory commercial regime flows from the Commercial Courts Act 2015 amendments — applies only to commercial disputes of the specified value.",
    ]
    return _gate("Order 8 Rule 1, CPC 1908", [ing], notes)


# ---------------------------------------------------------------------------
# Section 96 / Order 41 — first appeal
# ---------------------------------------------------------------------------
def check_first_appeal_section_96(
    decree_is_appealable: Optional[bool],
    is_consent_decree: Optional[bool] = None,
    below_small_cause_pecuniary_limit: Optional[bool] = None,
    question_of_law: Optional[bool] = None,
) -> SectionResult:
    """MADE_OUT = a first appeal under s.96 lies. The bars are s.96(3) consent decree and
    s.96(4) small-cause suits below the pecuniary limit (except on a question of law)."""
    auth = "Santosh Hazari v. Purushottam Tiwari (Dead) by LRs, (2001) 3 SCC 179"
    statute = "s.96 read with Order 41, CPC 1908"
    title = "First appeal lies under s.96"
    if decree_is_appealable is None:
        ing = _ing("s96", title, Status.UNKNOWN, statute, Burden.COMPLAINANT,
                   "Not stated whether the decision is a decree from which a first appeal lies.", auth)
    elif not decree_is_appealable:
        ing = _ing("s96", title, Status.FAIL, statute, Burden.COMPLAINANT,
                   "No appealable decree — a first appeal under s.96 lies only against a decree passed by a court exercising original jurisdiction.", auth,
                   cure="Identify an appealable decree, or pursue the correct remedy (e.g. Order 43 appeal from order, or revision under s.115).")
    elif is_consent_decree:
        ing = _ing("s96", title, Status.FAIL, statute, Burden.COMPLAINANT,
                   "Barred by s.96(3) — no appeal lies from a decree passed by the court with the consent of parties.", auth,
                   cure="A consent decree is not appealable; the remedy is to challenge the compromise itself (Order 23 Rule 3 proviso).")
    elif below_small_cause_pecuniary_limit:
        if question_of_law is None:
            ing = _ing("s96", title, Status.UNKNOWN, statute, Burden.COMPLAINANT,
                       "Decree is in a suit of small-cause nature below the s.96(4) pecuniary limit — need: does the appeal raise a question of law?", auth)
        elif question_of_law:
            ing = _ing("s96", title, Status.PASS, statute, Burden.COMPLAINANT,
                       "Appeal lies on a question of law — within the s.96(4) exception for small-cause suits below the pecuniary limit.", auth)
        else:
            ing = _ing("s96", title, Status.FAIL, statute, Burden.COMPLAINANT,
                       "Barred by s.96(4) — no appeal (except on a question of law) lies from a decree in a suit of small-cause nature below the prescribed pecuniary value.", auth,
                       cure="Confine the appeal to a question of law, within the s.96(4) limit.")
    else:
        ing = _ing("s96", title, Status.PASS, statute, Burden.COMPLAINANT,
                   "A first appeal lies — it is a valuable right and the whole case is open for rehearing on both fact and law.", auth)
    notes = [
        "First appeal is a valuable right; unless restricted by law the whole case is open for rehearing on both questions of fact and law (Santosh Hazari).",
        "The first appellate court MUST set out the points for determination, record its own reasons, and deal with the trial court's findings (Order 41 Rule 31; Santosh Hazari) — a judgment that fails to do so is liable to be set aside.",
    ]
    return _gate("Section 96 / Order 41, CPC 1908", [ing], notes)


# ---------------------------------------------------------------------------
# Section 151 — inherent powers of the court
# ---------------------------------------------------------------------------
def check_section_151_inherent_powers(
    express_provision_covers_the_matter: Optional[bool],
    needed_for_ends_of_justice_or_to_prevent_abuse: Optional[bool] = None,
    bona_fide_not_routine: Optional[bool] = None,
) -> SectionResult:
    """MADE_OUT = inherent power under s.151 is available. It cannot be invoked where an express
    provision governs, and is not to be used routinely (K.K. Velusamy)."""
    auth = "K.K. Velusamy v. N. Palanisamy, (2011) 11 SCC 275"
    statute = "s.151, CPC 1908"
    title = "Inherent power under s.151 available"
    if express_provision_covers_the_matter is None:
        ing = _ing("s151", title, Status.UNKNOWN, statute, Burden.COMPLAINANT,
                   "Need: does an express provision of the Code already govern the matter?", auth)
    elif express_provision_covers_the_matter:
        ing = _ing("s151", title, Status.FAIL, statute, Burden.COMPLAINANT,
                   "Inherent power cannot be invoked — where the Code contains an express provision covering the matter, s.151 does not apply and the court must act under that provision; inherent power cannot override an express bar.", auth,
                   cure="Proceed under the specific provision that governs (s.151 fills gaps; it does not displace express provisions — see also SCG Contracts on the 120-day bar).")
    elif needed_for_ends_of_justice_or_to_prevent_abuse is False:
        ing = _ing("s151", title, Status.FAIL, statute, Burden.COMPLAINANT,
                   "s.151 is invoked only to secure the ends of justice or to prevent abuse of the process of the court; neither is shown.", auth,
                   cure="Demonstrate that the order is necessary for the ends of justice or to prevent an abuse of process.")
    elif bona_fide_not_routine is False:
        ing = _ing("s151", title, Status.FAIL, statute, Burden.COMPLAINANT,
                   "Inherent power is not to be exercised routinely or merely for the asking; a routine/mala fide invocation (e.g. to delay or to fill an evidentiary lapse without cause) is refused.", auth,
                   cure="Show the application is bona fide and not a device to protract the trial; the power is used sparingly, subject to its limitations (K.K. Velusamy).")
    elif needed_for_ends_of_justice_or_to_prevent_abuse and bona_fide_not_routine:
        ing = _ing("s151", title, Status.PASS, statute, Burden.COMPLAINANT,
                   "No express provision covers the matter and the order is needed to secure the ends of justice / prevent abuse of process — inherent power may be exercised, subject to its limitations.", auth)
    else:
        ing = _ing("s151", title, Status.UNKNOWN, statute, Burden.COMPLAINANT,
                   "No express provision governs — need: is the order necessary for the ends of justice or to prevent abuse of process, and is the application bona fide (not routine)?", auth)
    notes = [
        "Inherent power saves what is necessary for the ends of justice or to prevent abuse of process; it does not confer a new jurisdiction and cannot override an express provision (K.K. Velusamy).",
        "It may, in appropriate cases and subject to its limitations, be invoked to reopen evidence or recall a witness — but never routinely, as that would defeat the trial-expediting amendments.",
    ]
    return _gate("Section 151, CPC 1908", [ing], notes)

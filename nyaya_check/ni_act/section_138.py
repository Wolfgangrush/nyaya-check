"""Section 138 NI Act 1881 — dishonour of cheque. First substantive module.

The six substantive ingredients live here; the PROCEDURE and EVIDENCE limbs are
delegated to the kernel (bnss + bsa), demonstrating the kernel/module split.

Ingredient map (K. Bhaskaran v. Sankaran Vaidhyan Balan, (1999) 7 SCC 510):
  1 legally enforceable debt           s.138 + s.139 presumption (Rangappa)
  2 cheque drawn by accused for it     s.138
  3 presented within validity          s.138 proviso (a)
  4 returned unpaid (funds reason)     s.138
  5 written demand within 30 days      s.138 proviso (b)
  6 drawer fails to pay within 15 days s.138 proviso (c)
  + limitation / locus  -> bnss kernel  (s.142)
  + service of notice   -> bsa kernel
"""
from __future__ import annotations

from datetime import timedelta

from ..core import bnss, bsa
from ..types import Burden, IngredientResult, SectionResult, Status, Verdict
from .._util import add_months, days_between
from .facts import Section138Facts

FUNDS_REASONS = {"insufficient_funds", "funds_insufficient", "exceeds_arrangement"}
CASELAW_COVERED = {"account_closed", "stop_payment", "signature_mismatch", "refer_to_drawer"}


def _ing(key, title, status, statute, burden, reason, authority=None, cure=None):
    return IngredientResult(key, title, status, statute, burden, reason, authority, cure)


def _i1_debt(f: Section138Facts) -> IngredientResult:
    auth = "Rangappa v. Sri Mohan, (2010) 11 SCC 441"
    if f.legally_enforceable_debt is None:
        return _ing("debt", "Legally enforceable debt or liability", Status.UNKNOWN,
                    "s.138 Explanation, NI Act 1881", Burden.COMPLAINANT,
                    "Whether a legally enforceable debt/liability existed is not stated.", auth)
    if f.legally_enforceable_debt:
        return _ing("debt", "Legally enforceable debt or liability", Status.PASS,
                    "s.138 Explanation; s.139, NI Act 1881", Burden.ACCUSED,
                    "A legally enforceable debt/liability is asserted; once cheque issuance is admitted, "
                    "s.139 presumes the cheque was for its discharge — the accused must rebut.", auth)
    return _ing("debt", "Legally enforceable debt or liability", Status.FAIL,
                "s.138, NI Act 1881", Burden.COMPLAINANT,
                "No legally enforceable debt/liability — s.138 is not attracted (e.g. gift, security not due, "
                "or a debt unenforceable in law).", auth,
                cure="A cheque for a time-barred debt CAN be enforceable if backed by a written promise "
                     "(s.25(3) Contract Act) — reassess. Otherwise s.138 does not lie; consider a civil suit.")


def _i2_cheque(f: Section138Facts) -> IngredientResult:
    if f.cheque_amount is not None and f.cheque_amount <= 0:
        return _ing("cheque", "Cheque drawn by accused to discharge the debt", Status.FAIL,
                    "s.138, NI Act 1881", Burden.COMPLAINANT,
                    f"Cheque amount ({f.cheque_amount}) must be positive — a s.138 cheque must be for a "
                    f"sum of money greater than zero.",
                    cure="Verify and supply the actual positive cheque amount.")
    if f.cheque_drawn_by_accused is None or f.cheque_for_discharge_of_debt is None:
        return _ing("cheque", "Cheque drawn by accused to discharge the debt", Status.UNKNOWN,
                    "s.138, NI Act 1881", Burden.COMPLAINANT,
                    "Not stated whether the accused drew the cheque to discharge the debt.")
    if f.cheque_drawn_by_accused and f.cheque_for_discharge_of_debt:
        return _ing("cheque", "Cheque drawn by accused to discharge the debt", Status.PASS,
                    "s.138, NI Act 1881", Burden.COMPLAINANT,
                    "The accused drew the cheque on his account to discharge the debt/liability.")
    return _ing("cheque", "Cheque drawn by accused to discharge the debt", Status.FAIL,
                "s.138, NI Act 1881", Burden.COMPLAINANT,
                "The cheque was not drawn by the accused on his own account to discharge the debt — s.138 "
                "fastens only on the drawer of the account.",
                cure="Confirm the drawer and the account; a cheque drawn by a third party / on another's "
                     "account will not sustain s.138 against this accused.")


def _i3_presentation(f: Section138Facts) -> IngredientResult:
    statute = "s.138 proviso (a), NI Act 1881"
    if f.cheque_date is None or f.presentation_date is None:
        return _ing("presentation", "Presented within the cheque's validity", Status.UNKNOWN,
                    statute, Burden.COMPLAINANT, "Cheque date or presentation date not supplied.")
    if f.presentation_date < f.cheque_date:
        return _ing("presentation", "Presented within the cheque's validity", Status.FAIL,
                    statute, Burden.COMPLAINANT,
                    f"Presentation date ({f.presentation_date.isoformat()}) predates the cheque date "
                    f"({f.cheque_date.isoformat()}) — a cheque cannot be validly presented before the date it bears.",
                    cure="Verify the cheque date and presentation date; a post-dated cheque is payable only "
                         "on or after the date written on it.")
    validity_end = add_months(f.cheque_date, f.cheque_validity_months)
    if f.presentation_date <= validity_end:
        return _ing("presentation", "Presented within the cheque's validity", Status.PASS,
                    statute, Burden.COMPLAINANT,
                    f"Presented on {f.presentation_date.isoformat()}, within the "
                    f"{f.cheque_validity_months}-month validity (expires {validity_end.isoformat()}).")
    return _ing("presentation", "Presented within the cheque's validity", Status.FAIL,
                statute, Burden.COMPLAINANT,
                f"Presented on {f.presentation_date.isoformat()}, after the cheque's "
                f"{f.cheque_validity_months}-month validity (expired {validity_end.isoformat()}); a stale "
                f"cheque cannot found a s.138 case.",
                cure="Obtain a fresh cheque from the drawer for the same liability and present it within its "
                     "validity; on dishonour a fresh cause of action arises (MSR Leathers).")


def _i4_dishonour(f: Section138Facts) -> IngredientResult:
    statute = "s.138, NI Act 1881"
    if f.dishonoured is None:
        return _ing("dishonour", "Cheque returned unpaid for a funds reason", Status.UNKNOWN,
                    statute, Burden.COMPLAINANT, "Not stated whether the cheque was dishonoured.")
    if not f.dishonoured:
        return _ing("dishonour", "Cheque returned unpaid for a funds reason", Status.FAIL,
                    statute, Burden.COMPLAINANT,
                    "The cheque was honoured/paid — no s.138 offence arises.")
    reason = (f.dishonour_reason or "").strip().lower()
    if reason == "":
        return _ing("dishonour", "Cheque returned unpaid for a funds reason", Status.UNKNOWN,
                    statute, Burden.COMPLAINANT,
                    "Dishonour is stated but the bank's reason is not — supply the return-memo reason.")
    if reason in FUNDS_REASONS:
        return _ing("dishonour", "Cheque returned unpaid for a funds reason", Status.PASS,
                    statute, Burden.COMPLAINANT,
                    f"Returned unpaid for '{reason}', a funds/arrangement reason squarely within s.138.")
    if reason in CASELAW_COVERED:
        return _ing("dishonour", "Cheque returned unpaid for a funds reason", Status.PASS,
                    statute, Burden.COMPLAINANT,
                    f"Returned for '{reason}'. Such returns attract s.138 where done to defeat the liability.",
                    authority="Laxmi Dyechem v. State of Gujarat, (2012) 13 SCC 375; "
                              "NEPC Micon Ltd v. Magma Leasing Ltd, (1999) 4 SCC 253")
    return _ing("dishonour", "Cheque returned unpaid for a funds reason", Status.UNKNOWN,
                statute, Burden.COMPLAINANT,
                f"Return reason '{reason}' — verify it relates to insufficiency of funds/arrangement; some "
                f"purely technical returns (e.g. image not clear) do not attract s.138.")


def _i5_notice(f: Section138Facts) -> IngredientResult:
    statute = "s.138 proviso (b), NI Act 1881"
    auth = "Econ Antri Ltd v. Rom Industries Ltd, (2014) 11 SCC 769 (counting of the 30 days)"
    repress_cure = ("If the cheque is still within its 3-month validity, re-present it; a fresh dishonour "
                    "starts a fresh 30-day notice window and a fresh cause of action "
                    "(MSR Leathers v. S. Palaniappan, (2013) 1 SCC 177).")
    if f.notice_sent is None:
        return _ing("notice", "Written demand within 30 days of dishonour-intimation", Status.UNKNOWN,
                    statute, Burden.COMPLAINANT, "Not stated whether a demand notice was issued.", auth)
    if not f.notice_sent:
        return _ing("notice", "Written demand within 30 days of dishonour-intimation", Status.FAIL,
                    statute, Burden.COMPLAINANT, "No demand notice was issued (proviso (b)).", auth,
                    cure=repress_cure)
    if f.dishonour_info_date is None or f.notice_date is None:
        return _ing("notice", "Written demand within 30 days of dishonour-intimation", Status.UNKNOWN,
                    statute, Burden.COMPLAINANT,
                    "Date of dishonour-intimation or notice date not supplied.", auth)
    gap = days_between(f.dishonour_info_date, f.notice_date)
    if gap < 0:
        return _ing("notice", "Written demand within 30 days of dishonour-intimation", Status.FAIL,
                    statute, Burden.COMPLAINANT,
                    "The notice predates the dishonour-intimation — recheck the dates.", auth)
    if f.notice_in_writing is False:
        return _ing("notice", "Written demand within 30 days of dishonour-intimation", Status.FAIL,
                    statute, Burden.COMPLAINANT, "The demand must be in writing.", auth,
                    cure="Issue a written demand notice.")
    if f.notice_demanded_cheque_amount is False:
        return _ing("notice", "Written demand within 30 days of dishonour-intimation", Status.FAIL,
                    statute, Burden.COMPLAINANT,
                    "The notice must demand the cheque amount specifically.", auth,
                    cure="Reissue the notice demanding the exact cheque sum.")
    if gap > 30:
        return _ing("notice", "Written demand within 30 days of dishonour-intimation", Status.FAIL,
                    statute, Burden.COMPLAINANT,
                    f"Notice issued {gap} days after intimation — beyond the 30-day limit (proviso (b)).",
                    auth, cure=repress_cure)
    if f.notice_in_writing is None:
        return _ing("notice", "Written demand within 30 days of dishonour-intimation", Status.UNKNOWN,
                    statute, Burden.COMPLAINANT,
                    "Not stated whether the demand notice was in writing.", auth)
    if f.notice_demanded_cheque_amount is None:
        return _ing("notice", "Written demand within 30 days of dishonour-intimation", Status.UNKNOWN,
                    statute, Burden.COMPLAINANT,
                    "Not stated whether the demand notice demanded the cheque amount specifically.", auth)
    return _ing("notice", "Written demand within 30 days of dishonour-intimation", Status.PASS,
                statute, Burden.COMPLAINANT,
                f"Notice issued {gap} day(s) after intimation — within 30 days (day of receipt excluded).",
                auth)


def _i6_failure_to_pay(f: Section138Facts) -> IngredientResult:
    statute = "s.138 proviso (c), NI Act 1881"
    if f.amount_paid_within_15_days is None:
        return _ing("nonpayment", "Drawer failed to pay within 15 days of notice", Status.UNKNOWN,
                    statute, Burden.ACCUSED, "Not stated whether the drawer paid within 15 days.")
    if f.amount_paid_within_15_days:
        return _ing("nonpayment", "Drawer failed to pay within 15 days of notice", Status.FAIL,
                    statute, Burden.ACCUSED,
                    "The drawer paid within 15 days of the notice — the offence is not complete (proviso (c)).",
                    cure="No s.138 offence; for any shortfall, a civil recovery suit may lie.")
    return _ing("nonpayment", "Drawer failed to pay within 15 days of notice", Status.PASS,
                statute, Burden.COMPLAINANT,
                "The drawer failed to pay within 15 days — the offence is complete on the 16th day.",
                authority="K. Bhaskaran v. Sankaran Vaidhyan Balan, (1999) 7 SCC 510")


def check_section_138(facts: Section138Facts) -> SectionResult:
    """Run the full s.138 check. Pure function; no I/O, no network, no model."""
    f = facts
    ings = [
        _i1_debt(f), _i2_cheque(f), _i3_presentation(f),
        _i4_dishonour(f), _i5_notice(f), _i6_failure_to_pay(f),
    ]

    # --- procedure: cause of action + limitation + locus (BNSS kernel) ---
    # On deemed service (notice_returned_unclaimed=True), notice_served_date must still
    # be set to the deemed-service date (e.g. postal endorsement/return date) in order
    # to compute the 15-day payment window and cause-of-action date; otherwise limitation
    # remains UNKNOWN even when service PASSes under C.C. Alavi Haji.
    coa = None
    if f.notice_served_date is not None:
        pay_deadline = f.notice_served_date + timedelta(days=15)
        coa = pay_deadline + timedelta(days=1)  # offence completes on the 16th day
    ings.append(bnss.complaint_limitation_ingredient(
        cause_of_action_date=coa, filing_date=f.complaint_filing_date, window_months=1,
        statute="s.142(1)(b), NI Act 1881 (special 1-month limitation; overrides general s.514 BNSS)",
        authority="Yogendra Pratap Singh v. Savitri Pandey, (2014) 10 SCC 713; proviso to s.142(1)(b) (condonation)",
    ))
    ings.append(bnss.complainant_locus_ingredient(f.complainant_is_payee_or_holder))

    # --- evidence: service of notice (BSA kernel) ---
    ings.append(bsa.notice_service_presumption_ingredient(
        notice_sent=f.notice_sent,
        notice_served_date=f.notice_served_date,
        notice_returned_unclaimed=f.notice_returned_unclaimed,
    ))

    if any(i.failed for i in ings):
        verdict = Verdict.NOT_MADE_OUT
    elif any(i.unknown for i in ings):
        verdict = Verdict.NEEDS_INFO
    else:
        verdict = Verdict.MADE_OUT

    notes = [
        "Jurisdiction: file where the payee's bank branch (in which the cheque was presented) is situated — "
        "s.142(2) NI Act (2015 amendment), overruling Dashrath Rupsingh Rathod, (2014) 9 SCC 129.",
        "If the demand notice, return memo, or cheque image is relied on in ELECTRONIC form, a s.63 BSA "
        "certificate is mandatory — run nyaya_check.core.bsa.electronic_record_certificate_ingredient.",
        "This is decision-support, not legal advice. Verify every limb against the current statute and "
        "case law before acting.",
    ]
    if f.notice_returned_unclaimed and f.notice_served_date is None:
        notes.append(
            "Deemed service (unclaimed): supply the deemed-service date (e.g. the postal endorsement or "
            "return date) as notice_served_date to compute the 15-day payment window and cause-of-action date."
        )
    return SectionResult(section="Section 138, NI Act 1881", verdict=verdict, ingredients=ings, notes=notes)

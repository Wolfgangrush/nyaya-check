"""BNSS kernel — criminal-procedure checks reused by every criminal complaint.

Bharatiya Nagarik Suraksha Sanhita 2023 (replacing CrPC 1973). These helpers
return composable IngredientResults so a substantive module (e.g. s.138 NI Act)
can fold criminal-procedure limbs into its own check:

  * complaint_limitation_ingredient — premature / in-time / time-barred + condonation
  * complainant_locus_ingredient     — who may complain
"""
from __future__ import annotations

from datetime import date
from typing import Optional

from ..types import Burden, IngredientResult, Status
from .._util import add_months


def complaint_limitation_ingredient(
    cause_of_action_date: Optional[date],
    filing_date: Optional[date],
    window_months: int = 1,
    statute: str = "limitation for a criminal complaint",
    authority: Optional[str] = None,
) -> IngredientResult:
    """Generic criminal-complaint limitation gate.

    A complaint filed BEFORE the cause of action accrues is premature; one filed
    AFTER the window (default 1 month) is time-barred (subject to condonation).
    s.138 NI Act carries its own special window via s.142(1)(b) — the caller passes it in.
    """
    title = "Complaint within limitation"
    if cause_of_action_date is None or filing_date is None:
        return IngredientResult(
            "limitation", title, Status.UNKNOWN, statute, Burden.COMPLAINANT,
            "Cannot compute limitation — the cause-of-action date or the filing date is not supplied.",
            authority=authority,
        )

    if filing_date < cause_of_action_date:
        return IngredientResult(
            "limitation", title, Status.FAIL, statute, Burden.COURT,
            f"Complaint filed on {filing_date.isoformat()} is PREMATURE — the cause of action accrues only "
            f"on {cause_of_action_date.isoformat()}. A premature complaint is not maintainable.",
            authority="Yogendra Pratap Singh v. Savitri Pandey, (2014) 10 SCC 713",
            cure=f"Withdraw and re-file on or after {cause_of_action_date.isoformat()}; the defect cannot be "
                 f"cured by later events in the same complaint.",
        )

    window_end = add_months(cause_of_action_date, window_months)
    if filing_date > window_end:
        delay = (filing_date - window_end).days
        return IngredientResult(
            "limitation", title, Status.FAIL, statute, Burden.COMPLAINANT,
            f"Complaint filed on {filing_date.isoformat()} is beyond the limitation window "
            f"(expired {window_end.isoformat()}; {delay} day(s) late).",
            authority=authority,
            cure="File an application for condonation/extension of delay showing sufficient cause (proviso to "
                 "s.142(1)(b) NI Act for cheque complaints; s.519 BNSS for general offences); annex the "
                 "explanation for each day of delay.",
        )

    return IngredientResult(
        "limitation", title, Status.PASS, statute, Burden.COMPLAINANT,
        f"Complaint filed on {filing_date.isoformat()} is within the window "
        f"(cause of action {cause_of_action_date.isoformat()}; window ends {window_end.isoformat()}).",
        authority=authority,
    )


def complainant_locus_ingredient(
    is_payee_or_holder: Optional[bool],
    statute: str = "s.142(1)(a), NI Act 1881",
) -> IngredientResult:
    title = "Complainant has locus"
    if is_payee_or_holder is None:
        return IngredientResult(
            "locus", title, Status.UNKNOWN, statute, Burden.COMPLAINANT,
            "Not stated whether the complainant is the payee or holder in due course.",
        )
    if is_payee_or_holder:
        return IngredientResult(
            "locus", title, Status.PASS, statute, Burden.COMPLAINANT,
            "The complainant is the payee / holder in due course and may maintain the complaint.",
        )
    return IngredientResult(
        "locus", title, Status.FAIL, statute, Burden.COMPLAINANT,
        "Only the payee or holder in due course may complain under s.138 (s.142(1)(a)).",
        cure="Have the complaint filed by the payee/holder, or by a duly authorised representative with a "
             "proper power of attorney and averment of knowledge (A.C. Narayanan v. State of Maharashtra, "
             "(2014) 11 SCC 790).",
    )

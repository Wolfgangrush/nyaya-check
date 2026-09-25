"""Structured facts for a Section 138 NI Act check.

Every field is Optional and defaults to None. None means "not supplied" -> the
relevant ingredient returns UNKNOWN rather than guessing. This is deliberate:
the tool never invents a fact to force a verdict.

The advocate (or an OPTIONAL, LOCAL fact-extractor — see nyaya_check.extract)
fills these in. Dates are datetime.date.
"""
from __future__ import annotations

from dataclasses import dataclass
from datetime import date
from typing import Optional

from .._util import parse_date


@dataclass
class Section138Facts:
    # Ingredient 1 — legally enforceable debt or liability (s.138 + s.139 presumption)
    legally_enforceable_debt: Optional[bool] = None
    debt_description: Optional[str] = None

    # Ingredient 2 — cheque drawn by the accused to discharge that debt
    cheque_drawn_by_accused: Optional[bool] = None
    cheque_for_discharge_of_debt: Optional[bool] = None
    cheque_amount: Optional[float] = None

    # Ingredient 3 — presented to the bank within the cheque's validity (proviso (a))
    cheque_date: Optional[date] = None
    presentation_date: Optional[date] = None
    cheque_validity_months: int = 3

    # Ingredient 4 — returned unpaid for a funds reason (main s.138)
    dishonoured: Optional[bool] = None
    dishonour_reason: Optional[str] = None   # see FUNDS_REASONS in section_138.py
    dishonour_info_date: Optional[date] = None  # date payee got the bank's return memo

    # Ingredient 5 — written demand notice within 30 days of dishonour-intimation (proviso (b))
    notice_sent: Optional[bool] = None
    notice_date: Optional[date] = None
    notice_in_writing: Optional[bool] = True
    notice_demanded_cheque_amount: Optional[bool] = True

    # Ingredient 6 — drawer failed to pay within 15 days of receiving notice (proviso (c))
    notice_served_date: Optional[date] = None
    amount_paid_within_15_days: Optional[bool] = None

    # Ingredient 7 — complaint by payee/holder, filed within limitation (s.142)
    complainant_is_payee_or_holder: Optional[bool] = True
    complaint_filing_date: Optional[date] = None

    @classmethod
    def from_dict(cls, d: dict) -> "Section138Facts":
        """Build from a plain dict (e.g. parsed JSON). Date fields accept ISO strings."""
        date_fields = {
            "cheque_date", "presentation_date", "dishonour_info_date",
            "notice_date", "notice_served_date", "complaint_filing_date",
        }
        kwargs = {}
        for f in cls.__dataclass_fields__:  # type: ignore[attr-defined]
            if f in d:
                kwargs[f] = parse_date(d[f]) if f in date_fields else d[f]
        return cls(**kwargs)

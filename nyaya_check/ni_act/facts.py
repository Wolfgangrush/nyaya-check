"""Structured facts for a Section 138 NI Act check.

Every field is Optional and defaults to None. None means "not supplied" -> the
relevant ingredient returns UNKNOWN rather than guessing. This is deliberate:
the tool never invents a fact to force a verdict.

The advocate (or an OPTIONAL, LOCAL fact-extractor — see nyaya_check.extract)
fills these in. Dates are datetime.date.
"""
from __future__ import annotations

import math
from dataclasses import dataclass
from datetime import date
from typing import Optional

from .._util import parse_date

_BOOL_FIELDS = frozenset({
    "legally_enforceable_debt",
    "cheque_drawn_by_accused",
    "cheque_for_discharge_of_debt",
    "dishonoured",
    "notice_sent",
    "notice_in_writing",
    "notice_demanded_cheque_amount",
    "notice_returned_unclaimed",
    "amount_paid_within_15_days",
    "complainant_is_payee_or_holder",
})
_STR_FIELDS = frozenset({"debt_description", "dishonour_reason"})
_DATE_FIELDS = frozenset({
    "cheque_date",
    "presentation_date",
    "dishonour_info_date",
    "notice_date",
    "notice_served_date",
    "complaint_filing_date",
})
_IGNORED_KEYS = frozenset({"_comment"})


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
    notice_in_writing: Optional[bool] = None
    notice_demanded_cheque_amount: Optional[bool] = None

    # Ingredient 6 — drawer failed to pay within 15 days of receiving notice (proviso (c))
    # If returned unclaimed (deemed service), supply the deemed-service date (e.g. postal
    # endorsement/return date) in notice_served_date to compute limitation.
    notice_served_date: Optional[date] = None
    notice_returned_unclaimed: Optional[bool] = None
    amount_paid_within_15_days: Optional[bool] = None

    # Ingredient 7 — complaint by payee/holder, filed within limitation (s.142)
    complainant_is_payee_or_holder: Optional[bool] = None
    complaint_filing_date: Optional[date] = None

    @classmethod
    def from_dict(cls, d: dict) -> "Section138Facts":
        """Build from a plain dict (e.g. parsed JSON). Date fields accept ISO strings."""
        if not isinstance(d, dict):
            raise TypeError(f"Expected a dict of facts, got {type(d).__name__}.")
        known = set(cls.__dataclass_fields__)  # type: ignore[attr-defined]
        unknown = set(d) - known - _IGNORED_KEYS
        if unknown:
            raise ValueError(f"Unknown fact field(s): {', '.join(sorted(unknown))}")

        kwargs = {}
        for f in known:
            if f not in d:
                continue
            val = d[f]
            if f in _DATE_FIELDS:
                kwargs[f] = parse_date(val)
            elif val is None and f != "cheque_validity_months":
                kwargs[f] = None
            elif f in _BOOL_FIELDS:
                if not isinstance(val, bool):
                    raise TypeError(f"Field '{f}' must be a bool or None, got {type(val).__name__}.")
                kwargs[f] = val
            elif f in _STR_FIELDS:
                if not isinstance(val, str):
                    raise TypeError(f"Field '{f}' must be a str or None, got {type(val).__name__}.")
                kwargs[f] = val
            elif f == "cheque_amount":
                if isinstance(val, bool) or not isinstance(val, (int, float)) or not math.isfinite(val):
                    raise TypeError(f"Field '{f}' must be a finite number or None, got {type(val).__name__}.")
                kwargs[f] = float(val)
            elif f == "cheque_validity_months":
                if isinstance(val, bool) or not isinstance(val, int) or val <= 0:
                    raise TypeError(f"Field '{f}' must be a positive int, got {val!r}.")
                kwargs[f] = val
        return cls(**kwargs)

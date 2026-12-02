"""Date helpers. Stdlib only — the deterministic core carries zero dependencies
so it runs fully offline on any machine (sovereign by construction)."""
from __future__ import annotations

import calendar
from datetime import date, datetime
from typing import Optional


def parse_date(value) -> Optional[date]:
    """Accept an ISO 'YYYY-MM-DD' string, a date, a datetime, or None."""
    if value is None or value == "":
        return None
    if isinstance(value, datetime):
        return value.date()
    if isinstance(value, date):
        return value
    if not isinstance(value, str):
        raise TypeError(f"Expected an ISO date string, date, or None; got {type(value).__name__}.")
    return date.fromisoformat(value)


def add_months(d: date, months: int) -> date:
    """Add calendar months, clamping the day to the end of the target month.

    Used for the cheque validity period (3 months from date of issue, per the
    RBI directive in force since 01-04-2012) and the one-month limitation under
    s.142(1)(b) NI Act.
    """
    m = d.month - 1 + months
    y = d.year + m // 12
    m = m % 12 + 1
    last = calendar.monthrange(y, m)[1]
    return date(y, m, min(d.day, last))


def days_between(start: date, end: date) -> int:
    """Signed day count. (end - start)."""
    return (end - start).days

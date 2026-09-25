"""The AI boundary — kept OUT of the deterministic core.

"AI reads, code decides." A fact-extractor turns a messy paragraph (a client's
account, a draft complaint) into structured facts. It NEVER decides the law.
The verdict always comes from the deterministic checker.

Design rules enforced here:
  * The core (types, core/*, ni_act/section_138) never imports this module.
  * Nothing here makes a network call. Any real model is injected by the caller
    (e.g. a LOCAL llama/qwen on the user's own machine) so no client data leaves.
  * Default behaviour is fully manual: you build Section138Facts yourself.
"""
from __future__ import annotations

from typing import Callable, Optional, Protocol

from .ni_act.facts import Section138Facts


class FactExtractor(Protocol):
    def extract_section_138(self, text: str) -> Section138Facts:
        ...


class ManualExtractor:
    """No AI. You pass a dict of facts; we validate and structure them.
    This is the sovereign default — works offline, nothing to trust."""

    def extract_section_138(self, text: str) -> Section138Facts:  # pragma: no cover - guard
        raise NotImplementedError(
            "ManualExtractor does not parse free text. Build facts directly:\n"
            "    Section138Facts(legally_enforceable_debt=True, ...)\n"
            "or Section138Facts.from_dict({...})."
        )


class LocalLLMExtractor:
    """Plug in a LOCAL model. `complete` takes a prompt and returns JSON text that
    maps to Section138Facts fields. The model only EXTRACTS facts; it never rules.
    Always show the extracted facts back to the user for confirmation before checking.
    """

    def __init__(self, complete: Callable[[str], str]):
        self._complete = complete

    def extract_section_138(self, text: str) -> Section138Facts:
        import json
        prompt = _SECTION_138_PROMPT + "\n\nCASE TEXT:\n" + text
        raw = self._complete(prompt)
        data = json.loads(_strip_code_fence(raw))
        return Section138Facts.from_dict(data)


_SECTION_138_PROMPT = """You are a fact-extractor, NOT a lawyer. Read the case text and output ONLY a JSON
object with these keys (omit any you cannot determine — do NOT guess):
  legally_enforceable_debt (bool), cheque_drawn_by_accused (bool),
  cheque_for_discharge_of_debt (bool), cheque_amount (number),
  cheque_date, presentation_date, dishonoured (bool), dishonour_reason (string),
  dishonour_info_date, notice_sent (bool), notice_date, notice_served_date,
  amount_paid_within_15_days (bool), complainant_is_payee_or_holder (bool),
  complaint_filing_date.
Dates must be ISO 'YYYY-MM-DD'. Output JSON only, no commentary."""


def _strip_code_fence(s: str) -> str:
    s = s.strip()
    if s.startswith("```"):
        s = s.split("\n", 1)[1] if "\n" in s else s
        if s.endswith("```"):
            s = s[: -3]
        if s.startswith("json"):
            s = s[4:]
    return s.strip()

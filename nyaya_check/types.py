"""Result types for NYAYA-CHECK.

A check NEVER returns prose-as-truth. Every ingredient returns a typed result
with the statute it rests on, the case-law anchor, who bears the burden of proof,
and — when it fails — the cure path an advocate can use. The verdict is computed
from the ingredients, not authored by a model.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import List, Optional


class Status(str, Enum):
    PASS = "PASS"        # ingredient satisfied on the facts given
    FAIL = "FAIL"        # ingredient not satisfied
    UNKNOWN = "UNKNOWN"  # a required fact is missing — cannot decide


class Verdict(str, Enum):
    MADE_OUT = "MADE_OUT"          # every ingredient PASSes
    NOT_MADE_OUT = "NOT_MADE_OUT"  # at least one ingredient FAILs
    NEEDS_INFO = "NEEDS_INFO"      # no FAIL, but at least one UNKNOWN


class Burden(str, Enum):
    COMPLAINANT = "COMPLAINANT"
    ACCUSED = "ACCUSED"
    COURT = "COURT"


@dataclass
class IngredientResult:
    key: str
    title: str
    status: Status
    statute: str
    burden: Burden
    reason: str
    authority: Optional[str] = None   # case-law anchor, if any
    cure: Optional[str] = None        # advocate's cure path when status is FAIL

    @property
    def failed(self) -> bool:
        return self.status is Status.FAIL

    @property
    def unknown(self) -> bool:
        return self.status is Status.UNKNOWN

    def to_dict(self) -> dict:
        return {
            "key": self.key,
            "title": self.title,
            "status": self.status.value,
            "statute": self.statute,
            "burden": self.burden.value,
            "reason": self.reason,
            "authority": self.authority,
            "cure": self.cure,
        }


@dataclass
class SectionResult:
    section: str
    verdict: Verdict
    ingredients: List[IngredientResult]
    notes: List[str] = field(default_factory=list)

    @property
    def failed_ingredients(self) -> List[IngredientResult]:
        return [i for i in self.ingredients if i.failed]

    @property
    def unknown_ingredients(self) -> List[IngredientResult]:
        return [i for i in self.ingredients if i.unknown]

    def summary(self) -> str:
        n_fail = len(self.failed_ingredients)
        n_unknown = len(self.unknown_ingredients)
        if self.verdict is Verdict.MADE_OUT:
            return f"{self.section}: MADE OUT — all {len(self.ingredients)} ingredients satisfied."
        if self.verdict is Verdict.NOT_MADE_OUT:
            return f"{self.section}: NOT MADE OUT — {n_fail} ingredient(s) fail."
        return f"{self.section}: NEEDS INFO — {n_unknown} ingredient(s) cannot be decided yet."

    def to_dict(self) -> dict:
        return {
            "section": self.section,
            "verdict": self.verdict.value,
            "ingredients": [i.to_dict() for i in self.ingredients],
            "notes": self.notes,
        }

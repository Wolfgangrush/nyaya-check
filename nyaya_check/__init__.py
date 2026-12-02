"""NYAYA-CHECK — a deterministic cause-of-action checker for Indian law.

Architecture
------------
  core/   the kernel: the three codes every case rests on
            cpc  (Code of Civil Procedure 1908)        -> civil gate, Order 7 Rule 11
            bnss (Bharatiya Nagarik Suraksha Sanhita)   -> criminal procedure
            bsa  (Bharatiya Sakshya Adhiniyam 2023)      -> evidence, s.63 electronic records
  ni_act/ first substantive module (s.138), plugging into bnss + bsa

The law lives in code (deterministic, auditable, never hallucinated). An optional,
LOCAL fact-extractor (nyaya_check.extract) may read messy text into structured facts,
but it never decides the law and the core never imports it — so the engine runs fully
offline with no data egress.
"""
from .types import Burden, IngredientResult, SectionResult, Status, Verdict
from .core import bnss, bsa
from . import cpc
from .ni_act import Section138Facts, check_section_138

try:
    from importlib.metadata import PackageNotFoundError, version as _pkg_version

    __version__ = _pkg_version("nyaya-check")
except PackageNotFoundError:
    __version__ = "0.1.0a0"

__all__ = [
    "Burden", "IngredientResult", "SectionResult", "Status", "Verdict",
    "Section138Facts", "check_section_138",
    "cpc", "bnss", "bsa",
]

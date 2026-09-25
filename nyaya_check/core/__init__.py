"""NYAYA-CHECK kernel — the three core codes every case rests on.

    cpc   — Code of Civil Procedure 1908        (civil gate: Order 7 Rule 11, limitation, jurisdiction)
    bnss  — Bharatiya Nagarik Suraksha Sanhita   (criminal procedure: complaint, cognizance, limitation)
    bsa   — Bharatiya Sakshya Adhiniyam 2023      (evidence: presumptions, burden, s.63 electronic records)

Substantive modules (e.g. nyaya_check.ni_act.section_138) declare WHICH kernel
checks they need and compose the kernel's IngredientResults into their own
SectionResult. Build the kernel once; reuse it under every substantive law.
"""
from . import cpc, bnss, bsa  # noqa: F401

__all__ = ["cpc", "bnss", "bsa"]

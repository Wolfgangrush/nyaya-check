# NYAYA-CHECK

**A deterministic cause-of-action checker for Indian law.** Paste the facts of a case; it tells you which legal *ingredient* is satisfied, which limb is missing, who bears the burden of proof, and — when a limb fails — the cure path. The law lives in **code**, not in a language model, so the verdict is auditable and never hallucinated.

> Decision-support for advocates and courts. **Not legal advice.** Verify every limb against the current statute and case law before acting.

---

## In plain words

A law library tells you what a law *says*. NYAYA-CHECK tells you whether **your case actually satisfies that law** — point by point. You give it the facts; it walks the legal test, ticks the boxes that are met, flags the box that is missing, says who has to prove what, and tells you how to cure a gap. Because the legal tests live in **code, not in an AI**, the answer is auditable and never made-up.

**How it works, in three steps:**
1. You give it the facts of your matter (e.g. a cheque-bounce under s.138 via the CLI or Python API, or a civil-suit gate via the Python API `nyaya_check.cpc`).
2. NYAYA-CHECK runs the statutory test for that cause of action — each required ingredient, the burden of proof, the limitation period.
3. It returns a verdict: which limbs are satisfied, which is missing, and the fix path.

**Who it's for:** advocates (and courts) who want a fast, reliable *"does this case even stand up?"* check before drafting or filing.

---

## The idea in one line

- A **library** stores the *text* of a law so you can read it.
- A **checker** stores the *test* of a law so you can check your case against it.

NYAYA-CHECK is a **checker**. It is the litigation cousin of the `dpdp-law-to-code` engine — the same "rules-as-code" move, aimed at causes of action instead of compliance obligations.

## AI reads, code decides

The deterministic core (`nyaya_check.core`, `nyaya_check.ni_act`, `nyaya_check.cpc`) imports **no AI and makes no network call** — it runs fully offline. An *optional, local* fact-extractor library interface (`nyaya_check.extract`) can read a messy paragraph into `Section138Facts`, but it **only extracts facts; it never rules on the law**, and callers should display the extracted facts back for user confirmation before passing them to `check_section_138`. (The CLI `nyaya_check.cli` currently accepts Section 138 JSON inputs directly and does not invoke the extractor or CPC checks.) No client data has to leave the machine — sovereign by construction.

## Architecture — three core codes as the kernel

Every case rests on the same procedural and evidentiary spine. That spine is the **kernel**; substantive laws are **modules** that plug into it.

```
nyaya_check/
  core/            # the kernel — the 3 codes every case rests on
    cpc.py         # Code of Civil Procedure 1908      -> civil gate (Order 7 Rule 11)
    bnss.py        # Bharatiya Nagarik Suraksha Sanhita -> criminal procedure (complaint, limitation, locus)
    bsa.py         # Bharatiya Sakshya Adhiniyam 2023    -> evidence (presumptions, s.63 electronic records)
  cpc/             # full-Code CPC checker package (25 encoded provisions + coverage ledger)
    provisions.py  # tranche 1: s.9, s.10, s.11, ss.15-20, s.80, O.39 R.1-2
    provisions_t2.py .. provisions_t5.py  # tranches 2-5: pleadings, appeals, execution, receiver, interest
    structure.py   # PARTS, ORDERS, COVERAGE ledger, coverage_summary()
  ni_act/          # first substantive module
    section_138.py # cheque bounce — plugs into bnss + bsa
  extract.py       # the optional, local AI boundary (reads facts; never rules)
```

Build the kernel once; reuse it under every substantive law. (Civil causes use the **CPC** gate; criminal complaints like s.138 use **BNSS + BSA**.)

## Two faces of the same engine

| Face | What it says | For whom |
|------|--------------|----------|
| **Offense (harden)** | "This limb is weak — here's how to cure it before you file, and what the other side will attack." | the advocate (sells as an *edge*) |
| **Defense (screen)** | "This is hopeless / defective." | whoever *filters* litigation — court/registry, legal-aid (DLSA), in-house teams, insurers |

## Quickstart

```bash
python -m nyaya_check.cli examples/example_late_notice.json
python -m nyaya_check.cli examples/example_good.json --json
```

```python
from nyaya_check import Section138Facts, check_section_138

facts = Section138Facts(
    legally_enforceable_debt=True,
    cheque_drawn_by_accused=True, cheque_for_discharge_of_debt=True,
    dishonoured=True, dishonour_reason="insufficient_funds",
    # ... dates ...
)
result = check_section_138(facts)
print(result.summary())
for i in result.ingredients:
    print(i.status.value, i.title, "->", i.cure or "")
```

```python
from nyaya_check import cpc

print(cpc.coverage_summary())
res = cpc.check_section_9_jurisdiction(
    suit_of_civil_nature=True,
    cognizance_expressly_or_impliedly_barred=False,
)
print(res.summary())
```

## Section 138 ingredients encoded

| # | Ingredient | Anchor |
|---|------------|--------|
| 1 | Legally enforceable debt or liability | s.138 Expl.; s.139 presumption (*Rangappa*) |
| 2 | Cheque drawn by the accused to discharge it | s.138 |
| 3 | Presented within the cheque's validity | s.138 proviso (a) |
| 4 | Returned unpaid for a funds reason | s.138 (*Laxmi Dyechem* on account-closed) |
| 5 | Written demand within 30 days of intimation | s.138 proviso (b) (*Econ Antri*; *MSR Leathers* cure) |
| 6 | Drawer fails to pay within 15 days | s.138 proviso (c) (*K. Bhaskaran*) |
| + | Limitation & locus | s.142 (*Yogendra Pratap Singh*) — **BNSS kernel** |
| + | Service of notice | s.27 GC Act (*C.C. Alavi Haji*) — **BSA kernel** |

## Tests

```bash
python -m unittest discover -s tests -v
```

No third-party dependency required.

## Status & roadmap

- **v0.1.0a0** — kernel scaffold (CPC O.7 R.11, BNSS, BSA s.63), 25 encoded CPC provisions across `nyaya_check.cpc` (tracked in `cpc.COVERAGE`), and the s.138 NI Act module.
- Next modules: civil money-suit / eviction (CPC gate), more BNS offences (BNSS), and the standalone **s.63 BSA evidence-integrity** tool (grows out of `core/bsa.py`).

## Notices

- **Brand:** ships under the **Vidhi Likhit** family (new work).
- **License:** MIT — free to use, modify and redistribute. See `LICENSE`.
- This tool encodes publicly available statutory tests and reported case law. It is an aid to professional judgment, never a substitute for it.

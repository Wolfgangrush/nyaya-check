"""The CPC 1908 structural map — verified against the bare act (2026-06-24 research).

'All sections, all Orders' is represented here as data so the full-Code encoding
program is trackable and nothing is silently skipped. COVERAGE marks which
provisions already have an encoded check.
"""
from __future__ import annotations

# The Body — Parts mapped to their section ranges (Part I runs 9–35B; the int 35
# stands for the 35/35A/35B cluster). Verified against IndiaCode + bare-act mirrors.
PARTS = [
    ("Preliminary", 1, 8),
    ("Part I — Suits in General", 9, 35),
    ("Part II — Execution", 36, 74),
    ("Part III — Incidental Proceedings", 75, 78),
    ("Part IV — Suits in Particular Cases", 79, 88),
    ("Part V — Special Proceedings", 89, 93),
    ("Part VI — Supplemental Proceedings", 94, 95),
    ("Part VII — Appeals", 96, 112),
    ("Part VIII — Reference, Review and Revision", 113, 115),
    ("Part IX — Special Provisions relating to the High Courts", 116, 120),
    ("Part X — Rules", 121, 131),
    ("Part XI — Miscellaneous", 132, 158),
]
LAST_SECTION = 158

# The First Schedule — Orders I–LI (+ lettered insertions). Verified list.
ORDERS = {
    "I": "Parties to Suits",
    "II": "Frame of Suit",
    "III": "Recognized Agents and Pleaders",
    "IV": "Institution of Suits",
    "V": "Issue and Service of Summons",
    "VI": "Pleadings Generally",
    "VII": "Plaint",
    "VIII": "Written Statement, Set-off and Counter-claim",
    "IX": "Appearance of Parties and Consequence of Non-Appearance",
    "X": "Examination of Parties by the Court",
    "XI": "Discovery and Inspection",
    "XII": "Admissions",
    "XIII": "Production, Impounding and Return of Documents",
    "XIV": "Settlement of Issues and Determination of Suit on Issues of Law",
    "XV": "Disposal of the Suit at the First Hearing",
    "XV-A": "Case Management Hearing (commercial suits)",
    "XVI": "Summoning and Attendance of Witnesses",
    "XVI-A": "Attendance of Witnesses Confined or Detained in Prisons",
    "XVII": "Adjournments",
    "XVIII": "Hearing of the Suit and Examination of Witnesses",
    "XIX": "Affidavits",
    "XX": "Judgment and Decree",
    "XX-A": "Costs",
    "XXI": "Execution of Decrees and Orders",
    "XXII": "Death, Marriage and Insolvency of Parties",
    "XXIII": "Withdrawal and Adjustment of Suits",
    "XXIV": "Payment into Court",
    "XXV": "Security for Costs",
    "XXVI": "Commissions",
    "XXVII": "Suits by or against the Government or Public Officers",
    "XXVII-A": "Suits Involving a Substantial Question of Law as to Interpretation of the Constitution",
    "XXVIII": "Suits by or against Military or Naval Men or Airmen",
    "XXIX": "Suits by or against Corporations",
    "XXX": "Suits by or against Firms and Persons Carrying on Business in Names Other than Their Own",
    "XXXI": "Suits by or against Trustees, Executors and Administrators",
    "XXXII": "Suits by or against Minors and Persons of Unsound Mind",
    "XXXII-A": "Suits Relating to Matters Concerning the Family",
    "XXXIII": "Suits by Indigent Persons",
    "XXXIV": "Suits Relating to Mortgages of Immovable Property",
    "XXXV": "Interpleader",
    "XXXVI": "Special Case",
    "XXXVII": "Summary Procedure",
    "XXXVIII": "Arrest and Attachment before Judgment",
    "XXXIX": "Temporary Injunctions and Interlocutory Orders",
    "XL": "Appointment of Receivers",
    "XLI": "Appeals from Original Decrees",
    "XLII": "Appeals from Appellate Decrees",
    "XLIII": "Appeals from Orders",
    "XLIV": "Appeals by Indigent Persons",
    "XLV": "Appeals to the Supreme Court",
    "XLVI": "Reference",
    "XLVII": "Review",
    "XLVIII": "Miscellaneous",
    "XLIX": "Chartered High Courts",
    "L": "Provincial Small Cause Courts",
    "LI": "Presidency Small Cause Courts",
}
BASE_ORDER_COUNT = 51  # Orders I–LI (excludes lettered insertions)

# Encoding coverage — 'encoded' | 'todo'. The program is full CPC; this is the ledger.
COVERAGE = {
    "O.7 R.11 (rejection of plaint)": "encoded",
    "s.9 (jurisdiction of civil courts)": "encoded",
    "s.10 (res sub judice)": "encoded",
    "s.11 (res judicata)": "encoded",
    "ss.15-20 (place of suing)": "encoded",
    "s.80 (notice to government)": "encoded",
    "O.39 R.1-2 (temporary injunction)": "encoded",
    # --- tranche 2 (encoded 2026-06-27, landmark-grounded) ---
    "O.6 R.17 (amendment of pleadings)": "encoded",
    "O.1 R.10 (parties)": "encoded",
    "O.2 R.2 (splitting claims)": "encoded",
    "O.8 R.1 (written statement; commercial vs ordinary)": "encoded",
    "s.96 / O.41 (first appeal)": "encoded",
    "s.151 (inherent powers)": "encoded",
    # --- tranche 3 (encoded 2026-06-27, landmark-grounded) ---
    "O.9 R.13 (set aside ex-parte decree)": "encoded",
    "s.47 (execution; decree-nullity objection)": "encoded",
    "O.37 (summary suits; leave to defend)": "encoded",
    "O.38 R.5 (attachment before judgment)": "encoded",
    # --- tranche 4 (encoded 2026-06-27, landmark-grounded) ---
    "s.100 (second appeal — substantial question of law)": "encoded",
    "s.115 (revision — post-2002 scope)": "encoded",
    "O.23 R.3 (compromise of suit)": "encoded",
    "s.144 (restitution)": "encoded",
    # --- tranche 5 (encoded 2026-06-27, landmark-grounded) ---
    "O.40 R.1 (receiver — five Ps)": "encoded",
    "O.41 R.27 (additional evidence in appeal)": "encoded",
    "O.6 R.2 (material facts vs particulars)": "encoded",
    "s.34 (interest)": "encoded",
    # --- tranche 6+ (todo) ---
    "O.14 (settlement of issues)": "todo",
    "O.22 (death / abatement of parties)": "todo",
    "s.24 (transfer of cases)": "todo",
    "O.1 R.8 (representative suits)": "todo",
}


def coverage_summary() -> str:
    done = sum(1 for v in COVERAGE.values() if v == "encoded")
    todo = sum(1 for v in COVERAGE.values() if v == "todo")
    return (f"CPC coverage: {done} provisions encoded, {todo} tracked-todo. "
            f"Full Code = {LAST_SECTION} sections + {BASE_ORDER_COUNT} Orders — the program continues.")

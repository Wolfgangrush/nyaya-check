"""BSA kernel — evidence checks reused across causes of action.

Bharatiya Sakshya Adhiniyam 2023 (replacing the Evidence Act 1872). Two pieces
the rest of NYAYA-CHECK leans on:

  * notice_service_presumption_ingredient — deemed service of a statutory notice
  * electronic_record_certificate_ingredient — s.63 BSA (ex-s.65B) certificate gate
        (this is the kernel seed of the standalone PRAMAAN evidence-integrity tool)
"""
from __future__ import annotations

from datetime import date
from typing import Optional

from ..types import Burden, IngredientResult, Status


def notice_service_presumption_ingredient(
    notice_sent: Optional[bool],
    notice_served_date: Optional[date],
    notice_returned_unclaimed: Optional[bool] = None,
) -> IngredientResult:
    """Service of the s.138 demand notice — actual or deemed."""
    title = "Service of demand notice (actual or deemed)"
    statute = "s.27 General Clauses Act 1897; presumptions under BSA 2023"
    authority = "C.C. Alavi Haji v. Palapetty Muhammed, (2007) 6 SCC 555"

    if notice_sent is False:
        return IngredientResult("service", title, Status.FAIL, statute, Burden.COMPLAINANT,
                                "No notice was sent, so the question of service does not arise.",
                                authority=authority)
    if notice_served_date is not None:
        return IngredientResult("service", title, Status.PASS, statute, Burden.COMPLAINANT,
                                f"Notice was served on {notice_served_date.isoformat()}.",
                                authority=authority)
    if notice_returned_unclaimed:
        return IngredientResult("service", title, Status.PASS, statute, Burden.ACCUSED,
                                "Notice sent by registered post to the correct address and returned "
                                "'unclaimed' is presumed served; the drawer must rebut the presumption.",
                                authority=authority)
    return IngredientResult("service", title, Status.UNKNOWN, statute, Burden.COMPLAINANT,
                            "Date of service not supplied. If sent to the correct address by registered post, "
                            "service is presumed even if unclaimed (C.C. Alavi Haji).",
                            authority=authority)


def electronic_record_certificate_ingredient(
    relies_on_electronic_record: Optional[bool],
    certificate_present: Optional[bool] = None,
    hash_recorded: Optional[bool] = None,
) -> IngredientResult:
    """s.63 BSA (ex-s.65B Evidence Act) — admissibility gate for electronic records.

    Where any relied-on record is electronic (email demand notice, e-cheque image,
    bank's electronic return memo, screenshots), a s.63 certificate is mandatory for
    admissibility. This is the kernel seed of the PRAMAAN tool.
    """
    title = "s.63 BSA certificate for electronic records"
    statute = "s.63, Bharatiya Sakshya Adhiniyam 2023 (ex-s.65B, Evidence Act 1872)"
    authority = ("Anvar P.V. v. P.K. Basheer, (2014) 10 SCC 473; "
                 "Arjun Panditrao Khotkar v. Kailash Kushanrao Gorantyal, (2020) 7 SCC 1")

    if relies_on_electronic_record is None:
        return IngredientResult("s63", title, Status.UNKNOWN, statute, Burden.COMPLAINANT,
                                "Not stated whether any relied-on record is electronic. If yes, a s.63 "
                                "certificate is required.", authority=authority)
    if not relies_on_electronic_record:
        return IngredientResult("s63", title, Status.PASS, statute, Burden.COMPLAINANT,
                                "No electronic record relied on — s.63 certificate not required.",
                                authority=authority)
    if certificate_present:
        extra = "" if hash_recorded else " Record the hash (SHA-256/512) at capture to harden the chain of custody."
        return IngredientResult("s63", title, Status.PASS, statute, Burden.COMPLAINANT,
                                "A s.63 certificate accompanies the electronic record." + extra,
                                authority=authority)
    return IngredientResult("s63", title, Status.FAIL, statute, Burden.COMPLAINANT,
                            "An electronic record is relied on but no s.63 certificate is on record — it is "
                            "inadmissible without it.",
                            authority=authority,
                            cure="Obtain the two-part s.63(4)(c) certificate signed by (i) a person in charge of "
                                 "the computer or communication device or the management of the relevant activities "
                                 "(whichever is appropriate) and (ii) an expert, with the hash of the record; "
                                 "file it with the document. Note: where the device/record is with a third party "
                                 "outside the party's possession or control, see Arjun Panditrao Khotkar on "
                                 "summoning the certificate or seeking judicial exemption after diligent steps.")

"""
Comprehensive test suite for the DOB extractor.
Covers all Indian government document formats: Aadhaar, PAN, Passport, Driving License.
Run:  python scratch/test_dob_extractor.py
"""
import sys
import os

# Force UTF-8 for stdout so Hindi labels print correctly on Windows
if sys.stdout.encoding.lower() != "utf-8":
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from app.services.field_extraction_service import FieldExtractionService

svc = FieldExtractionService()

passed = 0
failed = 0
total  = 0


def run(desc: str, text: str, expected):
    global passed, failed, total
    total += 1
    result = svc._extract_dob(text)
    ok = result == expected
    if ok:
        passed += 1
        print(f"  PASS  {desc}")
    else:
        failed += 1
        print(f"  FAIL  {desc}")
        print(f"        input    => {repr(text[:80])}")
        print(f"        expected => {repr(expected)}")
        print(f"        got      => {repr(result)}")


def section(title: str):
    print(f"\n{'='*60}")
    print(f"  {title}")
    print(f"{'='*60}")


# ---------------------------------------------------------------------------
# 1. AADHAAR CARD
# ---------------------------------------------------------------------------
section("1. AADHAAR CARD")

run("DOB: DD/MM/YYYY",
    "Rahul Kumar\nMale\nDOB: 15/08/1990\n1234 5678 9012",
    "15/08/1990")

run("DOB: DD-MM-YYYY",
    "DOB: 08-03-1985",
    "08/03/1985")

run("DOB: DD.MM.YYYY",
    "DOB: 22.11.2000",
    "22/11/2000")

run("Date of Birth: DD/MM/YYYY",
    "Date of Birth: 01/01/1995",
    "01/01/1995")

run("D.O.B: DD/MM/YYYY",
    "D.O.B: 05/07/1988",
    "05/07/1988")

run("D.O.B with space after colon",
    "D.O.B : 14/02/1993",
    "14/02/1993")

run("Year of Birth only (Aadhaar front)",
    "Priya Sharma\nFemale\nYear of Birth: 1992\n9876 5432 1098",
    "01/01/1992")

run("YOB short label",
    "YOB: 1985",
    "01/01/1985")

run("Label on line above date",
    "DOB\n08/08/1990",
    "08/08/1990")

run("DOB: 8-digit DDMMYYYY (no separators)",
    "DOB: 08081990",
    "08/08/1990")

run("DOB: 8-digit YYYYMMDD (no separators)",
    "DOB: 19900808",
    "08/08/1990")


# ---------------------------------------------------------------------------
# 2. PAN CARD
# ---------------------------------------------------------------------------
section("2. PAN CARD")

run("Date of Birth label, date on next line",
    "ABCDE1234F\nRAHUL KUMAR SINGH\nRAMESH KUMAR SINGH\nDate of Birth\n08/08/1990",
    "08/08/1990")

run("DOB uppercase",
    "DOB 01/01/1995",
    "01/01/1995")

run("2-digit year 90 -> 1990",
    "DOB: 08/08/90",
    "08/08/1990")

run("2-digit year 05 -> 2005",
    "DOB: 01/06/05",
    "01/06/2005")

run("Born label",
    "Born: 30/09/1978",
    "30/09/1978")


# ---------------------------------------------------------------------------
# 3. PASSPORT
# ---------------------------------------------------------------------------
section("3. PASSPORT")

run("Date of Birth: DD Mon YYYY",
    "Date of Birth: 08 Aug 1990",
    "08/08/1990")

run("DOB: DD-MON-YYYY uppercase",
    "DOB: 08-AUG-1990",
    "08/08/1990")

run("Born: DD/Mon/YYYY",
    "Born: 15/Mar/1985",
    "15/03/1985")

run("DOB: YYYY-MM-DD ISO format",
    "Date of Birth: 1990-08-08",
    "08/08/1990")

run("Full month name: August",
    "DOB: 08 August 1990",
    "08/08/1990")

run("Full month name: January",
    "Date of Birth: 01 January 2000",
    "01/01/2000")

run("Full month name: December",
    "DOB: 25 December 1975",
    "25/12/1975")

run("Standalone: MonthName DD, YYYY",
    "issued August 15, 1990 at Mumbai",
    "15/08/1990")


# ---------------------------------------------------------------------------
# 4. DRIVING LICENSE
# ---------------------------------------------------------------------------
section("4. DRIVING LICENSE")

run("D.O.B: DD.MM.YYYY",
    "MH-12-20230012345\nRahul Kumar\nD.O.B: 12.04.1988\nBlood: B+",
    "12/04/1988")

run("Birth Date label",
    "Birth Date: 25/12/1975",
    "25/12/1975")

run("DOB with pipe separator after label",
    "Name: Amit Sharma | DOB: 04/07/1991 | Blood: O+",
    "04/07/1991")


# ---------------------------------------------------------------------------
# 5. OCR MISREAD CORRECTION
# ---------------------------------------------------------------------------
section("5. OCR MISREAD CORRECTION")

run("AUQ -> AUG",  "DOB: 08 AUQ 1990",  "08/08/1990")
run("JAM -> JAN",  "DOB: 15 JAM 1985",  "15/01/1985")
run("OCI -> OCT",  "DOB: 01 OCI 2000",  "01/10/2000")
run("SEF -> SEP",  "DOB: 30 SEF 1995",  "30/09/1995")
run("MOV -> NOV",  "DOB: 11 MOV 1988",  "11/11/1988")
run("JOL -> JUL",  "DOB: 04 JOL 1992",  "04/07/1992")
run("AUS -> AUG",  "DOB: 22 AUS 2001",  "22/08/2001")
run("FEE -> FEB",  "DOB: 14 FEE 1979",  "14/02/1979")
run("MAS -> MAR",  "DOB: 21 MAS 2003",  "21/03/2003")
run("APB -> APR",  "DOB: 09 APB 1996",  "09/04/1996")
run("DES -> DEC",  "DOB: 31 DES 1980",  "31/12/1980")


# ---------------------------------------------------------------------------
# 6. HINDI LABELS
# ---------------------------------------------------------------------------
section("6. HINDI LABELS")

run("janm tithi (hindi dob label)",
    "\u091c\u0928\u094d\u092e \u0924\u093f\u0925\u093f: 08/08/1990",
    "08/08/1990")

run("janm label (short form)",
    "\u091c\u0928\u094d\u092e: 15/03/1985",
    "15/03/1985")

run("janm dinaank label",
    "\u091c\u0928\u094d\u092e \u0926\u093f\u0928\u093e\u0902\u0915: 22/11/2000",
    "22/11/2000")


# ---------------------------------------------------------------------------
# 7. STANDALONE FALLBACK (no label)
# ---------------------------------------------------------------------------
section("7. STANDALONE FALLBACK (no label)")

run("DD/MM/YYYY among other text",
    "Name: John Doe\n08/08/1990\nGender: Male",
    "08/08/1990")

run("YYYY-MM-DD standalone",
    "Name: Jane\n1985-03-15\nAddress: Delhi",
    "15/03/1985")

run("DD MonName YYYY in sentence",
    "born 08 August 1990 in India",
    "08/08/1990")

run("Aadhaar number NOT confused with date",
    "Aadhaar: 1234 5678 9012\nDOB: 05/09/1990",
    "05/09/1990")


# ---------------------------------------------------------------------------
# 8. FULL DOCUMENT INTEGRATION
# ---------------------------------------------------------------------------
section("8. FULL DOCUMENT INTEGRATION")

def run_doc(desc, method, text, expected_dob):
    global passed, failed, total
    total += 1
    fields = method(text)
    result = fields.get("dob")
    ok = result == expected_dob
    if ok:
        passed += 1
        print(f"  PASS  {desc}  =>  dob={result!r}")
    else:
        failed += 1
        print(f"  FAIL  {desc}")
        print(f"        expected => {expected_dob!r}")
        print(f"        got      => {result!r}")
        print(f"        fields   => {fields}")


run_doc("AADHAAR full pipeline",
    svc._extract_aadhaar_fields,
    "Rahul Kumar Singh\nMale\nDOB: 15/08/1990\n1234 5678 9012\nAddress: 42, MG Road",
    "15/08/1990")

run_doc("PAN full pipeline",
    svc._extract_pan_fields,
    "ABCDE1234F\nRAHUL KUMAR\nRAMESH KUMAR\nDate of Birth\n08/08/1990",
    "08/08/1990")

run_doc("PASSPORT full pipeline (month name)",
    svc._extract_passport_fields,
    "A1234567\nSINGH\nRAHUL KUMAR\nDate of Birth: 08 Aug 1990\nNationality: INDIAN",
    "08/08/1990")

run_doc("DL full pipeline (D.O.B dot separator)",
    svc._extract_dl_fields,
    "MH-12-20230012345\nRahul Kumar Singh\nD.O.B: 12.04.1988\nBlood Group: B+",
    "12/04/1988")

run_doc("AADHAAR Year-of-Birth only",
    svc._extract_aadhaar_fields,
    "Priya Sharma\nFemale\nYear of Birth: 1992\n9876 5432 1098",
    "01/01/1992")


# ---------------------------------------------------------------------------
# 9. SANITY / REJECTION CHECKS
# ---------------------------------------------------------------------------
section("9. SANITY & REJECTION CHECKS")

run("No date in text -> None",
    "Name: John\nGender: Male\nBlood: O+",
    None)

run("Future year rejected (2099)",
    "DOB: 08/08/2099",
    None)

run("Ancient year rejected (1850)",
    "DOB: 08/08/1850",
    None)

run("Invalid day 32 rejected",
    "DOB: 32/01/1990",
    None)

run("Invalid month 13 rejected",
    "DOB: 08/13/1990",
    None)


# ---------------------------------------------------------------------------
# SUMMARY
# ---------------------------------------------------------------------------
print()
print("=" * 60)
pct = int(100 * passed / total) if total else 0
status = "ALL PASSED" if failed == 0 else f"{failed} FAILED"
print(f"  RESULTS: {passed}/{total} passed  |  {status}  |  {pct}%")
print("=" * 60)
print()

if failed:
    sys.exit(1)

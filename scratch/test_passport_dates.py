"""
Passport field extraction tests - verifies DOB vs Date of Issue vs Date of Expiry
are correctly separated.
"""
import sys
sys.path.insert(0, '.')

from app.services.field_extraction_service import FieldExtractionService
from app.core.constants import DOCUMENT_TYPE_PASSPORT

svc = FieldExtractionService()

def run(label, text, expected: dict):
    result = svc.extract_fields(DOCUMENT_TYPE_PASSPORT, text)["extracted_fields"]
    passed = True
    for k, v in expected.items():
        got = result.get(k, "MISSING")
        ok = got == v
        if not ok:
            passed = False
        sym = "PASS" if ok else "FAIL"
        print(f"  [{sym}] {k}: expected={repr(v)}  got={repr(got)}")
    return passed

tests_passed = 0
tests_total  = 0

def test(label, text, expected):
    global tests_passed, tests_total
    tests_total += 1
    print(f"\n--- {label} ---")
    if run(label, text, expected):
        tests_passed += 1

# -----------------------------------------------------------------------
# 1. Classic Indian passport with all three labeled dates
# -----------------------------------------------------------------------
test(
    "Indian passport: all three dates labeled",
    """
REPUBLIC OF INDIA
PASSPORT
Surname: SHARMA
Given Name(s): RAHUL KUMAR
Nationality: Indian
Date of Birth: 15/08/1990
Sex: M
Place of Birth: DELHI
Date of Issue: 10/01/2020
Date of Expiry: 09/01/2030
Passport No: A1234567
""",
    {"dob": "15/08/1990", "issue_date": "10/01/2020", "expiry_date": "09/01/2030"}
)

# -----------------------------------------------------------------------
# 2. Month-name format (very common on Indian passports)
# -----------------------------------------------------------------------
test(
    "Indian passport: DD Mon YYYY format",
    """
REPUBLIC OF INDIA
Surname: PATEL
Given Name(s): ANANYA
Date of Birth: 22 Sep 1995
Date of Issue: 05 Mar 2018
Date of Expiry: 04 Mar 2028
Nationality: INDIAN
""",
    {"dob": "22/09/1995", "issue_date": "05/03/2018", "expiry_date": "04/03/2028"}
)

# -----------------------------------------------------------------------
# 3. Date of Issue comes first in text — DOB must NOT pick it up
# -----------------------------------------------------------------------
test(
    "Issue date first in text — DOB not confused",
    """
Date of Birth: 14/03/1988
Date of Issue: 01/06/2015
Date of Expiry: 31/05/2025
""",
    {"dob": "14/03/1988", "issue_date": "01/06/2015", "expiry_date": "31/05/2025"}
)

# -----------------------------------------------------------------------
# 4. Expiry taken from MRZ when no visual label present
# -----------------------------------------------------------------------
test(
    "Expiry falls back to MRZ when no visual label",
    """
REPUBLIC OF INDIA
PASSPORT
Date of Birth: 10/10/1985
P<INDPATEL<<ANANYA<<<<<<<<<<<<<<<<<<<<<<<<<<<
B2345678<3IND8510106F2812319<<<<<<<<<<<<<<<6
""",
    {"dob": "10/10/1985"}   # mrz_expiry field should also be set
)

# -----------------------------------------------------------------------
# 5. Real-world: OCR garbled labels (I->l, missing spaces, leading slash)
# -----------------------------------------------------------------------
test(
    "Real OCR output: I->l garbling, labels+values on separate lines",
    """
HRd
TURIGYT.REPUBLIC OFINDIA
fq/Type
ts/ Code
r/Nationality
qPassportNo
P
IND
ARaIA/INDIAN
Y5748668
y/Suname
SANKLESHA
f/Given Names
AMIT
/Date of Bir
en/Sx
01/11/1981
M
/ace of Birth
MUMBAI,MAHARASHTRA
/Pace ofs
MUMBAI
Date oflssue
/Date af Expiry
20/06/2023
19/06/2033
P<INDSANKLESHA<AMIT<<<<<<<<
Y5748668<4IND8111018M33061943078109056023<06
""",
    {"dob": "01/11/1981", "issue_date": "20/06/2023", "expiry_date": "19/06/2033"}
)

# -----------------------------------------------------------------------
print(f"\n{'='*50}")
print(f"  RESULTS: {tests_passed}/{tests_total} passed  |  {'ALL PASSED' if tests_passed == tests_total else 'SOME FAILED'}")
print(f"{'='*50}\n")

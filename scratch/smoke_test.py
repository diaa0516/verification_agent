import sys, os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from app.services.field_extraction_service import FieldExtractionService
from app.services.verification_service import VerificationService
from app.services.fraud_detection_service import FraudDetectionService

fe = FieldExtractionService()
vs = VerificationService()

# ── DOB extraction smoke test ─────────────────────────────────────────────────
dob_cases = [
    ("DOB: 08/08/2004",           "08/08/2004"),
    ("DOB\n08/08/2004",           "08/08/2004"),
    ("DOB. 08/08/2004",           "08/08/2004"),
    ("DOB:08/08/2004Female",      "08/08/2004"),
    ("DOB: 08082004",             "08/08/2004"),
    ("DOB: 08 08 2004",           "08/08/2004"),
    ("Date of Birth: 08-08-2004", "08/08/2004"),
    ("DOB: 20040808",             "08/08/2004"),
    ("DOB: 080804",               "08/08/2004"),
]

print("=== DOB Extraction ===")
all_ok = True
for text, expected in dob_cases:
    got = fe._extract_dob(text)
    ok  = (got == expected)
    if not ok:
        all_ok = False
    print(f"  {'OK' if ok else 'FAIL'} | input: {text!r:<35} | got: {got!r} (expected: {expected!r})")
print(f"  All DOB extraction tests {'PASSED' if all_ok else 'FAILED'}\n")

# ── DOB validation smoke test ─────────────────────────────────────────────────
val_cases = [
    "08/08/2004", "08-08-2004", "08.08.2004", "2004-08-08",
    "08 08 2004",
]
print("=== DOB Validation ===")
for dob in val_cases:
    ok, detail = vs._validate_dob(dob)
    print(f"  {'OK' if ok else 'FAIL'} | {dob!r:<20} | {detail}")

# ── Face detection smoke test ─────────────────────────────────────────────────
images = {
    "Aadhaar":  "government_test_assets/aadhaar/images/aadhaar_0000.png",
    "PAN":      "government_test_assets/pan/images/pan_0000.png",
    "Passport": "government_test_assets/passport/images/passport_0000.png",
}

print("\n=== Face Detection ===")
for label, img_path in images.items():
    res = FraudDetectionService.detect(img_path)
    fd  = res.get("signals", {}).get("face_presence", {})
    count   = fd.get("face_count", 0)
    cascade = fd.get("cascade_used", "n/a")
    no_face = "NO_FACE_DETECTED" in res.get("fraud_flags", [])
    print(f"  {'OK' if count > 0 else 'FAIL'} | {label:<8} | faces={count} | cascade={cascade} | NO_FACE_flag={'YES' if no_face else 'no'}")

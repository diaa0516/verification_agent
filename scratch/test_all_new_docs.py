"""
Test script for all 7 newly added document types:
  1. Income Certificate
  2. Caste Certificate
  3. Bank Passbook
  4. Land Records
  5. Ration Card
  6. Domicile Certificate
  7. Vending Certificate

Generates a synthetic PNG image with printed text for each doc type,
then POSTs it to the running /verify-pipeline endpoint and prints results.
"""
import sys, os, json, io, time
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import requests
from PIL import Image, ImageDraw, ImageFont

API_URL = "http://localhost:8000/api/v1/verify-pipeline"

# ──────────────────────────────────────────────────────────────────────────────
# Helpers
# ──────────────────────────────────────────────────────────────────────────────

def make_doc_image(lines: list[str], width=900, height=700, bg="white", fg="black") -> bytes:
    """Render a list of text lines onto a white PNG and return raw bytes."""
    img = Image.new("RGB", (width, height), color=bg)
    draw = ImageDraw.Draw(img)
    try:
        font = ImageFont.truetype("C:/Windows/Fonts/arial.ttf", 24)
        font_title = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 28)
    except Exception:
        font = font_title = ImageFont.load_default()

    y = 40
    for i, line in enumerate(lines):
        f = font_title if i == 0 else font
        draw.text((60, y), line, fill=fg, font=f)
        y += 40

    buf = io.BytesIO()
    img.save(buf, format="PNG")
    return buf.getvalue()


def post_image(name: str, img_bytes: bytes) -> dict:
    files = {"file": (f"{name}.png", img_bytes, "image/png")}
    resp = requests.post(API_URL, files=files, timeout=120)
    resp.raise_for_status()
    return resp.json()


def print_result(doc_label: str, result: dict):
    print(f"\n{'='*70}")
    print(f"  DOCUMENT : {doc_label}")
    print(f"  CLASSIFIED AS : {result.get('document_type', 'N/A')}")
    print(f"  DECISION  : {result.get('decision_result', {}).get('decision', 'N/A')}")
    print(f"  CONFIDENCE: {result.get('decision_result', {}).get('confidence', 'N/A')}")
    print(f"  FRAUD RISK: {result.get('fraud_result', {}).get('fraud_risk', 'N/A')}")
    print(f"  EXTRACTED FIELDS:")
    for k, v in (result.get("extracted_fields") or {}).items():
        print(f"    {k:30s}: {v}")
    verify = result.get("verification_result", {})
    print(f"  PASSED CHECKS : {verify.get('passed_checks', [])}")
    print(f"  FAILED CHECKS : {verify.get('failed_checks', [])}")
    print(f"  REASONS       : {result.get('decision_result', {}).get('reasons', [])}")
    print(f"{'='*70}")


# ──────────────────────────────────────────────────────────────────────────────
# Data
# ──────────────────────────────────────────────────────────────────────────────

income_lines = [
    "INCOME CERTIFICATE",
    "Government of Maharashtra",
    "Certificate No: IC/MH/2024/00456",
    "",
    "This is to certify that Ramesh Kumar",
    "son of Suresh Kumar, residing at",
    "Village: Pune, District: Pune",
    "",
    "Annual Income: Rs. 1,50,000 (One Lakh Fifty Thousand)",
    "",
    "Issued by: Tehsildar, Haveli Taluka",
    "Date: 12/03/2024",
    "",
    "[ GOVERNMENT SEAL ]",
]

caste_lines = [
    "CASTE CERTIFICATE",
    "Government of Bihar",
    "Certificate No: CC/BR/2024/09876",
    "",
    "This is to certify that Rajesh Kumar",
    "son of Mohan Lal, residing at Patna",
    "belongs to Scheduled Caste (SC) category.",
    "",
    "Date: 10/02/2024",
    "[ SEAL OF ISSUING AUTHORITY ]"
]

bank_lines = [
    "STATE BANK OF INDIA",
    "Savings Account Passbook",
    "",
    "Account Holder : Priya Sharma",
    "Account Number : 31234567890",
    "IFSC Code      : SBIN0012345",
    "Branch         : Andheri East, Mumbai - 400069",
    "MICR Code      : 400002051"
]

land_lines = [
    "LAND RECORDS - RECORD OF RIGHTS",
    "Government of Rajasthan",
    "Khasra No: 124/5",
    "Khatauni No: 45",
    "",
    "Owner Name: Vikram Singh",
    "Total Land Area: 4.5 Acres",
    "Village: Jodhpur",
    "",
    "Date: 01/04/2024"
]

ration_lines = [
    "DEPARTMENT OF FOOD & CIVIL SUPPLIES",
    "RATION CARD",
    "Government of Uttar Pradesh",
    "Ration Card No: RC543210987",
    "Card Type: BPL",
    "",
    "Head of Family: Savita Devi",
    "Total Members: 4",
    "Family Members:",
    "1. Savita Devi (Self)",
    "2. Anil Kumar (Son)",
    "3. Aarti Kumari (Daughter)",
    "4. Sunil Kumar (Son)"
]

domicile_lines = [
    "DOMICILE CERTIFICATE",
    "Revenue Department, Government of Karnataka",
    "Certificate No: DOM/KA/2024/5678",
    "",
    "This is to certify that Anjali Reddy",
    "daughter of Venkat Reddy, is a",
    "Bonafide Resident of State: Karnataka",
    "District: Bengaluru",
    "",
    "Date: 05/01/2024"
]

vending_lines = [
    "MUNICIPAL CORPORATION OF DELHI",
    "STREET VENDOR VENDING CERTIFICATE",
    "ULB-TVC Recommendation Letter",
    "Vendor ID: NDMC/2024/00789",
    "",
    "This is to certify that Santosh Kumar",
    "is registered as a Street Vendor.",
    "Vending Zone: Connaught Place, Zone 1",
    "Category: Mobile Vending",
    "",
    "Date: 22/05/2024"
]


# ──────────────────────────────────────────────────────────────────────────────
# Run tests
# ──────────────────────────────────────────────────────────────────────────────

def main():
    # wait briefly for server if just started
    print("Waiting for server to be ready...")
    for attempt in range(10):
        try:
            requests.get("http://localhost:8000/api/v1/health", timeout=5)
            print("Server is ready.\n")
            break
        except Exception:
            time.sleep(3)
    else:
        print("ERROR: Server not reachable at http://localhost:8000 — make sure run.py is running.")
        sys.exit(1)

    tests = [
        ("Income Certificate",     income_lines),
        ("Caste Certificate",      caste_lines),
        ("Bank Passbook",          bank_lines),
        ("Land Records",           land_lines),
        ("Ration Card",            ration_lines),
        ("Domicile Certificate",   domicile_lines),
        ("Vending Certificate",    vending_lines),
    ]

    all_passed = True
    for label, lines in tests:
        print(f"\n>>> Submitting: {label}...")
        try:
            img_bytes = make_doc_image(lines)
            result = post_image(label.replace(" ", "_"), img_bytes)
            print_result(label, result)
            decision = result.get("decision_result", {}).get("decision", "")
            if decision not in ("APPROVED", "MANUAL_REVIEW"):
                print(f"  [!]  Unexpected decision: {decision}")
                all_passed = False
            else:
                print(f"  [OK]  Decision acceptable: {decision}")
        except Exception as e:
            print(f"  [FAIL]  FAILED: {e}")
            all_passed = False

    print("\n" + ("="*70))
    print("ALL TESTS PASSED [OK]" if all_passed else "SOME TESTS NEED REVIEW [!]")
    print("="*70)


if __name__ == "__main__":
    main()

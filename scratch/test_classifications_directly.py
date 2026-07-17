import sys
sys.path.insert(0, '.')

from app.services.classification_service import ClassificationService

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

user_uploaded_text = """
12512506226010455515
8943
.
sf.
adid d a 3af  3ne.
af 
 
RO-Q3
,90,000
,R0,000
R3-8
,80,000
Ro8-0y
Hr .f  i f   r  3e
39.
/y
9.
8888888984
.
8/
3.
8.
Digitally signed by
NIHN KISAN BODKE
TAHSILOFFICE KA
Date:2025-06-23 11:4
AM
4
4
f3//
Printed By-OTiD VLE Name Setu Suvidha Kendra Kalyan.Date:23/06/2025 11:45AM
"""

tests = [
    ("Income Certificate (Synthetic)", income_lines),
    ("Caste Certificate (Synthetic)", caste_lines),
    ("Bank Passbook (Synthetic)", bank_lines),
    ("Land Records (Synthetic)", land_lines),
    ("Ration Card (Synthetic)", ration_lines),
    ("Domicile Certificate (Synthetic)", domicile_lines),
    ("Vending Certificate (Synthetic)", vending_lines),
    ("User Uploaded Image Text", user_uploaded_text.splitlines())
]

all_passed = True
for name, lines in tests:
    text = "\n".join(lines)
    doc_type = ClassificationService.classify(text)
    print(f"{name:35s} -> {doc_type}")
    if "Synthetic" in name:
        expected = name.split(" (")[0].upper().replace(" ", "_")
        if doc_type != expected:
            print(f"  [ERROR] Expected {expected}, got {doc_type}")
            all_passed = False

if all_passed:
    print("\nALL CLASSIFICATION TESTS PASSED DIRECTLY!")
else:
    print("\nSOME CLASSIFICATION TESTS FAILED!")

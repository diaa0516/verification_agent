import sys
import os
import re
from typing import Optional

def custom_extract_name(text: str, doc_type: str = "GENERIC") -> Optional[str]:
    # 1. Try explicit label first
    label_match = re.search(
        r"(?:Name|Full Name)[: \t\r\n]+([A-Za-z \t\.\'-]{3,50})", text, re.IGNORECASE
    )
    if label_match:
        val = label_match.group(1).strip()
        return re.sub(r"\s+", " ", val)

    # 2. Prepare lines and filter out forbidden/noisy lines
    forbidden_words = {
        "government", "india", "unique", "identification", "authority", "uidai",
        "income", "tax", "department", "republic", "passport", "driving", "licence",
        "license", "transport", "union", "territory", "state", "card", "identity",
        "dob", "date", "birth", "year", "gender", "male", "female", "transgender",
        "father", "mother", "husband", "wife", "address", "enrollment", "registration",
        "signature", "holder", "valid", "expiry", "issue", "rto", "national", "regional",
        "director", "commissioner", "deputy", "office", "official", "ministry", "home",
        "affairs", "permanent", "account", "number", "cardholder", "validity", "issued",
        "belgique", "belgium", "royaume", "kingdom", "nationalite", "nationality",
        "signature", "holder", "pasport", "travel", "document", "surname", "given", "names",
        "govt", "of"
    }

    def is_valid_name_candidate(line: str) -> bool:
        line_clean = line.strip()
        if not line_clean:
            return False
        # Must start with letter, only contain letters, spaces, dots, single quotes, hyphens
        if not re.match(r"^[A-Za-z][A-Za-z \t\.\'-]{3,45}$", line_clean):
            return False
        # Check number of words (must be >= 2)
        words = line_clean.split()
        if len(words) < 2:
            return False
        # Check for forbidden words
        for w in words:
            if w.lower() in forbidden_words:
                return False
        # Average word length should be >= 2.5
        avg_len = sum(len(w) for w in words) / len(words)
        if avg_len < 2.5:
            return False
        return True

    lines = [line.strip() for line in text.splitlines()]
    
    # 3. Proximity search: find lines containing DOB, Gender, or Aadhaar/PAN pattern
    # and look at lines above them.
    anchor_indices = []
    for i, line in enumerate(lines):
        if re.search(r"\b(dob|birth|yob|born|male|female|m/f|gender)\b", line, re.IGNORECASE):
            anchor_indices.append(i)
        elif re.search(r"\b\d{4}[\s\-]?\d{4}[\s\-]?\d{4}\b", line): # Aadhaar number
            anchor_indices.append(i)
        elif re.search(r"\b[A-Z]{5}[0-9]{4}[A-Z]\b", line): # PAN number
            anchor_indices.append(i)

    # Look at lines above each anchor (up to 4 lines above)
    for anchor_idx in anchor_indices:
        candidates = []
        for offset in range(1, 5):
            prev_idx = anchor_idx - offset
            if prev_idx >= 0:
                cand = lines[prev_idx]
                if is_valid_name_candidate(cand):
                    candidates.append((offset, cand))
        
        if candidates:
            # For PAN card, the Holder's Name is usually above the Father's Name (further from DOB)
            if doc_type == "PAN" and len(candidates) >= 2:
                # Sort by offset descending to get the one further from DOB
                candidates.sort(key=lambda x: x[0], reverse=True)
                return re.sub(r"\s+", " ", candidates[0][1])
            else:
                # Default: return the closest valid candidate (first in candidates list)
                return re.sub(r"\s+", " ", candidates[0][1])

    # 4. Fallback: Search all lines globally and return the first valid candidate
    for line in lines:
        if is_valid_name_candidate(line):
            return re.sub(r"\s+", " ", line)

    return None

if __name__ == "__main__":
    # Test case 1: The user's specific case
    user_ocr = """
TT BER
3ITEITTHIRE HRER
Government of India
SR T ET
Unique Identification Authority of India
Enrollment No: 1234/56789/12345
To
Anklta Rajesh Dedhia
Ankita Rajesh Dedhia
DOB: 08/08/2004
Female
9100 6530 5596
"""
    # Test case 2: Aadhaar 0000 case (where Name is followed by newline)
    aadhaar_ocr = """
UNIQUE IDENTIFICATION AUTHORITY OF INDIA
AADHAAR CARD
AADHAAR NUMBER
ISSUE
05
3266 9185 8624
PINCC:TE:
NAME
HAMSINI VORA
FATHER'S NAME
QARIN JOHAL
DATE OF BIRTH
20/02/1950
GENDER
MALE
ADDRESS: 77, PAN...
"""

    # Test case 3: PAN 0000 case
    pan_ocr = """
INCOME TAX DEPARTMENT
GOVT OF INDIA
YAHVI VARGHESE
BHAVANI VORA
29/08/1966
Permanent Account Number
SBTSC2561S
"""
    
    name1 = custom_extract_name(user_ocr, "AADHAAR")
    name2 = custom_extract_name(aadhaar_ocr, "AADHAAR")
    name3 = custom_extract_name(pan_ocr, "PAN")
    
    print(f"Extracted Name 1: '{name1}' (Expected: Ankita Rajesh Dedhia / Anklta Rajesh Dedhia)")
    print(f"Extracted Name 2: '{name2}' (Expected: HAMSINI VORA)")
    print(f"Extracted Name 3: '{name3}' (Expected: YAHVI VARGHESE)")

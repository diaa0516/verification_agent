import re
from datetime import datetime
from typing import Optional

def extract_dob(text: str) -> Optional[str]:
    # 1. Try label-preceded patterns first (matches even if glued or without separators)
    # DOB label followed by optional colons, spaces, dots, newlines, and then a date pattern.
    label_patterns = [
        # Label followed by date with separators (e.g. / - . space)
        r"(?:DOB|Date of Birth|Born|D\.O\.B|Birth)[:\s\-\.]*(\d{1,2}[\/\-\.\s]+\d{1,2}[\/\-\.\s]+\d{2,4})",
        # Label followed by 8-digit date without separators (e.g. 08082004 or 20040808)
        r"(?:DOB|Date of Birth|Born|D\.O\.B|Birth)[:\s\-\.]*(\d{8})",
        # Label followed by 6-digit date (e.g. 080804)
        r"(?:DOB|Date of Birth|Born|D\.O\.B|Birth)[:\s\-\.]*(\d{6})",
        # Label followed by 4-digit year (e.g. 2004)
        r"(?:DOB|Date of Birth|Born|D\.O\.B|Birth)[:\s\-\.]*(\d{4})",
    ]
    
    raw_date = None
    for pattern in label_patterns:
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            raw_date = match.group(1).strip()
            break

    if not raw_date:
        # 2. Fallback: Standalone dates (no label, with separators)
        standalone_patterns = [
            r"(\d{1,2}[\/\-\.]\d{1,2}[\/\-\.]\d{4})",
            r"(\d{4}[\/\-\.]\d{1,2}[\/\-\.]\d{1,2})",
            r"\b(\d{8})\b",
        ]
        for pattern in standalone_patterns:
            match = re.search(pattern, text)
            if match:
                raw_date = match.group(1).strip()
                break

    if not raw_date:
        return None

    # Standardize the extracted raw_date to DD/MM/YYYY
    # Clean up non-digit, non-separator chars
    cleaned = re.sub(r"[^\d/\-\.\s]", "", raw_date).strip()
    
    # Try parsing with separators
    normalized_sep = re.sub(r"[\-\.\s]+", "/", cleaned)
    for fmt, regex in [("%d/%m/%Y", r"^\d{1,2}/\d{1,2}/\d{4}$"), 
                       ("%Y/%m/%d", r"^\d{4}/\d{1,2}/\d{1,2}$"),
                       ("%d/%m/%y", r"^\d{1,2}/\d{1,2}/\d{2}$")]:
        if re.match(regex, normalized_sep):
            try:
                dt = datetime.strptime(normalized_sep, fmt)
                if 1900 <= dt.year <= datetime.now().year + 1:
                    return dt.strftime("%d/%m/%Y")
            except ValueError:
                pass

    # Try parsing digit-only string (no separators)
    digits_only = re.sub(r"\D", "", cleaned)
    if len(digits_only) == 8:
        # Try both formats, but ensure the year is between 1900 and current year + 1
        for fmt in ["%d%m%Y", "%Y%m%d"]:
            try:
                dt = datetime.strptime(digits_only, fmt)
                if 1900 <= dt.year <= datetime.now().year + 1:
                    return dt.strftime("%d/%m/%Y")
            except ValueError:
                pass
    elif len(digits_only) == 6:
        for fmt in ["%d%m%y", "%y%m%d"]:
            try:
                dt = datetime.strptime(digits_only, fmt)
                if dt.year > datetime.now().year:
                    dt = dt.replace(year=dt.year - 100)
                if 1900 <= dt.year <= datetime.now().year + 1:
                    return dt.strftime("%d/%m/%Y")
            except ValueError:
                pass
    elif len(digits_only) == 4:
        # Year only
        year_val = int(digits_only)
        if 1900 <= year_val <= datetime.now().year + 1:
            return f"01/01/{year_val}"

    return raw_date  # Return original if parsing failed

if __name__ == "__main__":
    test_cases = [
        "DOB: 08/08/2004",
        "DOB\n08/08/2004",
        "DOB. 08/08/2004",
        "DOB:08/08/2004Female",
        "DOB: 08082004",
        "DOB: 08 08 2004",
        "Date of Birth: 08-08-2004",
        "DOB: 08082004Female",
        "08/08/2004Male",
        "No label but 08/08/2004 present",
        "Glued 08/08/2004glued",
        "DOB: 20040808",
        "DOB: 080804",
        "DOB: 2004",
    ]
    
    for tc in test_cases:
        res = extract_dob(tc)
        print(f"Input: '{tc:<35}' => Extracted & Standardized DOB: '{res}'")

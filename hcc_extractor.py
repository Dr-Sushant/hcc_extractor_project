import pandas as pd
import re

# Load the cleaned ICD-HCC mapping file once
df = pd.read_csv("icd_hcc_cleaned.csv")
df.dropna(subset=["ICD-10-CM Codes", "HCC Code"], inplace=True)

# Function to expand ICD-10 ranges (e.g., C92.00–C92.02)
def expand_icd_codes(code_string):
    if not isinstance(code_string, str):
        return []
    expanded_codes = []
    for part in code_string.split(","):
        part = part.strip()
        if "-" in part and not part.endswith("-"):
            try:
                prefix = re.match(r"([A-Z]\d+)", part).group(1)
                start = part.split("-")[0].strip()
                end = part.split("-")[1].strip()
                if len(start) == len(end):
                    expanded_codes.append(start)
                    expanded_codes.append(end)
                else:
                    expanded_codes.append(part)  # fallback if non-numeric
            except:
                expanded_codes.append(part)
        else:
            expanded_codes.append(part)
    return [code.strip().upper() for code in expanded_codes if code]

# Build lookup dictionary: ICD → (HCC, Description)
icd_to_hcc = {}
for _, row in df.iterrows():
    icd_codes = expand_icd_codes(row["ICD-10-CM Codes"])
    hcc_code = str(row["HCC Code"]).strip()
    desc = str(row["HCC Category Description"]).strip()
    for icd in icd_codes:
        icd_to_hcc[icd] = (hcc_code, desc)

# Keywords to ICD mapping (for clinical text input)
keyword_icd_map = {
    "diabetes": "E11.9",
    "type 2 diabetes": "E11.9",
    "ckd": "N18.3",
    "chronic kidney disease": "N18.3",
    "copd": "J44.9",
    "hiv": "B20",
    "sepsis": "R65.20",
    "leukemia": "C92.00",
    "depression": "F32.9",
}

# Extraction function used in Streamlit
def extract_hcc_codes(text):
    found = []

    # Try to find ICD-10 codes (alphanumeric codes like E11.9 or J44)
    icd_codes = re.findall(r"[A-Z][0-9]{2}[A-Z0-9\.]{0,4}", text.upper())

    # Add keyword-based ICDs
    for keyword, icd in keyword_icd_map.items():
        if re.search(rf"\b{keyword}\b", text.lower()):
            icd_codes.append(icd)

    # Deduplicate
    icd_codes = list(set(icd_codes))

    # Match to HCCs
    for icd in icd_codes:
        match = icd_to_hcc.get(icd)
        if match:
            hcc_code, desc = match
            found.append((icd, hcc_code, desc))

    return found

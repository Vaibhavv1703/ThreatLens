import re
import json
from extract import extract_cve

CVE_ID_PATTERN = re.compile(r"^CVE-\d{4}-\d{4,}$")
EXAMPLE_CVE = "CVE-2026-99999"
cve_id = EXAMPLE_CVE

# cve_id = input("Enter a CVE-ID (CVE-2026-99999): ")

if(not CVE_ID_PATTERN.fullmatch(cve_id)):
    raise ValueError("Ivalid CVE-ID entered")

cve_record = extract_cve(cve_id)
print(json.dumps(cve_record, indent=3))
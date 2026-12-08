import requests
import json

NVD_API_URL = "https://services.nvd.nist.gov/rest/json/cves/2.0"

def extract_cve(cve_id):
    response = requests.get(
            NVD_API_URL, 
            params={"cveId": cve_id}, 
            timeout=20
        )
    response.raise_for_status() # If 4xx or 5xx received
    data = response.json()

    vulnerabilities = data.get("vulnerabilities")
    if not vulnerabilities:
        raise ValueError("No CVE record found.")

    vulnerability = vulnerabilities[0]

    cve = vulnerability.get("cve")

    descriptions = cve['descriptions']
    description = None

    for desc in descriptions:
        if(desc.get("lang") == 'en'):
            description = desc.get("value")
            break


    published = cve.get("published") 
    lastModified = cve.get("lastModified")

    metrics = cve.get("metrics", {})
    version = None
    base_score = None
    base_severity = None
    
    CVSSmetrics = (
        metrics.get("cvssMetricV40")
        or  metrics.get("cvssMetricV31")
        or metrics.get("cvssMetricV30")
        or metrics.get("cvssMetricV2")
    )

    if CVSSmetrics:
        CVSSdata = CVSSmetrics[0].get("cvssData")

        if isinstance(CVSSdata, dict):
            version = CVSSdata.get("version")
            base_score = CVSSdata.get("baseScore")
            base_severity = CVSSdata.get("baseSeverity") or CVSSmetrics[0].get("baseSeverity")
            

    affected = cve.get("affected")
    affectedData = []
    if affected:
        for item in affected:
            affectedData.extend(item.get("affectedData", []))
                
    weaknesses = cve.get("weaknesses", [])
    weakness_value = []
    for weakness in weaknesses:
        for desc in weakness.get("description"):
            if desc.get("lang") == "en":
                weakness_value.append(desc.get("value"))
                break

    references = cve.get("references")


    cve_record = {
        "id": cve_id,
        "description": description,
        "published": published,
        "last_modified": lastModified,
        "cvss": {
            "version": version, 
            "base_score": base_score,
            "severity": base_severity
        },
        "affected_products": affectedData,
        "weaknesses": weakness_value,
        "references": references
    }

    return cve_record
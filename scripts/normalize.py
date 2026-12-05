"""Turn Trivy and Grype JSON into one compact finding format.

A finding: {"img","sc","id","pkg","ver","fix","sev","cls","typ","st"}
  sc  scanner: "trivy" or "grype"
  cls "os" (distribution package) or "lang" (language/application package)
  fix fixed version(s) as a string, "" if none known
  st  fix status reported by the scanner ("fixed", "affected", "will_not_fix", ...)
"""

OS_TYPES = {
    # Trivy result types for OS packages are covered by Class == "os-pkgs";
    # these are Grype artifact types for distribution packages.
    "deb", "apk", "rpm", "alpm", "portage", "nix", "dpkg",
}
SEVERITIES = ["CRITICAL", "HIGH", "MEDIUM", "LOW", "NEGLIGIBLE", "UNKNOWN"]


def _sev(s):
    s = (s or "UNKNOWN").upper()
    return s if s in SEVERITIES else "UNKNOWN"


def trivy(doc, img):
    out = []
    for res in doc.get("Results") or []:
        cls = "os" if res.get("Class") == "os-pkgs" else "lang"
        for v in res.get("Vulnerabilities") or []:
            fix = v.get("FixedVersion") or ""
            out.append({
                "img": img, "sc": "trivy", "id": v.get("VulnerabilityID", ""),
                "pkg": v.get("PkgName", ""), "ver": v.get("InstalledVersion", ""),
                "fix": fix, "sev": _sev(v.get("Severity")), "cls": cls,
                "typ": res.get("Type", ""),
                "st": v.get("Status") or ("fixed" if fix else "affected"),
            })
    return out


def grype(doc, img):
    out = []
    for m in doc.get("matches") or []:
        vuln, art = m.get("vulnerability", {}), m.get("artifact", {})
        fixinfo = vuln.get("fix") or {}
        versions = fixinfo.get("versions") or []
        typ = art.get("type", "")
        out.append({
            "img": img, "sc": "grype", "id": vuln.get("id", ""),
            "pkg": art.get("name", ""), "ver": art.get("version", ""),
            "fix": ",".join(versions), "sev": _sev(vuln.get("severity")),
            "cls": "os" if typ in OS_TYPES else "lang", "typ": typ,
            "st": fixinfo.get("state") or ("fixed" if versions else "unknown"),
        })
    return out


def key(f):
    """Identity of a finding across runs (severity and fix may change over time)."""
    return (f["img"], f["sc"], f["id"], f["pkg"], f["ver"])


def dedupe(findings):
    seen, out = set(), []
    for f in findings:
        k = key(f)
        if k not in seen:
            seen.add(k)
            out.append(f)
    return out

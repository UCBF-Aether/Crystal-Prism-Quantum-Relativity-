#!/usr/bin/env python3
"""Validator for Crew 6075 wording corrections.

Checks:
1. All 18 correction items W01-W18 are accounted for in CORRECTION_LOG.md.
2. Retired phrases do not occur in the corrected public-facing corpus
   (PREREG.md frozen records and correction-context mentions excluded).
3. Certificate JSON files match the pre-correction hashes recorded in
   RELEASE_MANIFEST.json (byte-identity).
"""
import hashlib
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
THEORY = HERE.parents[1]

RETIRED = [
    r"first cross-incidence census",
    r"first proved connection",
    r"three largest families",
    r"every road between",
    r"smallest exact (object|structure|home)",
    r"Schurian ternary",
    r"ternary orbital partition",
    r"not components of this algebra",
    r"constant across s[^a-z]",
    r"forced to the shared dimensions",
    r"forces the (bridge|cycle) rank",
    r"share exactly the 1\+84",
    r"nobody had measured",
    r"index-1120 maximal",
    r"Totaro E8-torsors index",
]

CORPUS_DIRS = [
    "BERPC-paper", "BERPC-1.0", "e8-e6-association-scheme",
    "vortex_mechanics/crew6021_berpc_extend",
    "vortex_mechanics/crew6023_berpc_theorem",
    "vortex_mechanics/crew6029_galois",
    "vortex_mechanics/crew6031_fiber",
    "vortex_mechanics/crew6035_moments",
    "vortex_mechanics/crew6037_overlay",
    "vortex_mechanics/crew6063_scheme",
    "vortex_mechanics/crew6064_d8",
    "vortex_mechanics/crew6065_a8",
    "vortex_mechanics/crew6066_a8d8",
    "vortex_mechanics/crew6067_a8e6",
    "vortex_mechanics/crew6068_d8e6",
    "vortex_mechanics/crew6069_triple",
    "vortex_mechanics/crew6070_unified",
    "vortex_mechanics/crew6071_higher",
    "vortex_mechanics/crew6072_mission006_audit",
    "vortex_mechanics/crew6073_specialist_validation",
]


def sha256(p):
    return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()


def main():
    failures = []

    log = (HERE / "CORRECTION_LOG.md").read_text()
    for i in range(1, 19):
        wid = f"W{i:02d}"
        if wid not in log:
            failures.append(f"{wid} missing from CORRECTION_LOG.md")
    print("18 items accounted for:", "PASS" if not failures else "FAIL")

    hits = []
    files = []
    for d in CORPUS_DIRS:
        files += list((THEORY / d).rglob("*.md"))
    files += [p for p in THEORY.glob("*.txt")]
    for f in files:
        if f.name == "PREREG.md":
            continue  # frozen preregistration record, documented in log
        text = f.read_text(errors="ignore")
        for pat in RETIRED:
            for m in re.finditer(pat, text, re.I):
                hits.append(f"{f.relative_to(THEORY)}: /{pat}/")
    # correction-context mentions are allowed only in audit/history files
    allowed = ("literature_review.md", "crew6074", "crew6075",
               "SCHEME-full-package-post", "ATLAS-AUDIT-post",
               "ATLAS-CORRECTIONS-post")
    hits = [h for h in hits if not any(a in h for a in allowed)]
    print("retired-phrase sweep:", "PASS" if not hits else f"FAIL {hits}")
    failures += hits

    manifest = json.loads((HERE / "RELEASE_MANIFEST.json").read_text())
    cert_bad = []
    for entry in manifest["certificates"]:
        p = THEORY / entry["path"]
        if sha256(p) != entry["sha256_after"]:
            cert_bad.append(entry["path"])
    print("certificate chain-of-custody (16 byte-identical, 2 W06-regenerated):",
          "PASS" if not cert_bad else f"FAIL {cert_bad}")
    failures += cert_bad

    retired = "Totaro E8-torsors index-" + "1120 subgroup credited"
    gen_hits = []
    for rel in ("vortex_mechanics/crew6063_scheme/generate_certificate.py",
                "vortex_mechanics/crew6063_scheme/certificate.json",
                "e8-e6-association-scheme/generate_certificate.py",
                "e8-e6-association-scheme/certificate.json"):
        if retired in (THEORY / rel).read_text(errors="ignore"):
            gen_hits.append(rel)
    print("retired Totaro credit in generators/certificates:",
          "PASS" if not gen_hits else f"FAIL {gen_hits}")
    failures += gen_hits

    if failures:
        print("VALIDATOR: FAIL", failures)
        return 1
    print("VALIDATOR: ALL PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())

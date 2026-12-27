#!/usr/bin/env python3
"""Verify root system, shells, positions, manifest hashes."""
import hashlib
from pathlib import Path

from _berpc_verify_common import (CERT_DIR, check, load, pkey, roots, sh,
                                  shells)

cert = load("a2_orbits.json")
claims = cert["claims"]
check(len(roots) == claims["roots"] == 240, "root count")
check(len(shells) == claims["shells"] == 12, "shell count")
origin = ((0, 0),) * 3
positions = {pkey(r) for r in roots}
# 4 roots project to the origin; 136 nonzero positions + origin = 137.
check(origin in positions, "origin position present")
check(len(positions) == claims["positions_incl_origin"] == 137,
      f"positions {len(positions)} != 137")
check([sh.count(i) for i in range(12)] == claims["shell_root_counts"],
      "shell root counts")
check(claims["shell_root_counts"] ==
      [4, 16, 6, 24, 48, 12, 24, 48, 24, 16, 12, 6], "shell counts value")

manifest = (CERT_DIR / "manifest.sha256").read_text().strip().splitlines()
seen = set()
for line in manifest:
    digest, name = line.split("  ", 1)
    seen.add(name)
    actual = hashlib.sha256((CERT_DIR / name).read_bytes()).hexdigest()
    check(actual == digest, f"manifest hash mismatch: {name}")
check(seen == {"a2_orbits.json", "branching.json", "d5_signature.json",
               "generate_certificates.py"}, "manifest file set")
print("verify_roots: 240 roots, 12 shells, 137 positions, manifest OK")

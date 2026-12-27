#!/usr/bin/env python3
"""Adversarial tests: corrupt the certificate, REFRESH the manifest
(so rejection cannot be by hash), and require the independent
verifier to reject for mathematical reasons. Positive control first.
"""
import copy
import hashlib
import json
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
cert = json.loads((HERE / "certificate.json").read_text())
SIGMA_STAR = [4, 0, 0, 0, 0, 0, 24, 0, 0, 0, 12, 0]


def run(c):
    with tempfile.TemporaryDirectory() as td:
        p = Path(td) / "certificate.json"
        p.write_text(json.dumps(c, separators=(",", ":")) + "\n")
        digest = hashlib.sha256(p.read_bytes()).hexdigest()
        (Path(td) / "manifest.sha256").write_text(
            f"{digest}  certificate.json\n")
        r = subprocess.run(
            [sys.executable, str(HERE / "verify_independent.py"),
             "--cert-dir", td],
            capture_output=True, text=True)
        return r.returncode


cases = []

def case(name, mutate):
    c = copy.deepcopy(cert)
    mutate(c)
    cases.append((name, c))

case("drop one D5", lambda c: c["d5"].pop(0))
case("duplicate one D5 over another",
     lambda c: c["d5"].__setitem__(1, copy.deepcopy(c["d5"][0])))
def _fake_star(c):
    for e in c["d5"]:
        if e["signature"] != SIGMA_STAR:
            e["signature"] = list(SIGMA_STAR)
            return
case("fake second sigma* signature", _fake_star)
def _alter_star(c):
    for e in c["d5"]:
        if e["signature"] == SIGMA_STAR:
            e["signature"][6] = 23
            return
case("alter sigma* occupancy 24->23", _alter_star)
def _alter_root(c):
    e = c["d5"][0]
    e["roots"][0] = (e["roots"][0] + 1) % 240
case("alter one D5 root index", _alter_root)
case("drop one E6", lambda c: c["e6"].pop(0))
def _alter_containing(c):
    c["d5"][0]["e6_containing"] = c["d5"][0]["e6_containing"][:3]
case("drop one containing-E6 entry", _alter_containing)
def _alter_simple(c):
    e = c["d5"][0]
    e["simple"][0] = e["simple"][1]  # duplicate: Gram entry 8, want -4
case("corrupt a D5 simple-system witness", _alter_simple)

fails = 0
rc = run(cert)
print(f"positive control: exit {rc} (want 0)")
fails += rc != 0
for name, c in cases:
    rc = run(c)
    ok = rc != 0
    print(f"{'PASS' if ok else 'FAIL'} reject: {name} (exit {rc})")
    fails += not ok
print(f"{len(cases) + 1 - fails}/{len(cases) + 1} adversarial tests pass")
sys.exit(1 if fails else 0)

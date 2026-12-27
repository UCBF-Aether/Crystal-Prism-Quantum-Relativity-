#!/usr/bin/env python3
"""BERPC-1.0 tests: positive controls (verifier accepts genuine
certificates) and adversarial negative controls (verifier must reject
corrupted certificates).  Corruptions are applied to copies in a temp
directory; the real certificates are never touched.  Manifest hashes
are refreshed after corruption where noted, so rejection must come
from the mathematics, not merely from the hash check.
"""
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CERT = ROOT / "CERTIFICATES"
VERIFIER = ROOT / "VERIFIER"
SCRIPTS = ["verify_roots.py", "verify_orbits.py",
           "verify_branching.py", "verify_uniqueness.py"]


def run(script, cert_dir=None):
    cmd = [sys.executable, str(VERIFIER / script)]
    if cert_dir is not None:
        cmd.append(str(cert_dir))
    return subprocess.run(cmd, capture_output=True, text=True)


def refresh_manifest(d):
    lines = []
    for name in ["a2_orbits.json", "branching.json", "d5_signature.json",
                 "generate_certificates.py"]:
        digest = hashlib.sha256((d / name).read_bytes()).hexdigest()
        lines.append(f"{digest}  {name}")
    (d / "manifest.sha256").write_text("\n".join(lines) + "\n")


def corrupted(mutate, refresh=True):
    d = Path(tempfile.mkdtemp(prefix="berpc-corrupt-"))
    for f in CERT.iterdir():
        if f.is_file():
            shutil.copy(f, d / f.name)
    mutate(d)
    if refresh:
        refresh_manifest(d)
    return d


def edit_json(d, name, fn):
    p = d / name
    data = json.loads(p.read_text())
    fn(data)
    p.write_text(json.dumps(data, indent=1, sort_keys=True) + "\n")


results = []


def expect(name, script, cert_dir, should_pass):
    r = run(script, cert_dir)
    ok = (r.returncode == 0) == should_pass
    results.append(ok)
    print(f"{'PASS' if ok else 'FAIL'}  {name}: {script} exit={r.returncode}"
          f" (expected {'0' if should_pass else 'nonzero'})")
    if not ok:
        print(r.stdout[-2000:], r.stderr[-2000:])


# Positive controls: genuine certificates, all four verifiers.
for s in SCRIPTS:
    expect("positive", s, None, True)

# Negative controls (manifest refreshed unless stated).
cases = [
    ("drop one A2 embedding", "verify_orbits.py",
     lambda d: edit_json(d, "a2_orbits.json",
                         lambda c: c["embeddings"].pop())),
    ("duplicate A2 embedding", "verify_orbits.py",
     lambda d: edit_json(d, "a2_orbits.json",
                         lambda c: c["embeddings"].append(c["embeddings"][0]))),
    ("flip A2 signature count", "verify_orbits.py",
     lambda d: edit_json(d, "a2_orbits.json",
                         lambda c: c["signature_table"][0].update(count=999))),
    ("alter embedding root", "verify_orbits.py",
     lambda d: edit_json(d, "a2_orbits.json",
                         lambda c: c["embeddings"][0]["roots"][0].__setitem__(0, 2))),
    ("claim stabilizer 193", "verify_orbits.py",
     lambda d: edit_json(d, "a2_orbits.json",
                         lambda c: c["claims"].update(shell_stabilizer_order=193))),
    ("relabel triplet as singlet", "verify_branching.py",
     lambda d: edit_json(d, "branching.json", lambda c: [
         r.update(sector="singlet") for r in c["roots"]
         if r["sector"] == "triplet"][:1])),
    ("drop branching root", "verify_branching.py",
     lambda d: edit_json(d, "branching.json", lambda c: c["roots"].pop())),
    ("claim triplet 82", "verify_branching.py",
     lambda d: edit_json(d, "branching.json",
                         lambda c: c["claims"].update(triplet=82))),
    ("drop one D5 subsystem", "verify_uniqueness.py",
     lambda d: edit_json(d, "d5_signature.json",
                         lambda c: c["d5_subsystems"].pop())),
    ("fake second 19-position D5", "verify_uniqueness.py",
     lambda d: edit_json(d, "d5_signature.json", lambda c:
                         c["d5_subsystems"][0]["signature"].__setitem__(1, 19))),
    ("alter unique 19 signature", "verify_uniqueness.py",
     lambda d: edit_json(d, "d5_signature.json", lambda c:
                         c["claims"].update(
                             unique_19_signature=[4, 0, 0, 0, 0, 0, 23, 0, 0, 0, 12, 0]))),
    ("tamper without manifest refresh", "verify_roots.py",
     lambda d: edit_json(d, "branching.json",
                         lambda c: c["claims"].update(triplet=82))),
]
for name, script, mutate in cases:
    refresh = name != "tamper without manifest refresh"
    d = corrupted(mutate, refresh=refresh)
    expect(name, script, d, False)
    shutil.rmtree(d)

print(f"\n{sum(results)}/{len(results)} tests passed")
sys.exit(0 if all(results) else 1)

#!/usr/bin/env python3
"""Adversarial suite for Mission 009 reconstruction."""
import copy, json, subprocess, sys
from pathlib import Path
import reconstruct as R

HERE = Path(__file__).resolve().parent
table = json.loads((HERE / "table.json").read_text())["rows"]
passed = 0
def check(name, fn):
    global passed
    fn(); passed += 1; print(f"PASS {name}")

def expect_invalid(name, a, d, e):
    def fn():
        try:
            R.reconstruct(a, d, e)
        except R.InvalidInput:
            return
        raise AssertionError(f"{name} was accepted")
    check(name, fn)

rep = table[3]["canonical_representative"]  # orbit 4 exceptional
A, D, E = rep["A_roots"], rep["D_roots"], rep["E_roots"]

# 1-8 invalid/malformed inputs
expect_invalid("wrong A count", A[:-1], D, E)
expect_invalid("wrong D count", A, D[:-1], E)
expect_invalid("duplicate index", A[:-1] + [A[0]], D, E)
expect_invalid("index out of range", A[:-1] + [240], D, E)
expect_invalid("negative index", A[:-1] + [-1], D, E)
expect_invalid("non-integer index", A[:-1] + ["x"], D, E)
expect_invalid("boolean index", A[:-1] + [True], D, E)
# admissible-size but not a family member: swap one root for an outsider
outsider = next(i for i in range(240) if i not in A)
expect_invalid("non-member A set", A[:-1] + [outsider], D, E)
outsider_d = next(i for i in range(240) if i not in D)
expect_invalid("non-member D set", A, D[:-1] + [outsider_d], E)
# families swapped
expect_invalid("A/D swapped", D, A, E)

def idempotent():
    for r in table:
        rep = r["canonical_representative"]
        c = R.reconstruct(rep["A_roots"], rep["D_roots"], rep["E_roots"])
        assert c["reconstructed_orbit"] == r["orbit_id"]
check("canonical reps reconstruct to own orbit (22/22)", idempotent)

def invariance():
    for r in table:
        rep = r["canonical_representative"]
        for g in (0, 37, 119, 239):
            a = R.act(R.mask_of(rep["A_roots"]), R.REFL[g])
            d = R.act(R.mask_of(rep["D_roots"]), R.REFL[g])
            e = R.act(R.mask_of(rep["E_roots"]), R.REFL[g])
            c = R.reconstruct(R.members(a), R.members(d), R.members(e))
            assert c["reconstructed_orbit"] == r["orbit_id"]
check("Weyl-transformed reps keep orbit (88 cases)", invariance)

def witness_ok():
    r = table[4]  # orbit 5 exceptional partner
    rep = r["canonical_representative"]
    word = [3, 50, 51, 200]
    a = R.apply_word(R.mask_of(rep["A_roots"]), word)
    d = R.apply_word(R.mask_of(rep["D_roots"]), word)
    e = R.apply_word(R.mask_of(rep["E_roots"]), word)
    c = R.reconstruct(R.members(a), R.members(d), R.members(e), witness=True)
    w = c["verification_witness"]["reflection_root_indices_applied_left_to_right"]
    assert R.apply_word(a, w) == R.mask_of(rep["A_roots"])
    assert R.apply_word(d, w) == R.mask_of(rep["D_roots"])
    assert R.apply_word(e, w) == R.mask_of(rep["E_roots"])
check("constructive Weyl witness reaches canonical rep", witness_ok)

def bit_flip_table():
    rows = copy.deepcopy(table)
    rows[3]["bit"] = 1 - rows[3]["bit"]
    keys = [(tuple(r["signature"]), r["type"], r["bit"]) for r in rows]
    assert len(set(keys)) < 22, "bit flip should collide profiles"
check("tampered bit collides profiles (detected)", bit_flip_table)

def profile_collision_free():
    keys = [(tuple(r["signature"]), r["type"], r["bit"]) for r in table]
    assert len(set(keys)) == 22
    joint = [(tuple(r["signature"]), r["type"]) for r in table]
    assert len(set(joint)) == 20
check("no profile collisions; 20 joint -> 22 profiles", profile_collision_free)

def cli_invalid():
    bad = HERE / "_bad_input.json"
    bad.write_text(json.dumps({"A_roots": [0, 1], "D_roots": D, "E_roots": E}))
    p = subprocess.run([sys.executable, str(HERE / "reconstruct.py"), str(bad)],
                       capture_output=True, text=True)
    bad.unlink()
    assert p.returncode == 2 and "error" in p.stderr
check("CLI rejects malformed input with reason", cli_invalid)

def cli_demo():
    p = subprocess.run([sys.executable, str(HERE / "reconstruct.py"),
                        "--demo-orbit", "22"], capture_output=True, text=True)
    assert p.returncode == 0
    assert json.loads(p.stdout)["reconstructed_orbit"] == 22
check("CLI demo-orbit 22", cli_demo)

print(f"ADVERSARIAL {passed}/{passed} PASS")

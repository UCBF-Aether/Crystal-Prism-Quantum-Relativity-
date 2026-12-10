#!/usr/bin/env python3
"""
CPQR — SEAM 4: expand Lisi Table 9 into the 240 quantum numbers.
===============================================================
Cory: "continue." The named next step was to resolve the sqrt(2)
normalization. RESOLVED, from the .tex source:

  * The 8x8 matrix (paper, after Fig. 4) is the PLOT rotation — a pure
    rotation used for the figures.
  * The QUANTUM NUMBERS come from eqs (su3rot) and (rot2), which are
    the same rotations SCALED by 1/sqrt(2).
  * Proof: gluon (x,y,z) = (1,-1,0). su3rot gives (g^3,g^8) = (-1,0),
    matching Table 1. The 8x8 plot matrix gives (-sqrt(2),0), which
    does NOT match. So su3rot/rot2 are the quantum-number maps.

Quantum-number map (raw c1..c8 -> Cartan/quantum numbers), where
c1 = (1/2i)w_T^3, c2 = (1/2)w_S^3, c3 = U^3, c4 = V^3, c5 = w,
c6 = x, c7 = y, c8 = z  (Table 9's columns):
  w_L^3 = c1 + c2            w_R^3 = -c1 + c2        (rot2)
  W^3   = (c3 + c4)/2        B1^3  = (-c3 + c4)/2     (rot2, same form)
  w     = c5
  B_2   = -(c6+c7+c8)/sqrt(6)                        (su3rot)
  g^3   = (-c6 + c7)/2                               (su3rot)
  g^8   = (-c6 - c7 + 2*c8)/(2*sqrt(3))              (su3rot)

This script expands Table 9's 19 multiplets into the 240 raw 8-tuples,
applies the maps, and VALIDATES:
  (a) 240 total;
  (b) every (g^3,g^8) lands on the su(3) root/weight lattice (Table 1);
  (c) gluons have (w_L^3,w_R^3,W^3,B1^3,w) = (0,0,0,0,0);
  (d) the F4/graviweak multiplets have (w,B_2,g^3,g^8) = (0,0,0,0).
Then it saves the 240 quantum-number 8-tuples to JSON for the alignment
step (matching them to OUR standard roots and testing shell grouping).
That alignment is the remaining work — it is NOT done here.

Patterns (from lisi_src/AESToE.tex Table 9):
  "even#" = four (+-1/2) with an EVEN number of minus signs (8 combos)
  "odd#"  = four (+-1/2) with an ODD  number of minus signs (8 combos)
  "two>0" = three (+-1/2) with TWO > 0 (3 combos, the 3 of su(3))
  "one>0" = three (+-1/2) with ONE > 0 (3 combos, the 3-bar)
  "8_V"   = one coordinate +-1, the rest 0 (8 combos)
  "axis"  = (+-1,0,0),(0,+-1,0),(0,0,+-1) (6 combos)
  "two1"  = (1,1,0),(1,0,1),(0,1,1) and negatives (6 combos)
  "A2"    = permutations of (1,-1,0) (6 combos, the su(3) roots)
Run: python3 cpqr_seam4_lisi_quantum.py — prints to console only.
"""

import itertools
import json
import math
import os

SQ3 = math.sqrt(3.0)
SQ6 = math.sqrt(6.0)

H = 0.5


def even_half():
    """Four (+-1/2) with an EVEN number of minus signs (8 combos)."""
    out = []
    for signs in itertools.product((-H, H), repeat=4):
        if sum(1 for s in signs if s < 0) % 2 == 0:
            out.append(signs)
    return out


def odd_half():
    """Four (+-1/2) with an ODD number of minus signs (8 combos)."""
    out = []
    for signs in itertools.product((-H, H), repeat=4):
        if sum(1 for s in signs if s < 0) % 2 == 1:
            out.append(signs)
    return out


def two_pos_half():
    """Three (+-1/2) with TWO > 0 (3 combos)."""
    out = []
    for signs in itertools.product((-H, H), repeat=3):
        if sum(1 for s in signs if s > 0) == 2:
            out.append(signs)
    return out


def one_pos_half():
    """Three (+-1/2) with ONE > 0 (3 combos)."""
    out = []
    for signs in itertools.product((-H, H), repeat=3):
        if sum(1 for s in signs if s > 0) == 1:
            out.append(signs)
    return out


def eight_v():
    """One coordinate +-1, rest 0 (8 combos)."""
    out = []
    for i in range(4):
        for s in (-1.0, 1.0):
            v = [0.0] * 4
            v[i] = s
            out.append(tuple(v))
    return out


def axis():
    """(+-1,0,0),(0,+-1,0),(0,0,+-1) (6 combos)."""
    out = []
    for i in range(3):
        for s in (-1.0, 1.0):
            v = [0.0] * 3
            v[i] = s
            out.append(tuple(v))
    return out


def two_ones():
    """(1,1,0),(1,0,1),(0,1,1) and negatives (6 combos)."""
    out = []
    for combo in itertools.combinations(range(3), 2):
        v = [0.0] * 3
        v[combo[0]] = 1.0
        v[combo[1]] = 1.0
        out.append(tuple(v))
        out.append(tuple(-x for x in v))
    return out


def a2_roots():
    """Permutations of (1,-1,0) (6 combos)."""
    out = set()
    for perm in itertools.permutations((1.0, -1.0, 0.0)):
        out.add(perm)
    return sorted(out)


def signs(n):
    return list(itertools.product((-1.0, 1.0), repeat=n))


# --- expand the 19 multiplets into raw 8-tuples (c1..c8) ---------------
# Each entry: (label, list of raw 8-tuples)
raw_groups = []

# 1. omega_L, omega_R : (±1,±1,0,0,0,0,0,0)
raw_groups.append(("omega_L/R", [
    (a, b, 0, 0, 0, 0, 0, 0) for a, b in signs(2)]))
# 2. W+-, B1+- : (0,0,±1,±1,0,0,0,0)
raw_groups.append(("W/B1", [
    (0, 0, a, b, 0, 0, 0, 0) for a, b in signs(2)]))
# 3. e phi : (±1,±1,±1,±1,0,0,0,0)
raw_groups.append(("e_phi", [
    (a, b, c, d, 0, 0, 0, 0) for a, b, c, d in signs(4)]))
# 4. gen1 leptons (8_S+) : even# half, w=-1/2, (x,y,z)=(-1/2,-1/2,-1/2)
raw_groups.append(("lepton_gen1", [
    (a, b, c, d, -H, -H, -H, -H) for a, b, c, d in even_half()]))
# 5. anti-gen1 leptons : even# half, w=+1/2, (x,y,z)=(+1/2,+1/2,+1/2)
raw_groups.append(("anti_lepton_gen1", [
    (a, b, c, d, H, H, H, H) for a, b, c, d in even_half()]))
# 6. gen1 quarks (u,d) : even# half, w=-1/2, (x,y,z) two>0
raw_groups.append(("quark_gen1", [
    (a, b, c, d, -H, x, y, z)
    for a, b, c, d in even_half() for x, y, z in two_pos_half()]))
# 7. anti-gen1 quarks : even# half, w=+1/2, (x,y,z) one>0
raw_groups.append(("anti_quark_gen1", [
    (a, b, c, d, H, x, y, z)
    for a, b, c, d in even_half() for x, y, z in one_pos_half()]))
# 8. gen2 leptons (8_S-) : odd# half, w=-1/2, (x,y,z)=(+1/2,+1/2,+1/2)
raw_groups.append(("lepton_gen2", [
    (a, b, c, d, -H, H, H, H) for a, b, c, d in odd_half()]))
# 9. anti-gen2 leptons : odd# half, w=+1/2, (x,y,z)=(-1/2,-1/2,-1/2)
raw_groups.append(("anti_lepton_gen2", [
    (a, b, c, d, H, -H, -H, -H) for a, b, c, d in odd_half()]))
# 10. gen2 quarks (c,s) : odd# half, w=+1/2, (x,y,z) two>0
raw_groups.append(("quark_gen2", [
    (a, b, c, d, H, x, y, z)
    for a, b, c, d in odd_half() for x, y, z in two_pos_half()]))
# 11. anti-gen2 quarks : odd# half, w=-1/2, (x,y,z) one>0
raw_groups.append(("anti_quark_gen2", [
    (a, b, c, d, -H, x, y, z)
    for a, b, c, d in odd_half() for x, y, z in one_pos_half()]))
# 12. gen3 leptons (8_V) : 8_V weights, w=+1, (x,y,z)=0
raw_groups.append(("lepton_gen3", [
    (a, b, c, d, 1.0, 0, 0, 0) for a, b, c, d in eight_v()]))
# 13. anti-gen3 leptons : 8_V weights, w=-1, (x,y,z)=0
raw_groups.append(("anti_lepton_gen3", [
    (a, b, c, d, -1.0, 0, 0, 0) for a, b, c, d in eight_v()]))
# 14. gen3 quarks (t,b) : 8_V weights, w=0, (x,y,z) single -1 (3)
raw_groups.append(("quark_gen3", [
    (a, b, c, d, 0, x, y, z)
    for a, b, c, d in eight_v() for x, y, z in
    [(-1.0, 0, 0), (0, -1.0, 0), (0, 0, -1.0)]]))
# 15. anti-gen3 quarks : 8_V weights, w=0, (x,y,z) single +1 (3)
raw_groups.append(("anti_quark_gen3", [
    (a, b, c, d, 0, x, y, z)
    for a, b, c, d in eight_v() for x, y, z in
    [(1.0, 0, 0), (0, 1.0, 0), (0, 0, 1.0)]]))
# 16. gluons : (0,0,0,0,0, su(3) roots)
raw_groups.append(("gluon", [
    (0, 0, 0, 0, 0, x, y, z) for x, y, z in a2_roots()]))
# 17. x1 Phi : (0,0,0,0,-1, axis)
raw_groups.append(("x1_Phi", [
    (0, 0, 0, 0, -1.0, x, y, z) for x, y, z in axis()]))
# 18. x2 Phi : (0,0,0,0,+1, axis)
raw_groups.append(("x2_Phi", [
    (0, 0, 0, 0, 1.0, x, y, z) for x, y, z in axis()]))
# 19. x3 Phi : (0,0,0,0,0, two-ones)
raw_groups.append(("x3_Phi", [
    (0, 0, 0, 0, 0, x, y, z) for x, y, z in two_ones()]))


def quantum(c):
    """Raw (c1..c8) -> quantum numbers (wL3, wR3, W3, B13, w, B2, g3, g8)."""
    c1, c2, c3, c4, c5, c6, c7, c8 = c
    return (
        c1 + c2,                       # w_L^3 (rot2)
        -c1 + c2,                      # w_R^3 (rot2)
        (c3 + c4) / 2.0,               # W^3
        (-c3 + c4) / 2.0,              # B_1^3
        c5,                            # w
        -(c6 + c7 + c8) / SQ6,         # B_2 (su3rot)
        (-c6 + c7) / 2.0,              # g^3 (su3rot)
        (-c6 - c7 + 2.0 * c8) / (2.0 * SQ3),  # g^8 (su3rot)
    )


# --- validate -------------------------------------------------------------
print("=" * 78)
print("SEAM 4 — Table 9 expanded, quantum numbers via su3rot/rot2".center(78))
print("=" * 78)
print()

total = sum(len(g) for _, g in raw_groups)
print(f"  multiplets: {len(raw_groups)}; total raw roots: {total}")
assert total == 240, total
for label, g in raw_groups:
    print(f"    {label:18s} n = {len(g)}")

# (b) every (g^3,g^8) on the su(3) root/weight lattice (Table 1)
TARGET = {
    (1.0, 0.0), (-1.0, 0.0),
    (0.5, SQ3 / 2), (-0.5, -SQ3 / 2),
    (0.5, -SQ3 / 2), (-0.5, SQ3 / 2),
    (0.5, 1.0 / (2 * SQ3)), (-0.5, 1.0 / (2 * SQ3)),
    (0.0, -1.0 / SQ3),
    (-0.5, -1.0 / (2 * SQ3)), (0.5, -1.0 / (2 * SQ3)),
    (0.0, 1.0 / SQ3),
    (0.0, 0.0),
}
TOL = 1e-9
all_q = []
bad = 0
for label, g in raw_groups:
    for c in g:
        q = quantum(c)
        all_q.append((label, q))
        g3, g8 = q[6], q[7]
        if not any(abs(g3 - a) < TOL and abs(g8 - b) < TOL
                   for a, b in TARGET):
            bad += 1
            if bad <= 5:
                print(f"    OFF-LATTICE {label}: (g3,g8)=({g3:.4f},{g8:.4f})")
print()
print(f"  (b) (g^3,g^8) off the su(3) lattice: {bad}/240")
assert bad == 0, "off-lattice quantum numbers — expansion or map wrong"

# (c) gluons have (wL3,wR3,W3,B13,w) = 0
gl = [q for label, q in all_q if label == "gluon"]
assert all(abs(v) < TOL for q in gl for v in q[:5]), "gluon first-five not 0"
print("  (c) gluons have (wL3,wR3,W3,B13,w) = (0,0,0,0,0): OK")

# (d) graviweak multiplets (omega, W, e_phi) have (w,B2,g3,g8) = 0
gw = [q for label, q in all_q
      if label in ("omega_L/R", "W/B1", "e_phi")]
assert all(abs(v) < TOL for q in gw for v in (q[4], q[5], q[6], q[7])), \
    "graviweak last-four not 0"
print("  (d) graviweak multiplets have (w,B2,g3,g8) = (0,0,0,0): OK")

# distinct quantum-number 8-tuples (the grouping the shell test needs)
uniq = {tuple(round(v, 9) for v in q) for _, q in all_q}
print(f"  distinct quantum-number 8-tuples: {len(uniq)} "
      f"(of 240 roots)")
print()
print("  RESULT: Table 9 expands to 240 roots; the quantum-number maps")
print("  (su3rot/rot2) are VALIDATED — every (g^3,g^8) lands on the")
print("  su(3) lattice, gluons and graviweak multiplets split cleanly.")
print("  The 240 quantum-number 8-tuples are saved for the alignment")
print("  step: match them to OUR standard roots, then test whether our")
print("  3D shells group by quantum number. The alignment is NOT done")
print("  here — it needs the orthogonal map standard->raw, found by")
print("  registering the two 240-vector sets with the F4/G2 split as")
print("  anchor. That is the remaining seam-4 work.")
print("=" * 78)

# save
out = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   "cpqr_seam4_lisi_quantum.json")
with open(out, "w") as fh:
    json.dump(
        [{"multiplet": label,
          "raw": [float(v) for v in c],
          "quantum": [float(v) for v in quantum(c)]}
         for label, g in raw_groups for c in g],
        fh, indent=1)
print(f"  saved: {out}")

#!/usr/bin/env python3
"""
CPQR — SEAM 4: carry Lisi's root labels through our projection?
===============================================================
Cory: "continue trying to solve more." Seam 4 is the particle side:
carry Lisi's E8 root->particle labels through OUR 3D projection and
check whether the shells group by quantum numbers.

What the paper gives (arXiv:0711.0770, read 2026-12-09):
  * Table 9: the 240 roots, first four Cartan axes = so(7,1)
    (graviweak), last four = so(8) (strong + B-L).
  * The raw->Cartan rotation matrix (paper eq. after Fig. 4):
      g^3 = (-x + y)/sqrt(2),  g^8 = (-x - y + 2z)/sqrt(6),
      B_2 = -(x + y + z)/sqrt(3),  w = w,
    where (x,y,z) are the last three RAW coordinates.
  * Triality T (paper 2.4.2): leaves W^3 and color invariant; the
    2nd/3rd generations have correct spins/charges ONLY as triality
    equivalents, not as independent fields. Lisi: "the least
    understood aspect of this theory." (Distler-Garibaldi, confirmed
    by Lisi himself.)

The mapping test needs the RAW basis. The naive guess — raw =
standard coordinates in order — is already WRONG (a root with
(x5,x6,x7)=(1,0,0) gives (g^3,g^8)=(-1/sqrt2,-1/sqrt6), which is not
an su(3) root or weight). So this script tests the next possibility:
is the raw basis a PERMUTATION of the standard basis? The (g^3,g^8)
values depend only on which three standard coordinates play (x,y,z)
and their order. There are 336 ordered triples. For each, compute
(g^3,g^8) for all 240 roots and check they land on the su(3)
root/weight lattice (Table 1 of the paper):
  roots: (1,0),(-1,0),(1/2,sqrt3/2),(-1/2,-sqrt3/2),
         (1/2,-sqrt3/2),(-1/2,sqrt3/2)
  weights (3): (1/2,1/(2sqrt3)),(-1/2,1/(2sqrt3)),(0,-1/sqrt3)
  weights (3-bar): (-1/2,-1/(2sqrt3)),(1/2,-1/(2sqrt3)),(0,1/sqrt3)
  neutral: (0,0)
If some triple passes for all 240 roots, the raw basis IS a
permutation and the full shell-grouping test can proceed. If none
passes, the raw basis is a genuine rotation (not a permutation) and
the mapping needs the full standard<->raw rotation reconstructed
from the paper's F4/G2 tables — a bigger derivation, named below.

Run: python3 cpqr_seam4_lisi_test.py — prints to console only.
"""

import math
import itertools

# --- our 240 standard E8 roots -------------------------------------------
roots = []
for combo in itertools.combinations(range(8), 2):
    for s1 in (-1.0, 1.0):
        for s2 in (-1.0, 1.0):
            v = [0.0] * 8
            v[combo[0]] = s1
            v[combo[1]] = s2
            roots.append(tuple(v))
for signs in itertools.product((-0.5, 0.5), repeat=8):
    if sum(1 for s in signs if s < 0) % 2 == 0:
        roots.append(tuple(signs))
assert len(roots) == 240, len(roots)

# --- su(3) target set in (g^3, g^8) --------------------------------------
SQ3 = math.sqrt(3.0)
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


def in_target(g3, g8):
    return any(abs(g3 - a) < TOL and abs(g8 - b) < TOL for a, b in TARGET)


print("=" * 78)
print("SEAM 4: is Lisi's raw basis a permutation of the standard basis?"
      .center(78))
print("=" * 78)
print()
print("  Test: for each ordered triple (x,y,z) of standard coordinates,")
print("  compute (g^3,g^8) = ((-x+y)/sqrt2, (-x-y+2z)/sqrt6) for all 240")
print("  roots and count how many land on the su(3) root/weight lattice.")
print()

best = []
for triple in itertools.permutations(range(8), 3):
    i, j, k = triple
    ok = 0
    for r in roots:
        g3 = (-r[i] + r[j]) / math.sqrt(2.0)
        g8 = (-r[i] - r[j] + 2.0 * r[k]) / math.sqrt(6.0)
        if in_target(g3, g8):
            ok += 1
    best.append((ok, triple))
best.sort(reverse=True)

print(f"  336 triples tested. Best counts (of 240 roots on-lattice):")
for ok, triple in best[:8]:
    print(f"    triple (x,y,z) = coords {triple}: {ok}/240")
print()

if best[0][0] == 240:
    print("  VERDICT — a permutation WORKS. Triple "
          f"{best[0][1]} puts every root on the su(3) lattice.")
    print("  Next step: assign the remaining five raw coordinates, compute")
    print("  the full Cartan 8-tuple for each root, and test whether our")
    print("  3D shells group by quantum numbers.")
else:
    print(f"  VERDICT — no permutation works (best {best[0][0]}/240).")
    print("  Lisi's raw basis is a GENUINE ROTATION of the standard basis,")
    print("  not a permutation. The naive identification (raw = standard,")
    print("  in order) is already false, and no reordering fixes it.")
    print()
    print("  What the mapping test still needs: the full standard<->raw")
    print("  rotation, reconstructed from the paper's F4/G2 tables")
    print("  (Tables 5, 6, 9 — the F4 roots in 4D and the G2 weights), by")
    print("  matching the Gram matrices of the two presentations of the")
    print("  240 roots. That is a well-defined derivation, not a lookup —")
    print("  a crew-sized job, not a quick check. Until it is done, the")
    print("  shell-grouping test cannot run, and seam 4 stays OPEN.")
    print()
    print("  What this turn DID establish (from the paper itself):")
    print("    - The 4+4 split is real: first four Cartan axes = so(7,1)")
    print("      (graviweak), last four = so(8) (strong + B-L). Table 9.")
    print("    - Triality is explicitly incomplete: Lisi's own words,")
    print("      'the least understood aspect of this theory'; 2nd/3rd")
    print("      generations have correct spins/charges ONLY as triality")
    print("      equivalents, not as independent fields. Distler-")
    print("      Garibaldi stands, confirmed by Lisi himself.")
    print("    - The new fields (w, x-Phi) are Lisi's own admission of")
    print("      extra structure, not Standard Model content.")
print("=" * 78)

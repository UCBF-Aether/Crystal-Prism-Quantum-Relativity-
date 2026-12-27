# Crew 6015B — Shell incidence: octahedral mechanism, exact

**Grade: EXACT mechanism proof (known group action, script-verified) for the
Crew 6014A shell-uniform incidence regularity. No novelty claim, no physics
claim, ledger untouched (84).**

Script `crew6015b.py` (stdlib only, exact Q(phi) arithmetic, floats only for
display), rerun identical (`run.log` = `run2.log`), ALL EXACT CHECKS PASS.

Projection (as 6013A/6014A): `p_k=(x_k+phi*x_{k+4})/sqrt(2+phi)`, k=0,1,2,
x=root/2. 240 E8 roots -> 137 positions, 12 shells, multiplicities
60x1 + 64x2 + 13x4, 76 exact squared-chord values, 9,316 pairs.

## The mechanism, in three exact steps

**1. Octahedral action with an 8D lift.** The 48 signed coordinate
permutations (full octahedral group O_h, order 48) act on the 137
positions. The action is not an accident of the picture: it lifts to the
E8 roots themselves. Permute the coordinate pairs (0,4), (1,5), (2,6) as
whole pairs, flip both signs in a pair together, and fix the dropped pair
(3,7). Verified for all 48 group elements x 240 roots: the lift preserves
the root set (sign flips come in pairs, so spinor parity is preserved),
and projection intertwines, `proj(lift_g(r)) = g . proj(r)`. Hence fibers
and multiplicities are preserved exactly, as is every shell radius.

**2. Shells are exactly the octahedral orbits.** The action has exactly
12 orbits on the 137 positions, and they coincide set-for-set with the
12 radial shells. Transitivity is constructive: from any shell
representative, exactly |stabilizer| group elements carry it to each
other member. Orbit-stabilizer 48 = n x |stab| holds shell by shell:

| shell | radius | positions | mult | stabilizer | orbit pattern |
|------:|-------:|----------:|-----:|-----------:|---------------|
| 0 | 0.000000 | 1 | 4 | 48 | origin |
| 1 | 0.281389 | 8 | 2 | 6 | body-diagonal (t,t,t) |
| 2 | 0.324920 | 6 | 1 | 8 | axis (t,0,0) |
| 3 | 0.525731 | 6 | 4 | 8 | axis (t,0,0) |
| 4 | 0.725530 | 24 | 2 | 2 | (t,t,u), t!=u |
| 5 | 0.743496 | 12 | 1 | 4 | face-diagonal (t,t,0) |
| 6 | 0.850651 | 6 | 4 | 8 | axis (t,0,0) |
| 7 | 0.986715 | 24 | 2 | 2 | (t,t,u), t!=u |
| 8 | 1.000000 | 24 | 1 | 2 | face-plane (t,u,0), t!=u |
| 9 | 1.191982 | 8 | 2 | 6 | body-diagonal (t,t,t) |
| 10 | 1.203002 | 12 | 1 | 4 | face-diagonal (t,t,0) |
| 11 | 1.376382 | 6 | 1 | 8 | axis (t,0,0) |

Pattern types are read off exact squared coordinates. Note the four axis
shells (2, 3, 6, 11), two body-diagonal shells (1, 9), two face-diagonal
shells (5, 10) — the phi-ladder families of 6013A are single pattern
types at phi-related radii — plus three generic 24-orbits (4, 7, 8) whose
only symmetry is one swap/sign, stabilizer 2.

**3. Incidence uniformity is forced, not observed.** Given two positions
in one shell, step 2 supplies a signed permutation carrying one to the
other; it is an isometry preserving every shell and every chord distance.
Therefore, for every one of the 76 exact squared-chord values d2 and every
target shell t, the neighbour count A[d2][s][t] per position is constant
across source shell s. The script verifies this directly for all 76
relations (not just via the proof), plus:

- reciprocity `N_s A[s][t] = N_t A[t][s]` for all s, t, d2;
- reconstruction of all 9,316 unweighted and 28,538 multiplicity-weighted
  pair counts from the tensor alone;
- row sums over all 76 relations = 136 at every shell;
- per-shell centroid exactly 0 and covariance exactly `(r^2/3) I`
  (the same group forcing: an O_h-invariant symmetric tensor is scalar,
  and the trace is r^2).

Full tensor: `incidence_tensor.json`; shell table + counterexample:
`summary.json`.

## Boundary: weaker than an association scheme

Shell-uniform incidence does **not** upgrade to constant intersection
numbers. Deterministic exact counterexample (searched in fixed order over
the smallest relations): for a, b, c with d2 = 18/5-(11/5)phi,
21/20-(3/5)phi, 49/20-(7/5)phi, two c-related pairs have intersection
counts |{z : z a-related to x, b-related to y}| equal to 0 and 1
respectively. So the 76 chord relations on 137 points are not an
association scheme, and 6014A's "association-scheme-style" wording should
stay at "style": the exact structure is an octahedral orbit incidence
tensor, explained completely by the group action above. What the group
does *not* explain remains 6014A's candidate content: Galois closure of
the weighted spectrum with counts preserved, and the fiber types.

## Honest boundaries

- Known mathematics (signed permutations, orbit-stabilizer) applied to a
  stated projection; the CPQR content is only that this projection's
  shells are single O_h orbits with the lift above, closing the
  "mechanism identified" line of 6014A point 4 as a proof.
- No claim that O_h is the full symmetry group of the position set
  (not tested here); no alpha derivation (137 is a position count);
  no ledger entry proposed.
- Upgrade path: none needed for incidence; the open exact item is a
  structural proof of Galois count preservation (6014A upgrade path).

## Files

- `crew6015b.py` — exact script, ALL EXACT CHECKS PASS, rerun identical
- `incidence_tensor.json` — A[d2][source][target] for all 76 d2, with
  unweighted/weighted pair counts
- `summary.json` — shell table, orbit patterns, stabilizers, counterexample
- `run.log`, `run2.log`

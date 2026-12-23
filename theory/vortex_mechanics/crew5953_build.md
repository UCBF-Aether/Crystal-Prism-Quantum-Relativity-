# Crew 5953 — JOINT SELECTION WITHOUT BIT: co-evolutionary annealing

Date 2026-12-23. Prereg `crew5953_prereg.md` (bars before compute;
novelty there: co-evolution/replicator/logsumexp 0/0 in
CPQR-SOLVED.md/STATUS.md). Script `crew5953_check.py` exit 0, log
`crew5953_check.log`, numbers `crew5953_summary.json`. Independent
rerun `crew5953_verify.py` (fresh seed 777, N=1000, direct root-sum
scoring, exit 0) agrees: V1/V2 joint 0, D5 enrich 0 / 0.054, block
medians C 0.002/0.001, Phi 0.499/0.499, U 0.250/0.250.
Geometry reused 5918/5920/5935/5940. Closed 5918-5950 not repeated
(no leakage/saturation/level-set/pin/subspace rerun).
Ledger 84 counted wins (42 SOLVED 18 DERIVED 22 VERIFIED
2 CONSTRUCTED) unchanged, reported not edited; ledger/STATUS untouched.
Step 0.05 in script = normalised tangent step length (rad), stated.

## Verdict: NOT SOLVED (joint exactly 0; majority support emerges; obstruction proved)
Per prereg bars: joint E6 enrichment 0 in V1 and V2 (<2x), Phi median
0.499/0.375 (>=0.25, minority support does not emerge). PARTIAL/SOLVED
not met. The failure is structural, not tuning (obstruction below).

## Numbers (strict win; joint baseline (1/27)(4/1120))
- V0 isotropic control N=4000: D5 1.03x, A2 0.63x, joint 0;
  block means C 0.379 Phi 0.376 U 0.244.
- V1 per-root both families N=4000: D5 0, A2 0.35x, joint 0/4000
  (E4 and E6 identical counts); block means C 0.174 Phi 0.498
  U 0.328, medians C 0.002 Phi 0.499 U 0.250; minority-support
  fraction 0.0028. Annealing suppresses C, not Phi: the compromise
  is majority (Phi+U) support, opposite the 42.3x C+U cell.
- V2 raw both N=2000: D5 0.081x, A2 0.42x, joint 0; means
  C 0.180 Phi 0.496 U 0.324. Normalisation does not rescue it.
- V3 D5-only: D5 0, joint 0; means C 0.171 Phi 0.500 U 0.329
  (same majority attractor as V1 — D5 term dominates the compromise).
- V4 A2-only: D5 0.96x, A2 0.42x, joint 0; block means
  C 0.375 Phi 0.380 U 0.245 ≈ isotropic. Controls nominally
  "opposite" by prereg median test (V3 Phi>C; V4 C median 0.378 vs
  Phi 0.377) but A2-only pull is essentially nil — mechanism story
  (A2 pulls to C under maximisation) is false as stated.
- V5 sign-flip (minimise V1): D5 0.04x, A2 43.96x (p=0.157),
  joint 0; means C 0.727 Phi 0.168 U 0.106. Minimisation does find
  the rep A2 plane — see obstruction: the D5 family construction
  already smuggles rep A2 in, so this is not bit-free selection.
- Hysteresis (beta 200->1->200): joint 0, Phi median 0.499,
  minority fraction 0.0028 — majority state retained, no memory
  of a minority state to retain. Stability (0.1 rad perturbation,
  re-anneal beta=200): joint 0, Phi median 0.499 — majority
  attractor is stable. History/stability select the wrong support.

## Obstruction (why no variant of this class can work)
The 27 D5s are the D5s inside the E6 subsystem orthogonal to the rep
A2 plane (geometry construction, 5935/5940). Verify script, exact:
E6-Weyl (reflections in the 72 E6 roots) orbit of unique D5 = 27/27
(transitive), orbit of rep A2 = 1/1120 (fixed pointwise plane).
Full E8-Weyl orbits are 27/27 and 1120/1120. The co-evolution
objective (logsumexp over both families, any normalisation, either
sign, any beta schedule) is invariant under E6-Weyl, and isotropic
initial g is invariant in distribution, so final g distribution is
E6-Weyl invariant. Hence P(unique D5 strict winner) =
P(some D5 strict winner)/27 <= 1/27: D5 enrichment <=1x for ANY
such dynamics, and joint enrichment is capped by the D5 leg.
Observed D5 = 0 because flow lands on symmetric fixed points where
several D5s tie (strict win fails). Conversely rep A2 is fixed by
the group, so A2 enrichment is allowed (V5 43.96x) — but only
because choosing the E6/D5 family already used rep A2. The unique
D5 is distinguished only relative to P (shell signature / w), so
selecting it requires a P-breaking input: exactly the 5940/5944
1-bit (minority-vs-majority / Gamma / quartic-form). Co-evolution,
annealing, hysteresis and stability without P cannot supply it;
with P they are the closed 5944 routes.

## Grade
**NOT SOLVED** — co-evolutionary annealing from isotropic starts
selects majority Phi+U support (Phi mean 0.498, C mean 0.174),
joint 0/4000 and 0/2000 in both normalisations, hysteresis and
stability retain the majority attractor, and an exact E6-Weyl
transitivity obstruction caps D5 (hence joint) enrichment at 1x
for every P-free family-co-evolution dynamics. The bit is not
derived; this route proves a P-breaking input is necessary, which
is where 5944 left it. No mass/alpha consequence. Ledger 84 stands.

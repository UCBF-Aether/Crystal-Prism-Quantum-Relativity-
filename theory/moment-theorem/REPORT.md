# Crew 6035 — Moment-integrality mechanism (Galois + fiber)

**Grade: SOLVED as scoped** (exact finite theorem + mechanism
identification, certificate + independent verifier + adversarial
suite; novelty conditional; ledger untouched, parent grades).
Exploratory arithmetic preceded the preregistration bars (disclosed in
PREREG.md); this is mechanism identification, not blind prediction.

## Mechanism in one paragraph
Fiber multiplicity weighting is exactly root-pair counting, and root
pairs are governed by the E8 root distribution, which is isotropic
through degree 6 (spherical 7-design; first non-isotropic Weyl
invariant at degree 8). Hence M_1,M_2,M_3 equal the isotropic values
43200, 97200, 277200. Galois conjugation is s→−s in
d²=(U+s/√5)/2 with s integral, which makes every M_k rational and
gives the termwise expansion whose denominators are [1,1,1,5,1,2,5]
for k=1..7. The degree-8 deviation Δ_4=4536/5 carries the first
denominator 5; at k=5 the deviation is forced to Δ_5=(55/3)Δ_4
(degree-10 invariant = norm² × degree-8), and 55/3 cancels that 5,
so M_5=3491532 is integral without any new design level. Unweighted
moments (denominators up to 32000 at k=7) show the fiber weighting is
the switch. At k=8 the denominator is already 4000 (exploratory):
integrality is a low-k phenomenon with a named cause, not a pattern
to extrapolate.

## Bars
B1 fiber-root identity k=1..7 PASS. B2 (U,s) parametrization, 76
types, s-symmetry PASS. B3 expansion + A-integrality + denominators
[1,1,1,5,1,2,5] PASS. B4 Δ_1..3=0, Δ_4..7 exact PASS.
B5 Δ_5=(55/3)Δ_4 for both projectors PASS. B6 unweighted contrast
PASS. B7 regeneration byte-identical, independent verifier ALL PASS.
B8 adversarial 17/17 PASS.

## Files
PREREG.md, THEOREM.md, generate_certificate.py, certificate.json,
manifest.sha256, verify_independent.py, test_adversarial.py,
generator.log, verifier.log, adversarial.log.

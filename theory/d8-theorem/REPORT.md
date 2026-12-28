# Crew 6064 Report — D8 census theorem (2026-12-27)

Grade: SOLVED as scoped (exact finite theorem, certificate +
independent verifier + adversarial suite). Ledger untouched at 84;
parent grades. Novelty conditional, classical D8/spinor branching
credited, no physics claim. Candidate-new only as an assembled, machine-verified census package and in the spinor-recovery/triple-census formulations; the count 135, the scheme and SRG(135,64,28,32) are known. Explicit finite tables, not located in the literature searched on 2026-12-28; novelty conditional. Subsystem counts and branching rules are classical (Douglass–Pfeiffer–Röhrle 2013, Table 5) and are credited, not claimed. No physics claim is proved by this mathematics.

Chosen target: the maximal D8 subsystem, the strongest E8 subsystem
census not yet done in this programme (A2/E6, D5, A4, D4, A2xA2,
A1xE7, A5, and the E6 scheme were already packaged). A short
exploratory scratch preceded preregistration and is disclosed in
PREREG.md (sha256 093c7e38...); every number was then re-derived
under the preregistered bars B1-B8, all passing.

Headline results: 240 = 112 (D8) + 128 (spinor); spinor differences
and sums recover the D8 roots at constant multiplicity 32 resp. 16;
exactly 135 D8 subsystems in E8, proved complete by the
chain/orbit identity 135 x 10,321,920 = 1,393,459,200 with no
imported conjugacy lemma; each root in exactly 63 subsystems; pair
intersections are only A7 (56 roots, 4,320 pairs) or D4xD4
(48 roots, 4,725 pairs); triple intersections
{48:1575, 32:40320, 24:302400, 16:56700}; the 135 subsystems form a
primitive Schurian rank-3 association scheme, valencies
(1, 64, 70), whose A7 graph is SRG(135,64,28,32) with eigenvalues
64, 4, -8 and multiplicities 1, 84, 50.

Verification: certificate.json 157,910 bytes, sha256
eb4097e001caad3d66d75bbb8f1565c7b24a2803ac8da4cd73be471c9e0fbdcb,
regeneration byte-identical; independent verifier 37/37 PASS
(lattice roots, all-root-reflection orbit, bottom-up chain DP,
brute canonical bases, Fraction ranks; no shared code);
adversarial 25/25 (positive control + 24 corruptions rejected
mathematically; verifier never reads the manifest).

Two generator asserts were corrected during the build before any
certificate was written: the D8 pair census zero count is 3,472
(not 3,360) and the D4 component zero count is 72 (not 144). Both
were arithmetic slips in guessed assert constants, caught by the
asserts themselves; no preregistered bar changed.

Files: PREREG.md, THEOREM.md, REPORT.md, README.md,
generate_certificate.py, verify_independent.py, test_adversarial.py,
certificate.json, manifest.sha256, generator.log, verifier.log,
adversarial.log. Python standard library only; generator ~4 s,
verifier ~7 s, adversarial ~75 s.

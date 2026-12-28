# Mission 011 report

Grade: SOLVED as scoped. Ledger 84 pending Cory grading. Track A frozen;
nobody contacted; Kit untouched.

Unified engine reconstructs any admissible ordered quadruple (a,d,e,x)
to its unique W(E8) orbit among 4,453 extension orbits (1,761/488/2,204
by fourth family), computing the parent profile itself with no parent
label supplied. Complete profile and minimal key color_energy_nox are
both globally unique across 22 parents x 3 families: cross-parent
confusion is impossible. Cross-parent adversarial test: 66/66
representatives and 66/66 Weyl transforms reconstruct correctly.

Ablation: degree_sequence is the only individually necessary block in
the complete profile (removal leaves sole collision 3064/3066); all
other blocks are redundant given it. Smallest sufficient principled
block tested: color_energy_nox, 8 integers, 42.2 avg canonical-JSON
bytes, sufficient alone. Entry level: no 3 color-energy entries
suffice, 14 four-entry subsets do. Minimality is scoped relative to
tested components/measure; no global minimality or information
optimality claimed. Completeness, uniqueness, minimality distinguished
in DEFINITIONS/ABLATION.

Verification: independent stdlib verifier ALL CHECKS PASS (66 censuses,
stabilizer orders, partitions, representatives, all block hashes,
ablation recount, cross-parent key uniqueness). Adversarial 17/17.
Prior art: double-coset/suborbit formalism classical (Mission 010
audit); explicit unified tabulation candidate-new conditional on
searched sources; no first/physics claim.

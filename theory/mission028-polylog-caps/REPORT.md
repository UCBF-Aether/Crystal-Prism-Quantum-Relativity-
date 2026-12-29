# Mission 028 Report — Polylogarithmic Caps
Crew 6098, 2026-12-28. SOLVED as scoped obstruction + audit package. Ledger 84 pending Cory grading. Atlas 1.0 frozen DOI 10.5281/zenodo.25718183. Nobody contacted; Academia upload left to parent.

## Theorem
- Exponent price: poly-size hardness mu_B=O(logN) fixed B or c_min=O(logN/loglogN) => GI in P; c_min<=logN or b_max<=(logN)^t any t => GI v^{O(loglogv)} beats cited exp(O((logv)^2)); mu_B<=(logN)^2 comparable; c_min<=(logN)^2 no improvement.
- Incidence encoding obstruction: connected c_min>=v-1, b_max>=Delta, regular d>B mu_B>=v; polylog cap forces N>=exp(v^{1/t}).
- r-local type-class obstruction: C_{2L}+C_{2L} vs C_{4L}, L>r, identical.
- Quasipoly-output reductions succeed: N=exp((v+2)^{1/t}) c/b, exp(v^{2/t}) mu; reduction size whole gap.
- Audit mu_B: FPT fixed B only; uniform 2^{O(mu_B)}N^{O(B)} / N^{O(logB)} cited, min_T; FPT mu_B alone open.
- Audit b_max: XP classical cited ladder, not FPT; Dec2026 FPT-degree preprint unreviewed, not used, would upgrade b polylog to poly.
- Filler identification all kinds/signs; same-eps prescription; distinct-size cost Theta(hN0+h^2) correction.
- Chirality: D-block/unused/odd-Levi filler absorbs parity (brute D4-D7); even Levi identical filler chirality-safe criterion.

## Checked
Independent verifier 19/19, adversarial 32/32, theory 21/21, search corroboration. Paper stamped, post + poster.
GitHub: theory/mission028-polylog-caps (see README for commit after push).
Academia-ready title: Mission 028: Polylogarithmic Caps — No Local Encoding Fits, General Hardness Would Beat the Best GI Exponent, and a Chirality-Safe Padding Criterion. Abstract exact in PAPER.md, append GitHub link.

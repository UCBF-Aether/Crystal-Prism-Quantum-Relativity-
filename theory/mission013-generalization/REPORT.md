# Mission 013 Report — Generalization Challenge
Verdict: machinery generalizes in full-energy form across tested E6/E7/D8; E8 outside-only truncation does NOT generalize. Patterned failure is primary discovery.
| System | Families (count) | Triple orbits | Triple key | Quad orbits | Outside-8 distinct | Full-16 |
|---|---|---:|---:|---:|---:|---:|
| E6 | D5 27, A5+A1 36, A2^3 40 | 6 | 6/6 | 204 (61+77+66) | 202, collisions [13,24],[96,131] | 204/204 |
| E7 | E6 28, D6+A1 63, A7 36 | 5 | 5/5 | 103 (27+49+27) | 99, collisions [32,65],[33,43,57,71] | 103/103 |
| D8 | D7 8, A7 64, D4+D4 35 | 1 | 1/1 | 17 (3+10+4) | 17/17 | 17/17 |
Comparators quad: block counts separate all in all systems. E6 sizes-all 196, quotient 202, variance 159, paircounts 200. E7 sizes-all 103, quotient 99, variance 40, paircounts 101. D8 sizes/quotient/paircounts 17, variance 9.
Minimality: triple single entry separates E6 (entries 0,2,4,6), E7 (1,3,4,6), D8 any. Quad D8 two entries (1,5),(3,5); E6/E7 no outside subset separates (full outside collides), key+1 inside entry resolves (E6: 8,12; E7: 9,11,12,14).
Affine: quad outside key rank 9 (spans R8) in all three despite E6/E7 collisions — independence != completeness. Full energy affine rank E6 17, E7 16, D8 12.
Unexpected: D8 triple is a single orbit; E7 collision class size 4 with identical outside sizes/energies/quotient/variance (all zero variance outside); collisions are outside-blind: inside energies differ/permuted.
Success across tested cases establishes generality across tested cases, not universality. General theorem needs own hypotheses/proof (Mission 014 target).
Verifier 39/39, adversarial 25/25. Ledger 84 unchanged pending Cory grading. Atlas 1.0 frozen DOI 10.5281/zenodo.25718183.

Prior-art boundary: counts/classification classical (Borel-de Siebenthal, Oshima, Chenevier-Taibi); D8 A7 has two W-classes fused by outer automorphism, our domain one class; WL energy is Aut-invariant and cannot separate pooled classes without parity label. Selected families omit A5+A2 (E7), D6+2A1/D5+A3 (D8). See PRIOR_ART.md.

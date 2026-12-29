# Theory 029 — consolidation proof notes
## C1 terminology
Fixed t>0, fixed C: (v+2)^{1/t}/(log v)^C -> infinity and v^{2/t}/(log v)^C -> infinity, positive power dominates fixed log power. Hence exp((v+2)^{1/t}), exp(v^{2/t}) exceed every exp((log v)^C): not quasipolynomial in v. Exponents o(v): subexponential. Not polynomial: not poly-time many-one reductions. M028 Thm4 restated as GI-hardness under subexponential-size reductions. Algorithm quasipolynomial in N unaffected.
## C2 implication direction
H = poly-size cap-preserving hardness reduction exists. A = GI bound by composition. O = not-H. Proved H=>A, contrapositive not-A=>O. No proof O=>A or O=>not-A; obstruction proof would settle neither. Withdrawn: "no unconditional obstruction without GI progress", "equivalent in strength". Local-encoding obstructions unconditional for their classes, unaffected.
## Consolidated theorem assembly map
(A) M025 Thm1 k=1 canonical, Thm2 k=2 GI-complete, Thm10 subsets, Thm3 fixed rank, Thm4-6 degree Omega(r)/hafnian.
(B) M026 Thm1 cap dichotomy, Thm2 profile (quoted with M027 Thm5 quantifiers), Thm3 irreducible, Thm4 maximal proper, Thm5 maximal rank, necessary conditions.
(C) M027 Thm1 FPT c_min, Thm2 FPT mu_B fixed B cited, Thm3 XP b_max cited, Thm4 single-cap padding, Thm5 profile hardness, Thm7 intermediate open, Thm8 quantifiers, Thm9 feasibility; M028 Thm5-7 audits (uniform B, XP status, filler all kinds/signs, distinct-size Theta(hN0+h^2)).
(D) M028 Thm1 exponent price (conditional), Thm2 incidence obstruction, Thm3 r-local obstruction, Thm4 restated subexponential-size by C1; inference governed by C2.
(E) M025 Thm7-9 chirality domains + balanced obstruction; M028 Thm8 chirality-safe padding.
## Ledger discipline
Proved = no cited step. Conditional/cited = Luks, Babai-Luks assembly, Booth-Colbourn, Borel-de Siebenthal, CFI/Grohe, Hajiaghayi-JafariRaviz, Babai, Valiant; exponent-price conditionals; unreviewed FPT-degree conditional not used. Computational = finite corroboration with exact domains, L5 falsified in general. Open = poly-size polylog hardness/general obstruction, split k=2, joint detector, uniform FPT questions, practical E8, specialist verification. No taxonomy expansion in M029.

# Crew 5945 build log — MASS OVERLAY — NOT SOLVED
Prereg: crew5945_prereg.md (before computing; bars: tight <=0.1%, near <=1%;
SOLVED = one construction, both independent ratios tight, 0 fitted params,
expected false tight <0.01; PARTIAL = both <=1% one tight, same construction).
Novelty grep: CPQR-SOLVED.md 3 old fractal/overlay hits (flower-overlap
visualization-only; Crew1332, Crew1448 NOT SOLVED), STATUS.md 2 (1332/1448);
no 5931/5940-44/BERPC mass-overlay entry. 5931 nesting/lambda^n not repeated.

Targets: mu/e=206.768, tau/e=3477.44, tau/mu=16.817 (quotient asserted).

Results (script crew5945_check.py, rerun identical, asserts: 240 roots |r|^2=2,
alignment histogram, Coxeter eigenvalue exp(2pi i/30)):
- F1 staircase counts {240,126,72,40,20,8}+dims+Coxeter, a/b & (a/b)^2,
  182 trials: 0 tight. Closest mu/e (72/5)^2=207.36 (+0.29%, near only,
  no partner); tau/e (240/4)^2=3600 (+3.52%); tau/mu 16 (-4.86%).
- F2a Coxeter-plane overlay: 240 distinct points, every multiplicity =1,
  8 radius shells x 30 points each, density ratio max/min = 1.000 exactly.
  The overlay is perfectly uniform — degeneracy made visible, no density
  contrast to read mass from. Rays 61, counts 2-4.
- F2b support staircase counts k=2..8: 4,12,24,40,60,84,240; 42 trials,
  0 tight/near; closest mu/e 225 (+8.8%), tau/e 3600 (+3.5%).
- F3 alignment counts by <r,r0>: 1,56,126,56,1 (asserted); 16 trials,
  0 tight/near; closest tau/e 56^2=3136 (-9.8%). Interference S(q)=
  |sum exp(iq.r)|^2/240, q=s r0 s=0.25..3: falls 232.6 -> 1.21 smoothly
  (no plateau at targets); q=root: S=143.657 identical for all 24 checked
  (Weyl transitivity — again invariant, ratio 1 between directions).
- F4 fractal multiplicity: PRIMARY consecutive depths same b predicts equal
  successive ratios; observed log ratios 5.332 vs 2.822 (ratio 1.889) —
  structurally excluded, best single b=58.97 misses by -71%/+251%.
  SECONDARY any depths/modes/powers: 1512 trials, 0 tight, 0 near;
  closest mu/e 216 (+4.5%), tau/e 3249 (-6.6%), tau/mu 17 (+1.09%).
  Required effective M: linear 206.768/3477.44 (subset sum 206=126+72+8
  exists, -0.37%, not tight, no tau partner; 3477 unreachable, max subset
  sum 506); coherent sqrt-M 14.379/58.970 (nearest staircase 60 -> mass
  3600, +3.5%).
- F5 partitions (112 vs 128; dot classes 57/126/57): max ratio 2.25. Nothing.

Trials total 1761 candidates x3 targets = 5283; rough expected false tight
hits ~1.27 — even a lone tight hit would not have cleared SOLVED. Observed
tight hits: 0 in every family.

Verdict: NOT SOLVED (prereg bars). No PARTIAL: no construction gets both
ratios within 1%. Honest read: overlay density in E8/BERPC is uniform
(multiplicity 1, shells 30x8, S direction-invariant) exactly as the
degeneracy theorem requires; fractal multiplicity with one branching rule
predicts equal successive log-ratios, contradicted by 1.889x. Mass-as-overlay
needs a symmetry-breaking input not present in staircase/projection counts
— same wall as 5931, now closed for count/density/interference versions too.
Ledger: 84 counted wins unchanged, not edited.
Files: crew5945_prereg.md, crew5945_check.py, crew5945_summary.json,
crew5945_check.log, this log, in ~/workspace/theory/vortex_mechanics/.

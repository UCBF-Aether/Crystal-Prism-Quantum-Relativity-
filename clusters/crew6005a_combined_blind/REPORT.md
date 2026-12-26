# Crew 6005A — Combined cluster model frozen, new uniform sample

**Grade: PARTIAL (strong) / NOT SOLVED. Ledger untouched (84).**
Files: `PREREG.md` sha256 `4b846b7585b7f856066463f026025ea2e38239e540ece536400b7d4640a53ee2`,
`crew6005a.py`, `run.log`.

## Frozen exact formula (6004C combined, unchanged)
Screened d=1; a0eff=a0·E(z), a0=1.043442e-10, Om=0.3, H0=70;
fstar=0.015/0.8=0.01875; fg_src=max(fgas,0.157−fstar);
R500 from M500=500ρc(z)·4π/3·R³; excess=√(a0eff/gbar);
N=max(1,R/Ra0); combined=(fb_src/fb)[1+excess(√fg_src+√(N·fstar))/√fb_src].
Control MOND×2 given same a0(z)/reservoir/ICL mechanism.

## New sample
X-COP n=10 not in seen 6003B/6004 12 or merging 7: A1644, A85, A2319,
A3266, A3158, A1795, RXC1825, A644, A2029, Zw1215. A2142 excluded seen,
A2255 excluded incomplete fgas in sources used. M500 X-COP/Ghirardini2019,
fgas Corasaniti2021 Table 2 (X-COP/Eckert2019). Hydrostatic masses, low-z
0.047–0.077, so a0(z) leg is weak here (E≈1.02–1.04).

## Scores median/mean/worst %
| model | median | mean | worst |
|---|---|---|---|
| **combined frozen** | **10.1** | **8.6** | **16.3** |
| MOND×2 same-mech | 19.4 | 17.5 | 27.5 |
| combined, measured-fstar sensitivity | 6.5 | 6.2 | 11.9 |
| MOND×2, measured-fstar sensitivity | 18.0 | 16.7 | 25.0 |

Combined passes preregistered bar (≤15/≤15/≤25, beat control median+mean)
and beats control on 10/10 frozen, 8/10 sensitivity. Signed frozen
−0.9% to +16.3%, mostly overpredicting — opposite sign to seen weak-lensing
sample underprediction, consistent with hydrostatic M500 being lower than
lensing M500. Measured-fstar (Chiu scaling/0.8) improves, not worsens, here.

## Why not SOLVED
(1) Same agent froze formula then extracted sample — holdout, not double-blind.
(2) Hydrostatic, low-z uniform sample; a0(z) and reservoir legs barely tested,
mass-definition shift can move scores. (3) Coherence d=1 still a setting
(6003A/6004B). (4) a0(z) BTFR evolution untested. (5) WALLABY loss unchanged.

## Verdict / upgrade
Combined stack survives first new-sample test and beats fair control.
Next: weak-lensing uniform sample spanning z, measured per-cluster fstar/fgas,
audited M500, scored once; plus high-z galaxy BTFR a0(z) test.

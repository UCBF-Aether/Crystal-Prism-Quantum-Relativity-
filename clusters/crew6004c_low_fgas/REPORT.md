# Crew 6004C — Low-fgas cluster class (CL-J1226.9+3332): mechanism, no tuning

**Grade: PARTIAL (strong candidate stack) / NOT SOLVED. Ledger untouched (84).**
Script `crew6004c.py`, `run.log`. Seen sample = 6003B holdout 12 reused.
Disclosure: mechanisms were chosen after seeing CL-J1226 as worst case —
uniform rules, external constants, zero per-cluster tuning, but post-hoc
selection means this is a candidate to blind-test, not a solve.

## The class, and an input audit first
Only 2/12 are low-fgas (<0.09): CL-J1226.9+3332 (z=0.890, fg=0.040,
err −56%) and Abell 2034 (fg=0.073, err −15%). So "low fgas" alone is
not the failure — CL is extreme in fg AND highest z.
Audit: scored inputs (M500=15.30e14, fg=0.040, obs boost 18.18) are
inconsistent with published CL values: NIKA+2015 M500=5.96e14,
fgas(R500)=0.146; Maughan+2007 M500≈5.2e14, fg(R2500)=0.10. With
literature-consistent inputs obs boost collapses to 6.21 and screened
err improves −56.2% → −24.6% (NIKA) — input mass/aperture mismatch
explains roughly half the outlier, not all. At scored M, no fg in
0.04–0.30 makes screened match; required excess multiplier 2.47,
i.e. a0 ×6.08, vs E(z)=1.65. Audit is sensitivity only — fixing one
cluster's inputs without re-auditing all 12 would be cherry-picking.

## Uniform mechanisms scored on all 12 (median/mean/worst %)
Constants external: a0(z)=a0·E(z) (a0~cH/2π candidate, 5989B);
reservoir fg_src=max(fg, 0.157−fstar) (cosmic fb, missing gas beyond
R500 still sources vortex; converted per measured baryon);
ICL fstar_eff=fstar/0.8 (ICL ≈20% of total stellar light).
MOND×2 given the same mechanism each time (fair control).
| mechanism | screened | MOND×2 same-mech | CL err |
|---|---|---|---|
| base (6003B) | 11.8/16.6/56.2 | 9.9/13.1/58.5 | −56% |
| a0(z) | 7.5/10.6/41.7 | 10.0/12.8/46.9 | −42% |
| reservoir | 8.8/11.7/35.3 | 9.6/10.0/28.7 | −35% |
| ICL | 8.6/13.5/53.7 | 9.8/13.1/57.1 | −54% |
| **combined** | **5.7/7.1/17.9** | 11.2/10.5/17.5 | −16% |

Combined passes the numeric bar (≤15/≤15/≤25) and beats same-mechanism
MOND×2 on median and mean (worst 17.9 vs 17.5, essentially tied);
signed errors −18% to +9%, one-signed underprediction closed.
Each leg alone helps median/mean; none alone fixes CL. a0(z) is the
only leg that preferentially lifts high-z (CL −56→−42) while barely
moving low-z; reservoir preferentially lifts low-fg (Abell 2034
−15→+2); ICL is a small uniform shift and may double-count if the
assumed fstar=0.015 already included ICL — weakest leg.

## Why not SOLVED
(1) Post-hoc stack of three mechanisms selected on a seen sample —
menu/selection effect unquantified. (2) a0(z) not derived; it predicts
BTFR evolution Vf∝E(z)^1/4 (+13% at z=0.89) that must survive galaxy
data, untested here. (3) Reservoir coupling (gas beyond R500 sourcing
inside-R500 lensing at full strength) assumed, no profile kernel.
(4) Input audit unresolved for the other 11 — if CL's fg/M definitions
are mismatched, others may be too, in either direction.
(5) Coherence d=1 still a setting (6003A); WALLABY loss unchanged.

## Verdict / upgrade
Low-fgas class mechanism candidate = a0(z) evolution + cosmic baryon
reservoir (+ICL accounting), uniform, no tuning, CL −56% → −16%,
sample 5.7/7.1/17.9 beating same-mechanism MOND×2 median/mean.
Upgrade: freeze combined model, blind-score a NEW uniform sample with
measured per-cluster fstar/fgas and audited M500 definitions, and test
a0(z) against high-z galaxy BTFR. If it holds there, this becomes a
real solve candidate; until then PARTIAL.

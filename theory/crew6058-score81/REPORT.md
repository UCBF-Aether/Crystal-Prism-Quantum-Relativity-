# Crew 6058 — Score frozen n=81 blind: PARTIAL, bar FAILED (sharper gate not supported)

**Grade: PARTIAL / NOT SOLVED, preregistered bar FAILED on 2 of 7 legs.
Ledger untouched (84).** Preregistration `PREREG.md` sha256
`d023223483b58123e6520d2b780ffb7dd4af7148f167b98a91d505ea925920d6`,
frozen 2026-12-27 before scoring. Sample: Crew 6055 frozen n=81
(canonical-JSON sha256 `6c6b1f0a…2e67e`, verified in-script; file
bytes differ by trailing newline), scored once under the Crew 6052
frozen MC log-q likelihood stack (ND=2000, seed 6058, sigma_int=0.15),
rerun byte-identical. Grade ceiling was PARTIAL regardless: design
bars unmet (n=81/90, groups 7/40, transition 31/35, median sig_lnM
0.496/0.40, gas errors absent).

## Declared repair
eRASS1 tabulates no Mgas errors, so sig_lnMgas=0.20 for all systems
(the Crew 6052 design cap) was declared in the preregistration as a
named setting before scoring. Sensitivities at 0.10/0.30, dropping
8 poor-NFW-fit systems, and dropping the 1 dz>0.05 gas match move
SGD overall A only within 0.992–1.001 and change no verdict.
Note: 6 of the 7 group systems carry the poor-fit flag, so that
sensitivity leaves groups n=1 — the group leg is fragile by
construction and was never design-strength.

## Results (A = stacked amplitude, ideal 1; mu/se; chi2/n; ll0)
Primary, all n=81: **SGD 0.997** (−0.003±0.025, 39/81, ll0 15.2),
GD 0.954 (−0.047±0.025, 33/81, ll0 18.0), B 0.987, BD 0.698,
MONDx2 0.965. SGD's overall amplitude is essentially exact, but GD
has the better loglikelihood at mu=0 because its scatter is smaller.

By bin (SGD / GD / B):
- Groups n=7: 1.083 / 1.100 / **1.674** — profile-D suppression is
  doing real work at group scale; unscreened Model B overpredicts
  by ~67% stacked. Errors are large (±0.23 in mu), so this is
  direction, not confirmation.
- Transition n=31: **1.111 / 0.990 / 1.126** — the old 1→3e14 fade
  (GD) is centred; the sharper 1→2e14 fade (SGD) leaves transition
  systems ~11% overpredicted, nearly as much as no gate at all.
  This is the opposite of the Crew 6043/6049 seen-sample direction
  that motivated the sharper gate.
- Clusters n=43: 0.913 / 0.923 / 0.908 — all gate variants coincide
  (gate=0) and underpredict by ~9% stacked (mu −0.091±0.034,
  ~2.7 sigma). A cluster-scale amplitude offset, or sample/aperture
  systematic, sits underneath the gate question.

## Bar legs (Crew 6052 blind bar, unchanged)
PASS: overall |A−1|≤0.15 (0.003), |mu|≤2se, transition bin
|A−1|≤0.20, clusters bin |A−1|≤0.20, ll0 SGD>B.
FAIL: ll0 SGD>GD (15.2 vs 18.0), transition SGD closer than GD
(0.111 vs 0.010). **Bar FAILED.**

## Honest reading
The sharper gate as frozen is not supported on this blind sample;
the older, slower fade describes the transition bin better here,
and no endpoint retune on this sample is permitted. What survives:
group-scale suppression direction (B fails badly there), SGD/GD/B
all near unity overall, universal BD refuted again (0.698), and a
~9% cluster underprediction shared by every variant that needs its
own preregistered look (aperture ratio median 1.028, fgas>cosmic in
15/81, sig_lnM above design). Clusters/gate remain NOT SOLVED;
endpoints remain settings; WALLABY loss unchanged. Next honest
doors: a group-scale direct-WL release scored under the frozen
design, or a fresh preregistration for the cluster amplitude offset
— never a gate retune on these 81.

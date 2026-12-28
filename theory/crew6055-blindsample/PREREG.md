# Crew 6055 PREREG — assemble the Crew 6052 sharpgate blind sample
Frozen 2026-12-27 before any Crew 6055 table extraction or audit
computation. Abstract-level catalogue sizes/flags were seen during
search (Okabe+2025 78 eRASS1 individual WL, 3 misassociated + 12
poor NFW fits; Umetsu+2026 AMALGAM 41 CHEX-MATE direct WL, median
S/N 6.5; Herbonnet+2020 MENeaCS 48 + CCCP 52); no per-system
masses, gas masses, bins, or scores were extracted before this hash.
This crew ASSEMBLES and AUDITS only. It does not score SGD/GD/B or
any model, does not compute q/A/loglik, and does not tune anything,
so the assembled sample stays blind for a later one-shot score under
the Crew 6052 frozen gate/estimator/bar. Ledger untouched (84).
WALLABY loss unchanged.

## Design being assembled against (Crew 6052, unchanged)
Direct weak-lensing M500 (not WL-calibrated proxy/population mass),
Mgas inside the SAME r500 aperture, unseen vs 6038 XXL-100 /
6039 CCCP scored / 6043 HSC-XXL blind, target n>=90 with
groups (M14<1) >=40, transition (1<=M14<3) >=35,
clusters (M14>=3) >=15, median sig_lnM <= 0.40. Bins by observed
direct-WL M14. fs fixed at scoring time (not this crew).

## Candidate pools, in declared priority order
1. Okabe+2025 (arXiv:2503.09952) 78 eRASS1 clusters, individual
   HSC-SSP WL masses, no X-ray prior. Gas join: Bulbul+2024
   eRASS1 catalogue (VizieR J/A+A/685/A106) Mgas and its aperture
   radius, by name/coordinates. Paper-flagged misassociated systems
   are excluded (wrong counterpart = wrong system); poor-NFW-fit
   systems are retained but flagged, with counts reported both ways
   (no SNR/quality cherry-picking beyond the misassociation flag).
2. Umetsu+2026 (arXiv:2606.24142) AMALGAM 41 CHEX-MATE Planck
   clusters, direct WL M500. Gas join: CHEX-MATE X-ray gas mass
   table if a per-cluster Mgas(<r500) table is publicly tabulated;
   otherwise this pool is recorded as gas-join-blocked, not filled
   with a proxy/scaling-relation gas mass.
3. Herbonnet+2020 (arXiv:1912.04414) MENeaCS 48 nearby clusters,
   direct WL masses (CCCP half excluded: seen in 6039). Gas join:
   eRASS1 catalogue by coordinates/name if matched; aperture
   recorded as tabulated.
Pools explicitly rejected as not direct per-cluster WL, recorded
in the audit with reason: Chiu+2025 HSC eRASS1 (count-rate
population masses), Grandis+2024/Kleinebreil+2025 eRASS1
(population calibration), Chiu+2022 eFEDS (ensemble count-rate
mass), Akino+2022 HSC-XXL (seen; no tabulated per-cluster
Mgas(<r500)), LoCuSS/Mantz WtG/CCCP (seen in prior crews).

## Assembly rules
- Deduplicate across pools by coordinates (match radius 5 arcmin)
  and by normalised name; first pool in priority order wins.
- Unseen check: name/coordinate cross-match against seen lists
  extractable locally (6038 Eckert XXL ids, 6039 CCCP names,
  6043 HSC-XXL ids) plus pool-level exclusions above; any system
  matching a seen list is excluded and counted. Coordinate match
  radius 5 arcmin where coordinates exist on both sides.
- sig_lnM from tabulated asymmetric errors as
  0.5*(ln(M+e_hi)-ln(M-e_lo)) when both exist and M>e_lo, else
  e/M; sig_lnMgas likewise. h-dependence converted to plain
  Msun with the paper's stated h (recorded per pool).
- Aperture audit: ratio r_gas_aperture / r500,WL per system where
  both are tabulated/derivable (r500,WL from M500,WL and z,
  H0=70, Om=0.3). Same-aperture leg passes only if gas mass is
  tabulated inside r500,WL itself or the aperture ratio is
  within [0.9,1.1] for the median system; otherwise the leg is
  recorded FAILED with the median ratio, not repaired by scaling
  the gas mass (that would be a model, not a measurement).
- No system is dropped for its mass, fgas, bin, or error size.
  Systems lacking a gas join or errors are counted as join
  failures, not silently removed from the audit denominators.

## Bars (assembly audit, not a physics score)
PASS (sample ready to score blind under 6052) requires ALL of:
n>=90 assembled with gas join; groups>=40; transition>=35;
clusters>=15; median sig_lnM<=0.40; direct-WL leg clean for every
assembled system; same-aperture leg as defined above; unseen leg
clean. Any leg short = PARTIAL assembly with each shortfall
quantified (how many more systems of which bin, what median
sig_lnM was achieved, aperture ratio), the frozen assembled
sample still saved with hash for a future score, and no scoring
done here. Rerun byte-identical.

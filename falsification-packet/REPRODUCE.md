# Reproduce everything, from a clean clone

Requirements: Python 3.10 or newer, standard library only for exact checks
and falsification checker. No pip installs. No network. No random numbers.

## 1. Exact architecture
python3 exact/exact_verify.py
Expected:
verify shells/positions: 12 137 shell counts: [4, 16, 6, 24, 48, 12, 24, 48, 24, 16, 12, 6]
verify E6: 1120 A2, 45 signatures, posdist {35: 80, 51: 512, 64: 120, 72: 408}
verify D5: 27, posdist {17: 6, 19: 1, 27: 16, 34: 4} 8 signatures, unique 19 signature count 1
verify stabilizer: 192
ALL EXACT CHECKS PASS

Also run: python3 exact/exact_e6.py ; python3 exact/exact_d5.py ;
python3 exact/exact_stabilizer.py

## 2. Falsification door
python3 falsification_test.py --setting alpha --candidate candidate_demo.py
Expected: error 0.0262767 percent, bar 0.01 percent, RESULT FAIL, exit 1.
Replace candidate_demo.py derive() with a real derivation, rerun.
Settings: alpha, alpha_inverse, electron_mass_mev,
muon_electron_ratio, tau_electron_ratio

## 3. Galaxy vortex law
python3 vortex.py
Prints one worked galaxy example with frozen coefficients from README.
Full benchmark data and scorer: ../benchmark/ in this repository,
DOI 10.5281/zenodo.24845951. Blind rerun: freeze law, scorer, galaxy list,
pass bars before data access; report median, mean, MOND, worst cases, losses.

## 4. Paper
DOI 10.5281/zenodo.25596951, CC BY 4.0, preprint not peer reviewed.

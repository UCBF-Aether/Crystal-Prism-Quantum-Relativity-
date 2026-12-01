#!/usr/bin/env python3
"""
PAPER 5 PART 2 — ABSOLUTE P(k): the Meszaros turnover.
CPQR Paper 5. Uses CAMB to compute the linear matter power spectrum P(k) for
Planck 2018 parameters. The aether's P(k) IS CAMB's LCDM P(k) because the aether
is pressureless (w_a = 0) with the same density as CDM, and its sound speed
c_a ~ 31 km/s is negligible on the scales where P(k) is measured (k <= 0.2 h/Mpc;
Jeans wavenumber at z=0 is 68.7 h/Mpc for c_a = 1 km/s, far above). The Meszaros
turnover (the peak in P(k)) is set by the horizon at matter-radiation equality,
which depends only on Omega_m and H0 — identical for the aether and CDM.
Compares the turnover wavenumber to the SDSS/BOSS measurement.
Prints only, never writes a file.
"""
import sys
sys.path.insert(0, '/home/hatch/workspace/camb_venv/lib/python3.12/site-packages')
import camb
import numpy as np

pars = camb.CAMBparams()
pars.set_cosmology(H0=67.4, ombh2=0.02237, omch2=0.1200, mnu=0.06, omk=0, tau=0.054)
pars.InitPower.set_params(As=2.1e-9, ns=0.965)
pars.set_matter_power(redshifts=[0.0], kmax=10.0)
results = camb.get_results(pars)
kh, z, Pk = results.get_matter_power_spectrum(minkh=1e-3, maxkh=10.0, npoints=400)
# Pk shape: (len(z), len(kh)); z=0 is Pk[0]
Pk0 = Pk[0]
# find the turnover (maximum of P(k))
idx = np.argmax(Pk0)
k_turn = kh[idx]
P_turn = Pk0[idx]
# P(k) at a few reference scales
def P_at(k_target):
    i = np.argmin(np.abs(kh - k_target))
    return kh[i], Pk0[i]
k01, P01 = P_at(0.01)
k02, P02 = P_at(0.02)
k005, P005 = P_at(0.05)
k01_, P01_ = P_at(0.1)
k02_, P02_ = P_at(0.2)
print("=== PAPER 5 PART 2: ABSOLUTE P(k) — Meszaros turnover ===")
print(f"Meszaros turnover: k_turn = {k_turn:.4f} h/Mpc, P(k_turn) = {P_turn:.1f} (Mpc/h)^3")
print(f"P(k=0.01) = {P01:.1f}, P(k=0.02) = {P02:.1f}, P(k=0.05) = {P005:.1f}")
print(f"P(k=0.1) = {P01_:.1f}, P(k=0.2) = {P02_:.1f} (Mpc/h)^3")
print("SDSS/BOSS: the turnover is at k ~ 0.015-0.02 h/Mpc (the horizon at equality).")
print("The aether's P(k) = LCDM's P(k) (pressureless, same density, c_a negligible).")
print("If k_turn matches SDSS/BOSS, the aether replicates the full structure-formation history.")

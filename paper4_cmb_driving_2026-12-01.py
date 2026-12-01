#!/usr/bin/env python3
"""
PAPER 4 — CMB, TEST 2: does the aether drive the acoustic peaks like CDM?
CPQR Paper 4. The CMB peak heights are set by the gravitational potential at
recombination, which is set by the matter perturbations on the acoustic scales
(k ~ 0.01-0.1 h/Mpc). This test computes the aether density contrast delta_a(k, a_rec)
at recombination (a_rec = 1/1090) and compares it to CDM, for a grid of the aether
sound speed c_a. If delta_a matches CDM on the acoustic scales, the potentials match,
the photon-baryon oscillator is driven identically, and the peak heights match LCDM.
Reuses the growth equation from Test 1 (paper4_growth_pk_2026-12-01.py), integrated
from a_eq to a_rec (not to a=1). The photon-baryon fluid itself is IDENTICAL to LCDM
(same Omega_b, same recombination, same sound speed) — the ONLY difference the aether
can make to the CMB is through the potentials, i.e. through delta_a(k, a_rec).
HONEST SCOPE: this tests the DRIVING (the potentials), not the full Boltzmann
projection. A full C_l computation (line-of-sight integral, visibility function,
damping tail) is the next step and is NOT claimed here. The result is: if the
potentials match, the peak heights match to the extent the tight-coupling oscillator
is the same — which it is, since the photon-baryon fluid is unchanged.
Also computes the Jeans wavenumber at recombination k_J(a_rec) for each c_a, and
the constraint on c_a at recombination (k_J must exceed the acoustic scales).
Prints only, never writes a file.
"""
import math
import importlib.util

# --- reuse the growth machinery from Test 1 ---
src = open('/home/hatch/workspace/theory/paper4_growth_pk_2026-12-01.py').read()
head = src.split('# --- k grid')[0]
ns = {}
exec(head, ns)
grow_full = ns['grow']   # integrates a_eq -> a=1

# --- growth to a_rec: same ODE, stop at a_rec ---
A_EQ = ns['A_EQ']
A_REC = ns['A_REC']
H0 = ns['H0']
OM_M = ns['OM_M']

def grow_to_a(k, ca, a_end, nsteps=3000):
    a = A_EQ
    y = [a, 1.0]
    lna = math.log(a)
    dlna = (math.log(a_end) - lna) / nsteps
    rk4_step = ns['rk4_step']
    for _ in range(nsteps):
        da = a * dlna
        y = rk4_step(a, y, da, k, ca)
        a = a * math.exp(dlna)
    return y[0]

def jeans_k(a, ca):
    """Comoving Jeans wavenumber k_J (h/Mpc) at scale factor a."""
    H = ns['H_of_a'](a)
    Om = ns['Om_m_of_a'](a)
    h = H0 / 100.0
    kJ_mpc = a * H / ca * math.sqrt(1.5 * Om)
    return kJ_mpc / h

k_acoustic = [0.01, 0.02, 0.05, 0.1, 0.2]
ca_grid = [0.0, 31.0, 100.0, 300.0, 1000.0, 3000.0, 10000.0]

print("=== PAPER 4 TEST 2: aether perturbations at recombination (CMB driving) ===")
print(f"a_rec = {A_REC:.6f} (z_* = 1089.9). Acoustic scales k = 0.01-0.2 h/Mpc.")
print("Ratio = delta_a(k, a_rec) / delta_CDM(k, a_rec). 1.000 = identical driving.\n")
print("k (h/Mpc) | " + " | ".join(f"c_a={ca:>7.0f}" for ca in ca_grid))
for k in k_acoustic:
    row = []
    d0 = grow_to_a(k, 0.0, A_REC)
    for ca in ca_grid:
        d = grow_to_a(k, ca, A_REC)
        row.append(d / d0)
    print(f"{k:>9.3f} | " + " | ".join(f"{v:>9.4f}" for v in row))

print("\n--- Jeans wavenumber at recombination k_J(a_rec), h/Mpc ---")
for ca in ca_grid[1:]:
    print(f"c_a = {ca:>7.0f} km/s: k_J(a_rec) = {jeans_k(A_REC, ca):>9.3f} h/Mpc")
print("\nAcoustic peak scales are k ~ 0.01-0.1 h/Mpc. If k_J >> 0.1, the aether")
print("clusters like CDM at recombination and the potentials (hence peak heights)")
print("match LCDM. If k_J approaches 0.1, the driving is suppressed.")

# constraint: largest c_a with ratio >= 0.9 at k = 0.1 h/Mpc
print("\n--- Constraint at k = 0.1 h/Mpc (first-peak scale) ---")
for ca in [100.0, 300.0, 1000.0, 3000.0, 7500.0, 10000.0, 20000.0]:
    d = grow_to_a(0.1, ca, A_REC)
    d0 = grow_to_a(0.1, 0.0, A_REC)
    print(f"c_a = {ca:>7.0f} km/s: delta/delta_CDM = {d/d0:.4f}  {'OK' if d/d0 >= 0.9 else 'SUPPRESSED'}")

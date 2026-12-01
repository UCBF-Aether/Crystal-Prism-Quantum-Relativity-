#!/usr/bin/env python3
"""Sensitivity check for the vortex-memory toy model (subcluster only).
Varies sigma_gas and sigma_star; reports, for each combo, the tau range
that puts the vortex peak within 50 kpc of x_obs=-35, and the peak
vortex density at tau=100 Myr relative to the static (tau->0) peak
density (does the memory model keep enough mass at the peak?).
"""
import numpy as np

def peak_for_tau(M_gas, M_star, D, T, sg, ss, tau, x_obs=-35.0):
    x = np.arange(-700.0, 401.0, 2.0)
    dv = D / T
    dt = 1.0
    nsteps = int(T / dt)
    def gauss(x, mu, sig, mass):
        return mass * np.exp(-0.5 * ((x - mu) / sig) ** 2) / (sig * np.sqrt(2 * np.pi))
    rho_star = gauss(x, 0.0, ss, M_star)
    rho_v = rho_star + gauss(x, 0.0, sg, M_gas)
    for it in range(nsteps):
        t = (it + 1) * dt
        rho_bar = rho_star + gauss(x, -dv * t, sg, M_gas)
        rho_v += (rho_bar - rho_v) * (dt / tau)
    ipeak = int(np.argmax(rho_v))
    return x[ipeak], rho_v[ipeak]

taus = [25, 50, 75, 100, 150, 200, 300, 500, 1000]
print("SUBCLUSTER sensitivity: tau range with peak within 50 kpc of -35")
print(f"{'sigma_gas':>10} {'sigma_star':>10}  passing taus (Myr)")
for sg in [150, 200, 250, 300]:
    for ss in [75, 100, 150]:
        passing = [tau for tau in taus
                   if abs(peak_for_tau(8.88e12, 1.85e12, 194, 150, sg, ss, tau)[0] - (-35)) <= 50]
        print(f"{sg:>10} {ss:>10}  {passing}")

print()
print("Peak density at tau=100 Myr vs static peak (tau=10, closest to static):")
for sg in [150, 200, 250, 300]:
    for ss in [75, 100, 150]:
        _, p100 = peak_for_tau(8.88e12, 1.85e12, 194, 150, sg, ss, 100)
        _, p10 = peak_for_tau(8.88e12, 1.85e12, 194, 150, sg, ss, 10)
        print(f"  sg={sg} ss={ss}: peak density tau=100 / tau=10 = {p100/p10:.2f}")

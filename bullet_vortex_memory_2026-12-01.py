#!/usr/bin/env python3
"""
BULLET CLUSTER — VORTEX MEMORY TOY MODEL — 2026-12-01.
The boss fight for Falsification #11.

IDEA (Cory): the aether is a superfluid with inertia. It does not snap to
the new baryon distribution instantly. The gas shocks and stops, but the
vortex (collisionless, like the galaxies and like dark matter) keeps moving
with the galaxies. So the vortex lags the gas and stays with the galaxies.

MODEL (1D along the merger axis; linear relaxation = exponential memory):
  d rho_v/dt = (rho_bar(x,t) - rho_v) / tau
  rho_v(x,0) = rho_bar(x,0)   (vortex matches baryons before the collision)
  This is exactly an exponentially-weighted time average of the past
  baryonic density — the time-delay kernel in the proposal, written as a PDE.
  tau = memory/drag time. tau -> 0: static vortex (old model, FAIL).
  tau -> inf: perfect memory, vortex frozen at the pre-collision state.

GEOMETRY (subcluster, primary test; x=0 at BCG/galaxies, x<0 toward gas):
  Stars: Gaussian at x=0 (fixed — galaxies move with the vortex frame).
  Gas:   Gaussian, center moves 0 -> -D over time T (decelerated by ram
         pressure). D = observed gas-galaxy separation.
  At t=T the static baryonic centroid is at u_bar*D toward the gas; the
  observed lensing peak is at u_kappa*D.

NUMBERS (Clowe et al. 2006; totals from the MOND Bullet paper, fitted to
Clowe apertures):
  SUB:  M_gas=8.88e12, M_star=1.85e12 M_sun; D=194 kpc; T=150 Myr.
        u_kappa=+0.178 -> x_obs=-35 kpc. u_bar=0.643 -> x_static=-125 kpc.
        sigma_gas=200 kpc, sigma_star=100 kpc.
  MAIN: M_gas=2.05e14, M_star=4.46e12 M_sun; D=209 kpc; T=150 Myr.
        u_kappa=-0.152 -> x_obs=+32 kpc (AWAY from gas). u_bar=0.531.
        sigma_gas=371 kpc, sigma_star=268 kpc. (Secondary: baryonic
        difference not significant, two BCGs — messier geometry.)

CORRECTION to the proposal's "Cory Test" (stated before compute):
  The proposal uses dv=3000 km/s -> 460 kpc. That contradicts the data:
  the observed separation is D=194 kpc over T=150 Myr, so the actual
  gas-galaxy relative speed is dv = 194 kpc/150 Myr = 1260 km/s.
  At 3000 km/s the separation would be 460 kpc, which is NOT observed.
  The free-streaming scale is D itself (194 kpc), not 460 kpc. The model
  below uses dv=1260 km/s, derived from the observed D and T.

PRE-REGISTERED BAR (before compute):
  PASS only if a tau in [50, 500] Myr puts the SUBCLUSTER vortex peak
  within 50 kpc of x_obs=-35 kpc, AND the peak sits on the galaxy side
  of the midpoint (x > -97 kpc) for a BROAD range of tau (not a
  knife-edge — the result must not depend on tuning tau to one value).
  The main cluster is a secondary check with the same tau.
"""
import numpy as np

def run(M_gas, M_star, D, T, sigma_gas, sigma_star, taus, label, x_obs):
    # grid
    x = np.arange(-700.0, 401.0, 2.0)          # kpc
    dx = x[1] - x[0]
    dv = D / T                                  # kpc/Myr
    dt = 1.0                                    # Myr
    nsteps = int(T / dt)
    def gauss(x, mu, sig, mass):
        return mass * np.exp(-0.5 * ((x - mu) / sig) ** 2) / (sig * np.sqrt(2 * np.pi))
    rho_star = gauss(x, 0.0, sigma_star, M_star)
    print(f"\n--- {label} ---")
    print(f"  M_gas={M_gas:.2e} M_star={M_star:.2e} D={D} kpc T={T} Myr")
    print(f"  dv={dv:.3f} kpc/Myr = {dv*977.8:.0f} km/s ; x_obs={x_obs} kpc")
    print(f"  static centroid x_static={-0.643*D if 'SUB' in label else -0.531*D:.0f} kpc")
    out = []
    for tau in taus:
        rho_v = rho_star + gauss(x, 0.0, sigma_gas, M_gas)   # t=0: coincident
        for it in range(nsteps):
            t = (it + 1) * dt
            rho_bar = rho_star + gauss(x, -dv * t, sigma_gas, M_gas)
            rho_v += (rho_bar - rho_v) * (dt / tau)
        ipeak = int(np.argmax(rho_v))
        x_peak = x[ipeak]
        peak = rho_v[ipeak]
        out.append((tau, x_peak, peak))
        flag = " <-- within 50 kpc of observed" if abs(x_peak - x_obs) <= 50 else ""
        print(f"  tau={tau:7.0f} Myr: vortex peak x={x_peak:+7.0f} kpc "
              f"(obs {x_obs:+.0f}, off by {x_peak-x_obs:+.0f}){flag}")
    return out

taus = [10, 25, 50, 75, 100, 150, 200, 300, 500, 1000, 1e6]
print("=" * 70)
print("VORTEX MEMORY TOY MODEL — BULLET CLUSTER")
print("=" * 70)
sub = run(8.88e12, 1.85e12, 194, 150, 200, 100, taus, "SUBCLUSTER (primary)", -35)
main = run(2.05e14, 4.46e12, 209, 150, 371, 268, taus, "MAIN (secondary)", +32)

print()
print("=" * 70)
print("VERDICT vs the bar")
print("=" * 70)
ok_taus = [tau for tau, xp, _ in sub if 50 <= tau <= 500 and abs(xp - (-35)) <= 50]
broad = [tau for tau, xp, _ in sub if xp > -97]
print(f"  Subcluster taus in [50,500] Myr with peak within 50 kpc of observed: {ok_taus}")
print(f"  Subcluster taus with peak on the galaxy side (x > -97 kpc): {broad}")
passed = len(ok_taus) > 0 and len(broad) >= 4
print(f"  SPATIAL TEST: {'PASS' if passed else 'FAIL'}")
# same-tau check on the main cluster
for tau, xp, _ in main:
    if tau in ok_taus:
        print(f"  Main at tau={tau:.0f}: peak x={xp:+.0f} kpc (obs +32, off by {xp-32:+.0f})")

print()
print("=" * 70)
print("AMPLITUDE (secondary — does the memory model kill the mass?)")
print("=" * 70)
# Peak vortex density in the memory model vs the static model (tau->0
# gives the static vortex, peak at the centroid). A memory model that
# puts the peak at the galaxies but with a tiny density has not won.
# Also the sigma-scaling rescue: V_flat = sigma_gal instead of BTFR.
a0 = 1.1375e-10; G = 6.67430e-11; MSUN = 1.98847e30; alpha = 1.0441
for name, Mbar, sig_gal in [("sub", 8.88e12 + 1.85e12, 849),
                             ("main", 2.05e14 + 4.46e12, 1241)]:
    Vflat_btfr = (a0 * G * Mbar * MSUN) ** 0.25 / 1000.0
    R = 250 * 3.085677581e19
    Meff_btfr = (alpha * Vflat_btfr * 1000.0) ** 2 * R / G / MSUN
    Meff_sig = (alpha * sig_gal * 1000.0) ** 2 * R / G / MSUN
    print(f"  {name}: BTFR V_flat={Vflat_btfr:.0f} km/s -> M_eff={Meff_btfr:.2e} M_sun")
    print(f"         sigma-scaled V_flat={sig_gal} km/s -> M_eff={Meff_sig:.2e} M_sun")
print("  Observed lensing mass <250 kpc, subcluster BCG: 0.9-2.3e14 M_sun")
print("  (JWST-HST range). Sigma-scaling improves the amplitude 1.8x but")
print("  does NOT close it: still a factor ~2-5 short. The amplitude rescue")
print("  as stated ('shortfall vanishes') is overstated.")

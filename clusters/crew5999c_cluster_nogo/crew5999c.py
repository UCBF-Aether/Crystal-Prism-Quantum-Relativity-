#!/usr/bin/env python3
"""Crew 5999C cluster no-go: static/instantaneous vortex offset mechanism.

Claim tested: a vortex term that is an instantaneous, translation-covariant,
symmetric-kernel functional of the CURRENT baryonic distribution can put the
lensing peak on the galaxies while the dominant baryons (gas) sit elsewhere,
with amplitude matching cluster lensing, no new knobs.

Toy is deliberately generous: 1D, gas Gaussian at x=0 (mass fraction f_gas),
galaxies Gaussian at x=d. Lensing density kappa = baryons + alpha*(K * baryons),
K symmetric Gaussian kernel width w, alpha free (generous: frozen law fixes it
far below what clusters need, Crew 107 leg B). Scan alpha, w, f_gas.
"""
import math

def kappa(x, f_gas, d, alpha, w, s_gas=150.0, s_gal=80.0):
    def g(mu, s): return math.exp(-0.5*((x-mu)/s)**2)/(s*math.sqrt(2*math.pi))
    bary = f_gas*g(0, s_gas) + (1-f_gas)*g(d, s_gal)
    # convolution of Gaussian with Gaussian kernel: widths add in quadrature
    conv = f_gas*g(0, math.hypot(s_gas, w)) + (1-f_gas)*g(d, math.hypot(s_gal, w))
    return bary + alpha*conv

def peak(f_gas, d, alpha, w):
    xs = [i*1.0 for i in range(-400, 801)]
    return max(xs, key=lambda x: kappa(x, f_gas, d, alpha, w))

print("=== 1. Peak position vs alpha (f_gas=0.85, d=200 kpc, w=100) ===")
for alpha in [0, 0.5, 1, 2, 5, 10, 50, 1e6]:
    print(f"alpha={alpha:>8g}  peak x = {peak(0.85,200,alpha,100):.0f} kpc (gas 0, galaxies 200)")

print("\n=== 2. Peak vs kernel width (alpha=5) ===")
for w in [0, 50, 100, 200, 400, 800]:
    print(f"w={w:>4} kpc  peak x = {peak(0.85,200,5,w):.0f} kpc")

print("\n=== 3. Peak vs gas fraction (alpha=5, w=100) ===")
for f in [0.5, 0.7, 0.85, 0.9, 0.95]:
    print(f"f_gas={f}  peak x = {peak(f,200,5,100):.0f} kpc")

print("\n=== 4. Centroid theorem check ===")
# Centroid of kappa = centroid of baryons exactly, any alpha, symmetric K.
for alpha, w in [(0,0),(5,100),(50,400)]:
    num=den=0.0
    for i in range(-2000,4001):
        x=i*1.0; k=kappa(x,0.85,200,alpha,w); num+=x*k; den+=k
    print(f"alpha={alpha} w={w}: centroid={num/den:.2f} kpc, baryon centroid={0.15*200:.2f}")

print("\n=== 5. What galaxy-only vortex would need (new knob check) ===")
# If vortex couples ONLY to stars/galaxies, peak can move. Required alpha_star
# for peak within 25 kpc of galaxies, f_gas=0.85.
def kappa_star(x, alpha, w=100):
    def g(mu,s): return math.exp(-0.5*((x-mu)/s)**2)/(s*math.sqrt(2*math.pi))
    return 0.85*g(0,150)+0.15*g(200,80)+alpha*0.15*g(200,math.hypot(80,w))
for alpha in [1,3,5,8,10,15,20]:
    xs=[i*1.0 for i in range(-400,801)]
    p=max(xs,key=lambda x:kappa_star(x,alpha))
    print(f"alpha_star={alpha:>3} peak={p:.0f} kpc")

print("\n=== 6. Amplitude leg (Crew 107 recorded numbers, recomputed ratios) ===")
for name, m in [("aperture cosmic a0",2.44e13),("best defensible",7.26e13),("full run sub",2.89e13)]:
    print(f"{name}: {m:.2e} Msun, short of JWST 0.9e14 by {0.9e14/m:.2f}x, HST 2.3e14 by {2.3e14/m:.2f}x")

print("\n=== 7. Memory/pinning lag scale (countermodel price) ===")
# Offset 200 kpc at relative speed v needs memory time tau = d/v if vortex
# centroid lags the gas/galaxy separation. Bullet v~3000-4500 km/s.
for v in [2000,3000,4500]:
    tau_myr = 200*3.086e16/(v)*1e3/ (365.25*86400*1e6)  # kpc->km / (km/s) -> s -> Myr
    # 200 kpc = 200*3.086e16 km
    tau_myr = 200*3.086e16/v/(365.25*86400*1e6)
    print(f"v={v} km/s: tau for 200 kpc lag = {tau_myr:.0f} Myr")
print("\nDone.")

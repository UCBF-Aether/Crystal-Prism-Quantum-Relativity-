#!/usr/bin/env python3
"""Frozen CPQR galaxy vortex law, worked example. Standard library only."""
import math
G = 4.3009172706e-6
A0 = 3219.73
BETA = 0.887

def vortex_velocity(R, M_bar, R_HI, R_disk, gasfrac, V_bar):
    V_f = (G * M_bar * A0) ** 0.25
    log_r0 = -0.015 + 0.682*math.log10(R_HI) + 0.157*math.log10(R_disk) - 0.318*gasfrac
    r0 = 10 ** log_r0
    V_v = V_f * (1 - math.exp(-((R / r0) ** BETA)))
    V = math.sqrt(V_bar**2 + V_v**2)
    return V, V_v, V_f, r0

if __name__ == "__main__":
    V, V_v, V_f, r0 = vortex_velocity(R=10.0, M_bar=5e10, R_HI=15.0,
                                      R_disk=3.0, gasfrac=0.2, V_bar=120.0)
    print(f"V={V:.3f} km/s  V_v={V_v:.3f}  V_f={V_f:.3f}  r0={r0:.3f} kpc")
    print("Law: V^2=V_bar^2+V_v^2, V_v=V_f(1-exp(-(R/r0)^0.887)), V_f^4=G M_bar a0")

#!/usr/bin/env python3
"""Crew 6005B: a0(z)=a0*E(z) vs high-z galaxy BTFR/RAR public data.
Frozen prediction (6004C): Vf(z)/Vf(0)=E(z)^1/4 at fixed Mbar;
BTFR zero point at fixed V: Delta b = -log10 E(z) dex.
Retrospective scoring of published offsets; no fitting.
Cosmology Om=0.315 flat LCDM for E(z) only."""
import math
Om=0.315
def E(z): return math.sqrt(Om*(1+z)**3+(1-Om))
print("z  E(z)  Vf_ratio  Delta_b_pred_dex")
for z in [0.42,0.65,0.9,1.0,1.44,2.3]:
    print(f"{z:.2f} {E(z):.3f} {E(z)**0.25:.3f} {-math.log10(E(z)):.3f}")
print()
# Ubler+2017 KMOS3D bTFR Delta b vs local Lelli+2016, fixed slope 3.75
# z~0.9: -0.44 (b=10.68+-0.04), z~2.3: -0.27 (b=10.85+-0.05)
for z,obs,err in [(0.9,-0.44,0.04),(2.3,-0.27,0.05)]:
    pred=-math.log10(E(z))
    print(f"KMOS3D z={z}: obs {obs:+.2f}+-{err:.2f} pred {pred:+.3f} const-a0 0.000 "
          f"resid_E {obs-pred:+.3f} ({abs(obs-pred)/err:.1f} sigma stat) resid_const {obs:+.2f}")
# internal trend z0.9->2.3
obs_trend=0.17; err_trend=math.hypot(0.04,0.05)
pred_trend=-math.log10(E(2.3)/E(0.9))
print(f"KMOS3D internal trend obs {obs_trend:+.2f}+-{err_trend:.3f} pred {pred_trend:+.3f} const 0")
print()
# MUSE-DARK III Ciocan+2026 RAR a0(z~1)=2.38+-0.11 e-10, a1=1.59+-0.11
obs=2.38
for name,base in [("canonical SPARC 1.20",1.20),("CPQR local 1.1375",1.1375),("CPQR cosmic 1.043442",1.043442)]:
    pred=base*E(1.0)
    print(f"MUSE-DARK z~1 a0 obs {obs:.2f} pred[{name}] {pred:.3f} ratio obs/pred {obs/pred:.3f} const {base:.3f}")
print(f"MUSE-DARK linear a1=1.59; E(z) local slope da0/dz at z=1 for base1.2: {1.2*1.5*Om*4/E(1):.3f} e-10 per unit z (avg 0->1: {1.2*(E(1)-1):.3f})")
print()
# No-evolution counterpoints: predicted offsets that should have been seen
for name,z in [("FUDS z<=0.42",0.42),("Abril-Melgarejo z~0.65 BTFR no evol",0.65),("Di Teodoro z~1 sTFR no evol",1.0)]:
    print(f"{name}: predicted Delta b {-math.log10(E(z)):+.3f} dex, Vf +{(E(z)**0.25-1)*100:.1f}%")

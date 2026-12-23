#!/usr/bin/env python3
"""Independent rerun, different units/formulation: hbar c = 197.3269804 MeV fm,
explicit 4-momentum invariant. Compares to crew5948_summary.json."""
import json, math
hbarc = 197.3269804  # MeV fm
a_fm = 1.372937      # a in fm
shells = [0.2814,0.3249,0.5257,0.7255,0.7435,0.8507,0.9867,1.0000,1.1920,1.2030,1.3764]
target = 0.51099895
E = [hbarc/(a_fm*r) for r in shells]
closest = min(E, key=lambda x: abs(math.log(x/target)))
print(f"closest E={closest:.4f} MeV ratio={closest/target:.3f}")
print(f"L_req/a = {(hbarc/target)/a_fm:.3f}")
# 4-momentum: p1=(E,E,0,0), p2=(E,E cos t, E sin t,0), c=1; s=(p1+p2)^2
for deg in [0,90,180]:
    t=math.radians(deg); E0=0.51099895
    s=(2*E0)**2-(E0+E0*math.cos(t))**2-(E0*math.sin(t))**2
    print(f"theta={deg}: sqrt(s)={math.sqrt(max(s,0)):.6f} MeV, 2E sin(t/2)={2*E0*math.sin(t/2):.6f}")
s=json.load(open("crew5948_summary.json"))
assert abs(closest-s["closest_E_MeV"])<0.01, (closest,s["closest_E_MeV"])
assert abs(closest/target-s["ratio"])<0.01
print("VERIFY PASS: matches crew5948_summary.json; grade", s["grade"])

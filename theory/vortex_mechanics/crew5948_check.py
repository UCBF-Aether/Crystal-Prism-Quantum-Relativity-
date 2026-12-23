#!/usr/bin/env python3
"""Crew 5948: Breit-Wheeler convergence in CPQR crystal. See crew5948_prereg.md.
Primary (graded): E_i = hbar*c/(a*r_i), closest shell vs m_e c^2.
H1 identity and H3 diagnostics ungraded."""
import json, math

# constants (CODATA / SI exact where applicable)
c = 299792458.0
hbar = 1.054571817e-34
h = 6.62607015e-34
eV = 1.602176634e-19
m_e = 9.1093837015e-31
a = 1.372937e-15  # postulated ansatz (Crew 121/133/166), not derived
shells = [0.2814,0.3249,0.5257,0.7255,0.7435,0.8507,0.9867,1.0000,1.1920,1.2030,1.3764]  # Crew 165, x a

target_MeV = m_e*c**2/eV/1e6
print(f"target m_e c^2 = {target_MeV:.8f} MeV")

# H1 identity: invariant mass of two equal photons vs angle
print("\nH1 identity M_sys c^2 / (2E) = sin(theta/2):")
for deg in [0,30,60,90,120,180]:
    th = math.radians(deg)
    print(f"  theta={deg:3d} deg  ratio={math.sin(th/2):.6f}")
print(f"  head-on threshold E_gamma = m_e c^2 = {target_MeV:.6f} MeV each, total {2*target_MeV:.6f} MeV (m_e INPUT)")

# H2 primary
print("\nH2 primary E_i = hbar c/(a r_i):")
rows=[]
for i,r in enumerate(shells,1):
    E_MeV = hbar*c/(a*r)/eV/1e6
    rows.append((i,r,E_MeV,E_MeV/target_MeV))
    print(f"  shell {i:2d} r={r:.4f}  E={E_MeV:10.4f} MeV  E/(m_e c^2)={E_MeV/target_MeV:9.3f}")
closest = min(rows, key=lambda t: abs(math.log(t[3])))
print(f"closest shell {closest[0]} r={closest[1]} E={closest[2]:.4f} MeV ratio={closest[3]:.3f} miss x{closest[3]:.2f}")

# H3 diagnostics (ungraded)
bare = hbar*c/a/eV/1e6
print(f"\nH3 diagnostics (ungraded): hbar c/a = {bare:.4f} MeV ratio {bare/target_MeV:.3f}")
for name,pref in [("pi*hbar c/(a r_max)",math.pi),("h c/(a r_max)",2*math.pi)]:
    E = pref*hbar*c/(a*max(shells))/eV/1e6
    print(f"  {name} = {E:.4f} MeV ratio {E/target_MeV:.3f}")
L_req = hbar*c/(m_e*c**2)          # reduced Compton wavelength
lam = h*c/(m_e*c**2)               # photon wavelength at threshold
print(f"L_req = hbar/(m_e c) = {L_req:.6e} m = {L_req/a:.3f} a = {L_req/(a*max(shells)):.3f} a*r_max")
print(f"lambda_threshold = h c/(m_e c^2) = {lam:.6e} m = {lam/a:.1f} a")
print(f"shell span r_max/r_min = {max(shells)/min(shells):.4f} (needed span to reach threshold from bare voxel: {bare/target_MeV:.1f})")
# angle needed if E fixed at closest crystal scale: sin(theta/2)=m_e c^2/E
x = target_MeV/closest[2]
print(f"if E fixed at closest shell, threshold angle theta_min = {math.degrees(2*math.asin(x)):.4f} deg (any wider angle exceeds threshold; excess -> kinetic)")

ratio = closest[3]
grade = "PARTIAL" if ratio <= 2 else "NOT SOLVED"
print(f"\nGRADE (prereg bars): {grade}  (SOLVED needs <=1% + selection rule; PARTIAL needs ratio<=2; got x{ratio:.2f})")
summary = dict(crew=5948, grade=grade, target_MeV=target_MeV, a_m=a,
               closest_shell=closest[0], closest_r=closest[1], closest_E_MeV=closest[2],
               ratio=ratio, bare_voxel_MeV=bare, L_req_m=L_req, L_req_over_a=L_req/a,
               lambda_thresh_over_a=lam/a, shells=shells,
               E_MeV=[r[2] for r in rows], ledger="84 (42/18/22/2) unchanged")
with open("crew5948_summary.json","w") as f: json.dump(summary,f,indent=2)
print("wrote crew5948_summary.json")

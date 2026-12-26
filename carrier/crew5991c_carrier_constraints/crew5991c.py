import math
c=299792458.0; hbar_eVs=6.582119569e-16; eV=1.602176634e-19
# photon mass bound PDG ~1e-18 eV/c^2 -> Compton wavelength
m_eV=1e-18
lam_c=hbar_eVs*c/m_eV  # m (hbar c / m c^2 in eV units: hbar_eVs*c / m_eV)
print(f"photon mass bound {m_eV:.0e} eV/c^2 -> Compton wavelength > {lam_c:.3e} m = {lam_c/1.496e11:.2f} AU")
# phase stiffness: if phase tick coupling gives mass m^2 = g*K/rho /c^2 ... suppression needed vs lattice scale a
for a in [1e-35,1e-15,1e-10]:
    E_lat=hbar_eVs*c/a
    print(f"lattice a={a:.0e} m: lattice energy {E_lat:.3e} eV, mass-coupling suppression needed < {(m_eV/E_lat)**2:.3e} (squared ratio)")
# GW speed: light sqrt(K/rho_p), GW sqrt(C44/rho_s), K/C44=4/3
ratio=math.sqrt(4/3)
print(f"naive c_light/c_GW = sqrt(K/C44) = {ratio:.6f}, deviation {ratio-1:.3%} vs GW170817 bound ~1e-15")
print(f"required rho_phase/rho_shear = K/C44 = {4/3:.6f} exactly to equalize speeds (named setting unless derived)")
# dispersion lattice omega=(2c/a)sin(ka/2), v_g/c=cos(ka/2)~1-(ka)^2/8; Fermi GRB090510 E_QG,1>~10 E_Pl-ish -> a bound illustrative
Epl_eV=1.22e28
for Eqg_factor in [1,10]:
    # (E/Eqg) ~ (ka)^2/8 with E=31 GeV photon, delay bound fractional ~1e-18 order
    E=31e9; frac=E/(Eqg_factor*Epl_eV)
    ka=math.sqrt(8*frac); a=ka*hbar_eVs*c/E
    print(f"dispersion: E_QG>{Eqg_factor}E_Pl at 31GeV -> a < {a:.3e} m (order-of-magnitude, anchored bound)")
# birefringence hybrid prediction 0 vs strain-optic model
print("hybrid birefringence prediction: 0 exactly (gauge pol + isotropic phase tick)")
print("strain-optic (5988C) split mean 0.018 arcsec max 0.055, total kappa 1.214 already excluded by deflection")
# charge coupling
print("charge coupling: alpha unchanged by carrier (5990B chain alpha-invariant); carrier must couple via Q=T3+Y only, no extra millicharge: epsilon < ~1e-14-ish lab bounds (anchored, order)")

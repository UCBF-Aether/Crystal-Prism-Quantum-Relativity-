"""Crew 5996C: defect route vs GW170817 / polarizations / dk / kappa=2.
Stdlib + numpy. Deterministic, no RNG (fixed seed where used)."""
import math
import numpy as np

print("== 1. Cone speed: defects are sources, principal symbol unchanged ==")
# FCC 2:1:1 -> C11=2, C12=1, C44=1 (units of C44). Bulk K=(C11+2C12)/3=4/3.
K, C44 = 4/3, 1.0
xi_comp = math.sqrt(C44/K)          # shear GW / bulk (EM) cone, 5995C M_comp
xi_inv = 1/xi_comp                  # disformal identification, 5994A
bound = 1e-15                       # GW170817 |xi-1| record bound
for name, xi in [("composite/defect-elastic", xi_comp), ("disformal", xi_inv)]:
    print(f"{name}: xi={xi:.6f}  xi-1={xi-1:+.6f}  exceeds bound by x{abs(xi-1)/bound:.2e}")
# xi^2 = modulus ratio; passing GW170817 needs ratio = 1 within ~2e-15.
print(f"xi^2 elastic = {xi_comp**2:.4f} (need 1 +/- {2*bound:.0e}); "
      f"relative tuning needed = {abs(1-xi_comp**2):.1%} in modulus ratio")
# Defect terms enter wave eq. as source/lower-order: rho u_ddot - C nabla^2 u = f_defect.
# Characteristic speeds depend only on (C, rho): adding f cannot move xi. (Algebraic fact.)

print("\n== 2. Compatibility: defects CAN host TT strain (positive result) ==")
# Strain basis order [xx,yy,zz,xy,xz,yz]; k along z.
# sym grad u image: columns for u = x,y,z plane waves.
M = np.zeros((6,3))
M[4,0] = 0.5; M[5,1] = 0.5; M[2,2] = 1.0   # xz, yz, zz (up to ik factor)
e_plus = np.array([1,-1,0,0,0,0])/math.sqrt(2)
e_cross = np.array([0,0,0,1,0,0], dtype=float)
joint = np.column_stack([M, e_plus, e_cross])
print(f"rank(sym grad)={np.linalg.matrix_rank(M)}  rank(joint with TT)={np.linalg.matrix_rank(joint)}"
      "  -> TT disjoint from composite image (5995C reconfirmed)")
# Incompatibility eta = curl curl e: for e = cos(kz) e_plus, eta_xx = -d2 e_yy/dz2 etc.
k = 1.7
eta_xx = k*k/math.sqrt(2); eta_yy = k*k/math.sqrt(2)
print(f"eta(e_plus wave) diag = ({eta_xx:.4f},{eta_yy:.4f},0) != 0 for k={k}: "
      "TT strain is incompatible strain = dislocation/disclination density can source it")
print("eta(sym grad u) = 0 identically (Saint-Venant); defects are exactly the escape.")

print("\n== 3. Polarization content of defect-elastic radiation ==")
print("Displacement branches: L,T,T (3, vector content). Defect source f_defect")
print("excites the same 3 branches; edge-dislocation climb/dilatation adds scalar")
print("breathing channel. TT helicity +-2 content of sym-grad wave at same k: 0 (sec.2).")
print("Pure-TT requires independent h (C1) or relativistic defect network (extra premise).")

print("\n== 4. kappa / birefringence: defect ensemble anisotropy A ==")
for A in [0.0, 1e-4, 1.54e-4, 0.01, -0.01, 0.10]:
    print(f"A={A:+.5f}  gamma-1={2*A/7:+.3e}  kappa={2+2*A/7:.6f}  dk~A (order)")
print("Cassini |A|<1.54e-4 selects A~0 observationally; defect premises allow A!=0")
print("(aligned dislocation walls are anisotropic by construction).")
# Random-orientation averaging: A_rms = A_single/sqrt(N) in coherence volume.
for A_single in [1.0, 0.1]:
    N = (A_single/1.54e-4)**2
    print(f"A_single={A_single}: averaging to Cassini needs N>{N:.2e} defects/coherence volume")
print("Averaging suppresses A_rms but does not move mean cone speed (5994C): xi stays 0.866.")

print("\n== 5. Pinned-defect dispersion vs GW170817 ==")
# omega^2 = c_T^2 k^2 + omega_pin^2 -> v_g/c_T = sqrt(1-(f_pin/f)^2)
f = 100.0  # Hz, GW170817 band order
fpin_max = f*math.sqrt(2*bound)
print(f"even if c_T=c were tuned, |v_g/c-1|<1e-15 at f={f:.0f}Hz needs f_pin<{fpin_max:.2e} Hz")
for fpin in [1.0, 1e-3, 1e-6]:
    print(f"f_pin={fpin:g} Hz -> v_g/c-1 = {-0.5*(fpin/f)**2:.2e}")

print("\n== 6. Defect density scale for solar curvature (illustrative scaling) ==")
G, Msun, Rsun, c = 6.674e-11, 1.989e30, 6.957e8, 2.998e8
s = G*Msun/(Rsun*c*c)
R_tidal = s/Rsun**2            # curvature scale ~ s/L^2, L=Rsun
alpha = R_tidal*Rsun           # eta=curl(alpha) ~ alpha/L  => alpha ~ eta*L
print(f"s=GM/(Rc^2)={s:.3e}  curvature~{R_tidal:.3e} m^-2  alpha~{alpha:.3e} m^-1")
for b in [1e-26, 1.616e-35]:
    rho_d = alpha/b
    print(f"b={b:g} m: dislocation density rho=alpha/b={rho_d:.3e} m^-2, "
          f"spacing={1/math.sqrt(rho_d):.3e} m, area fraction rho*b^2={rho_d*b*b:.3e}")
print("Scaling only: b=a is a setting (seam 2); no density derived. Tiny area")
print("fraction means A~fraction would pass Cassini easily IF that coupling held -")
print("but coupling A(fraction) is itself an unsupplied constitutive premise.")

print("\n== 7. Relativistic defect network = P-frame-dyn relocated ==")
print("String-like defect wave speed sqrt(T/mu_line): =c iff T=mu_line c^2 (Nambu-Goto).")
print("Nonrelativistic dislocation: T~mu_shear b^2 ln(L/b)/4pi, mu_line~rho b^2")
print("-> speed ~ c_T * O(1) factor, xi~0.866 branch, not 1. Forcing T=mu c^2 +")
print("universal coupling + no extra pol = clauses C1+C2+C3 in defect language.")

print("\nVERDICT inputs: compatibility escaped (sec.2); xi, TT-only, dk=0, kappa=2")
print("each need extra premise (secs.1,3,4,7). Bar (b) PARTIAL.")

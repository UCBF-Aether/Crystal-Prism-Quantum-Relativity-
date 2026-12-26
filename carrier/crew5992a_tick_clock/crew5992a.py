import math
print("T1 compressibility identity, EOS P=A*rho^gamma")
for gamma in [1.0,4/3,5/3,2.0]:
    A,rho=0.7,1.3
    dP=A*gamma*rho**(gamma-1); K=rho*dP
    print(f" gamma={gamma:.3f} c_s^2=dP/drho={dP:.6f} K/rho={K/rho:.6f} diff={abs(dP-K/rho):.2e}")
print(" identity holds given definitions; EOS (A,gamma) i.e. K,rho values not supplied by ratios")
print("T2 sector menu from FCC ratios C11:C12:C44=2:1:1, K=(C11+2C12)/3=4/3 (units C44=1,rho=1)")
for name,C in [("C44 transverse",1),("K bulk/phase",4/3),("C11 longitudinal",2)]:
    print(f" {name}: speed={math.sqrt(C):.6f} kappa_s=C/K={C/(4/3):.4f} kappa={1+C/(4/3):.4f}")
print(" ratios fix menu only; selection needs gauge-bridge polarization occupation argument, not ratios")
print("T3 mode counting")
print(" gauge: 4-1 gauge-1 Gauss=2 transverse; theta nondynamical +0 => total 2")
print(" theta dynamical scalar +1 => total 3 (excluded variant, 5991A T2)")
print(" thermo bridge: statistical vacuum phonon branches are dynamical modes (3 branches)")
print("T4 dilemma horns")
print(" horn1 theta dynamical phase field: speed sqrt(stiffness/susceptibility), ratio is setting; extra scalar")
print(" horn2 theta background foliation label: nondynamical by definition; c_ph is background input setting")
print(" neither horn derives both P-tick and P-clock from architecture ratios/counts")
print("Bridge steps cited: gauge photon Cartan+2pol, alpha setting; thermo countable modes, sector speed setting; GR gamma=kappa_s conditional")

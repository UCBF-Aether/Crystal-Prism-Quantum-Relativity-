# Crew 5991B — Light carrier lattice simulation
Grade: PARTIAL (carrier constructed as consistent toy; kappa=2 imposed, not derived)
Ledger untouched; SOLVED/STATUS not edited. Preregistration in PREREG.md.

## Results (all preregistered bars met)
- B1 phase-hopping packet speed 1.12766 vs analytic dispersion 1.12928, -0.144% (bar 2%).
- B2 transverse polarization ratio drift 0.000% through propagation+refraction (bar 1%):
  both gauge components ride same phase tick, ratio preserved exactly by construction.
- B3 refraction in strain/index gradient: mean slope 0.05138 vs ray theory 0.05023,
  +2.29% (bar 10%). Packet bends toward higher n as medium picture requires.
- B4 imposed n=1+2GM/(rc^2) profile: integrated deflection 0.077544 vs analytic
  4GM/(bc^2)=0.080000 toy units, -3.07% (bar 5%; deficit is higher-order denominator).

## Honest labels
- Derived (given premises): packet speed from hopping dispersion; polarization
  preservation; bend rate from index gradient.
- Anchored: ray-theory comparison; analytic deflection.
- Setting/premise: hybrid carrier itself (gauge polarization + phase tick, Crew 5988A P1);
  kappa=2 and 1/r profile imposed in B4, NOT derived by simulation; toy lattice
  (1D hopping + 2D wave eq.), not full FCC/E8 construction; no photon-mass
  (Crew 334) check in toy.
Meaning: carrier is constructible and self-consistent in simulation — speed set by
phase sector, polarization untouched, refraction quantitative. It does not by itself
force kappa=2; that remains sector-selection premise from 5988A.

# Crew 5990B — Reduction bridge: staircase branching to gauge/QED

Date: 2026-12-26. No SOLVED/STATUS edits. Ledger unchanged.

## Grade: PARTIAL (exact branching bridge; alpha remains a setting)

The bridge shows CPQR's staircase architecture *reduces to* Standard Model
gauge structure with exact branching arithmetic. It does not derive the
fine-structure constant, gauge coupling values, or the breaking scale.
Compatibility/reduction is earned; derivation of alpha is not claimed.

## Explicit chain, labeled

1. **E8 adjoint 248 = 240 roots + 8 Cartan** — DERIVED (exact, prior BERPC
   record; re-verified dimension count in script).
2. **E8 → E6 × SU(3): 248 = (78,1) + (1,8) + (27,3) + (27bar,3bar)**
   — DERIVED as known Lie branching (78+8+81+81=248 exact). The second
   SU(3) here is a family/multiplicity factor giving three 27s; it is not
   color. CPQR's distinct claim is the physical staircase/medium reading,
   not new branching mathematics.
3. **E6 → SO(10) × U(1): 78 = 45+1+16+16bar; 27 = 16+10+1** — DERIVED
   branching dimensions exact. Each 27 therefore carries one SO(10) 16,
   i.e. one generation's worth of fermions plus exotics in the 10+1 that
   must be made heavy — ANCHORED interpretation (known E6 GUT structure);
   the mass mechanism for exotics is a SETTING/open piece, not derived here.
4. **SO(10) 16 → SU(3)×SU(2)×U(1)_Y one generation:**
   (3,2)_{1/6} + (3bar,1)_{-2/3} + (3bar,1)_{1/3} + (1,2)_{-1/2} +
   (1,1)_{1} + (1,1)_{0}, dimensions 6+3+3+2+1+1=16 exact.
   Hypercharge *ratios* are fixed by the embedding — DERIVED given the
   embedding; the overall Y normalization convention is ANCHORED to the
   standard convention. Exact rational checks: Tr Y = 0 and Tr Y^3 = 0
   over the 16 (anomaly-style traces vanish).
   Caveat: this bridge uses the E6/SO(10) route. In the D5 hypercharge
   frame (Crew 421 record) Y is not a generator and sin²θ_W is
   uncomputable there; the two frames must not be conflated.
5. **Electric charge Q = T3 + Y** — DERIVED arithmetic given step 4:
   Q(u)=2/3, Q(d)=-1/3, Q(ν)=0, Q(e)=-1, exact fractions in script.
6. **SM gauge sector dimension 8+3+1 = 12 generators** — DERIVED count.
   sin²θ_W = 3/8 at unification is the known SO(10)/GUT value — ANCHORED
   known result, not re-derived here; running to low energy depends on
   spectrum/thresholds — SETTING inputs.
7. **Electroweak breaking SU(2)×U(1)_Y → U(1)_em; photon = unbroken
   Q generator in the Cartan/frame sector** — ANCHORED known mechanism
   (Higgs VEV value is a SETTING). Photon massless because its generator
   is unbroken; polarizations 4−2=2 (gauge, not elastic shear — Crew
   5988A). CPQR carrier reading (gauge polarization + phase-sector tick,
   κ=2 light bending) remains PARTIAL conditional on constructing the
   hybrid carrier.
8. **QED limit:** below the EW scale the bridge lands on
   SU(3)_color × U(1)_em with photon coupling e, α = e²/(4π) in natural
   units — form DERIVED/standard; **α's value is a SETTING**. Script
   demonstrates the point: the entire branching chain is unchanged for
   α⁻¹ = 137.036, 100, or 200. Architecture fixes charges and structure;
   it does not fix coupling strength. This is the Settings Theorem
   boundary, consistent with the executable falsification packet
   (derive α inside at 0.01% to falsify).

## What this bridge earns / does not earn

- Earns: exact reduction compatibility — staircase branching contains
  three generations, correct hypercharge ratios, correct charges, photon
  in the unbroken Cartan sector, QED as the low-energy limit.
- Does not earn: α derived, coupling values, breaking/exotic mass scales,
  sin²θ_W low-energy value, or new branching mathematics (known Lie
  theory, credited).

## Files
- bridge_gauge.py — exact integer/rational verification, ALL PASS
- run.log — captured output

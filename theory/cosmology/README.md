# CPQR Cosmology — runnable artifacts

The cosmology side of Crystal Prism Quantum Relativity. Run with
`python3 <script>` (Python 3 + numpy), exit 0. Read the status section
first — this side is NOT closed, and the files say so themselves.

## What is here

| File | What it is |
|---|---|
| `CPQR-v4.1-TOE.md` | The v4.1 zero-holes TOE draft (2026-12-09). 1 axiom + 15 postulates = 16 inputs. |
| `cpqr_v4_1_toe.py` | The v4.1 TOE as a hybrid theory script: tells the theory as it computes. |
| `cpqr_vacuum_ckn.py` | Vacuum energy via the Cohen-Kaplan-Nelson bound. |

## Status — read before citing

- **v4.1 is DRAFT ONLY. Not adopted. NOT SOLVED as a version.** Zero
  holes only under the fill-as-postulate rule: every gap is filled by an
  explicit counted postulate, not derived. The one-axiom claim is gone;
  the count is 16 inputs.
- **V0 (vacuum energy) is by hand.** `V0 = 5.253e-10 J/m^3`, adopted
  2026-12-06, explicitly by hand.
- **CKN gives the scale, not the value.** The bound is 6.425e-9 J/m^3,
  about 12x above V0. PARTIAL: consistent, explains the 1e-10 J/m^3
  scale, does not predict the exact coefficient. V0 stays a setting.
- **No CMB + BAO + large-scale-structure fit without dark matter and
  without Lambda exists in this package.** AeST (Skordis & Zlosnik
  2021) is the closest template and it contains an explicit -2Lambda
  term. The cosmology gap is open.
- **Clusters are open.** The Bullet Cluster is not closed here. See the
  benchmark for the galaxy side, which is the closed and verified part.

## What the galaxy side has (for context)

The rotation-curve benchmark — 2,135 galaxies, zero knobs per galaxy,
independently reproduced — lives in `../benchmark/`. That is the part
that checks. This folder is the part that is still being hunted.

## Key numbers to check

- `cpqr_v4_1_toe.py`: prints "DRAFT ONLY — not adopted, NOT SOLVED as a version"
- `cpqr_vacuum_ckn.py`: "CKN gives the scale of V0, not the value. V0 stays a setting."

## Status

Cosmology is OPEN. Particles (see `../particles/`) are closed as
structure. Galaxies (see `../benchmark/`) are verified. Work by Cory
Brent and KURO, 2026-12-09/10.

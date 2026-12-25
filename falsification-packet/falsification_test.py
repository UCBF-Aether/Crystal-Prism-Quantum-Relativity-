#!/usr/bin/env python3
"""Executable falsification test for the Settings Theorem.

Derive any one named setting from inside the architecture, no fitted input,
units balancing, constants fixed before checking. Pass falsifies boundary.
Candidate file defines derive() -> float. No target reading allowed by honour
contract; checker only grades returned value against stated bar.
"""
import argparse, importlib.util, math, sys

TARGETS = {
    "alpha": 7.2973525693e-3,
    "alpha_inverse": 137.035999177,
    "electron_mass_mev": 0.51099895069,
    "muon_electron_ratio": 206.7682830,
    "tau_electron_ratio": 3477.23,
}

def load_candidate(path):
    spec = importlib.util.spec_from_file_location("candidate", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.derive()

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--setting", required=True, choices=sorted(TARGETS))
    ap.add_argument("--candidate", required=True)
    ap.add_argument("--bar-pct", type=float, default=0.01,
                    help="pass bar in percent, stated before running")
    args = ap.parse_args()
    value = float(load_candidate(args.candidate))
    target = TARGETS[args.setting]
    err_pct = abs(value - target) / target * 100.0
    passed = err_pct <= args.bar_pct
    print(f"setting: {args.setting}")
    print(f"derived: {value:.12g}")
    print(f"target:  {target:.12g}")
    print(f"error:   {err_pct:.6g}%")
    print(f"bar:     {args.bar_pct}% (stated before running)")
    print("RESULT: PASS - boundary falsified, theory strengthened" if passed
          else "RESULT: FAIL - boundary stands for this candidate")
    return 0 if passed else 1

if __name__ == "__main__":
    sys.exit(main())

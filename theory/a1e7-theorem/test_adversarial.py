#!/usr/bin/env python3
"""Crew 6054 adversarial suite: corrupt the certificate in ways a
manifest refresh cannot hide, and require the independent verifier
to reject each one mathematically. Positive control must pass.
"""
import copy
import json
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
BASE = json.loads((HERE / "certificate.json").read_text())


def run(cert):
    with tempfile.NamedTemporaryFile(
            "w", suffix=".json", delete=False) as f:
        json.dump(cert, f)
        name = f.name
    proc = subprocess.run(
        [sys.executable, str(HERE / "verify_independent.py"), name],
        capture_output=True, text=True)
    Path(name).unlink()
    return proc.returncode


def corruptions():
    cases = []

    def add(name, fn):
        cert = copy.deepcopy(BASE)
        fn(cert)
        cases.append((name, cert))

    add("dropped root", lambda c: c["roots"].pop())
    add("duplicated root",
        lambda c: c["roots"].__setitem__(0, c["roots"][1]))
    add("altered root coordinate",
        lambda c: c["roots"][0].__setitem__(0, c["roots"][0][0] + 1))
    add("dropped representative", lambda c: c["representatives"].pop())
    add("representative replaced by its antipode partner's neighbour",
        lambda c: c["representatives"].__setitem__(
            0, c["representatives"][1]))
    add("block member dropped", lambda c: c["blocks"][0].pop())
    add("block member duplicated",
        lambda c: c["blocks"][0].__setitem__(0, c["blocks"][0][1]))
    add("blocks swapped",
        lambda c: c["blocks"].__setitem__(
            slice(0, 2), [c["blocks"][1], c["blocks"][0]]))
    add("fake distinct count",
        lambda c: c.__setitem__("distinct_blocks", 119))
    add("fake block size",
        lambda c: c.__setitem__("block_sizes", {"126": 119, "125": 1}))
    add("orthogonal complement altered",
        lambda c: c["orthogonal_to_block"][0].__setitem__(
            0, c["blocks"][0][0]))
    add("outside dots altered",
        lambda c: c["outside_dots_per_block"].__setitem__("-4", 55))
    add("pair census count altered",
        lambda c: c["pair_census"][0].__setitem__(
            "count", c["pair_census"][0]["count"] + 1))
    add("pair intersection altered",
        lambda c: c["pair_census"][0].__setitem__("intersection", 61))
    add("root incidence altered",
        lambda c: c.__setitem__("root_incidence", {"63": 239, "62": 1}))
    add("co-incidence altered",
        lambda c: c["root_pair_coincidence"][0].__setitem__("together", 62))
    add("triple census count altered",
        lambda c: c["triple_census"][0].__setitem__(
            "count", c["triple_census"][0]["count"] - 1))
    add("triple components altered",
        lambda c: c["triple_census"][0].__setitem__(
            "components", [2, 24]))
    add("completion third block altered",
        lambda c: c["completions"][0].__setitem__(
            2, (c["completions"][0][2] + 1) % 120))
    add("completion dropped", lambda c: c["completions"].pop())
    add("completion duplicated",
        lambda c: c["completions"].__setitem__(0, c["completions"][1]))
    return cases


def main():
    results = []
    ok = run(BASE) == 0
    results.append(("positive control accepted", ok))
    print(("PASS " if ok else "FAIL ") + "positive control accepted")
    for name, cert in corruptions():
        ok = run(cert) != 0
        results.append((name, ok))
        print(("PASS " if ok else "FAIL ") + f"rejected: {name}")
    passed = sum(1 for _, ok in results if ok)
    print(f"{passed}/{len(results)} adversarial tests pass")
    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    sys.exit(main())

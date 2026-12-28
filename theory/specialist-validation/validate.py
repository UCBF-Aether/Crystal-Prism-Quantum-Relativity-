#!/usr/bin/env python3
"""Crew 6073 validator: cross-checks Mission 006 + audit certificates.
Stdlib only. Reads the two sibling crew certificates (paths overridable
by argv) and writes validation_certificate.json. Bars V1-V5 (PREREG.md).
"""
import json, sys, hashlib, pathlib
HERE = pathlib.Path(__file__).resolve().parent
C6071 = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else HERE.parent / "crew6071_higher/certificate.json"
C6072 = pathlib.Path(sys.argv[2]) if len(sys.argv) > 2 else HERE.parent / "crew6072_mission006_audit/audit_certificate.json"
W = 696729600
def rows6071(c):
    return sorted((tuple(o["signature"]), o["type"],
                   tuple(o["invariant_AD_minus_triple_pattern"]),
                   o["global_orbit_size"], o["triple_stabilizer_order"],
                   o["block_orbit_size"]) for o in c["orbits"])
def rows6072(c):
    return sorted((tuple(o["signature"]), o["type"], tuple(o["invariant"]),
                   o["global_size"], o["stabilizer"], o["block_size"])
                  for o in c["orbit_table"])
def check(c1, c2):
    r1, r2 = rows6071(c1), rows6072(c2)
    bars = {}
    bars["V1_tables_agree"] = r1 == r2
    bars["V2_counts_sums"] = (len(r1) == 22
        and sum(r[3] for r in r1) == 145152000
        and sum(r[5] for r in r1) == 151200
        and all(r[3] == 960 * r[5] for r in r1))
    bars["V3_orbit_stabilizer"] = all(r[3] * r[4] == W for r in r1)
    joint = {}
    for sig, typ, inv, g, s, b in r1:
        joint.setdefault((sig, typ), []).append((inv, g, s))
    splits = {k: sorted(v) for k, v in joint.items() if len(v) > 1}
    bars["V4_twenty_classes_two_splits"] = (
        len(joint) == 20 and len(splits) == 2
        and splits.get(((32, 22, 32), "A2+A1")) ==
            [((14, 10), 29030400, 24), ((18, 6), 14515200, 48)]
        and splits.get(((32, 22, 32), "A2+A1+A1")) ==
            [((12, 10), 7257600, 96), ((16, 6), 14515200, 48)]
        and len({(r[0], r[1], r[2]) for r in r1}) == 22)
    dims = {"A8-D8": 960, "A8-E6": 960, "D8-E6": 135}
    ok, ranks = True, {}
    for fam, entries in c1["flattenings"].items():
        ranks[fam] = {}
        for e in entries:
            ev = e["gram_eigenvalues"]
            ok &= sum(m for _, m in ev) == dims[fam]
            ok &= sum(l * m for l, m in ev) == e["trace"]
            ok &= sum(m for l, m in ev if l > 0) == e["rank"]
            ranks[fam][e["type"]] = e["rank"]
    ok &= all(v == 85 for v in ranks["A8-D8"].values())
    ok &= all(v == 85 for v in ranks["D8-E6"].values())
    ok &= all((v == 85) == (t == "A3+A1") for t, v in ranks["A8-E6"].items())
    ok &= sum(len(v) for v in c1["flattenings"].values()) == 30
    bars["V5_flattenings"] = bool(ok)
    return bars, r1, ranks
def main():
    raw1, raw2 = C6071.read_bytes(), C6072.read_bytes()
    c1, c2 = json.loads(raw1), json.loads(raw2)
    bars, rows, ranks = check(c1, c2)
    cert = {
      "package": "Crew 6073 specialist validation (Mission 006)",
      "bars": bars, "all_pass": all(bars.values()),
      "input_sha256": {"crew6071_certificate": hashlib.sha256(raw1).hexdigest(),
                       "crew6072_audit_certificate": hashlib.sha256(raw2).hexdigest()},
      "orbit_table": [{"signature": list(s), "type": t, "invariant": list(i),
                       "global_size": g, "stabilizer": st, "block_size": b}
                      for s, t, i, g, st, b in rows],
      "flattening_ranks": ranks,
      "assumptions": "ASSUMPTIONS.md A1-A7; theorem THEOREM.md H1-H4",
    }
    out = HERE / "validation_certificate.json"
    out.write_text(json.dumps(cert, indent=1, sort_keys=True) + "\n")
    for k, v in bars.items():
        print(k, "PASS" if v else "FAIL")
    print("ALL PASS" if cert["all_pass"] else "FAILURE")
    return 0 if cert["all_pass"] else 1
if __name__ == "__main__":
    sys.exit(main())

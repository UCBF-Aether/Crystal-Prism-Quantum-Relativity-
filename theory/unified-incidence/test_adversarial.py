#!/usr/bin/env python3
"""Adversarial: corrupt certificate fields; independent verifier must
reject each mathematically (it recomputes from roots, never manifest)."""
import copy, json, subprocess, sys, tempfile
from pathlib import Path
HERE = Path(__file__).parent
cert = json.loads((HERE/"certificate.json").read_text())
def run(c):
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as f:
        json.dump(c, f); path = f.name
    r = subprocess.run([sys.executable, str(HERE/"verify_independent.py"), path],
                       capture_output=True, text=True)
    return r.returncode
cases = []
def case(name, fn):
    c = copy.deepcopy(cert); fn(c); cases.append((name, c))
case("relation size +1", lambda c: c["relations"][0].update(size=c["relations"][0]["size"]+1))
case("drop relation", lambda c: c.update(relations=c["relations"][:-1], relation_count=25))
case("orbit size shrunk", lambda c: c["relations"][5].update(orbit_size=c["relations"][5]["orbit_size"]-1))
case("invariance false", lambda c: c["relations"][3].update(invariant=False))
case("bridge rank 86", lambda c: c["bridges"]["A8-D8"].update(rank=86))
case("gram eigenvalue altered", lambda c: c["bridges"]["D8-E6"].update(gram_eigenvalues=[[6048,1],[289,84]]))
case("gram multiplicity altered", lambda c: c["bridges"]["A8-E6"].update(gram_eigenvalues=[[6048,1],[588,83],[36,700]]))
case("cycle rank 84", lambda c: c["cycles"]["E6"].update(rank=84))
case("cycle eigenvalue altered", lambda c: c["cycles"]["A8"].update(eigenvalues=[[145152,1],[4033,84],[0,875]]))
case("dimension 27", lambda c: c.update(centralizer_dimension=27))
case("multiplicity 84->85", lambda c: c["family_multiplicities"].update(D8=[1,85,49]))
case("shared 700 dropped", lambda c: c["shared_constituents"].pop("700"))
case("shared dim 786", lambda c: c["shared_subspace_dims"].update({"A8-E6":786}))
case("triple determined true", lambda c: c.update(triple_types_determined_by_pairwise=True))
case("points 2216", lambda c: c.update(points=2216))
ok = run(cert) == 0
print("positive control", "PASS" if ok else "FAIL")
passed = ok
for name, c in cases:
    rejected = run(c) != 0
    print(name, "REJECTED" if rejected else "ACCEPTED-BAD")
    passed &= rejected
print(f"{sum(1 for _,c in cases) + 1} cases, overall", "PASS" if passed else "FAIL")
sys.exit(0 if passed else 1)

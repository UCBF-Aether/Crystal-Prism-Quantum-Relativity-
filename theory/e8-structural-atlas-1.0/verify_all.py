#!/usr/bin/env python3
"""Verify the E8 Structural Atlas 1.0 package. Stdlib only, no network.

Default mode checks the archive tables in ./archive exhaustively for
internal consistency (exact integer arithmetic), plus manifest.sha256
and PAPER.md headline numbers when those files are present.

    python3 verify_all.py            # archive checks only
    python3 verify_all.py --full     # + sibling mission verifiers

--full additionally runs the independent verifiers of the sibling
mission packages under ../vortex_mechanics (foundations crew6064/6065,
missions 001-011, audit crew6072, validation crew6073/6074), each as a
subprocess with a timeout. In --full mode a missing sibling directory
or script is a FAIL (reported explicitly); in default mode siblings
are not consulted at all (SKIP).

Exit status is nonzero if any section FAILs.
"""
import argparse
import collections
import hashlib
import itertools
import json
import pathlib
import re
import subprocess
import sys
import time

PKG = pathlib.Path(__file__).resolve().parent
ARCHIVE = PKG / "archive"

WEYL_ORDER = 696729600
TOTAL_TRIPLES = 145152000
FAMILY_SIZES = {"A": 960, "D": 135, "E": 1120}
FAMILY_COUNTS = {"A": 1761, "D": 488, "E": 2204}
COLLISION_CLASSES = {"P0": 483, "P1": 306, "P2": 1, "P3": 0}

# (label, sibling dir under ../vortex_mechanics, script)
SIBLINGS = [
    ("foundation D8 (crew6064)", "crew6064_d8", "verify_independent.py"),
    ("foundation A8 (crew6065)", "crew6065_a8", "verify_independent.py"),
    ("mission001 A8-D8 (crew6066)", "crew6066_a8d8", "verify_independent.py"),
    ("mission002 A8-E6 (crew6067)", "crew6067_a8e6", "verify_independent.py"),
    ("mission003 D8-E6 (crew6068)", "crew6068_d8e6", "verify_independent.py"),
    ("mission004 triple (crew6069)", "crew6069_triple", "verify_independent.py"),
    ("mission005 unified (crew6070)", "crew6070_unified", "verify_independent.py"),
    ("mission006 higher (crew6071)", "crew6071_higher", "verify_independent.py"),
    ("mission006 audit (crew6072)", "crew6072_mission006_audit", "audit.py"),
    ("specialist validation (crew6073)", "crew6073_specialist_validation",
     "validate.py"),
    ("prior-art audit (crew6074)", "crew6074_prior_art_atlas", "validate.py"),
    ("mission007 invariant (crew6076)", "crew6076_mission007_invariant",
     "verify_independent.py"),
    ("mission008 minimality (crew6077)", "crew6077_mission008_minimality",
     "verify_independent.py"),
    ("mission009 reconstruction (crew6078)",
     "crew6078_mission009_reconstruction", "verify_independent.py"),
    ("mission010 extension (crew6079)", "crew6079_mission010_extension",
     "verify_independent.py"),
    ("mission011 quadruple (crew6080)", "crew6080_mission011_quadruple",
     "verify_independent.py"),
]


class Section:
    def __init__(self, name):
        self.name = name
        self.failures = []
        self.notes = []

    def check(self, cond, msg):
        if not cond:
            self.failures.append(msg)
        return cond

    def note(self, msg):
        self.notes.append(msg)


def load(name):
    with open(ARCHIVE / name, "r", encoding="utf-8") as fh:
        return json.load(fh)


def check_triple(sec):
    data = load("triple_orbits.json")
    rows = data["rows"]
    sec.check(len(rows) == 22, "row count %d != 22" % len(rows))
    sec.check([r["orbit"] for r in rows] == list(range(1, 23)),
              "orbit ids are not 1..22 in order")
    total = sum(r["size"] for r in rows)
    sec.check(total == TOTAL_TRIPLES,
              "sizes sum %d != %d" % (total, TOTAL_TRIPLES))
    sec.check(data.get("total_triples") == TOTAL_TRIPLES,
              "meta total_triples mismatch")
    sec.check(data.get("weyl_group_order") == WEYL_ORDER,
              "meta weyl_group_order mismatch")
    for r in rows:
        sec.check(r["size"] * r["stabilizer"] == WEYL_ORDER,
                  "orbit %d: size*stabilizer != %d" % (r["orbit"], WEYL_ORDER))
        sec.check(r["size"] == r["block_size"] * 960,
                  "orbit %d: size != block_size*960" % r["orbit"])
        sec.check(r["bit"] in (0, 1), "orbit %d: bit not 0/1" % r["orbit"])
        sig = r["signature"]
        sec.check(sig[0] in (32, 56) and sig[1] in (18, 22, 30)
                  and sig[2] in (32, 40),
                  "orbit %d: signature %r outside allowed values"
                  % (r["orbit"], sig))
        rep = r["canonical_representative"]
        sets = {}
        for key, want in (("A_roots", 72), ("D_roots", 112), ("E_roots", 72)):
            roots = rep[key]
            sec.check(len(roots) == want and roots == sorted(set(roots))
                      and all(0 <= x <= 239 for x in roots),
                      "orbit %d: %s not %d sorted unique roots in 0..239"
                      % (r["orbit"], key, want))
            sets[key] = set(roots)
        inter = [len(sets["A_roots"] & sets["D_roots"]),
                 len(sets["A_roots"] & sets["E_roots"]),
                 len(sets["D_roots"] & sets["E_roots"])]
        sec.check(inter == sig,
                  "orbit %d: representative intersections %r != signature %r"
                  % (r["orbit"], inter, sig))
    profiles = [(tuple(r["signature"]), r["type"], r["bit"]) for r in rows]
    sec.check(len(set(profiles)) == 22,
              "profiles (signature,type,bit) distinct %d != 22"
              % len(set(profiles)))
    joint = collections.defaultdict(list)
    for r in rows:
        joint[(tuple(r["signature"]), r["type"])].append(r)
    sec.check(len(joint) == 20,
              "joint (signature,type) classes %d != 20" % len(joint))
    sec.check(data.get("joint_signature_type_classes") == 20,
              "meta joint class count mismatch")
    splits = {k: [r["orbit"] for r in v] for k, v in joint.items()
              if len(v) > 1}
    expected_splits = {((32, 22, 32), "A2+A1"): [4, 5],
                       ((32, 22, 32), "A2+A1+A1"): [6, 7]}
    sec.check(splits == expected_splits,
              "exceptional split joint classes %r != %r"
              % (splits, expected_splits))
    for key, orbits in expected_splits.items():
        pair = [r for r in rows if r["orbit"] in orbits]
        sec.check(sorted(r["bit"] for r in pair) == [0, 1],
                  "split %r: bit does not separate the pair" % (key,))
        sec.check(pair[0]["L"] != pair[1]["L"],
                  "split %r: L does not separate the pair" % (key,))
    sec.note("22 orbits, sizes sum %d, profiles 22 distinct, "
             "joint classes 20, splits at orbits 4/5 and 6/7" % total)
    return rows


def check_extension(sec, triple_rows):
    data = load("extension_orbits.json")
    rows = data["rows"]
    parent_stab = {r["orbit"]: r["stabilizer"] for r in triple_rows}
    sec.check(len(rows) == 4453, "row count %d != 4453" % len(rows))
    sec.check([r["id"] for r in rows] == list(range(1, 4454)),
              "extension ids are not 1..4453 in order")
    by_family = collections.Counter(r["family"] for r in rows)
    sec.check(dict(by_family) == FAMILY_COUNTS,
              "by-family counts %r != %r" % (dict(by_family), FAMILY_COUNTS))
    sec.check(data.get("family_sizes") == FAMILY_SIZES,
              "meta family_sizes mismatch")
    meta_stab = {int(k): v for k, v in data.get("parent_stabilizers",
                                                 {}).items()}
    sec.check(meta_stab == parent_stab,
              "meta parent_stabilizers disagree with triple table")
    census = collections.Counter()
    census_rows = collections.Counter()
    rep_seen = collections.defaultdict(set)
    hex64 = re.compile(r"^[0-9a-f]{64}$")
    for r in rows:
        fam = r["family"]
        sec.check(fam in FAMILY_SIZES and 1 <= r["parent"] <= 22,
                  "id %d: bad parent/family" % r["id"])
        census[(r["parent"], fam)] += r["size"]
        census_rows[(r["parent"], fam)] += 1
        ps = parent_stab[r["parent"]]
        sec.check(r["size"] >= 1 and ps % r["size"] == 0
                  and ps // r["size"] == r["quad_stabilizer"],
                  "id %d: parent_stab %d / size %d != quad_stabilizer %d"
                  % (r["id"], ps, r["size"], r["quad_stabilizer"]))
        sec.check(len(r["base_intersections"]) == 3
                  and all(isinstance(x, int) for x in r["base_intersections"]),
                  "id %d: base_intersections not 3 integers" % r["id"])
        sec.check(len(r["profile_hashes"]) == 4
                  and all(hex64.match(h) for h in r["profile_hashes"]),
                  "id %d: profile_hashes not 4 sha256 hex strings" % r["id"])
        sec.check(len(r["color_energy"]) == 16
                  and all(isinstance(x, int) for x in r["color_energy"]),
                  "id %d: color_energy not 16 integers" % r["id"])
        sec.check(0 <= r["rep_index"] < FAMILY_SIZES[fam],
                  "id %d: rep_index out of family range" % r["id"])
        rep_seen[(r["parent"], fam)].add(r["rep_index"])
    sec.check(len(census) == 66, "censuses %d != 66" % len(census))
    for (parent, fam), total in sorted(census.items()):
        sec.check(total == FAMILY_SIZES[fam],
                  "census parent %d family %s: orbit sizes sum %d != %d"
                  % (parent, fam, total, FAMILY_SIZES[fam]))
        sec.check(len(rep_seen[(parent, fam)]) == census_rows[(parent, fam)],
                  "census parent %d family %s: rep_index not unique"
                  % (parent, fam))
    sec.note("4453 rows (A 1761 / D 488 / E 2204), all 66 parent-family "
             "censuses sum to family size 960/135/1120, quad stabilizer "
             "arithmetic exact on every row")
    return rows


def collision_groups(rows, level, within_parent_family=True):
    groups = collections.defaultdict(list)
    for r in rows:
        key = ((r["parent"], r["family"], r["profile_hashes"][level])
               if within_parent_family else r["profile_hashes"][level])
        groups[key].append(r["id"])
    collisions = [sorted(v) for v in groups.values() if len(v) > 1]
    return groups, sorted(collisions)


def check_collision(sec, ext_rows):
    data = load("collision_hierarchy.json")
    sec.check(data.get("collision_classes") == COLLISION_CLASSES,
              "archive collision_classes %r != %r"
              % (data.get("collision_classes"), COLLISION_CLASSES))
    expected_orbits = {"P0": 1119, "P1": 658, "P2": 2, "P3": 0}
    expected_distinct = {"P0": 3817, "P1": 4101, "P2": 4452, "P3": 4453}
    for level in range(4):
        name = "P%d" % level
        groups, collisions = collision_groups(ext_rows, level)
        sec.check(len(collisions) == COLLISION_CLASSES[name],
                  "%s collision classes recomputed %d != %d"
                  % (name, len(collisions), COLLISION_CLASSES[name]))
        sec.check(sum(len(c) for c in collisions) == expected_orbits[name],
                  "%s orbits in collisions != %d"
                  % (name, expected_orbits[name]))
        sec.check(len(groups) == expected_distinct[name],
                  "%s distinct keys within parent+family %d != %d"
                  % (name, len(groups), expected_distinct[name]))
        arch = data["levels"][name]
        sec.check(arch["collision_classes"] == len(collisions)
                  and arch["orbits_in_collisions"]
                  == sum(len(c) for c in collisions)
                  and arch["distinct_keys_within_parent_family"] == len(groups),
                  "%s archive summary disagrees with recomputation" % name)
        g_groups, g_collisions = collision_groups(
            ext_rows, level, within_parent_family=False)
        glob = data["hierarchy_global"][name]
        sec.check(glob["distinct"] == len(g_groups)
                  and glob["collision_classes"] == len(g_collisions)
                  and glob["orbits_in_collisions"]
                  == sum(len(c) for c in g_collisions),
                  "%s global hierarchy disagrees with recomputation" % name)
    _, p2 = collision_groups(ext_rows, 2)
    sec.check(p2 == [[3064, 3066]],
              "sole P2 collision recomputed as %r != [[3064, 3066]]" % (p2,))
    witness = data["sole_P2_witness"]
    sec.check(witness["extension_orbits"] == [3064, 3066]
              and witness["parent_orbit"] == 11
              and witness["fourth_family"] == "E"
              and witness["sizes"] == [2, 2]
              and witness["quadruple_stabilizers"] == [48, 48]
              and witness["resolved_at_level"] == 3,
              "sole P2 witness record mismatch: %r" % (witness,))
    by_id = {r["id"]: r for r in ext_rows}
    a, b = by_id[3064], by_id[3066]
    sec.check(a["parent"] == b["parent"] == 11
              and a["family"] == b["family"] == "E"
              and a["size"] == b["size"] == 2
              and a["quad_stabilizer"] == b["quad_stabilizer"] == 48
              and a["profile_hashes"][2] == b["profile_hashes"][2]
              == witness["shared_profile_hash"]
              and a["profile_hashes"][3] != b["profile_hashes"][3],
              "witness rows 3064/3066 do not share P2 / split at P3")
    sec.note("P0 483, P1 306, P2 1 (sole witness 3064/3066, parent 11, "
             "family E), P3 0 — all recomputed from profile hashes")


def check_ablation(sec, ext_rows):
    data = load("ablation.json")
    totals = data["totals"]
    sec.check(totals["extension_orbits"] == 4453
              and totals["by_family"] == FAMILY_COUNTS
              and totals["minimal_key_block"] == "color_energy_nox"
              and totals["minimal_key_distinct"] == 4453
              and totals["complete_profile_distinct"] == 4453,
              "ablation totals mismatch: %r" % (totals,))
    sec.check(data["necessary_block"] == ["degree_sequence"],
              "necessary_block %r != ['degree_sequence']"
              % (data["necessary_block"],))
    loo_blocks = {k: v for k, v in data["leave_one_out"].items()
                  if v["distinct"] < 4453}
    sec.check(list(loo_blocks) == ["degree_sequence"]
              and loo_blocks["degree_sequence"]["distinct"] == 4452
              and loo_blocks["degree_sequence"]["witness_orbits"]
              == [3064, 3066],
              "leave-one-out necessary block mismatch")
    sufficient = sorted(k for k, v in data["single_block"].items()
                        if v["sufficient_alone"])
    sec.check(data["sufficient_alone_blocks"] == sufficient
              and "color_energy_nox" in sufficient,
              "sufficient-alone blocks mismatch")
    # Recompute the color-energy ablation exhaustively from the rows.
    cols = list(zip(*[r["color_energy"] for r in ext_rows]))

    def distinct(idx):
        return len(set(zip(*[cols[i] for i in idx])))

    sec.check(distinct(range(16)) == 4453, "full color_energy not distinct")
    sec.check(distinct(range(8)) == 4453,
              "minimal key (first eight entries) distinct %d != 4453"
              % distinct(range(8)))
    sec.check(distinct(range(8, 16)) == 4355,
              "x8 (last eight entries) distinct != 4355")
    entries = data["color_energy_entries"]
    sec.check(entries["full16_distinct"] == 4453
              and entries["nox8_distinct"] == 4453
              and entries["x8_distinct"] == 4355
              and entries["min_entry_subset_size"] == 4,
              "color_energy_entries summary mismatch")
    for k in range(8):
        idx = [i for i in range(8) if i != k]
        rec = entries["leave_one_entry_out_nox8"][str(k)]
        sec.check(distinct(idx) == rec["distinct"],
                  "leave-entry-%d-out distinct %d != archive %d"
                  % (k, distinct(idx), rec["distinct"]))
    groups = collections.defaultdict(list)
    for r in ext_rows:
        groups[tuple(r["color_energy"][i] for i in range(8) if i != 6)] \
            .append(r["id"])
    sec.check([v for v in groups.values() if len(v) > 1] == [[4166, 4168]],
              "entry-6 leave-out witness is not [4166, 4168]")
    # Exhaustive entry-subset scan: no <=3 entries suffice; the archive's
    # 4-entry list is exactly the set of sufficient 4-subsets of the 16.
    for size in (1, 2, 3):
        for subset in itertools.combinations(range(16), size):
            sec.check(distinct(subset) < 4453,
                      "entry subset %r of size %d unexpectedly suffices"
                      % (subset, size))
    good4 = [list(s) for s in itertools.combinations(range(16), 4)
             if distinct(s) == 4453]
    sec.check(good4 == entries["min_entry_subsets_16"],
              "sufficient 4-entry subsets recomputed %r != archive %r"
              % (good4, entries["min_entry_subsets_16"]))
    for subset in entries["min_entry_subsets_nox8"]:
        sec.check(all(i < 8 for i in subset) and distinct(subset) == 4453,
                  "nox8 min subset %r does not suffice" % (subset,))
    sec.note("minimal eight-integer key distinct on 4453; necessary block "
             "degree_sequence; exhaustive subset scan: none of size <=3 "
             "suffices, exactly %d sufficient 4-subsets" % len(good4))


def check_manifest(sec):
    manifest = PKG / "manifest.sha256"
    if not manifest.is_file():
        return "SKIP"
    checked = 0
    for lineno, line in enumerate(
            manifest.read_text(encoding="utf-8").splitlines(), 1):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        m = re.match(r"^([0-9a-fA-F]{64})[ \t]+\*?(.+)$", line)
        if not m:
            sec.check(False, "manifest line %d unparsable: %r" % (lineno, line))
            continue
        digest, rel = m.group(1).lower(), m.group(2).strip()
        if pathlib.Path(rel).name == "manifest.sha256":
            sec.note("manifest lists itself; self-entry skipped")
            continue
        path = (PKG / rel).resolve()
        if not sec.check(path.is_file(),
                         "manifest entry missing on disk: %s" % rel):
            continue
        h = hashlib.sha256()
        with open(path, "rb") as fh:
            for chunk in iter(lambda: fh.read(1 << 20), b""):
                h.update(chunk)
        sec.check(h.hexdigest() == digest,
                  "sha256 mismatch for %s" % rel)
        checked += 1
    sec.note("%d manifest entries verified" % checked)
    return None


def check_paper(sec):
    paper = PKG / "PAPER.md"
    if not paper.is_file():
        return "SKIP"
    text = paper.read_text(encoding="utf-8")

    def has_number(n):
        plain = str(n)
        grouped = format(n, ",")
        return bool(re.search(r"(?<!\d)(?:%s|%s)(?!\d)"
                              % (re.escape(plain), re.escape(grouped)), text))

    for n in (4453, TOTAL_TRIPLES, 22, 483, 306):
        sec.check(has_number(n), "PAPER.md does not mention %d" % n)
    sec.check(bool(re.search(r"eight[-\s]integer|8[-\s]integer", text,
                             re.IGNORECASE)),
              "PAPER.md does not mention the eight-integer key")
    sec.note("headline numbers 4453, 145152000, 22, 483, 306 and "
             "eight-integer all present")
    return None


def check_siblings(sec, timeout):
    root = PKG.parent / "vortex_mechanics"
    for label, dirname, script in SIBLINGS:
        path = root / dirname / script
        if not path.is_file():
            sec.check(False, "MISSING sibling verifier: %s (%s/%s)"
                      % (label, dirname, script))
            print("  FAIL %s — missing %s" % (label, path))
            continue
        start = time.time()
        try:
            proc = subprocess.run([sys.executable, script],
                                  cwd=str(path.parent),
                                  capture_output=True, text=True,
                                  timeout=timeout)
            elapsed = time.time() - start
            ok = proc.returncode == 0
            print("  %s %s (%.1fs, exit %d)"
                  % ("PASS" if ok else "FAIL", label, elapsed,
                     proc.returncode))
            if not ok:
                sec.check(False, "%s exited %d" % (label, proc.returncode))
                tail = (proc.stdout + proc.stderr).strip().splitlines()[-15:]
                for line in tail:
                    print("    | " + line)
        except subprocess.TimeoutExpired:
            sec.check(False, "%s timed out after %ds" % (label, timeout))
            print("  FAIL %s — timeout after %ds" % (label, timeout))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--full", action="store_true",
                    help="also run sibling mission independent verifiers "
                         "under ../vortex_mechanics (missing = FAIL)")
    ap.add_argument("--timeout", type=int, default=600,
                    help="per-sibling-verifier timeout in seconds "
                         "(default 600, --full only)")
    args = ap.parse_args(argv)

    start = time.time()
    sections = []

    def run(name, fn, *fn_args):
        sec = Section(name)
        try:
            result = fn(sec, *fn_args)
        except Exception as exc:  # missing/corrupt archive = FAIL, not crash
            sec.check(False, "%s: %s" % (type(exc).__name__, exc))
            result = None
        status = "FAIL" if sec.failures else (result or "PASS")
        print("%s %s" % (status, name))
        for note in sec.notes:
            print("  %s" % note)
        for failure in sec.failures[:20]:
            print("  FAIL: %s" % failure)
        if len(sec.failures) > 20:
            print("  ... and %d more failures" % (len(sec.failures) - 20))
        sections.append((name, status, sec))
        return sec

    triple_rows = []
    ext_rows = []

    def _triple(sec):
        nonlocal triple_rows
        triple_rows = check_triple(sec)

    def _extension(sec):
        nonlocal ext_rows
        ext_rows = check_extension(sec, triple_rows)

    run("triple orbits (archive/triple_orbits.json)", _triple)
    run("extension orbits (archive/extension_orbits.json)", _extension)
    run("collision hierarchy (archive/collision_hierarchy.json)",
        lambda sec: check_collision(sec, ext_rows))
    run("ablation / minimal key (archive/ablation.json)",
        lambda sec: check_ablation(sec, ext_rows))
    run("manifest.sha256", check_manifest)
    run("PAPER.md headline numbers", check_paper)
    if args.full:
        run("sibling mission verifiers (--full)",
            lambda sec: check_siblings(sec, args.timeout))
    else:
        print("SKIP sibling mission verifiers (default mode; "
              "use --full to run them)")

    elapsed = time.time() - start
    failed = [name for name, status, _ in sections if status == "FAIL"]
    print("elapsed %.2fs" % elapsed)
    if failed:
        print("OVERALL FAIL (%d section(s)): %s"
              % (len(failed), "; ".join(failed)))
        return 1
    print("OVERALL PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())

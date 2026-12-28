#!/usr/bin/env python3
"""Build the compact archive tables for the E8 Structural Atlas 1.0 package.

Extracts key tables from the local mission source certificates into
archive/*.json plus archive/INDEX.md. Deterministic: sorted keys, fixed
row order, no timestamps. Stdlib only, no network.

Usage:
    python3 build_archive.py [--source-root ../vortex_mechanics]
                             [--archive-dir archive]

--source-root is resolved relative to this script's directory unless it
is an absolute path. It must contain the crew6071/6078/6079/6080 mission
directories (and, for INDEX.md hashes, the other mission directories).
"""
import argparse
import collections
import hashlib
import json
import pathlib
import sys

SCRIPT_DIR = pathlib.Path(__file__).resolve().parent

TRIPLE_SRC = "crew6078_mission009_reconstruction/table.json"
EXT_SRC = "crew6079_mission010_extension/certificate.json"
QUAD_SRC = "crew6080_mission011_quadruple/certificate.json"
HIGHER_SRC = "crew6071_higher/certificate.json"

# (github slug under theory/, local dir relative to source root,
#  certificate file inside it; None -> fall back to manifest.sha256)
MISSION_PACKAGES = [
    ("a8-theorem", "crew6065_a8", "certificate.json"),
    ("d8-theorem", "crew6064_d8", "certificate.json"),
    ("e8-e6-association-scheme", "crew6063_scheme", "certificate.json"),
    ("a8d8-cross-census", "crew6066_a8d8", "certificate.json"),
    ("a8e6-cross-census", "crew6067_a8e6", "certificate.json"),
    ("d8e6-cross-census", "crew6068_d8e6", "certificate.json"),
    ("triple-census", "crew6069_triple", "certificate.json"),
    ("unified-incidence", "crew6070_unified", "certificate.json"),
    ("higher-incidence", "crew6071_higher", "certificate.json"),
    ("mission006-audit", "crew6072_mission006_audit", "audit_certificate.json"),
    ("specialist-validation", "crew6073_specialist_validation",
     "validation_certificate.json"),
    ("atlas-prior-art-audit", "crew6074_prior_art_atlas", None),
    ("atlas-wording-corrections", "crew6075_wording_corrections", None),
    ("mission007-invariant", "crew6076_mission007_invariant", "certificate.json"),
    ("mission008-minimality", "crew6077_mission008_minimality", "certificate.json"),
    ("mission009-reconstruction", "crew6078_mission009_reconstruction",
     "certificate.json"),
    ("mission010-extension", "crew6079_mission010_extension", "certificate.json"),
    ("mission011-quadruple", "crew6080_mission011_quadruple", "certificate.json"),
    ("berpc-paper", "../berpc-paper-push-staging/theory/berpc-paper",
     "certificate.json"),
]


def load_json(path):
    with open(path, "r", encoding="utf-8") as fh:
        return json.load(fh)


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def write_rows_json(path, meta, rows):
    """Deterministic JSON: meta keys sorted, one row per line."""
    lines = ["{"]
    items = sorted(meta.items())
    for key, value in items:
        lines.append(" %s: %s," % (json.dumps(key),
                                   json.dumps(value, sort_keys=True)))
    lines.append(' "rows": [')
    for i, row in enumerate(rows):
        comma = "," if i < len(rows) - 1 else ""
        lines.append("  " + json.dumps(row, sort_keys=True,
                                       separators=(",", ":")) + comma)
    lines.append(" ]")
    lines.append("}")
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def write_json(path, obj):
    path.write_text(json.dumps(obj, sort_keys=True, indent=1) + "\n",
                    encoding="utf-8")


def build_triple(src_root):
    table = load_json(src_root / TRIPLE_SRC)
    higher = load_json(src_root / HIGHER_SRC)
    rows = []
    for r in sorted(table["rows"], key=lambda r: r["orbit_id"]):
        rep = r["canonical_representative"]
        rows.append({
            "orbit": r["orbit_id"],
            "signature": r["signature"],
            "type": r["type"],
            "L": r["L"],
            "bit": r["bit"],
            "size": r["global_size"],
            "block_size": r["block_size"],
            "stabilizer": r["stabilizer"],
            "canonical_representative": {
                "A_roots": rep["A_roots"],
                "D_roots": rep["D_roots"],
                "E_roots": rep["E_roots"],
            },
        })
    joint = collections.defaultdict(list)
    for r in rows:
        joint[(tuple(r["signature"]), r["type"])].append(r["orbit"])
    split = [{"signature": list(sig), "type": typ, "orbits": orbits}
             for (sig, typ), orbits in sorted(joint.items()) if len(orbits) > 1]
    meta = {
        "description": ("22 W(E8) orbits of admissible (A8,D8,E6) triples. "
                        "Profile = (signature, type, bit); joint class = "
                        "(signature, type)."),
        "source": TRIPLE_SRC,
        "higher_source": HIGHER_SRC,
        "root_ordering": table["root_ordering"],
        "weyl_group_order": 696729600,
        "total_triples": higher["total_triples"],
        "triple_orbits": higher["triple_orbits"],
        "joint_signature_type_classes": higher["joint_signature_type_classes"],
        "split_joint_classes": split,
        "family_sizes": higher["family_sizes"],
        "row_count": len(rows),
    }
    return meta, rows


def build_extensions(src_root):
    ext_cert = load_json(src_root / EXT_SRC)
    quad_cert = load_json(src_root / QUAD_SRC)
    quad_by_id = {e["extension_orbit"]: e for e in quad_cert["extensions"]}
    rows = []
    for e in sorted(ext_cert["extensions"], key=lambda e: e["extension_orbit"]):
        q = quad_by_id[e["extension_orbit"]]
        # Cross-certificate agreement (exact, fail loudly on drift).
        for field in ("parent_orbit", "fourth_family", "size",
                      "quadruple_stabilizer_order"):
            assert e[field] == q[field], (e["extension_orbit"], field)
        rows.append({
            "id": e["extension_orbit"],
            "parent": e["parent_orbit"],
            "family": e["fourth_family"],
            "size": e["size"],
            "quad_stabilizer": e["quadruple_stabilizer_order"],
            "base_intersections": e["base_profile"]["intersections"],
            "rep_index": e["representative_family_index"],
            "profile_hashes": e["profile_hashes"],
            "color_energy": q["color_energy"],
        })
    parents = {p["parent_orbit"]: p["stabilizer_order"]
               for p in ext_cert["parents"]}
    meta = {
        "description": ("4453 fourth-subsystem extension orbits over the 22 "
                        "triple parents. family A/D/E = fourth subsystem "
                        "A8/D8/E6 (family sizes 960/135/1120). size = orbit "
                        "size under the parent stabilizer; quad_stabilizer = "
                        "parent_stabilizer / size. profile_hashes = "
                        "[P0,P1,P2,P3] profile hashes. color_energy = 16 "
                        "integers; the minimal key is its first eight "
                        "entries (color_energy_nox)."),
        "source": EXT_SRC,
        "quadruple_source": QUAD_SRC,
        "totals": ext_cert["totals"],
        "family_sizes": {"A": 960, "D": 135, "E": 1120},
        "parent_stabilizers": {str(k): parents[k] for k in sorted(parents)},
        "row_count": len(rows),
    }
    return meta, rows, ext_cert, quad_cert


def build_collision(ext_cert, quad_cert, ext_rows):
    levels = {}
    for level in range(4):
        groups = collections.defaultdict(list)
        for r in ext_rows:
            groups[(r["parent"], r["family"],
                    r["profile_hashes"][level])].append(r["id"])
        collisions = [v for v in groups.values() if len(v) > 1]
        listed = ext_cert["collisions"]["P%d" % level]
        assert len(collisions) == len(listed), level
        assert sorted(sorted(v) for v in collisions) == \
            sorted(sorted(c["extension_orbits"]) for c in listed), level
        by_family = collections.Counter(c["fourth_family"] for c in listed)
        resolved = collections.Counter(str(c["resolved_at_level"])
                                       for c in listed)
        levels["P%d" % level] = {
            "collision_classes": len(listed),
            "orbits_in_collisions": sum(len(c["extension_orbits"])
                                        for c in listed),
            "distinct_keys_within_parent_family": len(groups),
            "collision_classes_by_family": dict(sorted(by_family.items())),
            "resolved_at_level": dict(sorted(resolved.items())),
        }
    witness = ext_cert["collisions"]["P2"][0]
    return {
        "description": ("Collision hierarchy of the P0..P3 profile levels, "
                        "counted within each (parent orbit, fourth family) "
                        "census. A collision class is a set of >=2 extension "
                        "orbits sharing the level's profile hash."),
        "source": EXT_SRC,
        "quadruple_source": QUAD_SRC,
        "scope": "within (parent_orbit, fourth_family)",
        "levels": levels,
        "collision_classes": ext_cert["totals"]["collision_classes"],
        "sole_P2_witness": witness,
        "hierarchy_global": quad_cert["ablation"]["hierarchy_global"],
    }


def build_ablation(quad_cert):
    abl = quad_cert["ablation"]
    necessary = sorted(k for k, v in abl["leave_one_out"].items()
                       if v["distinct"] < quad_cert["totals"]["extension_orbits"])
    sufficient = sorted(k for k, v in abl["single_block"].items()
                        if v["sufficient_alone"])
    return {
        "description": ("Mission 011 ablation summary over the 4453 extension "
                        "orbits. necessary_block = the only complete-profile "
                        "block whose removal creates a collision. "
                        "minimal_key = color_energy_nox, the first eight "
                        "color_energy entries (eight-integer key)."),
        "source": QUAD_SRC,
        "totals": quad_cert["totals"],
        "necessary_block": necessary,
        "minimal_key": {
            "block": quad_cert["totals"]["minimal_key_block"],
            "definition": "first eight entries of color_energy",
            "distinct": quad_cert["totals"]["minimal_key_distinct"],
            "complete_profile_distinct":
                quad_cert["totals"]["complete_profile_distinct"],
        },
        "sufficient_alone_blocks": sufficient,
        "complete_profile": abl["complete_profile"],
        "leave_one_out": abl["leave_one_out"],
        "single_block": abl["single_block"],
        "color_energy_entries": abl["color_energy_entries"],
        "hierarchy_global": abl["hierarchy_global"],
    }


def build_index(src_root, archive_dir, counts):
    lines = []
    lines.append("# E8 Structural Atlas 1.0 — archive index")
    lines.append("")
    lines.append("Compact key tables extracted from the mission source "
                 "certificates by `../build_archive.py` (deterministic; "
                 "rerun it against the source tree to regenerate). "
                 "Verify with `../verify_all.py` (stdlib only, no network).")
    lines.append("")
    lines.append("## Archive tables")
    lines.append("")
    lines.append("| file | contents |")
    lines.append("|---|---|")
    lines.append("| `triple_orbits.json` | %d triple orbits: signature, type, "
                 "L, bit, size, stabilizer, canonical representative root "
                 "lists |" % counts["triple"])
    lines.append("| `extension_orbits.json` | %d extension orbits: id, "
                 "parent, family, size, quadruple stabilizer, base "
                 "intersections, P0–P3 profile hashes, 16-entry "
                 "color-energy vector |" % counts["extension"])
    lines.append("| `collision_hierarchy.json` | P0–P3 collision summary "
                 "(483 / 306 / 1 / 0 within parent+family) and the sole "
                 "P2 witness (orbits 3064 / 3066) |")
    lines.append("| `ablation.json` | necessary block, minimal "
                 "eight-integer key, entry-subset ablation |")
    lines.append("| `INDEX.md` | this file |")
    lines.append("")
    lines.append("Headline numbers: 22 triple orbits, sizes summing to "
                 "145152000; 4453 extension orbits (A 1761 / D 488 / "
                 "E 2204); collision classes P0 483, P1 306, P2 1, P3 0; "
                 "minimal key distinct on all 4453.")
    lines.append("")
    lines.append("## Mission packages")
    lines.append("")
    lines.append("GitHub paths are under `theory/`. Certificate SHA-256 "
                 "values are computed from the local source certificates "
                 "at archive-build time.")
    lines.append("")
    lines.append("| GitHub path | local source | certificate | SHA-256 |")
    lines.append("|---|---|---|---|")
    for slug, local_dir, cert_name in MISSION_PACKAGES:
        base = (src_root / local_dir)
        cert_rel = cert_name
        cert_path = base / cert_name if cert_name else None
        if cert_path is None or not cert_path.is_file():
            manifest = base / "manifest.sha256"
            if manifest.is_file():
                cert_rel = "manifest.sha256 (no certificate.json)"
                cert_path = manifest
            else:
                cert_rel = cert_name or "—"
                cert_path = None
        digest = sha256_file(cert_path) if cert_path else "MISSING LOCALLY"
        lines.append("| `theory/%s` | `%s` | `%s` | `%s` |"
                     % (slug, local_dir, cert_rel, digest))
    lines.append("")
    (archive_dir / "INDEX.md").write_text("\n".join(lines), encoding="utf-8")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--source-root", default="../vortex_mechanics",
                    help="mission source tree (default ../vortex_mechanics, "
                         "relative to this script)")
    ap.add_argument("--archive-dir", default="archive",
                    help="output directory (default archive/, relative to "
                         "this script)")
    args = ap.parse_args(argv)
    src_root = pathlib.Path(args.source_root)
    if not src_root.is_absolute():
        src_root = (SCRIPT_DIR / src_root).resolve()
    archive_dir = pathlib.Path(args.archive_dir)
    if not archive_dir.is_absolute():
        archive_dir = (SCRIPT_DIR / archive_dir).resolve()
    archive_dir.mkdir(parents=True, exist_ok=True)

    triple_meta, triple_rows = build_triple(src_root)
    ext_meta, ext_rows, ext_cert, quad_cert = build_extensions(src_root)
    collision = build_collision(ext_cert, quad_cert, ext_rows)
    ablation = build_ablation(quad_cert)

    write_rows_json(archive_dir / "triple_orbits.json", triple_meta, triple_rows)
    write_rows_json(archive_dir / "extension_orbits.json", ext_meta, ext_rows)
    write_json(archive_dir / "collision_hierarchy.json", collision)
    write_json(archive_dir / "ablation.json", ablation)
    build_index(src_root, archive_dir,
                {"triple": len(triple_rows), "extension": len(ext_rows)})

    for name in ("triple_orbits.json", "extension_orbits.json",
                 "collision_hierarchy.json", "ablation.json", "INDEX.md"):
        p = archive_dir / name
        print("%s %d bytes sha256=%s" % (name, p.stat().st_size, sha256_file(p)))
    return 0


if __name__ == "__main__":
    sys.exit(main())

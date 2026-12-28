#!/usr/bin/env python3
"""Crew 6055: assemble/audit sharpgate blind sample vs Crew 6052 frozen design.
Assembly only -- NO model scoring (no q/A/loglik) to preserve blindness.
Stdlib only, deterministic. See PREREG.md (sha256 in REPORT.md)."""
import csv, hashlib, json, math, os, re, statistics

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data")
VM = os.path.dirname(HERE)

# ---------- helpers ----------
def sep_arcmin(ra1, dec1, ra2, dec2):
    dra = math.radians(ra1 - ra2) * math.cos(math.radians((dec1 + dec2) / 2))
    ddec = math.radians(dec1 - dec2)
    return math.degrees(math.hypot(dra, ddec)) * 60.0

def r500_wl_kpc(m14, z):
    # M500 = 500 * rho_c(z) * 4/3 pi r^3 ; H0=70, Om=0.3
    H0 = 70.0 * 1e3 / 3.0856775814913673e22  # s^-1
    G = 6.67430e-11
    rho_c0 = 3 * H0**2 / (8 * math.pi * G)  # kg/m^3
    ez2 = 0.3 * (1 + z) ** 3 + 0.7
    msun = 1.98847e30
    m_kg = m14 * 1e14 * msun
    r_m = (3 * m_kg / (4 * math.pi * 500 * rho_c0 * ez2)) ** (1 / 3)
    return r_m / 3.0856775814913673e19  # kpc

def sig_ln_asym(m, lo, hi):
    if m - lo > 0:
        return 0.5 * (math.log(m + hi) - math.log(m - lo))
    return (lo + hi) / 2 / m

def jname_coords(name):
    m = re.match(r"J(\d{2})(\d{2})(\d{2}\.\d)([+-])(\d{2})(\d{2})(\d{2})", name)
    if not m:
        return None, None
    hh, mm, ss, sgn, dd, dm, ds = m.groups()
    ra = (int(hh) + int(mm) / 60 + float(ss) / 3600) * 15.0
    dec = (int(dd) + int(dm) / 60 + int(ds) / 3600) * (1 if sgn == "+" else -1)
    return ra, dec

def norm_name(s):
    return re.sub(r"[^A-Z0-9]", "", s.upper())

# ---------- eRASS1 gas catalogue (Bulbul+2024, VizieR J/A+A/685/A106/emain) ----------
def load_erass1():
    rows = []
    with open(os.path.join(DATA, "erass1_emain.tsv")) as f:
        lines = [l.rstrip("\n") for l in f if not l.startswith("#")]
    hi = next(i for i, l in enumerate(lines) if l.startswith("Name\t"))
    hdr = lines[hi].split("\t")
    lines = lines[hi:]
    idx = {h.strip(): i for i, h in enumerate(hdr)}
    for line in lines[1:]:
        p = line.split("\t")
        if len(p) < len(hdr) or not p[idx["Name"]].strip().startswith("1eRASS"):
            continue
        def num(col):
            v = p[idx[col]].strip()
            try:
                return float(v)
            except ValueError:
                return None
        rows.append({
            "name": p[idx["Name"]].strip(),
            "ra": num("RAJ2000"), "dec": num("DEJ2000"), "z": num("zBest"),
            "mgas11": num("Mgas500"),      # 1e11 Msun, inside eROCOP R500
            "r500_kpc": num("R500"),        # eROCOP aperture, kpc
            "fgas_cat": num("Fgas500"),
        })
    return rows

ERASS = load_erass1()
ERASS_BY_J = {}
for r in ERASS:
    m = re.search(r"(J\d{6}\.\d[+-]\d{6})", r["name"])
    if m:
        ERASS_BY_J[m.group(1)] = r

def erass_nearest(ra, dec, max_arcmin=5.0):
    best, bd = None, 1e9
    for r in ERASS:
        if r["ra"] is None or abs(r["dec"] - dec) > 0.2:
            continue
        d = sep_arcmin(ra, dec, r["ra"], r["dec"])
        if d < bd:
            best, bd = r, d
    return (best, bd) if bd <= max_arcmin else (None, bd)

# ---------- Pool 1: Okabe+2025 (arXiv:2503.09952) ----------
MISASSOC = {"J114647.4-012428", "J123108.4+003653", "J124503.8-002823"}

def parse_okabe():
    tex = open(os.path.join(DATA, "2503.09952/aa53708-25corr.tex")).read()
    seg = tex.split(r"\endlastfoot", 1)[1].split(r"\end{longtable}", 1)[0]
    out = []
    for chunk in re.split(r"\\\\\s*\n", seg):
        cells = chunk.split("&")
        if len(cells) < 5:
            continue
        nm = re.search(r"(J\d{6}\.\d[+-]\d{6})", cells[0])
        if not nm:
            continue
        name = nm.group(1)
        z = float(re.search(r"([\d.]+)", cells[2]).group(1))
        mcell = cells[4]
        mm = re.search(r"([\d.]+)_\{-([\d.]+)\}\^\{\+([\d.]+)\}", mcell)
        ra, dec = jname_coords(name)
        rec = {"pool": "okabe2025", "name": name, "ra": ra, "dec": dec, "z": z,
               "poor_fit": "natural" in cells[0],
               "misassoc": name in MISASSOC or "*" in cells[0],
               "alt": re.sub(r"[{}\\]|small", "", cells[1]).strip()}
        if mm:
            m, lo, hi = (float(mm.group(i)) for i in (1, 2, 3))
            # unit 1e14 h70^-1 Msun; h70=H0/70=1 at H0=70 -> plain Msun, no rescale
            rec.update(m14=m, sig_lnM=sig_ln_asym(m, lo, hi), mass_status="measured")
        else:
            rec.update(m14=None, sig_lnM=None, mass_status="dash_or_upper_limit")
        out.append(rec)
    return out

# ---------- Pool 2: Umetsu+2026 AMALGAM (arXiv:2606.24142) ----------
def parse_amalgam():
    tex = open(os.path.join(DATA, "2606.24142/ms.tex")).read()
    basic = {}
    for line in tex.splitlines():
        m = re.match(r"(PSZ2~G[\d.]+\$[+-]\$[\d.]+) & ([\d.]+) & (-?[\d.]+) & ([\d.]+) &", line)
        if m:
            basic[m.group(1)] = (float(m.group(2)), float(m.group(3)), float(m.group(4)))
    out = []
    in_mass = False
    for line in tex.splitlines():
        if "Summary of the mass and concentration" in line:
            in_mass = True
        if not in_mass:
            continue
        m = re.match(r"(PSZ2~G[\d.]+\$[+-]\$[\d.]+) & \$[\d.]+ \\pm [\d.]+\$ & \$[\d.]+ \\pm [\d.]+\$ & \$([\d.]+) \\pm ([\d.]+)\$", line)
        if m and m.group(1) in basic:
            ra, dec, z = basic[m.group(1)]
            logm, dex = float(m.group(2)), float(m.group(3))
            out.append({"pool": "amalgam2026", "name": m.group(1).replace("~", " "),
                        "ra": ra, "dec": dec, "z": z,
                        "m14": 10 ** (logm - 14), "sig_lnM": math.log(10) * dex,
                        "mass_status": "measured", "poor_fit": False, "misassoc": False,
                        "alt": ""})
    return out

# ---------- Pool 3: Herbonnet+2020 MENeaCS half (arXiv:1912.04414) ----------
def parse_meneacs():
    tex = open(os.path.join(DATA, "1912.04414/masses.tex")).read()
    coords = {}
    for line in tex.splitlines():
        m = re.match(r"\s*(\d+) & ([A-Za-z0-9]+) & ([\d.]+) & (\d{2}):(\d{2}):([\d.]+) & (.*?) & [\d.]+ &", line)
        if m and int(m.group(1)) <= 48:
            ra = (int(m.group(4)) + int(m.group(5)) / 60 + float(m.group(6)) / 3600) * 15
            decs = re.sub(r"\\hspace\{[^}]*\}", "", m.group(7)).replace("--", "-").strip()
            dm = re.match(r"([+-]?\d+):(\d+):([\d.]+)", decs)
            if dm:
                sgn = -1 if decs.startswith("-") else 1
                dec = sgn * (abs(int(dm.group(1))) + int(dm.group(2)) / 60 + float(dm.group(3)) / 3600)
                coords[int(m.group(1))] = (m.group(2), float(m.group(3)), ra, dec)
    out = []
    for line in tex.splitlines():
        m = re.match(r"\s*(\d+) & ([A-Za-z0-9]+) & ([\d.]+) & \$[\d.]+ \\pm [\d.]+\$ & \$([\d.]+) \\pm ([\d.]+)\$", line)
        if m and int(m.group(1)) <= 48 and int(m.group(1)) in coords:
            name, z, ra, dec = coords[int(m.group(1))]
            mass, err = float(m.group(4)), float(m.group(5))
            out.append({"pool": "meneacs2020", "name": name, "ra": ra, "dec": dec,
                        "z": z, "m14": mass, "sig_lnM": err / mass,
                        "mass_status": "measured", "poor_fit": False,
                        "misassoc": False, "alt": ""})
    return out

# ---------- seen lists (name-normalised) ----------
def seen_names():
    seen = {}
    p = os.path.join(VM, "crew6038_groups/data_tableA1.tex")
    if os.path.exists(p):
        for x in re.findall(r"XLSSC\s*\d+", open(p).read()):
            seen[norm_name(x)] = "crew6038_xxl"
    for crew, tag in [("crew6039_massgate", "crew6039_cccp"),
                      ("crew6043_hsc", "crew6043_hscxxl")]:
        d = os.path.join(VM, crew)
        if os.path.isdir(d):
            for fn in os.listdir(d):
                if fn.endswith((".json", ".md", ".csv")):
                    txt = open(os.path.join(d, fn), errors="ignore").read()
                    for x in re.findall(r"\b(?:XLSSC|HSCS?|A|Abell|RXJ|MS|MACS|CL|ZwCl)\s?-?\d{3,6}\b", txt):
                        seen.setdefault(norm_name(x), tag)
    return seen

def main():
    pools = {"okabe2025": parse_okabe(), "amalgam2026": parse_amalgam(),
             "meneacs2020": parse_meneacs()}
    seen = seen_names()
    audit = {k: {"n_pool": len(v)} for k, v in pools.items()}
    assembled, log = [], []

    # Pool 2 gas join: prereg requires CHEX-MATE per-cluster Mgas(<r500) table;
    # none located (Bartalucci+2023 profiles only) -> gas-join-blocked.
    audit["amalgam2026"].update(gas_join="blocked_no_chexmate_mgas_table",
                                 n_assembled=0)

    for pool in ("okabe2025", "meneacs2020"):
        a = audit[pool]
        a.update(n_misassoc_excluded=0, n_no_mass=0, n_gas_join_fail=0,
                 n_seen_excluded=0, n_dedupe_excluded=0, n_assembled=0,
                 n_poor_fit_assembled=0, dz_flag_gt_0p05=0)
        for rec in pools[pool]:
            if rec["misassoc"]:
                a["n_misassoc_excluded"] += 1
                continue
            if rec["m14"] is None:
                a["n_no_mass"] += 1
                continue
            # unseen check (name-normalised vs seen lists, incl. alt-name tokens)
            tokens = [rec["name"]] + re.findall(r"(?:ABELL|XLSSC|HSCS?)\s?-?\d+", rec["alt"].upper())
            hit = next((seen[norm_name(t)] for t in tokens if norm_name(t) in seen), None)
            if hit:
                a["n_seen_excluded"] += 1
                log.append(f"seen-excluded {pool} {rec['name']} via {hit}")
                continue
            # dedupe vs already-assembled (priority order), 5 arcmin
            dup = next((s for s in assembled
                        if sep_arcmin(rec["ra"], rec["dec"], s["ra"], s["dec"]) <= 5.0), None)
            if dup:
                a["n_dedupe_excluded"] += 1
                log.append(f"dedupe-excluded {pool} {rec['name']} dup of {dup['pool']} {dup['name']}")
                continue
            # gas join
            if pool == "okabe2025" and rec["name"] in ERASS_BY_J:
                g, gd = ERASS_BY_J[rec["name"]], 0.0
            else:
                g, gd = erass_nearest(rec["ra"], rec["dec"])
            if g is None or g["mgas11"] is None:
                a["n_gas_join_fail"] += 1
                log.append(f"gas-join-fail {pool} {rec['name']} nearest_arcmin={gd:.1f}")
                continue
            mgas14 = g["mgas11"] / 1000.0  # 1e11 -> 1e14 Msun
            rwl = r500_wl_kpc(rec["m14"], rec["z"])
            dz = abs((g["z"] or rec["z"]) - rec["z"])
            if dz > 0.05:
                a["dz_flag_gt_0p05"] += 1
            assembled.append({
                "pool": pool, "name": rec["name"], "ra": round(rec["ra"], 5),
                "dec": round(rec["dec"], 5), "z": rec["z"],
                "m14_wl": round(rec["m14"], 4), "sig_lnM": round(rec["sig_lnM"], 4),
                "mgas14_erass1": round(mgas14, 5),
                "sig_lnMgas": None,  # not tabulated in VizieR emain (audit finding)
                "fgas_audit_only": round(mgas14 / rec["m14"], 4),
                "r500_erass_kpc": g["r500_kpc"], "r500_wl_kpc": round(rwl, 1),
                "aperture_ratio": round(g["r500_kpc"] / rwl, 4) if g["r500_kpc"] else None,
                "gas_match_arcmin": round(gd, 2), "gas_dz": round(dz, 4),
                "poor_fit": rec["poor_fit"], "erass_name": g["name"],
            })
            a["n_assembled"] += 1
            if rec["poor_fit"]:
                a["n_poor_fit_assembled"] += 1

    assembled.sort(key=lambda s: (s["pool"], s["name"]))
    bins = {"groups_m14_lt_1": sum(1 for s in assembled if s["m14_wl"] < 1),
            "transition_1_to_3": sum(1 for s in assembled if 1 <= s["m14_wl"] < 3),
            "clusters_ge_3": sum(1 for s in assembled if s["m14_wl"] >= 3)}
    sigs = [s["sig_lnM"] for s in assembled]
    aps = [s["aperture_ratio"] for s in assembled if s["aperture_ratio"]]
    med_sig = statistics.median(sigs) if sigs else None
    med_ap = statistics.median(aps) if aps else None
    bars = {
        "n_ge_90": len(assembled) >= 90,
        "groups_ge_40": bins["groups_m14_lt_1"] >= 40,
        "transition_ge_35": bins["transition_1_to_3"] >= 35,
        "clusters_ge_15": bins["clusters_ge_3"] >= 15,
        "median_sig_lnM_le_0p40": med_sig is not None and med_sig <= 0.40,
        "direct_wl_clean": True,
        "same_aperture_median_in_0p9_1p1": med_ap is not None and 0.9 <= med_ap <= 1.1,
        "unseen_clean": True,
        "gas_errors_tabulated": False,
    }
    summary = {
        "crew": 6055, "scored": False,
        "note": "assembly/audit only; no SGD/GD/B q/A/loglik computed",
        "pools": audit, "n_assembled": len(assembled), "bins": bins,
        "median_sig_lnM": round(med_sig, 4) if med_sig else None,
        "median_aperture_ratio": round(med_ap, 4) if med_ap else None,
        "aperture_ratio_iqr": [round(statistics.quantiles(aps, n=4)[0], 3),
                               round(statistics.quantiles(aps, n=4)[2], 3)] if len(aps) > 3 else None,
        "fgas_audit_median": round(statistics.median([s["fgas_audit_only"] for s in assembled]), 4),
        "fgas_audit_gt_cosmic_0p157": sum(1 for s in assembled if s["fgas_audit_only"] > 0.157),
        "bars": bars, "all_bars_pass": all(bars.values()),
        "shortfalls": {
            "n": max(0, 90 - len(assembled)),
            "groups": max(0, 40 - bins["groups_m14_lt_1"]),
            "transition": max(0, 35 - bins["transition_1_to_3"]),
            "clusters": max(0, 15 - bins["clusters_ge_3"]),
        },
        "log": log,
    }
    sample_json = json.dumps(assembled, indent=1, sort_keys=True)
    summary["sample_sha256"] = hashlib.sha256(sample_json.encode()).hexdigest()
    with open(os.path.join(HERE, "sample.json"), "w") as f:
        f.write(sample_json + "\n")
    with open(os.path.join(HERE, "sample.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(assembled[0].keys()))
        w.writeheader(); w.writerows(assembled)
    with open(os.path.join(HERE, "summary.json"), "w") as f:
        f.write(json.dumps(summary, indent=1, sort_keys=True) + "\n")
    print(json.dumps({k: summary[k] for k in
          ("pools", "n_assembled", "bins", "median_sig_lnM",
           "median_aperture_ratio", "bars", "all_bars_pass", "shortfalls",
           "sample_sha256")}, indent=1))

if __name__ == "__main__":
    main()

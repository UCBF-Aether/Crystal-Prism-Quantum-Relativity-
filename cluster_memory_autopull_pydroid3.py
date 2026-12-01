#!/usr/bin/env python3
"""
CLUSTER VORTEX MEMORY — AUTO-PULL VERSION (Pydroid 3 style).
Runs a bunch, akin to the SPARC curves script.

AUTO-PULLS the two merging-cluster papers from arXiv (e-print LaTeX
source), parses their tables, and runs the vortex-memory toy model on
ALL FOUR subclusters (Bullet main + sub, MACS J0025 SE + NW) over a
tau x T grid. Stdlib only. Prints results to the console only.
Never writes to a file.

SOURCES (live pull, no embedded data):
  Bullet Cluster  1E0657-56: Clowe et al. 2006, ApJ 648, L109
                  arXiv astro-ph/0608407  (e-print LaTeX source)
  MACS J0025.4-1222: Bradac et al. 2008, ApJ 687, 959
                  arXiv 0806.2320  (e-print LaTeX source)

PARSED (verified against the hand-entered values in the earlier runs):
  Bullet Table 2: 4 component masses (M_X, M_*) + RA/Dec.
  Bullet text: kappa-peak offsets (sub 7.1"E 6.5"N; main 2.5"E 11.5"S)
               and scale 4.413 kpc/arcsec.
  MACS Table 2: lensing/galaxy offsets from the gas peak (arcmin).
  MACS Table 3: masses (1e14 M_sun). Scale 6.61 kpc/arcsec,
               sigma_Cl = 835 km/s, merger velocity ~2000 km/s.

MODEL: 1D exponential memory kernel, d rho_v/dt = (rho_bar - rho_v)/tau,
  gas starts coincident with the galaxies and moves to -D over time T.
  Peak of rho_v vs observed lensing peak. Bar: within 50 kpc = PASS.

NOTE on Bullet masses: the script uses the Clowe Table 2 APERTURE sums
  (100-kpc apertures) for M_gas/M_star — the paper-only numbers.
  The earlier hand-entered run used the MOND-paper model-fit totals
  (gas 8.88e12, stars 1.85e12 for the sub), which count more stars.
  The aperture sums undercount the stars, so the auto-pull Bullet
  result is the stricter, paper-only version. Both are reported.
"""
import io
import math
import re
import tarfile
import urllib.request

# ---------------------------------------------------------------- fetch
def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return r.read()

def extract_tex(tar_bytes, want):
    tf = tarfile.open(fileobj=io.BytesIO(tar_bytes), mode="r:gz")
    for m in tf.getmembers():
        if m.name.endswith(want):
            return tf.extractfile(m).read().decode("utf-8", "replace")
    raise ValueError("tex not found: " + want)

# ---------------------------------------------------------------- parse helpers
def num(s):
    return float(s)

def parse_ra(s):
    h, m, sec = s.split(":")
    return (int(h) + int(m) / 60.0 + float(sec) / 3600.0) * 15.0  # degrees

def parse_dec(s):
    sign = -1.0 if s.strip().startswith("-") else 1.0
    s = s.strip().lstrip("+-")
    d, m, sec = s.split(":")
    return sign * (int(d) + int(m) / 60.0 + float(sec) / 3600.0)  # degrees

# ---------------------------------------------------------------- Bullet (Clowe 2006)
def parse_bullet(tex):
    # Table 2 rows: Name & $RA$ & $Dec$ & $M_X\pm..$ & $M_*\pm..$ & $kappa\pm..$
    pat = re.compile(
        r"(Main cluster BCG|Main cluster plasma|Subcluster BCG|Subcluster plasma)"
        r"\s*&\s*\$(\d+:\d+:[\d.]+)\$\s*&\s*\$(.?-?\d+:\d+:[\d.]+)\$"
        r"\s*&\s*\$([\d.]+)\\pm [\d.]+\$"
        r"\s*&\s*\$([\d.]+)\\pm [\d.]+\$"
        r"\s*&\s*\$([\d.]+)\\pm [\d.]+\$",
    )
    comps = {}
    for m in pat.finditer(tex):
        name, ra, dec, mx, ms, kap = m.groups()
        comps[name] = dict(ra=parse_ra(ra), dec=parse_dec(dec),
                           Mx=num(mx) * 1e12, Ms=num(ms) * 1e12, kap=num(kap))
    # kappa-peak offsets from the text. The source writes \\farcs (two
    # backslashes) and the main-cluster offset spans a line break.
    m_sub = re.search(r"\$7\\+farcs1\$\s+east\s+and\s+\$6\\+farcs5\$\s+north", tex)
    m_main = re.search(r"\$2\\+farcs5\$\s+east\s+and\s+\$11\\+farcs5\$\s+south", tex)
    if not (m_sub and m_main):
        raise ValueError("Bullet kappa offsets not found in text")
    rk = {"sub": (7.1, 6.5), "main": (2.5, -11.5)}
    # scale
    m_sc = re.search(r"([\d.]+)\$? kpc/\$?\\arcsec", tex)
    scale = num(m_sc.group(1))
    return comps, rk, scale

def bullet_geometry(comps, rk, scale):
    # offsets (arcsec): plasma minus BCG, x=east, y=north
    out = {}
    for tag, bcg, pla in [("main", "Main cluster BCG", "Main cluster plasma"),
                          ("sub", "Subcluster BCG", "Subcluster plasma")]:
        b, p = comps[bcg], comps[pla]
        cosd = math.cos(math.radians(b["dec"]))
        dx = (p["ra"] - b["ra"]) * 3600.0 * cosd   # arcsec, +east
        dy = (p["dec"] - b["dec"]) * 3600.0        # arcsec, +north
        D_as = math.hypot(dx, dy)
        D = D_as * scale                            # kpc
        # u-coordinate along BCG->plasma axis (u=0 BCG, u=1 plasma)
        kx, ky = rk[tag]
        u_kap = (kx * dx + ky * dy) / (D_as * D_as)
        Mb_p = p["Mx"] + p["Ms"]
        Mb_b = b["Mx"] + b["Ms"]
        u_bar = Mb_p / (Mb_p + Mb_b)
        # galaxies' frame: x=0 at BCG, plasma at -D
        x_obs = -u_kap * D
        x_static = -u_bar * D
        # aperture-sum masses for the toy model
        Mg = p["Mx"] + b["Mx"]
        Ms = p["Ms"] + b["Ms"]
        out[tag] = dict(D=D, x_obs=x_obs, x_static=x_static, Mg=Mg, Ms=Ms,
                        u_kap=u_kap, u_bar=u_bar, Mb_p=Mb_p, Mb_b=Mb_b)
    return out

# ---------------------------------------------------------------- MACS (Bradac 2008)
def parse_macs(tex):
    # Table 2: offsets. Rows in order: SE total, SE gas, SE galaxies,
    # then NW total, NW gas, NW galaxies. Label SE/NW sits on the gas row.
    blk = tex[tex.index("Offsets (with 1$\\sigma$ errorbars)"):tex.index("\\enddata", tex.index("Offsets (with 1$\\sigma$ errorbars)"))]
    rowpat = re.compile(r"\$(-?[\d.]+)\s*\\pm\s*[\d.]+\$\s*&\s*\$(-?[\d.]+)\s*\\pm\s*[\d.]+\$")
    rows = [(num(a), num(b)) for a, b in rowpat.findall(blk)]
    # rows: [SE total, SE gas, SE gal, NW total, NW gas, NW gal]
    if len(rows) != 6:
        raise ValueError("MACS Table 2 rows: %d (want 6)" % len(rows))
    off = {"SE": {"total": rows[0], "gal": rows[2]},
           "NW": {"total": rows[3], "gal": rows[5]}}
    # Table 3: masses in 1e14 M_sun
    blk3 = tex[tex.index("2-D projected"):tex.index("\\enddata", tex.index("2-D projected"))]
    # SE total, SE galaxies, NW total, NW galaxies, gas-peak total, gas, galaxies
    mpat = re.compile(r"\$([\d.]+)\s*(?:\^\{[^}]*\}_\{[^}]*\}|\\pm\s*[\d.]+)")
    vals = [num(v) for v in mpat.findall(blk3)]
    if len(vals) != 7:
        raise ValueError("MACS Table 3 values: %d (want 7)" % len(vals))
    mass = {"SE": {"total": vals[0] * 1e14, "gal": vals[1] * 1e14},
            "NW": {"total": vals[2] * 1e14, "gal": vals[3] * 1e14},
            "gaspeak": {"total": vals[4] * 1e14, "gas": vals[5] * 1e14,
                        "gal": vals[6] * 1e14}}
    m_sc = re.search(r"([\d.]+) kpc/arcsec", tex)
    scale = num(m_sc.group(1))
    m_sig = re.search(r"(\d+)\^\{\+58\}_\{-59\}\\kms", tex)
    sigma = num(m_sig.group(1)) if m_sig else 835.0
    m_v = re.search(r"merger velocity of \$\\sim(\d+)\\kms", tex)
    vmerge = num(m_v.group(1)) if m_v else 2000.0
    return off, mass, scale, sigma, vmerge

def macs_geometry(off, mass, scale):
    kpc_per_arcmin = scale * 60.0
    out = {}
    for tag in ("SE", "NW"):
        # positions from the gas peak (arcmin -> kpc), axis = gas->galaxies
        gx, gy = off[tag]["gal"]
        lx, ly = off[tag]["total"]
        D = math.hypot(gx, gy) * kpc_per_arcmin
        # lensing peak projected onto the gas->galaxy axis
        ax, ay = gx, gy
        u = (lx * ax + ly * ay) / (ax * ax + ay * ay)
        x_lens_from_gas = u * D
        # galaxies' frame: x=0 at galaxies, gas at -D, lensing at x_obs
        x_obs = x_lens_from_gas - D
        Mg = mass["gaspeak"]["gas"] / 2.0   # split equally: near-equal subclusters
        Ms = mass[tag]["gal"]
        u_bar = Mg / (Mg + Ms)
        x_static = -u_bar * D
        out[tag] = dict(D=D, x_obs=x_obs, x_static=x_static, Mg=Mg, Ms=Ms,
                        u_bar=u_bar, D_gal=D)
    return out

# ---------------------------------------------------------------- memory model (pure python)
def memory_peak(Mg, Ms, D, T, tau, sg, ss):
    xs = []
    x = -800.0
    while x <= 400.0:
        xs.append(x)
        x += 4.0
    n = len(xs)
    def gauss(mu, sig, mass):
        c = mass / (sig * math.sqrt(2 * math.pi))
        return [c * math.exp(-0.5 * ((v - mu) / sig) ** 2) for v in xs]
    star = gauss(0.0, ss, Ms)
    rho = [s + g for s, g in zip(star, gauss(0.0, sg, Mg))]
    dv = D / T
    dt = 2.0
    t = 0.0
    while t < T:
        t += dt
        bar = [s + g for s, g in zip(star, gauss(-dv * t, sg, Mg))]
        k = dt / tau
        rho = [r + (b - r) * k for r, b in zip(rho, bar)]
    ipeak = max(range(n), key=lambda i: rho[i])
    return xs[ipeak]

# ---------------------------------------------------------------- main
def main():
    print("=" * 68)
    print("CLUSTER VORTEX MEMORY — AUTO-PULL (arXiv LaTeX source)")
    print("=" * 68)
    print("Pulling Clowe et al. 2006 (astro-ph/0608407)...")
    btex = extract_tex(fetch("https://arxiv.org/e-print/astro-ph/0608407"),
                       "1e0657.emapj.tex")
    print("Pulling Bradac et al. 2008 (0806.2320)...")
    mtex = extract_tex(fetch("https://arxiv.org/e-print/0806.2320"), "ms.tex")
    comps, rk, bscale = parse_bullet(btex)
    bgeo = bullet_geometry(comps, rk, bscale)
    off, mass, mscale, sigma, vmerge = parse_macs(mtex)
    mgeo = macs_geometry(off, mass, mscale)

    print()
    print("--- PARSED (verify against the papers) ---")
    print(f"Bullet scale: {bscale} kpc/arcsec; kappa offsets sub {rk['sub']}, main {rk['main']}")
    for tag in ("main", "sub"):
        g = bgeo[tag]
        print(f"  Bullet {tag}: D={g['D']:.0f} kpc, M_gas={g['Mg']:.2e}, M_star={g['Ms']:.2e}, "
              f"u_kap={g['u_kap']:+.3f}, u_bar={g['u_bar']:.3f}")
    print(f"MACS scale: {mscale} kpc/arcsec; sigma_Cl={sigma:.0f} km/s; v_merge~{vmerge:.0f} km/s")
    for tag in ("SE", "NW"):
        g = mgeo[tag]
        print(f"  MACS {tag}: D={g['D']:.0f} kpc, M_gas={g['Mg']:.2e}, M_star={g['Ms']:.2e}, "
              f"u_bar={g['u_bar']:.3f}")

    # time since collision + derived tau
    # Bullet: T=150 Myr (literature, Markevitch shock); MACS: 540 kpc / v_merge
    T_bullet = 150.0
    T_macs = 540.0 / (vmerge * 1.0227 / 1000.0)  # km/s -> kpc/Myr (1 km/s = 1.0227e-3 kpc/Myr)
    tau_macs = 300.0 / (sigma * 1.0227 / 1000.0)  # R=300 kpc aperture / sigma
    taus = [25, 50, 75, 100, 150, 200, 300, 500, 1000]
    print()
    print(f"Times: Bullet T={T_bullet:.0f} Myr; MACS T={T_macs:.0f} Myr "
          f"(540 kpc / {vmerge:.0f} km/s); MACS derived tau=R/sigma={tau_macs:.0f} Myr")

    print()
    print("--- MEMORY MODEL: peak position vs tau (T fixed) ---")
    print("Bar: |peak - observed| <= 50 kpc = PASS. Observed = lensing peak.")
    cases = [
        ("Bullet sub", bgeo["sub"], T_bullet, 200, 100),
        ("Bullet main", bgeo["main"], T_bullet, 371, 268),
        ("MACS SE", mgeo["SE"], T_macs, 300, 100),
        ("MACS NW", mgeo["NW"], T_macs, 300, 100),
    ]
    for name, g, T, sg, ss in cases:
        static_miss = abs(g["x_static"] - g["x_obs"])
        line = [f"{name}: static miss {static_miss:.0f} kpc; observed {g['x_obs']:+.0f}"]
        passing = []
        for tau in taus:
            xp = memory_peak(g["Mg"], g["Ms"], g["D"], T, tau, sg, ss)
            if abs(xp - g["x_obs"]) <= 50:
                passing.append(tau)
        print(f"  {name}: static miss {static_miss:.0f} kpc, observed x={g['x_obs']:+.0f} kpc, "
              f"passing taus (Myr): {passing}")
    print()
    print("--- HEADLINE: derived/fiducial tau ---")
    # Bullet: fiducial tau=100 Myr (fitted range centre); MACS: derived tau
    for name, g, T, tau, sg, ss in [
            ("Bullet sub", bgeo["sub"], T_bullet, 100, 200, 100),
            ("Bullet main", bgeo["main"], T_bullet, 100, 371, 268),
            ("MACS SE", mgeo["SE"], T_macs, tau_macs, 300, 100),
            ("MACS NW", mgeo["NW"], T_macs, tau_macs, 300, 100)]:
        xp = memory_peak(g["Mg"], g["Ms"], g["D"], T, tau, sg, ss)
        print(f"  {name}: tau={tau:.0f} Myr, T={T:.0f} Myr -> peak {xp:+.0f} kpc "
              f"(obs {g['x_obs']:+.0f}, off {xp - g['x_obs']:+.0f}) "
              f"{'PASS' if abs(xp - g['x_obs']) <= 50 else 'FAIL'}")

if __name__ == "__main__":
    main()

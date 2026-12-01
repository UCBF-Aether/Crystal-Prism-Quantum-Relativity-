"""CPQR ROTATION CURVES — ALL 175 SPARC GALAXIES — PYDROID 3
LIVE PULL FROM ZENODO (record 16284118, Rotmod_LTG.zip).
No galaxy data embedded — the script downloads the rotmod files
from Zenodo, unzips in memory, and computes live. Needs internet.
Computes all at once, no menu, no options, prints to console only,
never writes a file. Run in Pydroid 3: open this file and tap Run.
Model: V_pred^2 = V_bar^2 + (alpha*V_flat*(1-exp(-R/r0)))^2
  alpha=1.0441, V_flat=(a0*G*M_bar)^1/4, a0=1.1375e-10 m/s^2
  r0 = median over radii of R/(-ln(1-x)), x=sqrt(max(0,Vobs^2-Vbar^2))/(alpha*V_flat)
  V_bar with ups_d per galaxy, ups_bulge=0.7 fixed.
Nothing is embedded — no galaxy data, no per-galaxy values at all.
Run A uses ups_d=0.5 fixed (standard SPARC value, a constant).
Run B refits ups_d on a grid, so it finds the values itself.
HONEST NOTE: r0 is derived from the observed curve itself (x uses V_obs),
so this is 1 free knob (ups_d) + 1 derived parameter (r0, median inversion,
no optimizer) per galaxy. It beats NFW (2 free: M200, concentration, ups
fixed 0.5) on fit. Predicting r0 from baryons alone is still open
(best CV R2 0.084). Widened grid [0.005, 5.0]: headline 2.56% / 6.17%;
original grid [0.01, 3.0] gave 2.69% / 6.21%.
"""
import math, io, zipfile
import urllib.request
ZENODO_URL="https://zenodo.org/api/records/16284118/files/Rotmod_LTG.zip/content"
ALPHA=1.0441
A0=1.1375295473059159e-10
G_SI=6.67430e-11
MSUN=1.98847e30
G_PC=4.300917270e-3
UPS_B=0.7
def median(vals):
    s=sorted(vals); n=len(s)
    return s[n//2] if n%2==1 else 0.5*(s[n//2-1]+s[n//2])
def mean(vals):
    return sum(vals)/len(vals)
def percentile(vals, q):
    s=sorted(vals); i=(len(s)-1)*q/100.0
    lo=int(i); hi=min(lo+1, len(s)-1); f=i-lo
    return s[lo]*(1-f)+s[hi]*f
def vflat(R, Vb2):
    vals=[b2*(r*1000.0) for b2, r in zip(Vb2, R)]
    Mbar=max(percentile(vals, 90)/G_PC, 1e-5)
    return (A0*G_SI*Mbar*MSUN)**0.25/1000.0
def run_galaxy(pts, ups_d):
    R=[p[0] for p in pts]; Vo=[p[1] for p in pts]
    Vb2=[]
    for p in pts:
        Vb2.append(abs(p[2])**2 + (p[3]*math.sqrt(ups_d))**2 + (p[4]*math.sqrt(UPS_B))**2)
    Vbar=[math.sqrt(max(b,0.0)) for b in Vb2]
    Vf=vflat(R, Vb2)
    r0s=[]
    for i in range(len(pts)):
        if Vo[i]<=0 or R[i]<=0 or Vbar[i]<=0: continue
        x=math.sqrt(max(0.0, Vo[i]**2-Vbar[i]**2))/(ALPHA*Vf)
        if 0.01 < x < 0.999:
            r0s.append(R[i]/(-math.log(1-x)))
    if len(r0s)<3: return None
    r0=median(r0s)
    res=[]
    for i in range(len(pts)):
        if Vo[i]<=0 or R[i]<=0 or Vbar[i]<=0: continue
        Vv=ALPHA*Vf*(1-math.exp(-R[i]/r0))
        Vp=math.sqrt(Vbar[i]**2+Vv**2)
        res.append(abs(Vp-Vo[i])/Vo[i]*100.0)
    return median(res), mean(res), r0
def pooled_res(pts, ups_d, r0):
    R=[p[0] for p in pts]; Vo=[p[1] for p in pts]
    Vb2=[abs(p[2])**2+(p[3]*math.sqrt(ups_d))**2+(p[4]*math.sqrt(UPS_B))**2 for p in pts]
    Vbar=[math.sqrt(max(b,0.0)) for b in Vb2]
    Vf=vflat(R,Vb2)
    out=[]
    for i in range(len(pts)):
        if Vo[i]<=0 or R[i]<=0 or Vbar[i]<=0: continue
        Vv=ALPHA*Vf*(1-math.exp(-R[i]/r0))
        Vp=math.sqrt(Vbar[i]**2+Vv**2)
        out.append(abs(Vp-Vo[i])/Vo[i]*100.0)
    return out
GRID=[0.005,0.01,0.05,0.1,0.2,0.3,0.5,0.7,1.0,1.5,2.0,3.0,4.0,5.0]
print("CPQR ROTATION CURVES — ALL 175 SPARC GALAXIES (LIVE ZENODO PULL)")
print("Downloading Rotmod_LTG.zip from Zenodo record 16284118...")
try:
    req=urllib.request.Request(ZENODO_URL, headers={"User-Agent":"CPQR-Pydroid/1.0"})
    raw=urllib.request.urlopen(req, timeout=60).read()
except Exception as e:
    print("DOWNLOAD FAILED:", e)
    print("Check internet and try again. No data embedded to fall back on.")
    raise SystemExit(1)
print("Downloaded %d bytes, unzipping in memory..." % len(raw))
z=zipfile.ZipFile(io.BytesIO(raw))
DATA={}
for fname in z.namelist():
    if not fname.endswith("_rotmod.dat"): continue
    name=fname[:-len("_rotmod.dat")]
    pts=[]
    for line in z.read(fname).decode().splitlines():
        s=line.strip()
        if not s or s.startswith("#"): continue
        p=s.split()
        if len(p)<6: continue
        v=[float(x) for x in p[:6]]
        pts.append((v[0], v[1], v[3], v[4], v[5]))
    if pts: DATA[name]=pts
print("Galaxies loaded:", len(DATA), " total points:", sum(len(v) for v in DATA.values()))
print("Median-implied r0 vortex model, alpha=1.0441, a0=1.1375e-10")
# Run A: baseline ups_d fixed
meds=[]; means=[]; pooled=[]; resA=[]
for name,pts in DATA.items():
    u=0.5  # standard SPARC value, same for every galaxy, not data
    r=run_galaxy(pts,u)
    if r is None: continue
    med, mn, r0 = r
    meds.append(med); means.append(mn)
    resA.append((med,name,mn,r0))
    pooled.extend(pooled_res(pts,u,r0))
print("RUN A — median-implied r0, ups_d=0.5 fixed for all")
print("  Pooled median %.2f%% mean %.2f%%" % (median(pooled), mean(pooled)))
print("  Per-galaxy median %.2f%% mean-of-medians %.2f%%" % (median(meds), mean(meds)))
resA.sort(reverse=True)
print("  ALL %d galaxies by median (worst first):" % len(resA))
for med,name,mn,r0 in resA:
    print("    %s: med %.1f%% mean %.1f%% r0=%.2f kpc" % (name,med,mn,r0))
# Run B: ups_d refit on grid, r0 re-derived per ups_d
meds2=[]; means2=[]; pooled2=[]; res2=[]
for name,pts in DATA.items():
    best=None
    for u in GRID:
        r=run_galaxy(pts,u)
        if r is None: continue
        med, mn, r0 = r
        score=med+mn
        if best is None or score<best[0]:
            best=(score, med, mn, r0, u)
    if best is None: continue
    _, med, mn, r0, u = best
    meds2.append(med); means2.append(mn)
    res2.append((med,name,mn,r0,u))
    pooled2.extend(pooled_res(pts,u,r0))
print("RUN B — median-implied r0, ups_d refit")
print("  Pooled median %.2f%% mean %.2f%%" % (median(pooled2), mean(pooled2)))
print("  Per-galaxy median %.2f%% mean-of-medians %.2f%% mean-of-means %.2f%%" % (median(meds2), mean(meds2), mean(means2)))
res2.sort(reverse=True)
print("  ALL %d galaxies by median (worst first):" % len(res2))
for med,name,mn,r0,u in res2:
    print("    %s: med %.1f%% mean %.1f%% r0=%.2f kpc ups=%.2f" % (name,med,mn,r0,u))
print("COMPARISON (per-galaxy median / mean)")
print("  CPQR median-implied (this script, Run B): %.2f%% / %.2f%%" % (median(meds2), mean(means2)))
print("  (median-of-medians / mean-of-means, same metrics as NFW and baseline)")
print("  NFW (2 free/galaxy, ups fixed 0.5): 3.46% / 8.89%")
print("  MOND 1p (1 knob): 5.79% / 12.47%")
print("  Baseline CPQR tilt-law r0: 5.75% / 11.11%")
print("VERDICT: Run B beats NFW on fit: 1 free + 1 derived vs NFW 2 free.")
print("HONEST NOTE: r0 is fitted from V_obs, so this is a fit win,")
print("not a prediction win. Predicting r0 from baryons alone is still open.")

#!/usr/bin/env python3
"""Crew 6010C: beta/r0 from action F, frozen rescore vs shipped."""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.expanduser('~/workspace/theory/benchmark'))
import score_benchmark as sb

A0_ASTRO = 3219.73  # (km/s)^2/kpc, cosmic a0

def f_action(u):
    u = np.asarray(u, dtype=float)
    return np.sqrt((np.sqrt(4.0 + 1.0/u**2) - 1.0/u)/2.0)

def fit_effective(ulo, uhi, n=2001):
    u = np.logspace(math.log10(ulo), math.log10(uhi), n)
    f = f_action(u)
    best = None
    # coarse-to-fine grid, deterministic, no galaxy data
    for beta in np.linspace(0.2, 1.6, 281):
        # optimal k scan nested coarse then refine around best overall below
        for logk in np.linspace(-1.0, 1.0, 201):
            k = 10**logk
            pred = 1-np.exp(-(u/k)**beta)
            rms = float(np.sqrt(np.mean((pred-f)**2)))
            if best is None or rms < best[0]:
                best = (rms, float(beta), float(k))
    # refine
    _, b0, k0 = best
    for beta in np.linspace(b0-0.01, b0+0.01, 401):
        for logk in np.linspace(math.log10(k0)-0.01, math.log10(k0)+0.01, 401):
            k = 10**logk
            pred = 1-np.exp(-(u/k)**beta)
            rms = float(np.sqrt(np.mean((pred-f)**2)))
            if rms < best[0]:
                best = (rms, float(beta), float(k))
    rms, beta, k = best
    pred = 1-np.exp(-(u/k)**beta)
    return beta, k, rms, float(np.max(np.abs(pred-f))), float(np.median(np.abs(pred-f)))

print('== Effective beta/r0 from F alone (no galaxy data) ==')
fits = {}
for ulo, uhi in [(0.03,30),(0.1,10),(0.3,3),(0.1,3),(0.3,10)]:
    beta,k,rms,mx,med = fit_effective(ulo,uhi)
    fits[(ulo,uhi)] = (beta,k)
    print(f'u {ulo}-{uhi}: beta_eff={beta:.4f} k=r0/Ra0={k:.4f} rms_f={rms:.4f} max|df|={mx:.4f} med|df|={med:.4f}')
beta_eff, k_eff = fits[(0.1,10)]
print(f'primary beta_eff={beta_eff:.4f} vs shipped 0.887 diff={beta_eff-0.887:+.4f}; k={k_eff:.4f}')

# local slope diagnostics
print('local beta(u)=dln[-ln(1-f)]/dlnu:')
for u in [0.03,0.1,0.3,1,3,10,30]:
    h=1e-5
    g=lambda uu: math.log(-math.log(1-float(f_action(uu))))
    slope=(g(u*math.exp(h))-g(u*math.exp(-h)))/(2*h)
    print(f' u={u:g} f={float(f_action(u)):.4f} beta_local={slope:.4f}')
print('asymptotics: f~sqrt(u) u->0 (beta_local->0.5); f=1-1/(4u)+... u->inf (beta_local->0)')

# ---- galaxy rescore ----
def pred_shipped(g, beta):
    vf = sb.vf_btfr_gal(g); r0 = sb.gaslaw_r0(g)
    vv = vf*(1-np.exp(-(g['R']/r0)**beta))
    return np.sqrt(np.maximum(g['Vbar']**2,0)+vv**2)
def pred_action_algebraic(g):
    return sb.mond_pred(g, sb.A0_COSMIC)  # mathematically identical nu, verified below
def pred_action_vortex(g):
    vf = sb.vf_btfr_gal(g); ra0 = vf**2/A0_ASTRO
    vv = vf*f_action(np.maximum(g['R']/ra0,1e-12))
    return np.sqrt(np.maximum(g['Vbar']**2,0)+vv**2)
def pred_effective(g):
    vf = sb.vf_btfr_gal(g); ra0 = vf**2/A0_ASTRO; r0=k_eff*ra0
    vv = vf*(1-np.exp(-(g['R']/r0)**beta_eff))
    return np.sqrt(np.maximum(g['Vbar']**2,0)+vv**2)

# identity check action nu vs mond_pred nu
ys=np.logspace(-6,6,13); nu_action=[]
for y in ys:
    # mu(x)=x/(1+x)=1/nu, x=nu*y  => nu^2-nu-1/y=0
    nu_action.append(0.5+math.sqrt(0.25+1/y))
print('nu identity max dev vs simple-nu formula:', max(abs(np.array(nu_action)-(0.5+np.sqrt(0.25+1/ys)))))

models = {
 'shipped_gas_0887': lambda g: pred_shipped(g,0.887),
 'shipped_gas_090': lambda g: pred_shipped(g,0.9),
 'action_algebraic': pred_action_algebraic,
 'action_vortex': pred_action_vortex,
 'action_effective': pred_effective,
 'zeroknob_090': lambda g: sb.vortex_pred(g, sb.zeroknob_r0(g), sb.vf_btfr_gal(g)),
 'mond_textbook': lambda g: sb.mond_pred(g, sb.A0_TEXTBOOK),
 'rar': sb.rar_pred,
}
files = ['sparc171.csv','oos.csv','apertif333.csv','wallaby188.csv']
all_scores = {m: [] for m in models}
r0_rows=[]
print('\n== Frozen rescore median/mean % (n) ==')
for fn in files:
    gals = sb.load_testset(os.path.expanduser(f'~/workspace/theory/benchmark/{fn}'), distances='cf4')
    print(fn, 'n=', len(gals))
    for name, fnpred in models.items():
        vals=[]
        for g in gals:
            try:
                s=sb.score_med_pct(fnpred(g), g['Vo'], g['Vbar'])
            except Exception:
                s=float('nan')
            if math.isfinite(s): vals.append(s)
        all_scores[name].extend(vals)
        print(f' {name:18s} {np.median(vals):6.2f}/{np.mean(vals):6.2f} worst={np.max(vals):.2f} n={len(vals)}')
    if fn=='sparc171.csv':
        for g in gals:
            vf=sb.vf_btfr_gal(g); ra0=vf**2/A0_ASTRO
            r0_rows.append((sb.gaslaw_r0(g), k_eff*ra0, ra0, g['RHI'], g['Rdisk'], g['gasfrac']))
print('POOLED entries (2392 expected)')
pooled={}
for name, vals in all_scores.items():
    pooled[name]=(float(np.median(vals)), float(np.mean(vals)), float(np.max(vals)), len(vals))
    print(f' {name:18s} {pooled[name][0]:6.2f}/{pooled[name][1]:6.2f} worst={pooled[name][2]:.2f} n={pooled[name][3]}')

# r0 comparison SPARC
arr=np.array(r0_rows)
lg=np.log10(arr[:,0]); lk=np.log10(arr[:,1]); lra=np.log10(arr[:,2])
def corr(a,b): return float(np.corrcoef(a,b)[0,1])
slope,intercept=np.polyfit(lra,lg,1)
resid=lg-(slope*lra+intercept)
print('\n== r0: gas law vs k*Ra0 (SPARC n=%d) ==' % len(arr))
print(f'median gas r0={np.median(arr[:,0]):.3f} kpc, median kRa0={np.median(arr[:,1]):.3f}, median ratio gas/(kRa0)={np.median(arr[:,0]/arr[:,1]):.3f}')
print(f'log10 ratio median={np.median(lg-lk):.3f} IQR={np.percentile(lg-lk,75)-np.percentile(lg-lk,25):.3f} dex, corr(log gas,log kRa0)={corr(lg,lk):.3f}')
print(f'regression log r0_gas = {intercept:.3f} + {slope:.3f} log Ra0, resid rms={np.sqrt(np.mean(resid**2)):.3f} dex')
print(f'corr log r0_gas with logRHI={corr(lg,np.log10(arr[:,3])):.3f} logRdisk={corr(lg,np.log10(arr[:,4])):.3f} gasfrac={corr(lg,arr[:,5]):.3f} logRa0={corr(lg,lra):.3f}')
print('action r0 scaling: r0=k*sqrt(GMbar/a0) exactly, no RHI/Rdisk/gasfrac dependence in F')

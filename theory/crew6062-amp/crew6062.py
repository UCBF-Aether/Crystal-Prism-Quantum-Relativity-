import math,statistics,hashlib,pathlib,json,random
# Crew6062: derive/price mechanism for Crew6058 cluster amplitude
# offset mu=-0.091+-0.034 (n=43, A=0.913). Seen sample: ceiling
# CONSTRUCTED candidate. predict() is Crew6058's, parameterised.
HERE=pathlib.Path(__file__).parent
SAMPLE=HERE.parent/'crew6055_blindsample'/'sample.json'
G=6.67430e-11;Msun=1.98847e30;Mpc=3.085677581e22
BASE=dict(a0=1.043442e-10,H0=70.0,Om=0.3,FB=0.157,FS=0.01875,w=0.31,
          a0z=True,mgas_scale=1.0,mwl_scale=1.0)
def predict_B(z,M14,fg,p):
    M=M14*1e14*Msun;fb=fg+p['FS']
    w=p['w']*min(1.0,fb/p['FB'])
    fg_src=fg+w*max(0.0,p['FB']-p['FS']-fg);fb_src=fg_src+p['FS']
    Mbar=fb_src*M
    E=math.sqrt(p['Om']*(1+z)**3+1-p['Om'])
    H0=p['H0']*1e3/Mpc
    rho_c=3*(H0*E)**2/(8*math.pi*G)
    R=(3*M/(4*math.pi*500*rho_c))**(1/3)
    a0e=p['a0']*(E if p['a0z'] else 1.0)
    gbar=G*Mbar/R**2;excess=math.sqrt(a0e/gbar)
    Ra0=math.sqrt(G*Mbar/a0e);N=max(1.0,R/Ra0);conv=fb_src/fb
    mult=(math.sqrt(fg_src)+math.sqrt(N*p['FS']))/math.sqrt(fb_src)
    return conv+conv*excess*mult
def lnq(row,p):
    M14=row['m14_wl']*p['mwl_scale']
    mg=row['mgas14_erass1']*1000.0*p['mgas_scale']
    fg=mg*1e11/(M14*1e14)
    return math.log(predict_B(row['z'],M14,fg,p)*(fg+p['FS']))
sample=json.loads(SAMPLE.read_text())
canon=json.dumps(sample,indent=1,sort_keys=True)
h=hashlib.sha256(canon.encode()).hexdigest()
assert h=='6c6b1f0aa19f79dbfc2d600b982c2a025c58859dfcaa2897462a2e1f9002e67e'
bins={'groups':[r for r in sample if r['m14_wl']<1],
      'transition':[r for r in sample if 1<=r['m14_wl']<3],
      'clusters':[r for r in sample if r['m14_wl']>=3]}
cl=bins['clusters'];assert len(cl)==43
def med(rows,p): return statistics.median([lnq(r,p) for r in rows])
def mean(rows,p): return statistics.mean([lnq(r,p) for r in rows])
out={}
print('deterministic lnq median/mean by bin (model B):')
for k,rows in bins.items():
    out[k]=dict(n=len(rows),med=med(rows,BASE),mean=mean(rows,BASE))
    print(f" {k} n={len(rows)} med={out[k]['med']:+.4f} mean={out[k]['mean']:+.4f}")
TARGET=0.091  # +lnq needed at cluster scale (Crew6058 mu=-0.091)
# elasticities + required multiplicative knob change (bisection on
# cluster median lnq shift = +TARGET), each knob alone
knobs={}
for knob in ('a0','FS','FB','w','mgas_scale','mwl_scale','H0'):
    eps=0.01
    p1=dict(BASE);p1[knob]=BASE[knob]*(1+eps)
    p0=dict(BASE);p0[knob]=BASE[knob]*(1-eps)
    elas=(med(cl,p1)-med(cl,p0))/(2*eps)
    # bisection in log-factor
    def shift(lf):
        p=dict(BASE);p[knob]=BASE[knob]*math.exp(lf)
        return med(cl,p)-med(cl,BASE)
    lo,hi=-3.0,3.0
    flo,fhi=shift(lo)-TARGET,shift(hi)-TARGET
    req=None
    if flo*fhi<0:
        for _ in range(80):
            mid=(lo+hi)/2
            if (shift(mid)-TARGET)*flo<=0: hi=mid
            else: lo=mid;flo=shift(lo)-TARGET
        req=math.exp((lo+hi)/2)
    knobs[knob]=dict(elasticity=elas,required_factor=req,
                     required_value=(BASE[knob]*req if req else None))
    print(f"knob {knob}: elasticity={elas:+.3f} required x{req} -> {knobs[knob]['required_value']}")
# a0(z) on/off and local-a0 variant
for tag,mod in [('a0z_off',dict(a0z=False)),
                ('a0_local_1.1375e-10',dict(a0=1.1375e-10)),
                ('FS_double_ICL',dict(FS=0.0375)),
                ('w_0.5',dict(w=0.5)),('w_1.0',dict(w=1.0))]:
    p=dict(BASE);p.update(mod)
    d={k:med(rows,p)-med(rows,BASE) for k,rows in bins.items()}
    out[tag]=d;print(tag,{k:round(v,4) for k,v in d.items()})
# signature splits: per-system lnq residual, median split, diff/se
res=[(r,lnq(r,BASE)) for r in cl]
splits={}
for key in ('z','m14_wl','fgas_audit_only','aperture_ratio','sig_lnM'):
    vals=sorted(r[key] for r in cl);cut=vals[len(vals)//2]
    lo=[y for r,y in res if r[key]<cut];hi=[y for r,y in res if r[key]>=cut]
    def se(v): return statistics.pstdev(v)/math.sqrt(len(v)) if len(v)>1 else 9
    diff=statistics.median(hi)-statistics.median(lo)
    sed=math.sqrt(se(lo)**2+se(hi)**2)
    splits[key]=dict(cut=cut,lo_med=statistics.median(lo),
                     hi_med=statistics.median(hi),diff=diff,se=sed,
                     zscore=diff/sed if sed else None)
    print(f"split {key} cut={cut:.3f} lo={splits[key]['lo_med']:+.3f} "
          f"hi={splits[key]['hi_med']:+.3f} diff={diff:+.3f}+-{sed:.3f}")
for pool in sorted(set(r['pool'] for r in cl)):
    v=[y for r,y in res if r['pool']==pool]
    splits['pool_'+pool]=dict(n=len(v),med=statistics.median(v))
    print(f"pool {pool} n={len(v)} med={statistics.median(v):+.3f}")
# estimator Jensen simulation: truth lnq=0 for all; observed M,mgas
# scattered; Crew6052 MC bias-corrected stack recovered mu.
# Generative: true rows = cluster rows; M_obs=M_true*exp(N(0,sig)),
# mgas_obs likewise sig=0.20; q_obs from observed; estimator draws
# around observed and bias-corrects as in 6052/6058.
rng=random.Random(6062)
def q_of(z,M14,mg11,p=BASE):
    fg=mg11*1e11/(M14*1e14)
    return math.log(predict_B(z,M14,fg,p)*(fg+p['FS']))
# calibrate: shift each true mgas so true lnq=0 exactly (bisection)
true_rows=[]
for r in cl:
    lo,hi=1e-3,1e4
    for _ in range(60):
        mid=math.sqrt(lo*hi)
        if q_of(r['z'],r['m14_wl'],mid)<0: lo=mid
        else: hi=mid
    true_rows.append((r,math.sqrt(lo*hi)))
mus=[]
for trial in range(200):
    ys=[];ws=[]
    for r,mg_true in true_rows:
        Mobs=r['m14_wl']*math.exp(rng.gauss(0,r['sig_lnM']))
        mgobs=mg_true*math.exp(rng.gauss(0,0.20))
        lnq0=q_of(r['z'],Mobs,mgobs)
        draws=[q_of(r['z'],Mobs*math.exp(rng.gauss(0,r['sig_lnM'])),
                    mgobs*math.exp(rng.gauss(0,0.20))) for _ in range(200)]
        b=statistics.mean(draws)-lnq0
        var=statistics.pvariance(draws)+0.15**2
        ys.append(lnq0-b);ws.append(1/var)
    mus.append(sum(w*y for w,y in zip(ws,ys))/sum(ws))
est=dict(mu_mean=statistics.mean(mus),mu_sd=statistics.pstdev(mus),
         frac_below_minus_0p091=sum(1 for m in mus if m<-0.091)/len(mus))
print('estimator sim truth=0:',{k:round(v,4) for k,v in est.items()})

# --- addendum families ---
# a0(z)=a0*E(z)^p variants: monkeypatch via a0 scale per row is not
# in predict_B; emulate by scaling a0 by E(z)^(p-1) row-wise in lnq2
def lnq_mod(row,p,a0exp=None,fs_gamma=None):
    pp=dict(p)
    if a0exp is not None:
        E=math.sqrt(pp['Om']*(1+row['z'])**3+1-pp['Om'])
        pp['a0']=pp['a0']*E**(a0exp-1)
    if fs_gamma is not None:
        pp['FS']=pp['FS']*min(3.0,(row['m14_wl']/3.0)**fs_gamma)
    return lnq(row,pp)
mech={}
for tag,kw in [('a0E1.5',dict(a0exp=1.5)),('a0E2',dict(a0exp=2.0)),
               ('FSgamma0.5',dict(fs_gamma=0.5)),('FSgamma1',dict(fs_gamma=1.0))]:
    d={k:statistics.median([lnq_mod(r,BASE,**kw) for r in rows])-med(rows,BASE)
       for k,rows in bins.items()}
    mech[tag]=d;print(tag,{k:round(v,4) for k,v in d.items()})
# Eddington posterior-shift correction, exact q recompute
for alpha in (1.0,1.5,2.0,2.5,3.0):
    d={}
    for k,rows in bins.items():
        shifts=[]
        for r in rows:
            p=dict(BASE);p['mwl_scale']=math.exp(-alpha*r['sig_lnM']**2)
            shifts.append(lnq(r,p)-lnq(r,BASE))
        d[k]=statistics.median(shifts)
    mech[f'eddington_alpha{alpha}']=d
    print(f'eddington a={alpha}',{k:round(v,4) for k,v in d.items()})
out['mechanisms']=mech

# required a0 exponent p (bisection, cluster median shift=TARGET)
def shift_p(pp):
    return statistics.median([lnq_mod(r,BASE,a0exp=pp) for r in cl])-med(cl,BASE)
lo,hi=1.0,4.0
for _ in range(60):
    mid=(lo+hi)/2
    if shift_p(mid)<TARGET: lo=mid
    else: hi=mid
mech['a0_required_exponent']=(lo+hi)/2
print('a0 required exponent p=',round((lo+hi)/2,3))
# aperture correction mgas *= aperture_ratio^-alpha_gas
for ag in (1.0,1.5,2.0):
    d={}
    for k,rows in bins.items():
        shifts=[]
        for r in rows:
            pp=dict(BASE);pp['mgas_scale']=r['aperture_ratio']**(-ag)
            shifts.append(lnq(r,pp)-lnq(r,BASE))
        d[k]=statistics.median(shifts)
    mech[f'aperture_alpha{ag}']=d
    print(f'aperture a={ag}',{k:round(v,4) for k,v in d.items()})

summary=dict(prereg_sha256='4bc4a79fdccb77fe0d2bd81e03e2706059e576757ffb030dd7cfba82640748a9',
 sample_sha256=h,bins=out,knobs=knobs,splits=splits,estimator_sim=est,
 target_lnq=TARGET)
(HERE/'summary.json').write_text(json.dumps(summary,indent=1,sort_keys=True)+'\n')
print('summary.json written')

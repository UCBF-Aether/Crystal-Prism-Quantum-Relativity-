import math,statistics,hashlib,pathlib,json,random
# Crew6058 score frozen n=81 blind sample (Crew 6055 assembly) once
# under Crew 6052 frozen estimator. PREREG d0232234 frozen before
# scoring. Grade ceiling PARTIAL (design bars unmet: n/groups/
# transition/sig_lnM/gas-errors). predict/q_all/mc_stack copied
# verbatim from crew6052.py. Declared repair: sig_lnMgas=0.20 named
# setting (eRASS1 table has no gas errors), sensitivities reported.
HERE=pathlib.Path(__file__).parent
SAMPLE=HERE.parent/'crew6055_blindsample'/'sample.json'
G=6.67430e-11;Msun=1.98847e30;Mpc=3.085677581e22;a0=1.043442e-10
H0=70e3/Mpc;Om=0.3;FB=0.157;FS=0.01875;SIGINT=0.15
MODELS=('SGD','GD','B','BD','MOND')
LOG2=math.log10(2);LOG3=math.log10(3)
def E(z): return math.sqrt(Om*(1+z)**3+1-Om)
def rho_c(z): return 3*(H0*E(z))**2/(8*math.pi*G)
def gate_old(m14):
    if m14<=1: return 1.0
    if m14>=3: return 0.0
    return 1-math.log10(m14)/LOG3
def gate_new(m14):
    if m14<=1: return 1.0
    if m14>=2: return 0.0
    return 1-math.log10(m14)/LOG2
def predict(z,M14,fg):
    M=M14*1e14*Msun;fb=fg+FS
    w=0.31*min(1.0,fb/FB)
    fg_src=fg+w*max(0.0,FB-FS-fg);fb_src=fg_src+FS;Mbar=fb_src*M
    R=(3*M/(4*math.pi*500*rho_c(z)))**(1/3);a0e=a0*E(z)
    gbar=G*Mbar/R**2;excess=math.sqrt(a0e/gbar)
    Ra0=math.sqrt(G*Mbar/a0e);N=max(1.0,R/Ra0);conv=fb_src/fb
    mult=(math.sqrt(fg_src)+math.sqrt(N*FS))/math.sqrt(fb_src)
    S=min(1.0,excess**(-0.25))
    Se_new=1-gate_new(M14)*(1-S);Se_old=1-gate_old(M14)*(1-S)
    nu=0.5+math.sqrt(0.25+a0e/gbar)
    base=conv*excess*mult
    return (conv+Se_new*base,conv+Se_old*base,conv+base,
            conv+S*base,conv*(1+2*(nu-1)))
def q_all(z,M14,mgas11):
    fg=mgas11*1e11/(M14*1e14)
    R=predict(z,M14,fg)
    return tuple(r*(fg+FS) for r in R)
def mc_stack(rows,nd,seed,models=MODELS):
    rng=random.Random(seed)
    idx=[MODELS.index(k) for k in models]
    per=[]
    for r in rows:
        q0=q_all(r['z'],r['m14'],r['mgas11'])
        lnq0=[math.log(q0[i]) for i in idx]
        sums=[0.0]*len(idx);sums2=[0.0]*len(idx)
        for _ in range(nd):
            M=r['m14']*math.exp(rng.gauss(0,r['sig_lnM']))
            mg=r['mgas11']*math.exp(rng.gauss(0,r['sig_lnMgas']))
            qq=q_all(r['z'],M,mg)
            for j,i in enumerate(idx):
                v=math.log(qq[i]);sums[j]+=v;sums2[j]+=v*v
        d={}
        for j,k in enumerate(models):
            mean=sums[j]/nd;var=max(sums2[j]/nd-mean*mean,0.0)
            b=mean-lnq0[j]
            d[k]=(lnq0[j]-b,var+SIGINT**2)
        per.append((r['m14'],d))
    bins=[("all",per),("groups<1",[p for p in per if p[0]<1]),
          ("transition1-3",[p for p in per if 1<=p[0]<3]),
          ("clusters>=3",[p for p in per if p[0]>=3])]
    out={}
    for label,sub in bins:
        out[label]={}
        for k in models:
            if not sub:
                out[label][k]=dict(n=0);continue
            ws=[1/p[1][k][1] for p in sub];ys=[p[1][k][0] for p in sub]
            sw=sum(ws);mu=sum(w*y for w,y in zip(ws,ys))/sw
            se=1/math.sqrt(sw)
            chi2=sum(w*(y-mu)**2 for w,y in zip(ws,ys))
            ll0=-0.5*sum(w*y*y+math.log(2*math.pi/w) for w,y in zip(ws,ys))
            out[label][k]=dict(n=len(sub),mu=mu,se=se,A=math.exp(mu),
                chi2=chi2,loglik0=ll0,Neff=sw**2/sum(w*w for w in ws))
    return out
# ---- frozen sample, hash-verified before scoring ----
sample=json.loads(SAMPLE.read_text())
canon=json.dumps(sample,indent=1,sort_keys=True)
h=hashlib.sha256(canon.encode()).hexdigest()
assert h=='6c6b1f0aa19f79dbfc2d600b982c2a025c58859dfcaa2897462a2e1f9002e67e',h
assert len(sample)==81
def rows(sig_gas,drop_poor=False,drop_dz=False):
    out=[]
    for s in sample:
        if drop_poor and s['poor_fit']: continue
        if drop_dz and (s['gas_dz'] or 0)>0.05: continue
        out.append(dict(z=s['z'],m14=s['m14_wl'],
            mgas11=s['mgas14_erass1']*1000.0,sig_lnM=s['sig_lnM'],
            sig_lnMgas=sig_gas))
    return out
def show(tag,res):
    print(tag)
    for label in res:
        print(f" {label} "+" ".join(
          f"{k}:A={res[label][k]['A']:.3f} mu={res[label][k]['mu']:+.3f}+-{res[label][k]['se']:.3f} chi2={res[label][k]['chi2']:.0f}/{res[label][k]['n']} ll0={res[label][k]['loglik0']:.1f}"
          for k in MODELS if res[label][k]['n']))
primary=mc_stack(rows(0.20),2000,6058)
show('PRIMARY n=81 sig_lnMgas=0.20',primary)
sens={}
for tag,kw in [('sig_gas_0.10',dict(sig_gas=0.10)),
               ('sig_gas_0.30',dict(sig_gas=0.30)),
               ('drop_poor_fit',dict(sig_gas=0.20,drop_poor=True)),
               ('drop_dz',dict(sig_gas=0.20,drop_dz=True))]:
    sens[tag]=mc_stack(rows(**kw),2000,6058)
    show('SENS '+tag,sens[tag])
# ---- frozen blind bar (6052), PARTIAL ceiling ----
sgd=primary['all']['SGD']
legs={}
legs['overall_|A-1|<=0.15']=abs(sgd['A']-1)<=0.15
legs['overall_|mu|<=2se']=abs(sgd['mu'])<=2*sgd['se']
for b in ('transition1-3','clusters>=3'):
    legs[f'bin_{b}_|A-1|<=0.20']=abs(primary[b]['SGD']['A']-1)<=0.20
legs['ll0_SGD>GD']=sgd['loglik0']>primary['all']['GD']['loglik0']
legs['ll0_SGD>B']=sgd['loglik0']>primary['all']['B']['loglik0']
legs['transition_SGD_closer_than_GD']=(abs(primary['transition1-3']['SGD']['A']-1)
    <abs(primary['transition1-3']['GD']['A']-1))
print('BAR legs:',json.dumps(legs))
print('BAR', 'PASS (PARTIAL ceiling)' if all(legs.values()) else 'FAIL')
summary=dict(prereg_sha256='d023223483b58123e6520d2b780ffb7dd4af7148f167b98a91d505ea925920d6',
 sample_sha256=h,n=len(sample),
 bins={b:primary[b]['SGD']['n'] for b in primary},
 median_sig_lnM=round(statistics.median([s['sig_lnM'] for s in sample]),4),
 primary=primary,sensitivities=sens,bar_legs=legs,
 bar_pass=all(legs.values()),grade_ceiling='PARTIAL')
(HERE/'summary.json').write_text(json.dumps(summary,indent=1,sort_keys=True)+'\n')
print('summary.json written')

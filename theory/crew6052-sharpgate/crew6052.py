import math,statistics,hashlib,pathlib,json,re,random
# Crew6052 sharper gate + MC likelihood stack, frozen new-blind
# design (PREREG 60c83ed8 + addendum bd64b442). SGD gate G2: full D <=1e14, log-fade
# to 0 at 2e14 (old GD: 3e14). Estimator: MC log-q likelihood
# stack with per-system Jensen bias correction (repairs 6049
# linearised errors). Simulations price recovery/discrimination/
# power for the frozen n=90 design; seen 6043 sample is a
# direction diagnostic only, NOT scored. Grade ceiling CONSTRUCTED.
HERE=pathlib.Path(__file__).parent
SRC=HERE.parent/'crew6043_hsc'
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
# ---- seen sample (6043) parsing, identical to crew6049 ----
def parse_umetsu():
    rows={}
    for fn in ('table2a.tex','table2b.tex','table2c.tex'):
        for line in (SRC/'data'/fn).read_text().splitlines():
            c=[x.strip() for x in line.split('&')]
            if len(c)!=13 or not re.fullmatch(r'\d+',c[0]): continue
            m=re.search(r'([\d.]+) \\pm ([\d.]+)\$? \(\$([\d.]+)\$?\)',c[8])
            if not m: continue
            rows[int(c[0])]=dict(num=int(c[0]),z=float(c[3].strip('$ ')),
                m500_mean=float(m.group(1)),m500_err=float(m.group(2)),
                m14=float(m.group(3)),snr=float(c[11].strip('$ ')))
    return rows
def parse_adami():
    rows={}
    lines=[l for l in (SRC/'adami_xxl365gc.tsv').read_text().splitlines()
           if l and not l.startswith('#')]
    hdr=lines[0].split('\t')
    for l in lines[3:]:
        c=l.split('\t')
        if len(c)<len(hdr): c+=['']*(len(hdr)-len(c))
        d=dict(zip(hdr,[x.strip() for x in c]))
        if not d['XLSSC'].isdigit() or not d['Mgas500kpc']: continue
        eu=float(d['E_Mgas500kpc']) if d['E_Mgas500kpc'] else None
        el=float(d['e_Mgas500kpc']) if d['e_Mgas500kpc'] else None
        sig=(eu+el)/2 if (eu is not None and el is not None) else (eu or el)
        rows[int(d['XLSSC'])]=dict(mgas11=float(d['Mgas500kpc']),sig_mgas11=sig)
    return rows
def seen_ids():
    ids=set()
    for line in (HERE.parent/'crew6038_groups/data_tableA1.tex').read_text().splitlines():
        m=re.search(r'XLSSC\s*(\d+)',line)
        if m: ids.add(int(m.group(1)))
    return ids
um=parse_umetsu();ad=parse_adami();seen=seen_ids()
blind=[]
for num,r in sorted(um.items()):
    a=ad.get(num)
    if not a or num in seen: continue
    r=dict(r);r.update(a);blind.append(r)
for r in blind:
    r['fgas']=r['mgas11']*1e11/(r['m14']*1e14)
    r['sig_lnM']=math.sqrt(math.log(1+(r['m500_err']/r['m500_mean'])**2))
    r['sig_lnMgas']=(r['sig_mgas11']/r['mgas11']) if r['sig_mgas11'] else 0.0
# ---- MC likelihood stack estimator (frozen) ----
def mc_stack(rows,nd,seed,models=MODELS):
    """rows: dicts z,m14,mgas11,sig_lnM,sig_lnMgas. Returns per-model
    per-bin mu_hat/se/A/chi2/loglik0 using MC bias/variance."""
    rng=random.Random(seed)
    idx=[MODELS.index(k) for k in models]
    per=[]  # (m14, {k:(y,s2)})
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
# ---- seen-sample diagnostic (not a score) ----
diag=mc_stack(blind,2000,6052)
print(f"seen diagnostic n={len(blind)} (6043 sample, direction only)")
for label in diag:
    print(f"{label} "+" ".join(
      f"{k}:A={diag[label][k]['A']:.3f} mu={diag[label][k]['mu']:+.3f}+-{diag[label][k]['se']:.3f} ll0={diag[label][k]['loglik0']:.1f}"
      for k in MODELS if diag[label][k]['n']))
# ---- generative simulations ----
def solve_fgas(z,M14,model,target=1.0):
    i=MODELS.index(model)
    def q(fg): return predict(z,M14,fg)[i]*(fg+FS)-target
    lo,hi=0.00005,0.40
    if q(lo)>0 or q(hi)<0: return None
    for _ in range(60):
        mid=(lo+hi)/2
        if q(mid)<0: lo=mid
        else: hi=mid
    return (lo+hi)/2
BINDEF=[("groups<1",40,0.3,1.0),("transition1-3",35,1.0,3.0),
        ("clusters>=3",15,3.0,10.0)]
pool={label:[r for r in blind if (r['m14']<1 if label=="groups<1"
      else 1<=r['m14']<3 if label=="transition1-3" else r['m14']>=3)]
      for label,_,_,_ in BINDEF}
# clusters pool is n=2 in seen sample; fall back to transition pool
# for covariate templates (z/sigmas only), disclosed in report.
if len(pool["clusters>=3"])<8: pool["clusters>=3"]=pool["transition1-3"]
NCAT=60;ND_SIM=250
sim={}
for scenario in ("current","design"):
    for truth in ("SGD","GD","B"):
        rng=random.Random(6052000+1000*(scenario=="design")
                          +100*("SGD","GD","B").index(truth))
        mus={"all":[],"transition1-3":[]};cover={"all":0,"transition1-3":0}
        first=0;deltas=[];resampled=0;total=0
        for cat in range(NCAT):
            rows=[]
            for label,nb,mlo,mhi in BINDEF:
                made=0
                while made<nb:
                    total+=1
                    t=rng.choice(pool[label])
                    Mtrue=math.exp(rng.uniform(math.log(mlo),math.log(mhi)))
                    eps=rng.gauss(0,SIGINT)  # intrinsic scatter, addendum
                    fg=solve_fgas(t['z'],Mtrue,truth,math.exp(eps))
                    if fg is None:
                        resampled+=1;continue
                    if scenario=="design":
                        sM=rng.uniform(0.15,0.40);sG=min(t['sig_lnMgas'],0.20)
                    else:
                        sM=t['sig_lnM'];sG=t['sig_lnMgas']
                    Mobs=Mtrue*math.exp(rng.gauss(0,sM))
                    mgas_true=fg*Mtrue*1e3  # 1e11 Msun units: fg*M14*1e14/1e11
                    mgobs=mgas_true*math.exp(rng.gauss(0,sG))
                    rows.append(dict(z=t['z'],m14=Mobs,mgas11=mgobs,
                                     sig_lnM=sM,sig_lnMgas=sG))
                    made+=1
            st=mc_stack(rows,ND_SIM,100000+cat,models=("SGD","GD","B"))
            for lab in mus:
                mu=st[lab][truth]['mu'];se=st[lab][truth]['se']
                mus[lab].append(mu)
                if abs(mu)<=se: cover[lab]+=1
            ll={k:st["transition1-3"][k]['loglik0'] for k in ("SGD","GD","B")}
            best=max(ll,key=ll.get)
            if best==truth: first+=1
            wrong=max(v for k,v in ll.items() if k!=truth)
            deltas.append(ll[truth]-wrong)
        sim[f"{scenario}/{truth}"]=dict(
            median_mu_all=statistics.median(mus["all"]),
            median_mu_transition=statistics.median(mus["transition1-3"]),
            cover68_all=cover["all"]/NCAT,
            cover68_transition=cover["transition1-3"]/NCAT,
            transition_first_frac=first/NCAT,
            median_delta_loglik_transition=statistics.median(deltas),
            resample_frac=resampled/total)
        s=sim[f"{scenario}/{truth}"]
        print(f"sim {scenario} truth={truth}: med_mu all={s['median_mu_all']:+.3f} "
              f"trans={s['median_mu_transition']:+.3f} cover68 all={s['cover68_all']:.2f} "
              f"trans={s['cover68_transition']:.2f} first={s['transition_first_frac']:.2f} "
              f"med_dll={s['median_delta_loglik_transition']:.1f} resamp={s['resample_frac']:.3f}")
# ---- bars ----
sgd=sim["design/SGD"]
legs=dict(
 recovery_mu=abs(sgd['median_mu_all'])<=0.05 and abs(sgd['median_mu_transition'])<=0.05,
 coverage=0.50<=sgd['cover68_all']<=0.85,
 discrimination_avg=(sum(sim[f"design/{t}"]['transition_first_frac']
                         for t in ("SGD","GD","B"))/3)>=0.70,
 discrimination_sgd=sgd['transition_first_frac']>=0.60,
 seen_direction=abs(diag["transition1-3"]['SGD']['mu'])<abs(diag["transition1-3"]['GD']['mu']))
print("BAR:",'PASS' if all(legs.values()) else 'FAIL',legs)
print("PREREG sha256",hashlib.sha256((HERE/'PREREG.md').read_bytes()).hexdigest())
design=dict(
 gate_new="G2=1 M14<=1; 1-log10(M14)/log10(2) 1<M14<2; 0 M14>=2",
 gate_old="G=1 M14<=1; 1-log10(M14)/log10(3) 1<M14<3; 0 M14>=3",
 estimator="MC log-q likelihood stack, ND=2000, sigma_int=0.15, "
           "per-system Jensen bias correction, bins groups<1/transition1-3/clusters>=3",
 blind_sample="direct WL M500, Mgas inside same r500, unseen vs "
              "6038/6039/6043, target n>=90 (groups>=40,transition>=35,clusters>=15), "
              "median sig_lnM<=0.40 design requirement",
 blind_bar="SGD |A-1|<=0.15 and |mu|<=2se overall; bins n>=8 |A-1|<=0.20; "
           "SGD loglik0>GD,B overall; SGD transition |A-1|<GD transition |A-1|",
 prereg_sha256=hashlib.sha256((HERE/'PREREG.md').read_bytes()).hexdigest())
(HERE/'design.json').write_text(json.dumps(design,indent=1))
summ=dict(bar=all(legs.values()),legs=legs,seen_diagnostic=diag,sim=sim,
          design=design,n_seen=len(blind))
(HERE/'summary.json').write_text(json.dumps(summ,indent=1))

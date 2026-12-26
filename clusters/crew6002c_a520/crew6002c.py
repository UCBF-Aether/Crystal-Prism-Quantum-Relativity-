import math, statistics, hashlib, json
# Crew 6002C Abell 520 counterexample: mechanism/test, uniform profiles, diagnostic rescore.
# Frozen 6001A model/inputs. Literature: Mahdavi+2007 dark core on X-ray peak,
# fgas~0.15; Jee+2012 >10sigma, Jee+2014 ACS confirms, M/L 813+-78, peak between
# two luminous subclusters; Clowe+2012 no dark core, mass follows galaxies.
G=6.67430e-11; Msun=1.98847e30; Mpc=3.085677581e22; rho_c=9.2e-27
S=[("Bullet",15.2,0.112,0.020,100,100),("MACS J0025",5.0,0.09,0.010,265,240),
   ("El Gordo",11.7,0.133,0.010,290,230),("Musket Ball",4.8,0.12,0.02,300,259),
   ("Abell 520",10.0,0.15,0.01,500,0),("Sausage",20.8,0.14,0.02,400,400)]
def R500(M14): return ((3*M14*1e14*Msun/(4*math.pi*500*rho_c))**(1/3))/Mpc*1000 # kpc
def peak2(D,fg,fs,sg,ss):
    Ag=math.sqrt(fg)/sg**2; As=math.sqrt(fs)/ss**2; best=(0,-1)
    for i in range(4001):
        x=D*i/4000; k=Ag*math.exp(-x*x/(2*sg*sg))+As*math.exp(-(x-D)**2/(2*ss*ss))
        if k>best[1]: best=(x,k)
    return best[0]
def score(e): return statistics.median(e),statistics.mean(e),max(e)
rows=[]
for name,M14,fg,fs,D,obs in S:
    R=R500(M14); p=peak2(D,fg,fs,R/2,R/5)
    rows.append(dict(name=name,R=R,D=D,obs=obs,pred=p,fg=fg,fs=fs))
    print(f"{name:12s} R500={R:.0f}kpc sg={R/2:.0f} ss={R/5:.0f} D={D} obs={obs} pred={p:.0f}")
for label,sel in [("incl A520 Jee branch",rows),("excl A520",[r for r in rows if '520' not in r['name']])]:
    e=[abs(r['pred']-r['obs'])/max(r['obs'],50)*100 for r in sel]
    print(label, "median/mean/worst pct = %.1f/%.1f/%.1f"%score(e))
# T3 Clowe branch: A520 obs=D (mass follows galaxies)
e=[abs(r['pred']-(r['D'] if '520' in r['name'] else r['obs']))/max(r['D'] if '520' in r['name'] else r['obs'],50)*100 for r in rows]
print("incl A520 Clowe branch median/mean/worst pct = %.1f/%.1f/%.1f"%score(e))

# T1 compact gas threshold for A520
r=[x for x in rows if '520' in x['name']][0]
print("\nT1 A520 peak vs sigma_gas (ss frozen %.0f kpc):"% (r['R']/5))
thr=None
for sg in [600,500,400,300,250,200,175,150,125,100,75,50]:
    p=peak2(r['D'],r['fg'],r['fs'],sg,r['R']/5)
    print(f" sigma_gas={sg:4d} kpc predPeak={p:.0f}")
    if p<50 and thr is None: thr=sg
# analytic flip approx Ag>As: sqrt(fg)/sg^2 > sqrt(fs)/ss^2
sg_flip=(r['R']/5)*(r['fg']/r['fs'])**0.25
print(f" analytic amplitude flip sigma_gas < {sg_flip:.0f} kpc (=ss*(fg/fs)^1/4)")

# T2 three-component: galaxy clumps at -D/2,+D/2 (each fs/2), gas center fg
print("\nT2 three-component A520 geometry (frozen sigmas):")
sg,ss=r['R']/2,r['R']/5
def kappa3(x,D,fg,fs,sg,ss):
    return (math.sqrt(fg)/sg**2*math.exp(-x*x/(2*sg*sg))
      +sum(math.sqrt(fs/2)/ss**2*math.exp(-(x-c)**2/(2*ss*ss)) for c in (-D/2,D/2)))
for D in [300,400,500,600,800,1000]:
    xs=[-D/2+i*D/2000 for i in range(2001)]
    pk=max(xs,key=lambda x:kappa3(x,D,r['fg'],r['fs'],sg,ss))
    print(f" clump sep={D} kpc global peak at x={pk:.0f} (0=gas center), kappa_center/kappa_clump={kappa3(0,D,r['fg'],r['fs'],sg,ss)/kappa3(D/2,D,r['fg'],r['fs'],sg,ss):.2f}")
# same geometry applied to a Bullet-like case would break it? check fg/fs bullet
b=rows[0]; sgB,ssB=b['R']/2,b['R']/5
xs=[-250+i*0.25 for i in range(2001)]
pk=max(xs,key=lambda x:kappa3(x,500,b['fg'],b['fs'],sgB,ssB))
print(f" Bullet fractions in 3-comp geometry sep500: peak x={pk:.0f} center/clump={kappa3(0,500,b['fg'],b['fs'],sgB,ssB)/kappa3(250,500,b['fg'],b['fs'],sgB,ssB):.2f}")

# Blind rescore plan: frozen input table hash (uniform profile definitions)
plan={"model":"6001A two-comp, A~sqrt(M)/sigma^2","sigma_gas":"R500/2","sigma_star":"R500/5",
 "inputs":S,"branches":["Jee obs0","Clowe obsD"],"bar":"offset median<=15 mean<=20 incl A520"}
print("\nFrozen plan SHA256:",hashlib.sha256(json.dumps(plan,sort_keys=True).encode()).hexdigest())
print("Blind protocol: freeze hash -> uniform lensing/X-ray/galaxy profiles from one pipeline")
print("-> measured sigma_gas,sigma_star per cluster -> rescore once, no per-cluster tuning.")

print("\nSensitivity T2 q=sigma_star/sigma_gas (A520 sep500):")
for q in [1.0,0.7,0.5,0.4,0.3,0.2]:
    ss2=sg*q; xs=[-250+i*0.25 for i in range(2001)]
    pk=max(xs,key=lambda x:kappa3(x,500,r['fg'],r['fs'],sg,ss2))
    print(f" q={q:.1f} peak x={pk:.0f} center/clump={kappa3(0,500,r['fg'],r['fs'],sg,ss2)/kappa3(250,500,r['fg'],r['fs'],sg,ss2):.2f}")
print("\nUniform absolute sigmas all clusters (diagnostic, not frozen model):")
for sgU,ssU in [(760,304),(400,200),(300,150),(200,150),(200,100),(150,150)]:
    pp=[peak2(x['D'],x['fg'],x['fs'],sgU,ssU) for x in rows]
    e=[abs(p-x['obs'])/max(x['obs'],50)*100 for p,x in zip(pp,rows)]
    print(f" sg={sgU} ss={ssU} preds={','.join(f'{p:.0f}' for p in pp)} inclA520 med/mean/worst={'/'.join(f'{v:.1f}' for v in score(e))}")

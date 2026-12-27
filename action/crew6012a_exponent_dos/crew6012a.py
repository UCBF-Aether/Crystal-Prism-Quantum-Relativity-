import math

# beta fit like 6010C: Vv/Vf profile from mu: spherical g = nu(gN/a0)*gN,
# nu(z)=1/mu(x), x=g/a0 solves x*mu(x)=z. Vv^2 = R*(g-gN)?? Use 6011b
# convention check via profile: Vv/Vf = sqrt( sqrt(1+1/u^2?) ) -- instead
# replicate generic: total V^2/Vf^2 = u * x(u) where z=1/u^2, x*mu(x)=z,
# Vv^2 = V^2 - Vbar^2, Vbar^2/Vf^2 = 1/u. Fit Vv/Vf ~ (1-exp(-(u/k)^beta))^0.5? 
# Simpler: use known mapping beta_eff(n) monotonic; compute profile directly
# and fit shipped form Vv/Vf = 1-exp(-(u/k)^beta) as in 6010C approx check
# against mu1 beta 0.566 target to validate convention.

def mu_n(x,n): return x/(1+x**n)**(1/n)
def solve_x(z,mu):
    lo,hi=1e-12,1e12
    for _ in range(200):
        mid=math.sqrt(lo*hi)
        if mid*mu(mid)<z: lo=mid
        else: hi=mid
    return math.sqrt(lo*hi)
def profile(mu,u):
    z=1/u**2; x=solve_x(z,mu)
    vv2=u*x-1/u  # Vv^2/Vf^2 ; deep u large: x~1/u, u*x~1 good; small u: x~z, u*x=1/u vv=0
    return math.sqrt(max(vv2,0))
def fit_beta(mu):
    us=[10**(-1+2*i/80) for i in range(81)]
    ys=[profile(mu,u) for u in us]
    best=None
    for bi in range(20,301):
        b=bi/100
        for ki in range(10,401):
            k=ki/100
            err=sum((y-(1-math.exp(-(u/k)**b)))**2 for u,y in zip(us,ys))
            if best is None or err<best[0]: best=(err,b,k)
    return best[1],best[2],math.sqrt(best[0]/len(us))

for n in [1,1.5,math.pi/2,2,3]:
    print(f"mu_n n={n:.4f} beta,k,rms=", [round(v,4) for v in fit_beta(lambda x,n=n: mu_n(x,n))])

# Route1 power counting: DOS d dims g(w)~w^(d-1); u~T^(d+1), Cv~T^d
for d in [1,2,3]:
    print(f"DOS d={d}: DOS exp {d-1}, u exp {d+1}, Cv exp {d} (rational, no pi/2 exponent)")
print("thermo bridge: 3 branches, DOS w^2, u T^4, ratio phonon/photon 1.5")

# Route2 positive mixtures of mu1 over scales: lognormal sigma, angular ratio
def mu_mix(sigma):
    pts=[(-3+6*i/60) for i in range(61)]
    w=[math.exp(-p*p/2) for p in pts]; sw=sum(w)
    return lambda x: sum(wi*mu_n(x/math.exp(sigma*p),1) for wi,p in zip(w,pts))/sw
for s in [0.25,0.5,1.0]:
    print(f"mu1 scale-mixture sigma={s} beta,k,rms=", [round(v,4) for v in fit_beta(mu_mix(s))])
# sharpness: d2 ln mu/d(lnx)^2 at x=1 = -n/4 for mu_n; mixture bound
for n in [1,math.pi/2,2]:
    h=1e-4; f=lambda t: math.log(mu_n(math.exp(t),n))
    print(f"sharpness n={n:.4f}: {(f(h)-2*f(0)+f(-h))/h**2:.4f} vs -n/4={-n/4:.4f}")

# Route3 determinant integral: int_0^inf [1-k^2/(k^2+m^2)]dk = (pi/2)m
for m in [0.5,1.0,2.0]:
    N=200000; K=200*m; s=0.0
    for i in range(N):
        k=K*(i+0.5)/N; s+=(1-k*k/(k*k+m*m))*K/N
    s+= m*m/K  # tail approx int_K^inf m^2/k^2 dk
    print(f"det integral m={m}: {s:.6f}  (pi/2)m={math.pi/2*m:.6f} ratio={s/m:.6f}")
print("pi/2 here is a COEFFICIENT of m in free energy, dimensionful slot, not exponent of x")

# Bose integral coefficients: int x^3/(e^x-1)=pi^4/15 ; pi powers are coefficients
N=200000; s=sum(((i+0.5)*30/N)**3/(math.exp((i+0.5)*30/N)-1)*30/N for i in range(N))
print(f"Bose integral {s:.6f} pi^4/15={math.pi**4/15:.6f} (coefficient again)")

# Route4 logistic: mu_n^n = 1/(1+x^-n) = Fermi f with n*lnx = (mu-E)/kT
# slope n = energy-scale/kT : free ratio, pi/2 iff T chosen = scale/(k pi/2)
print("logistic slope n = Delta/(kT): bridge fixes neither Delta nor T for vortex sector -> setting")
print("VERDICT: no bridge DOS/free-energy integral derives exponent pi/2; pi/2 appears only as coefficient")

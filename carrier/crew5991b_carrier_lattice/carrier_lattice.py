import numpy as np

# --- B1: 1D phase-hopping (tight-binding) wave packet ---
# H psi = -J (psi_{n+1}+psi_{n-1}-2 psi_n); dispersion w(k)=2J(1-cos k), vg=2J sin k
N=800; J=1.0; k0=0.6; dt=0.02; steps=1500
n=np.arange(N)
psi=np.exp(-(n-200)**2/(2*18**2))*np.exp(1j*k0*n).astype(complex)
def rhs(p): return -1j*(-J)*(np.roll(p,1)+np.roll(p,-1)-2*p)
cent=[]
for s in range(steps):
    # RK4
    a=rhs(psi); b=rhs(psi+dt/2*a); c=rhs(psi+dt/2*b); d=rhs(psi+dt*c)
    psi+=dt/6*(a+2*b+2*c+d)
    if s%300==0:
        w=np.abs(psi)**2; cent.append((s*dt,(n*w).sum()/w.sum()))
w=np.abs(psi)**2; cent.append((steps*dt,(n*w).sum()/w.sum()))
vg_meas=(cent[-1][1]-cent[0][1])/(cent[-1][0]-cent[0][0])
vg_exact=2*J*np.sin(k0)
print(f"B1 vg meas {vg_meas:.5f} exact {vg_exact:.5f} err {100*(vg_meas/vg_exact-1):+.3f}%")

# --- B2+B3: 2D lattice wave equation, two transverse polarization components ---
# u_tt = div(c(x,y)^2 grad u); c = c0/(1+alpha*y) => n=1+alpha*y, bend toward +y
Nx,Ny=260,160; c0=0.45; alpha=0.0016; dt2=0.35; steps2=420
x=np.arange(Nx); y=np.arange(Ny)
X,Y=np.meshgrid(x,y)
cfield=c0/(1+alpha*(Y-80))
def packet(pol,shift=0.0):
    env=np.exp(-((X-45-shift)**2+(Y-80)**2)/(2*10**2))*np.cos(0.55*(X-45-shift))
    return env*pol
# polarization vector (Ey,Ez) = (0.8,0.6), both transverse to propagation x
comps=[packet(0.8),packet(0.6)]
prevs=[packet(p,shift=-c0*dt2) for p in (0.8,0.6)]  # u(t-dt)=packet centred at x0-c*dt
def lap(u):
    return (np.roll(u,1,1)+np.roll(u,-1,1)+np.roll(u,1,0)+np.roll(u,-1,0)-4*u)
traj=[]
for s in range(steps2):
    new=[]
    for u,up in zip(comps,prevs):
        un=2*u-up+dt2**2*cfield**2*lap(u)
        un[:2,:]=un[-2:,:]=un[:,:2]=un[:,-2:]=0
        new.append(un)
    prevs,comps=comps,new
    if s%60==0:
        inten=comps[0]**2+comps[1]**2
        traj.append(((X*inten).sum()/inten.sum(),(Y*inten).sum()/inten.sum()))
inten=comps[0]**2+comps[1]**2
traj.append(((X*inten).sum()/inten.sum(),(Y*inten).sum()/inten.sum()))
e0=np.sum(comps[0]**2); e1=np.sum(comps[1]**2)
ratio=np.sqrt(e1/e0); ratio0=0.6/0.8
print(f"B2 pol ratio meas {ratio:.5f} init {ratio0:.5f} drift {100*(ratio/ratio0-1):+.3f}%")
dx=traj[-1][0]-traj[0][0]; dy=traj[-1][1]-traj[0][1]
slope=dy/dx
# ray theory: theta(s) approx alpha*s_path for small alpha, mean slope ~ alpha*dx/2
slope_theory=alpha*dx/2
print(f"B3 traj dx {dx:.2f} dy {dy:.3f} mean slope {slope:.5f} ray theory {slope_theory:.5f} err {100*(slope/slope_theory-1):+.2f}%")

# --- B4: imposed kappa=2 profile, ray integral vs analytic (toy GM/c^2=1, b=50) ---
kappa=2.0; b=50.0; mu=1.0
z=np.linspace(-2000,2000,2000001); r=np.sqrt(b*b+z*z)
# grad_perp ln n, n=1+kappa*mu/r
integrand=(kappa*mu*b/r**3)/(1+kappa*mu/r)
theta=np.trapz(integrand,z); theta_exact=4*mu/b  # kappa=2 => 2*kappa*mu/b
print(f"B4 theta integral {theta:.6f} analytic {theta_exact:.6f} err {100*(theta/theta_exact-1):+.3f}%")
print("NOTE kappa=2 imposed in B4 profile, not derived by simulation")

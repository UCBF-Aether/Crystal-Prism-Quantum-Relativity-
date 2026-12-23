#!/usr/bin/env python3
"""Crew 5939 independent verify: fresh seed 777, direct formulas."""
import math, numpy as np
rng = np.random.default_rng(777)
# Q4 basin, rho=1 and rho=2.5, projected descent
for rho in (1.0, 2.5):
    H = rng.normal(size=(1000,3)); H *= rho/np.linalg.norm(H,axis=1,keepdims=True)
    for _ in range(4000):
        grad = np.sin(H); grad -= (grad*H).sum(axis=1,keepdims=True)/rho**2*H
        H -= 0.05*grad; H *= rho/np.linalg.norm(H,axis=1,keepdims=True)
    ax = 1-np.abs(H).max(axis=1)/rho
    print(f"rho={rho} axis_frac_tol1e-6={(ax<1e-6).mean():.4f} max_axdist={ax.max():.3e}")
    print(f"  F_axis={1-math.cos(rho):.12f} F_diag={3*(1-math.cos(rho/math.sqrt(3))):.12f}")
# Q3 formula random beta,gamma
for beta,gamma in [(2.0,0.3),(0.7,1.9),(1.3,1.3)]:
    def F4(h):
        x=h**2; return beta/2*(x**2).sum()+gamma*(x[0]*x[1]+x[0]*x[2]+x[1]*x[2])
    axis=np.array([1.,0,0]); diag=np.ones(3)/math.sqrt(3)
    print(f"beta={beta} gamma={gamma} axis-diag={F4(axis)-F4(diag):.12f} formula={(beta-gamma)/3:.12f}")
# series coefficient by finite difference of 1-cos
for h in (0.2,0.1,0.05):
    print(f"h={h} (1-cos h - h^2/2)/h^4={((1-math.cos(h))-h*h/2)/h**4:.8f} target -1/24={-1/24:.8f}")
# concavity: f'(x) sample monotonic
xs=np.linspace(1e-8,math.pi**2,50001); fp=np.sin(np.sqrt(xs))/(2*np.sqrt(xs))
print("fprime monotone decreasing:", bool((np.diff(fp)<=1e-15).all()))
print("exit 0")

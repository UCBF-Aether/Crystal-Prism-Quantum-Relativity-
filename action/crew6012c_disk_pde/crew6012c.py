#!/usr/bin/env python3
"""Crew 6012C: disk nonlinear-Poisson PDE for mu_{pi/2} vs shipped.

Solves div(mu(|grad Phi|/a0) grad Phi) = 4 pi G rho_b(R,z) axisymmetrically
(finite volume, half-domain z>=0, stretched grids, quasi-Newton tangent
iteration, exact spherical point-mass Dirichlet boundary for same mu_n),
with rho_b reconstructed as 7 nonnegative razor-thin exponential disks
NNLS-fit to benchmark Vbar^2 points + soft photometric-mass row
(lambda=0.1). Compares PDE vs algebraic mu_{pi/2} (same density and
benchmark Vbar) vs shipped gas-law vortex beta=0.887/0.9.
Protocol: benchmark CF4 + SA-v3, per-galaxy median |%|, median/mean/worst.
Lab-seen data, frozen rescore, NOT blind. n=pi/2 post-hoc (6011B).
See PREREG.md (written before Vobs scoring).
"""
import math, os, sys, time
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import spsolve
from scipy.special import erf, i0e, i1e, k0e, k1e
from scipy.optimize import nnls
sys.path.insert(0, os.path.expanduser('~/workspace/theory/benchmark'))
import score_benchmark as sb

G = 4.3009172706e-6          # kpc (km/s)^2 / Msun
A0 = 3219.73                 # (km/s)^2/kpc, cosmic a0
N_PI2 = math.pi / 2.0
SCALES = np.array([0.12, 0.25, 0.5, 1.0, 1.8, 3.2, 5.6])

def mu_n(x, n):
    x = np.asarray(x, float)
    # overflow-stable: mu = x/(1+x^n)^(1/n) = 1/(1+x^-n)^(1/n) for x>1
    return np.where(x > 1.0, (1.0 + np.clip(x,1e-30,1e30)**-n)**(-1.0 / n),
                    x / (1.0 + x**n)**(1.0 / n))

def alg_g(gN, n):
    """Solve mu_n(g/a0)*g = gN vectorized (Newton)."""
    y = np.maximum(np.asarray(gN, float), 0.0) / A0
    x = np.maximum(y, 1e-14)
    for _ in range(60):
        mu = mu_n(x, n)
        f = mu * x - y
        d = mu * (1.0 + 1.0 / (1.0 + x**n))
        step = f / d
        x = np.maximum(x - step, 1e-16)
        if np.max(np.abs(step) / np.maximum(x, 1e-12)) < 1e-13:
            break
    return x * A0

def v2_exp(R, M, h):
    y = np.maximum(np.asarray(R, float) / (2.0 * h), 1e-8)
    return (G * M / h) * 2.0 * y * y * (i0e(y) * k0e(y) - i1e(y) * k1e(y))

# ---------------- PDE solver ----------------
class DiskPDE:
    def __init__(self, Rdisk, Rmin_data, Rmax_data, Mtot,
                 qR=1.06, qZ=1.10, box_mult=1.0):
        Ra0 = math.sqrt(G * Mtot / A0)
        c0 = min(0.015 * Rdisk, max(0.4 * Rmin_data, 0.001 * Rdisk))
        Rbox = box_mult * max(25 * Rdisk, 4 * Rmax_data, 8 * Ra0)
        Zbox = box_mult * max(12 * Rdisk, 2 * Rmax_data, 4 * Ra0)
        NR = int(min(230, math.ceil(math.log(Rbox / c0) / math.log(qR)) + 1))
        NZ = int(min(150, math.ceil(math.log(Zbox / c0) / math.log(qZ)) + 1))
        self.Rc = c0 * qR**np.arange(NR)
        self.Zc = c0 * qZ**np.arange(NZ)
        self.Rf = np.concatenate([[0.0], np.sqrt(self.Rc[:-1] * self.Rc[1:]),
                                  [self.Rc[-1] * math.sqrt(qR)]])
        self.Zf = np.concatenate([[0.0], np.sqrt(self.Zc[:-1] * self.Zc[1:]),
                                  [self.Zc[-1] * math.sqrt(qZ)]])
        self.dZ = np.diff(self.Zf)
        self.NR, self.NZ = NR, NZ
        self.ann_area = math.pi * (self.Rf[1:]**2 - self.Rf[:-1]**2)
        self.Rref = math.hypot(self.Rf[-1], self.Zf[-1])
        self.Mtot = Mtot

    def source_mass(self, comps, hz):
        """Half-domain (z>=0) cell masses for exp-disk components (M,h)."""
        mass = np.zeros((self.NR, self.NZ))
        zfrac = 0.5 * (erf(self.Zf[1:] / (math.sqrt(2) * hz))
                       - erf(self.Zf[:-1] / (math.sqrt(2) * hz)))
        for M, h in comps:
            ann = M * ((1 + self.Rf[:-1] / h) * np.exp(-self.Rf[:-1] / h)
                       - (1 + self.Rf[1:] / h) * np.exp(-self.Rf[1:] / h))
            mass += ann[:, None] * zfrac[None, :]
        return mass

    def _phibc_table(self, n_exp):
        t = np.linspace(math.log(1e-4), math.log(self.Rref), 2000)
        s = np.exp(t)
        if n_exp is None:
            g = G * self.Mtot / s**2
        else:
            g = alg_g(G * self.Mtot / s**2, n_exp)
        integ = g * s
        cum = np.concatenate([[0.0],
                              np.cumsum(0.5 * (integ[1:] + integ[:-1]) * np.diff(t))])
        self._bc_t, self._bc_cum = t, cum

    def phibc(self, R, Z):
        r = np.maximum(np.hypot(np.asarray(R, float), np.asarray(Z, float)), 1e-4)
        return -(self._bc_cum[-1] - np.interp(np.log(r), self._bc_t, self._bc_cum))

    def solve(self, rhs_mass, n_exp, max_iter=30):
        """rhs_mass: half-domain cell masses. n_exp=None => Newtonian.
        Returns Phi, info dict."""
        NR, NZ = self.NR, self.NZ
        rhs = 4 * math.pi * G * rhs_mass
        self._phibc_table(n_exp)
        RR, ZZ = np.meshgrid(self.Rc, self.Zc, indexing='ij')
        Phi = self.phibc(RR, ZZ)
        bcR = self.phibc(np.array([self.Rf[-1]]), self.Zc)      # (NZ,)
        bcZ = self.phibc(self.Rc, np.array([self.Zf[-1]]))      # (NR,)
        areaR = 2 * math.pi * self.Rf[:, None] * self.dZ[None, :]
        distR = np.concatenate([[1.0], self.Rc[1:] - self.Rc[:-1],
                                [self.Rf[-1] - self.Rc[-1]]])[:, None]
        areaZ = np.tile(self.ann_area[:, None], (1, NZ + 1))
        distZ = np.concatenate([[1.0], self.Zc[1:] - self.Zc[:-1],
                                [self.Zf[-1] - self.Zc[-1]]])[None, :]

        def residual(Phi):
            gz = np.zeros_like(Phi)
            gz[:, 1:-1] = (Phi[:, 2:] - Phi[:, :-2]) / (self.Zc[2:] - self.Zc[:-2])[None, :]
            gz[:, 0] = (Phi[:, 1] - Phi[:, 0]) / (self.Zc[1] - self.Zc[0])
            gz[:, -1] = (Phi[:, -1] - Phi[:, -2]) / (self.Zc[-1] - self.Zc[-2])
            gr = np.zeros_like(Phi)
            gr[1:-1] = (Phi[2:] - Phi[:-2]) / (self.Rc[2:] - self.Rc[:-2])[:, None]
            gr[0] = (Phi[1] - Phi[0]) / (self.Rc[1] - self.Rc[0])
            gr[-1] = (Phi[-1] - Phi[-2]) / (self.Rc[-1] - self.Rc[-2])
            gnR = np.zeros((NR + 1, NZ)); gtR = np.zeros((NR + 1, NZ))
            gnR[1:-1] = (Phi[1:] - Phi[:-1]) / (self.Rc[1:] - self.Rc[:-1])[:, None]
            gtR[1:-1] = 0.5 * (gz[1:] + gz[:-1])
            gnR[-1] = (bcR - Phi[-1]) / (self.Rf[-1] - self.Rc[-1]); gtR[-1] = gz[-1]
            gnZ = np.zeros((NR, NZ + 1)); gtZ = np.zeros((NR, NZ + 1))
            gnZ[:, 1:-1] = (Phi[:, 1:] - Phi[:, :-1]) / (self.Zc[1:] - self.Zc[:-1])[None, :]
            gtZ[:, 1:-1] = 0.5 * (gr[:, 1:] + gr[:, :-1])
            gnZ[:, -1] = (bcZ - Phi[:, -1]) / (self.Zf[-1] - self.Zc[-1]); gtZ[:, -1] = gr[:, -1]

            def mu_tan(gn, gt):
                if n_exp is None:
                    return np.ones_like(gn), np.ones_like(gn)
                x = np.hypot(gn, gt) / A0
                mu = mu_n(np.maximum(x, 1e-300), n_exp)
                scale = np.maximum(np.abs(gn), np.abs(gt))
                frac = np.where(scale > 0,
                                (gn / np.maximum(scale, 1e-300))**2 /
                                np.maximum((gn / np.maximum(scale, 1e-300))**2 +
                                           (gt / np.maximum(scale, 1e-300))**2, 1e-300),
                                0.0)
                inv = np.where(x > 1.0,
                               np.clip(x,1e-30,1e30)**-n_exp /
                               (1.0 + np.clip(x,1e-30,1e30)**-n_exp),
                               1.0 / (1.0 + x**n_exp))
                return mu, mu * (1.0 + frac * inv)

            muR, tanR = mu_tan(gnR, gtR)
            muZ, tanZ = mu_tan(gnZ, gtZ)
            fluxR = muR * areaR * gnR
            fluxZ = muZ * areaZ * gnZ
            F = (fluxR[1:] - fluxR[:-1]) + (fluxZ[:, 1:] - fluxZ[:, :-1]) - rhs
            cR = tanR * areaR / distR; cR[0] = 0.0
            cZ = tanZ * areaZ / distZ; cZ[:, 0] = 0.0
            return F, cR, cZ

        rms_rhs = math.sqrt(np.mean(rhs**2)) + 1e-300
        F, cR, cZ = residual(Phi)
        rmsF = math.sqrt(np.mean(F**2)) / rms_rhs
        iters = 0; converged = False; maxdelta = np.inf
        for it in range(max_iter):
            iters = it + 1
            diag = (cR[:-1] + cR[1:] + cZ[:, :-1] + cZ[:, 1:]).ravel()
            n_all = NR * NZ
            rows = [np.arange(n_all)]; cols = [np.arange(n_all)]; vals = [diag]
            a = np.arange((NR - 1) * NZ); c = cR[1:-1].ravel()
            rows += [a, a + NZ]; cols += [a + NZ, a]; vals += [-c, -c]
            ii = np.repeat(np.arange(NR), NZ - 1); jj = np.tile(np.arange(NZ - 1), NR)
            a = ii * NZ + jj; c = cZ[:, 1:-1].ravel()
            rows += [a, a + 1]; cols += [a + 1, a]; vals += [-c, -c]
            A = sparse.coo_matrix(
                (np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))),
                shape=(n_all, n_all)).tocsc()
            try:
                delta = spsolve(A, F.ravel()).reshape(NR, NZ)
            except Exception:
                break
            if not np.all(np.isfinite(delta)):
                break
            step = 1.0
            for _ in range(6):
                Phi_new = Phi + step * delta
                F_new, cR_new, cZ_new = residual(Phi_new)
                rms_new = math.sqrt(np.mean(F_new**2)) / rms_rhs
                if rms_new <= rmsF or step <= 1.0 / 32:
                    break
                step *= 0.5
            maxdelta = float(np.max(np.abs(step * delta)))
            Phi, F, cR, cZ, rmsF = Phi_new, F_new, cR_new, cZ_new, rms_new
            if maxdelta < 1.0 and rmsF < 1e-3:
                converged = True
                break
        return Phi, {'iters': iters, 'converged': converged,
                      'rmsF_rel': rmsF, 'maxdelta': maxdelta,
                      'NR': NR, 'NZ': NZ}

    def vcirc(self, Phi, Rq):
        gr = np.gradient(Phi[:, 0], self.Rc)
        lg = np.log(np.maximum(gr, 1e-14)); lR = np.log(self.Rc); lq = np.log(Rq)
        g = np.exp(np.interp(lq, lR, lg))
        # log-log linear extrapolation outside grid centres
        lo = lq < lR[0]; hi = lq > lR[-1]
        if np.any(lo):
            slope = (lg[1] - lg[0]) / (lR[1] - lR[0])
            g[lo] = np.exp(lg[0] + slope * (lq[lo] - lR[0]))
        if np.any(hi):
            slope = (lg[-1] - lg[-2]) / (lR[-1] - lR[-2])
            g[hi] = np.exp(lg[-1] + slope * (lq[hi] - lR[-1]))
        return np.sqrt(np.maximum(Rq * g, 0.0))

# ---------------- reconstruction ----------------
def reconstruct(g, lam=0.1):
    scales = g['Rdisk'] * SCALES
    A = np.column_stack([v2_exp(g['R'], 1.0, h) for h in scales])
    y = g['Vbar']**2
    w = 1.0 / np.sqrt(y + (0.15 * y.max())**2)
    Mphot = g['Mbar'] * (1e9 if g['survey'] == 'SPARC' else 1.0)
    if lam > 0 and Mphot and math.isfinite(Mphot) and Mphot > 0:
        Aa = np.vstack([A * w[:, None],
                        lam * np.ones((1, len(scales))) / Mphot * math.sqrt(np.median(y))])
        ya = np.concatenate([y * w, [lam * math.sqrt(np.median(y))]])
    else:
        Aa, ya = A * w[:, None], y * w
    coef, _ = nnls(Aa, ya)
    comps = [(float(coef[i]), float(scales[i])) for i in range(len(scales))
             if coef[i] > 0]
    if not comps:
        comps = [(float(Mphot), float(g['Rdisk']))]
    Vrecon = np.sqrt(np.maximum(A @ coef, 0.0))
    return comps, Vrecon, float(coef.sum()), float(Mphot)

def pde_pred(g, comps, n_exp, hz_frac=0.015, qR=1.06, qZ=1.10, box_mult=1.0):
    Mtot = sum(M for M, _ in comps)
    solver = DiskPDE(g['Rdisk'], g['R'].min(), g['R'].max(), Mtot,
                     qR=qR, qZ=qZ, box_mult=box_mult)
    mass = solver.source_mass(comps, hz_frac * g['Rdisk'])
    Phi, info = solver.solve(mass, n_exp)
    return solver.vcirc(Phi, g['R']), info

def shipped_pred(g, beta):
    vf = sb.vf_btfr_gal(g); r0 = sb.gaslaw_r0(g)
    vv = vf * (1 - np.exp(-(g['R'] / r0)**beta))
    return np.sqrt(np.maximum(g['Vbar']**2, 0) + vv**2)

def score(pred, g):
    return sb.score_med_pct(pred, g['Vo'], g['Vbar'])

# ---------------- validation ----------------
def validation():
    print('== Solver validation (synthetic) ==')
    Rd, M = 3.0, 5e10
    Rq = Rd * np.array([0.3, 0.5, 1, 2, 3, 5, 8, 10.0])
    gfake = {'Rdisk': Rd, 'R': Rq}
    comps = [(M, Rd)]
    Vana = np.sqrt(v2_exp(Rq, M, Rd))
    for hz_frac in (0.015, 0.1):
        V, info = pde_pred(gfake, comps, None, hz_frac=hz_frac)
        err = np.abs(V - Vana) / Vana * 100
        print(f'Newtonian exp disk hz={hz_frac}Rd: V err med {np.median(err):.2f}% '
              f'max {np.max(err):.2f}% iters {info["iters"]} conv {info["converged"]}')
    # mu_pi/2 disk vs algebraic on same Newtonian g
    Vpde, info = pde_pred(gfake, comps, N_PI2)
    Valg = np.sqrt(Rq * alg_g(Vana**2 / Rq, N_PI2))
    print('mu_pi/2 exp disk R/Rd:', np.round(Rq / Rd, 2))
    print(' V PDE ', np.round(Vpde, 1))
    print(' V alg ', np.round(Valg, 1))
    print(' PDE/alg ratio', np.round(Vpde / Valg, 3),
          f'iters {info["iters"]} conv {info["converged"]} rmsF {info["rmsF_rel"]:.2e}')
    Vf = (G * M * A0)**0.25
    Rfar = np.array([10 * math.sqrt(G * M / A0)])
    Vfar, _ = pde_pred({'Rdisk': Rd, 'R': Rfar}, comps, N_PI2)
    print(f'BTFR far field: V(10 Ra0)={Vfar[0]:.1f} Vf={Vf:.1f} ratio {Vfar[0]/Vf:.3f}')
    # spherical Plummer: PDE vs algebraic exact
    a = 2.0
    solver = DiskPDE(a, 0.3, 20.0, M)
    RR, ZZ = np.meshgrid(solver.Rc, solver.Zc, indexing='ij')
    r2 = RR**2 + ZZ**2
    rho = 3 * M / (4 * math.pi * a**3) * (1 + r2 / a**2)**-2.5
    vol_half = solver.ann_area[:, None] * solver.dZ[None, :]
    mass = rho * vol_half
    Phi, info = solver.solve(mass, N_PI2)
    Rq2 = a * np.array([0.3, 0.5, 1, 2, 3, 5, 8, 10.0])
    Vp = solver.vcirc(Phi, Rq2)
    gN = G * M * Rq2 / (Rq2**2 + a**2)**1.5
    Va = np.sqrt(Rq2 * alg_g(gN, N_PI2))
    err = np.abs(Vp - Va) / Va * 100
    print(f'Spherical Plummer mu_pi/2 PDE vs algebraic: err med {np.median(err):.2f}% '
          f'max {np.max(err):.2f}% iters {info["iters"]} conv {info["converged"]}')
    print(' V PDE', np.round(Vp, 1)); print(' V alg', np.round(Va, 1))
    # grid refinement synthetic
    for qR, qZ, bm, lab in [(1.06, 1.10, 1.0, 'base'), (1.03, 1.05, 1.0, 'fine'),
                            (1.06, 1.10, 2.0, 'box x2'), (1.09, 1.14, 1.0, 'coarse')]:
        V, info = pde_pred(gfake, comps, N_PI2, qR=qR, qZ=qZ, box_mult=bm)
        print(f'grid {lab}: V=' + ' '.join(f'{v:.1f}' for v in V)
              + f' grid {info["NR"]}x{info["NZ"]}')

# ---------------- per-galaxy work ----------------
def work(task):
    setname, g, mode = task
    out = {'set': setname, 'galaxy': g['galaxy'], 'survey': g['survey']}
    try:
        if mode == 'main':
            comps, Vrecon, Mrecon, Mphot = reconstruct(g, lam=0.1)
            out['recon_err'] = float(np.median(
                np.abs(Vrecon - g['Vbar']) / np.maximum(g['Vbar'], 1.0)) * 100)
            out['mass_ratio'] = Mrecon / Mphot if Mphot else float('nan')
            Vpde, info = pde_pred(g, comps, N_PI2)
            out.update(info)
            out['pde_pi2'] = score(Vpde, g)
            gN_recon = Vrecon**2 / g['R']
            Valg_recon = np.sqrt(g['R'] * alg_g(gN_recon, N_PI2))
            out['alg_recon_pi2'] = score(Valg_recon, g)
            out['pde_over_alg_recon'] = float(np.median(Vpde / np.maximum(Valg_recon, 1e-9)))
            Valg_vbar = np.sqrt(g['R'] * alg_g(g['Vbar']**2 / g['R'], N_PI2))
            out['alg_vbar_pi2'] = score(Valg_vbar, g)
            out['shipped_0887'] = score(shipped_pred(g, 0.887), g)
            out['shipped_090'] = score(shipped_pred(g, 0.9), g)
            out['mond_cosmic_mu1_alg'] = score(sb.mond_pred(g, sb.A0_COSMIC), g)
        elif mode.startswith('lam'):
            lam = float(mode[3:])
            comps, _, _, _ = reconstruct(g, lam=lam)
            Vpde, info = pde_pred(g, comps, N_PI2)
            out['pde_pi2'] = score(Vpde, g); out.update(info)
        elif mode == 'hz01':
            comps, _, _, _ = reconstruct(g, lam=0.1)
            Vpde, info = pde_pred(g, comps, N_PI2, hz_frac=0.1)
            out['pde_pi2'] = score(Vpde, g); out.update(info)
        elif mode == 'mu1pde':
            comps, _, _, _ = reconstruct(g, lam=0.1)
            Vpde, info = pde_pred(g, comps, 1.0)
            out['pde_mu1'] = score(Vpde, g); out.update(info)
        elif mode == 'fine':
            comps, _, _, _ = reconstruct(g, lam=0.1)
            Vpde, info = pde_pred(g, comps, N_PI2, qR=1.03, qZ=1.05, box_mult=1.5)
            out['pde_pi2_fine'] = score(Vpde, g); out.update(info)
    except Exception as e:
        out['error'] = repr(e)
    return out

def summarize(rows, keys, label):
    print(f'\n== {label} ==')
    sets = []
    for r in rows:
        if r['set'] not in sets:
            sets.append(r['set'])
    for s in sets + ['POOLED']:
        sub = rows if s == 'POOLED' else [r for r in rows if r['set'] == s]
        print(f'-- {s} n={len(sub)}')
        for k in keys:
            vals = [r[k] for r in sub if k in r and math.isfinite(r[k])]
            if vals:
                print(f'   {k:22s} {np.median(vals):6.2f}/{np.mean(vals):6.2f} '
                      f'worst={np.max(vals):.2f} n={len(vals)}')

def main():
    t0 = time.time()
    validation()
    files = [('SPARC', 'sparc171.csv'), ('OOS', 'oos.csv'),
             ('APERTIF', 'apertif333.csv'), ('WALLABY', 'wallaby188.csv')]
    all_gals = {}
    tasks = []
    for setname, fn in files:
        gals = sb.load_testset(os.path.expanduser(f'~/workspace/theory/benchmark/{fn}'),
                               distances='cf4')
        all_gals[setname] = gals
        tasks += [(setname, g, 'main') for g in gals]
        print(setname, 'n=', len(gals))
    from multiprocessing import Pool
    with Pool(4) as pool:
        rows = pool.map(work, tasks, chunksize=8)
    errs = [r for r in rows if 'error' in r]
    fails = [r for r in rows if not r.get('converged', False)]
    print(f'\nmain done {time.time()-t0:.0f}s errors={len(errs)} nonconverged={len(fails)}')
    for r in errs[:10]:
        print(' ERROR', r['set'], r['galaxy'], r['error'])
    for r in fails[:10]:
        print(' NONCONV', r['set'], r['galaxy'], r.get('iters'), r.get('rmsF_rel'))
    summarize(rows, ['shipped_0887', 'shipped_090', 'alg_vbar_pi2',
                     'alg_recon_pi2', 'pde_pi2', 'mond_cosmic_mu1_alg'],
              'Main rescore median/mean %')
    # reconstruction + geometry diagnostics
    for s in ['SPARC', 'OOS', 'APERTIF', 'WALLABY', 'POOLED']:
        sub = rows if s == 'POOLED' else [r for r in rows if r['set'] == s]
        re_ = [r['recon_err'] for r in sub if 'recon_err' in r]
        mr = [r['mass_ratio'] for r in sub if 'mass_ratio' in r and math.isfinite(r['mass_ratio'])]
        ratio = [r['pde_over_alg_recon'] for r in sub if 'pde_over_alg_recon' in r]
        print(f'{s}: recon Vbar err med {np.median(re_):.2f}% mean {np.mean(re_):.2f}%; '
              f'Mrecon/Mphot med {np.median(mr):.3f} IQR {np.percentile(mr,25):.2f}-{np.percentile(mr,75):.2f}; '
              f'PDE/alg(same density) V ratio per-gal med: median {np.median(ratio):.3f} '
              f'IQR {np.percentile(ratio,25):.3f}-{np.percentile(ratio,75):.3f}')
        d = [r['pde_pi2'] - r['alg_recon_pi2'] for r in sub
             if 'pde_pi2' in r and 'alg_recon_pi2' in r]
        print(f'   score PDE - alg(same density): median {np.median(d):+.2f} pp mean {np.mean(d):+.2f} pp')
    # sensitivities on SPARC+WALLABY
    sens_tasks = []
    for mode in ['lam0.0', 'lam0.3', 'hz01', 'mu1pde']:
        for setname in ['SPARC', 'WALLABY']:
            sens_tasks += [(setname, g, mode) for g in all_gals[setname]]
    with Pool(4) as pool:
        srows = pool.map(work, sens_tasks, chunksize=8)
    # mode not stored in row; rerun grouping by order
    print('\n== Sensitivities SPARC+WALLABY (PDE score median/mean %) ==')
    idx = 0
    base = {(r['set'], r['galaxy']): r for r in rows}
    for mode in ['lam0.0', 'lam0.3', 'hz01', 'mu1pde']:
        for setname in ['SPARC', 'WALLABY']:
            n = len(all_gals[setname]); sub = srows[idx:idx + n]; idx += n
            key = 'pde_mu1' if mode == 'mu1pde' else 'pde_pi2'
            vals = [r[key] for r in sub if key in r and math.isfinite(r[key])]
            nf = sum(1 for r in sub if not r.get('converged', False))
            print(f' {mode:8s} {setname:8s} {np.median(vals):6.2f}/{np.mean(vals):6.2f} '
                  f'worst={np.max(vals):.2f} n={len(vals)} nonconv={nf}')
    # refinement subset: every 6th SPARC galaxy
    subset = all_gals['SPARC'][::6]
    with Pool(4) as pool:
        frows = pool.map(work, [('SPARC', g, 'fine') for g in subset], chunksize=4)
    diffs = []
    for r in frows:
        b = base.get((r['set'], r['galaxy']))
        if b and 'pde_pi2_fine' in r and 'pde_pi2' in b:
            diffs.append(r['pde_pi2_fine'] - b['pde_pi2'])
    print(f'\nRefinement subset SPARC n={len(diffs)}: fine-base score diff '
          f'median {np.median(diffs):+.3f} pp mean {np.mean(diffs):+.3f} '
          f'max|diff| {np.max(np.abs(diffs)):.3f} pp')
    print(f'\nDONE total {time.time()-t0:.0f}s')

if __name__ == '__main__':
    main()

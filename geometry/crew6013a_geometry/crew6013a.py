#!/usr/bin/env python3
"""Crew 6013A: exact E8 -> 3D projection geometry + visual data.
Exact arithmetic: roots are E8 roots x2 (integers); projection keys in Q(phi).
Floats used only for display coordinates / SVG, never for equality or counts.
Projection (CPQR staircase convention): p_k = (x_k + phi*x_{k+4})/sqrt(2+phi), k=0,1,2,
with x = root/2. Equality of positions decided on exact (a,b) pairs, a+b*phi.
"""
from fractions import Fraction as F
from collections import Counter, defaultdict
from functools import cmp_to_key
import itertools as it, json, math, os

HERE = os.path.dirname(os.path.abspath(__file__))
PHI = (1 + math.sqrt(5)) / 2

# --- 240 E8 roots, scaled x2, exact integers ---
roots = []
for i, j in it.combinations(range(8), 2):
    for si, sj in it.product((2, -2), repeat=2):
        v = [0]*8; v[i], v[j] = si, sj; roots.append(tuple(v))
roots += [s for s in it.product((1, -1), repeat=8) if sum(x < 0 for x in s) % 2 == 0]
assert len(roots) == len(set(roots)) == 240
assert all(sum(x*x for x in r) == 8 for r in roots)  # |root|^2=2 unscaled

def proj_key(r):  # exact position key: tuple of (a,b), coord ~ a+b*phi
    return tuple((F(r[k], 2), F(r[k+4], 2)) for k in range(3))

def r2_key(r):  # exact squared radius in Q(phi): returns (A,B), r^2=A+B*phi
    u = v = F(0)
    for k in range(3):
        x, y = F(r[k], 2), F(r[k+4], 2); u += x*x + y*y; v += 2*x*y + y*y
    return ((3*u - v)/5, (-u + 2*v)/5)  # 1/(2+phi) = (3-phi)/5

def _sgn(A, B):  # exact sign of A+B*sqrt5
    if B == 0: return (A > 0) - (A < 0)
    if A == 0: return (B > 0) - (B < 0)
    if (A > 0) == (B > 0): return 1 if A > 0 else -1
    c = (A*A > 5*B*B) - (A*A < 5*B*B); return c if A > 0 else -c

shell_keys = sorted({r2_key(r) for r in roots}, key=cmp_to_key(
    lambda p, q: _sgn(p[0]-q[0] + (p[1]-q[1])/2, (p[1]-q[1])/2)))
shell_of = {k: i for i, k in enumerate(shell_keys)}
root_shell = [shell_of[r2_key(r)] for r in roots]

pos = defaultdict(list)
for i, r in enumerate(roots): pos[proj_key(r)].append(i)

def coord(p):  # display only
    return tuple(float(a + b*PHI) / math.sqrt(2 + PHI) for a, b in p)

# --- exact claims ---
assert len(shell_keys) == 12                      # origin shell + 11 nonzero
assert len(pos) == 137                            # 136 nonzero positions + origin
mult = Counter(len(v) for v in pos.values())
assert mult == Counter({1: 60, 2: 64, 4: 13}), mult
assert 60*1 + 64*2 + 13*4 == 240
# every root landing on one position lies in one shell (exact)
assert all(len({root_shell[i] for i in v}) == 1 for v in pos.values())
# antipodal closure: every position's negative is a position (origin self-antipodal)
assert all(tuple((-a, -b) for a, b in p) in pos for p in pos)

shell_rows = []
for s in range(12):
    ps = [p for p, v in pos.items() if root_shell[v[0]] == s]
    ms = Counter(len(pos[p]) for p in ps)
    assert len(ms) == 1, (s, ms)  # uniform multiplicity within each shell
    A, B = shell_keys[s]
    shell_rows.append(dict(shell=s, r2_exact=[str(A), str(B)],
                           radius=math.sqrt(float(A + B*PHI)),
                           roots=sum(1 for i in range(240) if root_shell[i] == s),
                           positions=len(ps), multiplicity=next(iter(ms))))
assert [r['roots'] for r in shell_rows] == [4,16,6,24,48,12,24,48,24,16,12,6]
assert [r['positions'] for r in shell_rows] == [1,8,6,6,24,12,6,24,24,8,12,6]
assert [r['multiplicity'] for r in shell_rows] == [4,2,1,4,2,1,4,2,1,2,1,1]

# exact phi ladders between shells: r_j^2 = phi^2 * r_i^2 in Q(phi), phi^2=phi+1
def phi2_times(k):  # (phi+1)(A+B phi) = (A+B) + (A+2B) phi
    A, B = k; return (A + B, A + 2*B)
ladders = [(i, j) for i in range(12) for j in range(12)
           if i != j and phi2_times(shell_keys[i]) == shell_keys[j]]
assert ladders == [(2, 3), (3, 6), (5, 10), (6, 11)], ladders

# display-coordinate distance spectrum (rounded; descriptive, not exact claim)
cs = {p: coord(p) for p in pos}
ds = Counter()
plist = list(pos)
for a in range(len(plist)):
    for b in range(a+1, len(plist)):
        ds[round(math.dist(cs[plist[a]], cs[plist[b]]), 6)] += 1
inv_phi_pairs = ds[round(1/PHI, 6)]

# --- visual data export ---
records = []
for p, v in sorted(pos.items(), key=lambda kv: (root_shell[kv[1][0]], kv[0])):
    c = cs[p]
    records.append(dict(shell=root_shell[v[0]], multiplicity=len(v),
                        xyz=[round(x, 10) for x in c],
                        exact_key=[[str(a), str(b)] for a, b in p],
                        root_indices=v))
with open(os.path.join(HERE, 'positions.json'), 'w') as f:
    json.dump(dict(projection='p_k=(x_k+phi*x_{k+4})/sqrt(2+phi), k=0,1,2, x=root/2',
                   shells=shell_rows, phi_ladders=ladders, positions=records), f, indent=1)
with open(os.path.join(HERE, 'positions.csv'), 'w') as f:
    f.write('shell,multiplicity,x,y,z\n')
    for r in records:
        f.write(f"{r['shell']},{r['multiplicity']},{r['xyz'][0]},{r['xyz'][1]},{r['xyz'][2]}\n")

# SVG: two orthographic views; colour = multiplicity (gold 1, cyan 2, pink 4),
# point size grows with shell radius. Colourblind-safe palette, no blue/violet split.
COL = {1: '#e6a817', 2: '#0e9bb5', 4: '#e5488c'}
def panel(axes, ox, title):
    out = [f'<text x="{ox+210}" y="34" text-anchor="middle" font-size="19" '
           f'font-family="sans-serif" fill="#222">{title}</text>']
    for R in [r['radius'] for r in shell_rows[1:]]:
        out.append(f'<circle cx="{ox+210}" cy="260" r="{R*140:.1f}" fill="none" '
                   f'stroke="#cccccc" stroke-width="0.7"/>')
    for r in sorted(records, key=lambda r: r['xyz'][3-axes[0]-axes[1]]):
        x = ox + 210 + r['xyz'][axes[0]]*140; y = 260 - r['xyz'][axes[1]]*140
        rad = 2.2 + 2.6*shell_rows[r['shell']]['radius']
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{rad:.1f}" '
                   f'fill="{COL[r["multiplicity"]]}" fill-opacity="0.82" '
                   f'stroke="#333" stroke-width="0.4"/>')
    return '\n'.join(out)
svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="880" height="560" viewBox="0 0 880 560">',
       '<rect width="880" height="560" fill="white"/>',
       '<text x="440" y="24" text-anchor="middle" font-size="22" font-weight="bold" '
       'font-family="sans-serif" fill="#111">E8: 240 roots project to 137 positions, 12 shells</text>',
       panel((0, 1), 10, 'x-y view'), panel((0, 2), 450, 'x-z view')]
for i, (m, lab) in enumerate([(1, 'multiplicity 1 (60 positions)'),
                              (2, 'multiplicity 2 (64 positions)'),
                              (4, 'multiplicity 4 (13 positions)')]):
    svg.append(f'<circle cx="{150+i*260}" cy="522" r="7" fill="{COL[m]}" stroke="#333"/>'
               f'<text x="{164+i*260}" y="527" font-size="14" font-family="sans-serif" '
               f'fill="#222">{lab}</text>')
svg.append('</svg>')
with open(os.path.join(HERE, 'e8_projection.svg'), 'w') as f:
    f.write('\n'.join(svg))

print('240 roots ->', len(pos), 'positions (136 nonzero + origin),', len(shell_keys), 'shells')
print('multiplicity:', dict(sorted(mult.items())), ' 60 + 128 + 52 = 240')
print(f"{'shell':>5} {'radius':>9} {'roots':>6} {'pos':>4} {'mult':>5}  r^2 exact A+B*phi")
for r in shell_rows:
    print(f"{r['shell']:>5} {r['radius']:>9.6f} {r['roots']:>6} {r['positions']:>4} "
          f"{r['multiplicity']:>5}  {r['r2_exact'][0]} + ({r['r2_exact'][1]})phi")
print('phi ladders (radius x phi, exact):', ladders, ' chains 2-3-6-11 and 5-10')
print('antipodal closure: all 137 positions')
print('distinct display distances:', len(ds), '| pairs at 1/phi:', inv_phi_pairs)
print('wrote positions.json positions.csv e8_projection.svg')
print('ALL EXACT CHECKS PASS')

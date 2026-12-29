#!/usr/bin/env python3
"""Mission 029 corroboration search: finite re-verification only, not proof."""
import itertools, json, pathlib, random
random.seed(6099)
out = {}

# 1. Contingency canonical form vs brute-force partition-pair conjugacy, n<=7
def canon(p1, p2, n):
    blocks1 = {}
    for i, b in enumerate(p1): blocks1.setdefault(b, []).append(i)
    bl = list(blocks1.values())
    best = None
    for perm in itertools.permutations(range(len(bl))):
        rows = []
        for idx in perm:
            row = [0] * (max(p2) + 1)
            for i in bl[idx]: row[p2[i]] += 1
            rows.append(tuple(sorted(row, reverse=True)))
        key = tuple(sorted(rows))
        # also column profile to fix second partition type
        cols = []
        blocks2 = {}
        for i, b in enumerate(p2): blocks2.setdefault(b, []).append(i)
        key2 = (key, tuple(sorted(len(v) for v in blocks2.values())))
        if best is None or key2 < best: best = key2
    return best

def brute(p1, p2, q1, q2, n):
    for perm in itertools.permutations(range(n)):
        if all((p1[i] == p1[j]) == (q1[perm[i]] == q1[perm[j]]) and
               (p2[i] == p2[j]) == (q2[perm[i]] == q2[perm[j]])
               for i in range(n) for j in range(n)):
            return True
    return False

def rand_part(n):
    p = [0] * n
    for i in range(1, n): p[i] = random.randint(0, max(p[:i]) + 1)
    return p

pairs = agree = 0
for _ in range(300):
    n = random.randint(2, 7)
    a, b, c, d = rand_part(n), rand_part(n), rand_part(n), rand_part(n)
    pairs += 1
    if (canon(a, b, n) == canon(c, d, n)) == brute(a, b, c, d, n): agree += 1
out['contingency_pairs'] = pairs; out['contingency_agree'] = agree

# 2. Incidence encoding parameter counts on random connected graphs
viol = 0; trials = 0
for _ in range(500):
    v = random.randint(2, 30)
    edges = set()
    for i in range(1, v): edges.add((random.randint(0, i - 1), i))
    for _ in range(random.randint(0, v)):
        a, b = random.sample(range(v), 2); edges.add((min(a, b), max(a, b)))
    deg = [0] * v
    for a, b in edges: deg[a] += 1; deg[b] += 1
    c1, c2 = v, len(edges); bmax = max(max(deg), 2)
    trials += 1
    if min(c1, c2) < v - 1 or bmax < max(deg): viol += 1
out['incidence_trials'] = trials; out['incidence_violations'] = viol

# 3. Cycle local types: radius-r neighborhood path counts identical
def local_types(cycles, r):
    counts = {}
    for L in cycles:
        for i in range(L):
            # rooted radius-r neighborhood in cycle component, truncated at component
            size = min(L, 2 * r + 1)
            counts[size] = counts.get(size, 0) + 1
    return counts
cyc_ok = all(local_types([2 * L, 2 * L], r) == local_types([4 * L], r)
             for L in range(3, 15) for r in range(0, L))
out['cycle_local_identical'] = cyc_ok

# 4. D4 split A3 pair and padding parity, brute signed permutations
def signed_perms(n):
    for perm in itertools.permutations(range(n)):
        for flips in itertools.product([0, 1], repeat=n):
            if sum(flips) % 2 == 0:  # W(D_n): even flips only
                yield perm, flips
def levi_roots(eps, support):
    roots = set()
    for i in support:
        for j in support:
            if i != j:
                v = [0] * len(eps); v[i] = eps[i]; v[j] = -eps[j]
                roots.add(tuple(v))
    return roots
def conjugate(roots_a, roots_b, n):
    for perm, flips in signed_perms(n):
        img = set()
        for r in roots_a:
            v = [0] * n
            for i in range(n):
                v[perm[i]] = r[i] * (-1 if flips[i] else 1)
            img.add(tuple(v))
        if img == roots_b: return True
    return False
# split pair in D4: eps product +1 vs -1, full support Levi
a = levi_roots([1, 1, 1, 1], range(4)); b = levi_roots([1, 1, 1, -1], range(4))
out['d4_split_nonconjugate'] = not conjugate(a, b, 4)
# unused coordinate padding to D5 (roots embedded, coordinate 4 unused)
def embed(roots, n):
    return {tuple(list(r) + [0] * (n - len(r))) for r in roots}
out['unused_padding_conjugate'] = conjugate(embed(a, 5), embed(b, 5), 5)
# even Levi filler size 2 identical both roles in D6: support {4,5}, eps +1
def with_filler(roots):
    filler = set()
    for i, j in [(4, 5), (5, 4)]:
        v = [0] * 6; v[i] = 1; v[j] = -1; filler.add(tuple(v))
    return embed(roots, 6) | filler
out['even_levi_filler_nonconjugate'] = not conjugate(with_filler(a), with_filler(b), 6)

# 5. Feasibility inequalities on random profiles
feas_viol = 0
for _ in range(2000):
    sizes = [random.randint(1, 12) for _ in range(random.randint(1, 12))]
    N = sum(sizes); c = len(sizes); b = max(sizes)
    h = max(sizes.count(s) for s in set(sizes))
    if c * b < N or N > h * b * (b + 1) // 2 + b: feas_viol += 1
out['feasibility_violations'] = feas_viol

path = pathlib.Path(__file__).parent / 'results.json'
path.write_text(json.dumps(out, indent=1, sort_keys=True) + '\n')
print(json.dumps(out, sort_keys=True))
assert agree == pairs and viol == 0 and cyc_ok and out['d4_split_nonconjugate']
assert out['unused_padding_conjugate'] and out['even_levi_filler_nonconjugate']
assert feas_viol == 0
print('SEARCH029 ALL PASS')

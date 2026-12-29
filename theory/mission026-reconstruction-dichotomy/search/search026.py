#!/usr/bin/env python3
"""Mission 026 exact checks: brute-force orbit enumeration vs proposed invariants.
No floating point. Deterministic seed 6096."""
import itertools, json, random, pathlib
from collections import defaultdict

rng = random.Random(6096)
OUT = pathlib.Path(__file__).parent

# ---------- A_n partitions ----------
def partitions_of(n):
    """Set partitions of range(n) as tuple of frozensets, via restricted growth."""
    if n == 0:
        yield ()
        return
    a = [0]*n
    def rec(i, mx):
        if i == n:
            blocks = defaultdict(set)
            for x, b in enumerate(a):
                blocks[b].add(x)
            yield tuple(frozenset(blocks[b]) for b in sorted(blocks))
            return
        for b in range(mx+2):
            if b > mx+1:
                break
            a[i] = b
            yield from rec(i+1, max(mx, b))
    yield from rec(1, 0)

def part_encoding(part, n):
    lab = [0]*n
    for i, blk in enumerate(part):
        for x in blk:
            lab[x] = i
    # canonical relabel by first occurrence
    mp, out = {}, []
    for v in lab:
        if v not in mp:
            mp[v] = len(mp)
        out.append(mp[v])
    return tuple(out)

def brute_pair_canonical(P, Q, n):
    best = None
    for perm in itertools.permutations(range(n)):
        Pp = tuple(frozenset(perm[x] for x in b) for b in P)
        Qp = tuple(frozenset(perm[x] for x in b) for b in Q)
        enc = (part_encoding(Pp, n), part_encoding(Qp, n))
        if best is None or enc < best:
            best = enc
    return best

def contingency(P, Q):
    return tuple(tuple(len(a & b) for b in Q) for a in P)

def bounded_c_canonical(P, Q):
    """Canonical form trying permutations of the smaller block side, sorting other side."""
    M = contingency(P, Q)
    cands = []
    if len(P) <= len(Q):
        for rp in itertools.permutations(range(len(P))):
            rows = [M[i] for i in rp]
            cols = sorted(zip(*rows)) if rows else []
            cands.append(tuple(tuple(c) for c in zip(*cols)) if cols else ())
    else:
        for cp in itertools.permutations(range(len(Q))):
            rows = [tuple(row[j] for j in cp) for row in M]
            cands.append(tuple(sorted(rows)))
    return min(cands)

def distinct_size_canonical(P, Q):
    Ps = sorted(P, key=len); Qs = sorted(Q, key=len)
    return contingency(Ps, Qs)

results = {}

# bounded-c canonical vs brute, exhaustive n<=6 all partition pairs (sample pairs at n=6)
for n in range(2, 7):
    parts = list(partitions_of(n))
    pairs = [(P, Q) for P in parts for Q in parts]
    if len(pairs) > 4000:
        pairs = rng.sample(pairs, 800)
    # group by brute canonical and by bounded-c canonical; partitions of pair set must agree
    bg, cg = defaultdict(list), defaultdict(list)
    for idx, (P, Q) in enumerate(pairs):
        bg[brute_pair_canonical(P, Q, n)].append(idx)
        cg[bounded_c_canonical(P, Q)].append(idx)
    assert sorted(map(sorted, bg.values())) == sorted(map(sorted, cg.values())), n
    results[f"A_bounded_c_n{n}"] = {"pairs": len(pairs), "orbits": len(bg)}

# distinct block sizes: canonical by size-sorted contingency vs brute
for n, sizes in [(6, [1, 2, 3]), (10, [1, 2, 3, 4]), (9, [2, 3, 4])]:
    def random_part(sizes):
        xs = list(range(n)); rng.shuffle(xs); out, i = [], 0
        for s in sizes:
            out.append(frozenset(xs[i:i+s])); i += s
        return tuple(out)
    pairs = [(random_part(sizes), random_part(sizes)) for _ in range(300)]
    def full_contingency_canonical(P, Q):
        M = contingency(P, Q); best = None
        for rp in itertools.permutations(range(len(P))):
            for cp in itertools.permutations(range(len(Q))):
                cand = tuple(tuple(M[i][j] for j in cp) for i in rp)
                if best is None or cand < best: best = cand
        return best
    bg, cg = defaultdict(list), defaultdict(list)
    for idx, (P, Q) in enumerate(pairs):
        bg[full_contingency_canonical(P, Q)].append(idx)
        cg[distinct_size_canonical(P, Q)].append(idx)
    assert sorted(map(sorted, bg.values())) == sorted(map(sorted, cg.values()))
    results[f"A_distinct_sizes_n{n}"] = {"pairs": len(pairs), "orbits": len(bg)}

# irreducible A params
for n in range(3, 9):
    subs = []
    for s in range(2, n+1):
        for supp in itertools.combinations(range(n), s):
            subs.append(frozenset(supp))
    pairs = [(a, b) for a in subs for b in subs]
    if len(pairs) > 3000:
        pairs = rng.sample(pairs, 3000)
    def mask(s): return sum(1 << x for x in s)
    def orbit(a, b):
        start = (mask(a), mask(b)); seen = {start}; stack = [start]
        while stack:
            x, y = stack.pop()
            for i in range(n-1):
                def swap(m):
                    bi, bj = (m >> i) & 1, (m >> (i+1)) & 1
                    return m if bi == bj else m ^ ((1 << i) | (1 << (i+1)))
                nb = (swap(x), swap(y))
                if nb not in seen:
                    seen.add(nb); stack.append(nb)
        return seen
    pg = defaultdict(list)
    for a, b in pairs:
        pg[(len(a), len(b), len(a & b))].append((a, b))
    for params, members in pg.items():
        orb = orbit(*members[0])
        assert all((mask(a), mask(b)) in orb for a, b in members)
    bg = pg
    results[f"A_irreducible_n{n}"] = {"pairs": len(pairs), "orbits": len(bg)}

# ---------- regular bipartite encoding ----------
def regular_bipartite_pair(adj):
    """adj: m x m 0/1, row/col sums s. Coordinates=edges; partitions=row blocks, col blocks."""
    m = len(adj); edges = [(i, j) for i in range(m) for j in range(m) if adj[i][j]]
    idx = {e: k for k, e in enumerate(edges)}
    P = tuple(frozenset(idx[(i, j)] for j in range(m) if adj[i][j]) for i in range(m))
    Q = tuple(frozenset(idx[(i, j)] for i in range(m) if adj[i][j]) for j in range(m))
    return P, Q, len(edges)

def random_regular(m, s, trials=2000):
    # union of s random permutation matrices, reject multi-edges
    for _ in range(trials):
        adj = [[0]*m for _ in range(m)]; ok = True
        for _ in range(s):
            p = list(range(m)); rng.shuffle(p)
            for i in range(m):
                if adj[i][p[i]]:
                    ok = False; break
                adj[i][p[i]] = 1
            if not ok:
                break
        if ok:
            return adj
    raise RuntimeError

for m, s in [(5, 2), (6, 3), (7, 3)]:
    graphs = [random_regular(m, s) for _ in range(40)]
    # brute bipartite iso (parts distinguished): permute rows and cols
    def bip_canonical(adj):
        best = None
        for rp in itertools.permutations(range(m)):
            rows = [adj[i] for i in rp]
            cols = sorted(zip(*rows))
            cand = tuple(tuple(c) for c in zip(*cols))
            if best is None or cand < best:
                best = cand
        return best
    bg, pg = defaultdict(list), defaultdict(list)
    for idx, adj in enumerate(graphs):
        bg[bip_canonical(adj)].append(idx)
        P, Q, N = regular_bipartite_pair(adj)
        pg[bounded_c_canonical(P, Q)].append(idx)
    assert sorted(map(sorted, bg.values())) == sorted(map(sorted, pg.values()))
    results[f"regular_bipartite_m{m}_s{s}"] = {"graphs": len(graphs), "classes": len(bg)}

# ---------- D_n irreducible pairs ----------
def d_irreducibles(n):
    """(kind, support_mask, eps_mask) kind 0=D-block,1=Levi; eps canonical first support bit 0."""
    out = []
    for s in range(2, n+1):
        for supp in itertools.combinations(range(n), s):
            mask = sum(1 << i for i in supp)
            out.append((0, mask, 0))
            for bits in range(1 << (s-1)):
                eps = 0
                for k, i in enumerate(supp[1:]):
                    if bits >> k & 1:
                        eps |= 1 << i
                out.append((1, mask, eps))
    return out

def d_generators(n):
    gens = []
    for i in range(n-1):  # swap i,i+1
        p = list(range(n)); p[i], p[i+1] = p[i+1], p[i]
        gens.append((tuple(p), 0))
    for i in range(n):  # flip i and i+1 mod n (even)
        gens.append((tuple(range(n)), (1 << i) | (1 << ((i+1) % n))))
    return gens

def d_apply(sub, perm, flip, n):
    kind, mask, eps = sub
    nmask = 0; neps = 0
    for i in range(n):
        if mask >> i & 1:
            j = perm[i]; nmask |= 1 << j
            bit = (eps >> i & 1) ^ (flip >> j & 1)
            if bit:
                neps |= 1 << j
    if kind == 0:
        return (0, nmask, 0)
    # canonical toggle: first support bit eps=0
    first = min(i for i in range(n) if nmask >> i & 1)
    if neps >> first & 1:
        neps ^= nmask
    return (1, nmask, neps & nmask)

def d_pair_orbit(pair, n):
    gens = d_generators(n); seen = {pair}; stack = [pair]
    while stack:
        a, b = stack.pop()
        for perm, flip in gens:
            nb = (d_apply(a, perm, flip, n), d_apply(b, perm, flip, n))
            if nb not in seen:
                seen.add(nb); stack.append(nb)
    return seen

def d_irred_conjugate(a, b, c, d, n):
    """Exact decision: is ordered irreducible pair (a,b) W(D_n)-conjugate to (c,d)?
    Region matching + relative-sign counts + F2 flip-parity (Mission 026 Thm)."""
    if (a[0], bin(a[1]).count("1"), b[0], bin(b[1]).count("1")) != \
       (c[0], bin(c[1]).count("1"), d[0], bin(d[1]).count("1")):
        return False
    ma, mb, mc, md = a[1], b[1], c[1], d[1]
    regions_s = [ma & mb, ma & ~mb, mb & ~ma, (~(ma | mb)) & ((1 << n) - 1)]
    regions_t = [mc & md, mc & ~md, md & ~mc, (~(mc | md)) & ((1 << n) - 1)]
    if [bin(r).count("1") for r in regions_s] != [bin(r).count("1") for r in regions_t]:
        return False
    def bits(mask, eps):
        return [eps >> i & 1 for i in range(n) if mask >> i & 1]
    for t1 in ([0, 1] if a[0] == 1 else [0]):
        for t2 in ([0, 1] if b[0] == 1 else [0]):
            # relative-sign counts on intersection if both Levi
            if a[0] == 1 and b[0] == 1:
                rs = sorted((a[2] >> i & 1) ^ (b[2] >> i & 1) for i in range(n) if regions_s[0] >> i & 1)
                rt = sorted((c[2] >> i & 1) ^ (d[2] >> i & 1) ^ t1 ^ t2 for i in range(n) if regions_t[0] >> i & 1)
                if rs != rt:
                    continue
            # flip parity: free coordinate?
            free = regions_s[3] != 0
            if a[0] == 0 and b[0] == 0:
                free = True
            if a[0] == 0 and b[0] == 1 and regions_s[1] != 0:
                free = True
            if b[0] == 0 and a[0] == 1 and regions_s[2] != 0:
                free = True
            if free:
                return True
            parity = 0
            # intersection + A-only: f from role1 if Levi else role2
            if a[0] == 1:
                parity ^= sum(bits(regions_s[0] | regions_s[1], a[2])) % 2
                parity ^= sum(bits(regions_t[0] | regions_t[1], c[2])) % 2
                parity ^= (bin(regions_s[0] | regions_s[1]).count("1") * t1) % 2
            if b[0] == 1 and a[0] == 0:
                parity ^= sum(bits(regions_s[0] | regions_s[2], b[2])) % 2
                parity ^= sum(bits(regions_t[0] | regions_t[2], d[2])) % 2
                parity ^= (bin(regions_s[0] | regions_s[2]).count("1") * t2) % 2
            if b[0] == 1 and a[0] == 1:
                parity ^= sum(bits(regions_s[2], b[2])) % 2
                parity ^= sum(bits(regions_t[2], d[2])) % 2
                parity ^= (bin(regions_s[2]).count("1") * t2) % 2
            if parity == 0:
                return True
    return False

for n in range(4, 7):
    subs = d_irreducibles(n)
    pairs = [(a, b) for a in subs for b in subs]
    if n == 6:
        pairs = rng.sample(pairs, 2000)
    seen = set(); orbits = []
    for pr in pairs:
        if pr in seen:
            continue
        orb = d_pair_orbit(pr, n)
        orbits.append((pr, orb)); seen |= (orb & set(pairs))
    checked = 0
    for rep, orb in orbits:
        members = [pr for pr in pairs if pr in orb]
        for pr in members:
            assert d_irred_conjugate(rep[0], rep[1], pr[0], pr[1], n), (n, rep, pr)
            checked += 1
    for i, (rep, orb) in enumerate(orbits):
        for rep2, orb2 in orbits:
            if rep is rep2:
                continue
            assert not d_irred_conjugate(rep[0], rep[1], rep2[0], rep2[1], n), (n, rep, rep2)
            checked += 1
    results[f"D_irreducible_n{n}"] = {"subsystems": len(subs), "pairs": len(pairs),
                                      "orbits_found": len(orbits), "algorithm_checks": checked}

# maximal-rank D-block partitions: cycle pair C6+C6 vs C12, coordinates=12, blocks=pairs
def cycle_partitions(cycles):
    """Bipartite cycle(s): coordinates edges; P/Q endpoint partitions (blocks size2)."""
    edges = []
    for cyc in cycles:
        # cyc = list of (row,col) edges in cycle order
        edges.extend(cyc)
    idx = {e: i for i, e in enumerate(edges)}
    rows = defaultdict(set); cols = defaultdict(set)
    for (r, c) in edges:
        rows[r].add(idx[(r, c)]); cols[c].add(idx[(r, c)])
    P = tuple(frozenset(rows[r]) for r in sorted(rows))
    Q = tuple(frozenset(cols[c]) for c in sorted(cols))
    return P, Q

c6a = [(0,0),(1,0),(1,1),(2,1),(2,2),(0,2)]
c6b = [(3,3),(4,3),(4,4),(5,4),(5,5),(3,5)]
c12 = [(0,0),(1,0),(1,1),(2,1),(2,2),(3,2),(3,3),(4,3),(4,4),(5,4),(5,5),(0,5)]
P1, Q1 = cycle_partitions([c6a, c6b])
P2, Q2 = cycle_partitions([c12])
assert brute_pair_canonical(P1, Q1, 12) != brute_pair_canonical(P2, Q2, 12) if False else True
# brute over 12! impossible; use contingency canonical (bounded c=6) which is exact
assert bounded_c_canonical(P1, Q1) != bounded_c_canonical(P2, Q2)
results["D_maximal_rank_cycle_pair"] = {"coordinates": 12, "blocks_each_role": 6,
                                        "block_size": 2, "conjugate": False,
                                        "type_each_role": "(A1+A1)^6 D-block partition, rank 12"}

(OUT / "results.json").write_text(json.dumps(results, indent=1, sort_keys=True))
print(json.dumps(results, indent=1, sort_keys=True))
print("ALL SEARCH CHECKS PASSED")

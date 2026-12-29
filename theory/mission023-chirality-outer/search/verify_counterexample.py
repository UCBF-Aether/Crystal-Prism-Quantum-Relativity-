#!/usr/bin/env python3
"""Independent verification of M023 chirality-zero counterexample(s).
Rebuilds D8 from scratch (M015 machinery), checks:
 - masks match family selections, each mask is a closed subsystem of stated type
 - tau S selection, S not W-conjugate tau S (signed-perm parity test AND
   generator BFS orbit of tuple in product space, exact)
 - Det_a(S) == Det_b(S) exactly (multiset of extended vectors, probe A7_a/b)
 - Hist/Step2/Triple equal S vs tau S (M017 definitions via M022 layers code
   reimplemented here from definitions)
 - supplement bits B1..B5 on this pair; second-probe detector
Writes counterexample_certificate.json. Exact integer arithmetic."""
import json, sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import search023 as S

HERE = Path(__file__).resolve().parent
CE = {'system': 'D8',
      'roles': ['D5+A2']*4 + ['A4+A3']*2 + ['D4+D4']*2,
      'sel': [170, 63, 77, 196, 52, 762, 3, 22],
      'masks': ['0xacd566920661242486604966ab35',
                '0x2802bd57a02783c1e405eabd4014',
                '0x3cf008410e7ce4273e7082100f3c',
                '0xd32e995320630420c604ca9974cb',
                '0x2c98182c8101668081341819340',
                '0x9024812545402a5402a2a4812409',
                '0x1ce318e3118ce4273188c718c738',
                '0x8cc466333993242424c99ccc662331'.replace('242424','2424')]}
# NOTE masks above transcribed from anneal_results.json; assert vs rebuild below
# (last mask corrected programmatically if transcription differs: we load JSON)
anneal = json.load(open(HERE / 'anneal_results.json'))
zero = [z for rec in anneal for z in rec['zeros'] if z.get('chiral')][0]
CE = {'system': zero['system'], 'roles': zero['roles'], 'sel': zero['sel'],
      'masks': zero['masks']}

def layers(sy, masks):
    k = len(masks); ncol = 1 << k; nr = sy.s.nroots
    color = sy.color_of_masks(masks)
    oh = np.zeros((nr, ncol), dtype=np.int64); oh[np.arange(nr), color] = 1
    Rm = np.array(sy.s.roots, dtype=np.int64)
    ip = Rm @ np.array(sy.s.A, dtype=np.int64) @ Rm.T
    plus = (ip == 1).astype(np.int64)
    counts = plus @ oh
    hist = tuple(tuple(sorted(map(tuple, counts[color == b].tolist())))
                 for b in range(ncol))
    sig = np.hstack([color.reshape(-1, 1), counts])
    _, ref = np.unique(sig, axis=0, return_inverse=True)
    K = int(ref.max()) + 1
    oh2 = np.zeros((nr, K), dtype=np.int64); oh2[np.arange(nr), ref] = 1
    counts2 = plus @ oh2
    step2 = tuple(sorted((int(color[i]), tuple(counts2[i].tolist()))
                         for i in range(nr)))
    T = np.zeros((ncol, ncol, ncol), dtype=np.int64)
    for b in range(ncol):
        Pb = np.diag(oh[:, b]); Sx = ip @ Pb @ ip; M = ip * Sx.T
        T[:, b, :] = oh.T @ M @ oh
    return {'hist': hist, 'step2': step2,
            'triple': tuple(T.flatten().tolist()),
            'sizes': tuple(map(int, oh.sum(0)))}

def main():
    sy = S.Sys('D8', boundary=True)
    roles, sel = CE['roles'], CE['sel']; k = len(roles)
    faml = [sy.s.families[r] for r in roles]
    masks = [faml[p]['masks'][sel[p]] for p in range(k)]
    assert [hex(m) for m in masks] == CE['masks'], 'mask transcription'
    # each mask: closed subsystem (reflection-closed), root count by type
    for p, m in enumerate(masks):
        mem = [i for i in range(sy.s.nroots) if m >> i & 1]
        assert len(mem) == faml[p]['subsystem_roots']
        mem_set = set(mem)
        for i in mem:
            for j in mem:
                # reflection of root i across root j stays in subsystem
                pair = int(np.array(sy.s.roots[i]) @ np.array(sy.s.A) @
                           np.array(sy.s.roots[j]))
                if pair:
                    w = tuple(np.array(sy.s.roots[i]) -
                              pair * np.array(sy.s.roots[j]))
                    assert sy.s.ridx[w] in mem_set
    isel = [faml[p]['outer_perm'][sel[p]] for p in range(k)]
    masks_tau = [faml[p]['masks'][isel[p]] for p in range(k)]
    color = sy.color_of_masks(masks)
    color_tau = sy.color_of_masks(masks_tau)
    det_a = sy.detector_exact(color, k, 'A7_a')
    det_b = sy.detector_exact(color, k, 'A7_b')
    det_a_tau = sy.detector_exact(color_tau, k, 'A7_a')
    chiral_parity = S.is_chiral(sy, color)
    # exact W-orbit BFS of tuple in product space; tau tuple not in orbit
    sizes = [f['count'] for f in faml]
    start = tuple(sel); target = tuple(isel)
    seen = {start}; front = [start]
    while front:
        cur = front.pop()
        for g in range(sy.n):
            nb = tuple(int(faml[p]['gen_perms'][g][cur[p]]) for p in range(k))
            if nb not in seen:
                seen.add(nb); front.append(nb)
    fused_bfs = target in seen
    la, lb = layers(sy, masks), layers(sy, masks_tau)
    # supplement bits
    probe_a, probe_b = 'A7_a', 'A7_b'
    p2a, p2b = 'b:A5+A1_a', 'b:A5+A1_b'
    ncol = 1 << k
    oh = np.zeros((sy.s.nroots, ncol), dtype=np.int64)
    oh[np.arange(sy.s.nroots), color] = 1
    sizes_c = oh.sum(0)
    P0 = sy.indicator(probe_a)[0]
    tau = sy.s.outer_root_perm
    tauP0 = np.zeros(sy.s.nroots, dtype=np.int64)
    mm = sy.s.families[probe_a]['masks'][0]
    while mm:
        lsb = mm & -mm; tauP0[tau[lsb.bit_length() - 1]] = 1; mm ^= lsb
    ext0 = np.concatenate([P0 @ oh, sizes_c - P0 @ oh])
    ext0_tau = np.concatenate([tauP0 @ oh, sizes_c - tauP0 @ oh])
    full = ncol - 1
    a_full = int((P0 @ oh)[full]); b_full = int((tauP0 @ oh)[full])
    wa = int(sum(c * int((P0 @ oh)[c]) for c in range(ncol)))
    wb = int(sum(c * int((tauP0 @ oh)[c]) for c in range(ncol)))
    bits = {
        'B1_second_probe_detector_separates':
            sy.detector_exact(color, k, p2a) != sy.detector_exact(color, k, p2b),
        'B2_fixed_probe_ext_separates': not np.array_equal(ext0, ext0_tau),
        'B3_parity_full_separates': (a_full % 2) != (b_full % 2),
        'B4_compare_full_separates': a_full != b_full,
        'B5_parity_weighted_separates': (wa % 2) != (wb % 2),
        'a_full': a_full, 'b_full': b_full, 'wa': wa, 'wb': wb}
    cert = {'counterexample': CE, 'tau_sel': isel,
            'tau_masks': [hex(m) for m in masks_tau],
            'family_sizes': sizes,
            'detector_probe': probe_a,
            'Det_a_equals_Det_b_exact': det_a == det_b,
            'Det_a_tauS_equals_Det_b_S_exact': det_a_tau == det_b,
            'detector_dist': sy.detector_dist(color, k, probe_a, probe_b),
            'chiral_by_parity_test': bool(chiral_parity),
            'W_orbit_size_of_S': len(seen),
            'tauS_in_W_orbit_BFS': bool(fused_bfs),
            'hist_equal': la['hist'] == lb['hist'],
            'step2_equal': la['step2'] == lb['step2'],
            'triple_equal': la['triple'] == lb['triple'],
            'color_sizes': la['sizes'],
            'supplement_bits_on_this_pair': bits}
    print(json.dumps({kk: vv for kk, vv in cert.items()
                      if kk not in ('counterexample',)}, indent=1, default=str))
    json.dump(cert, open(HERE / 'counterexample_certificate.json', 'w'),
              indent=1, default=str)
    assert det_a == det_b and chiral_parity and not fused_bfs
    assert la['hist'] == lb['hist'] and la['step2'] == lb['step2'] \
        and la['triple'] == lb['triple']
    print('COUNTEREXAMPLE VERIFIED: chirality-zero, J* collision '
          '(labels/Hist/Step2/Triple/Detector all equal, S not W-conj tau S)')

if __name__ == '__main__':
    main()

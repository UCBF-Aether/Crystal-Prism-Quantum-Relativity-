#!/usr/bin/env python3
"""Stage 3 driver: run C annealer k=5,6,7, exact-verify best pairs
(Hist distance ordered pairs, margins, half coords, translate,
Step2/Triple if Hist-equal). Checkpoint stage3_anneal.json/.log.
Caps: k5 steps=400k restarts=6/target, k6 250k x6, k7 120k x6;
3 target types each (all_half, exactly1_half, kminus1_half),
modes alternate double_swap / swap_penalty. Seed fixed.
"""
import json, subprocess, time
from pathlib import Path
import core020 as D
import core019 as C

HERE = Path(__file__).resolve().parent
res = {'stage': 3, 'seed': 609003, 'runs': [], 'caps': {}}
logf = open(HERE / 'stage3_anneal.log', 'w')
def log(m):
    print(m, flush=True); logf.write(m + '\n'); logf.flush()
def ckpt():
    json.dump(res, open(HERE / 'stage3_anneal.json', 'w'), indent=1, default=str)

def support_to_x(supp, k):
    x = [0] * (1 << k)
    for a in supp:
        x[a] = 1
    return x

def main():
    subprocess.run(['gcc', '-O3', '-march=native', str(HERE / 'stage3_anneal.c'),
                    '-o', str(HERE / 'stage3_anneal'), '-lm'], check=True)
    plan = [(5, 400000, 6), (6, 250000, 6), (7, 120000, 6)]
    for k, steps, restarts in plan:
        res['caps'][f'k{k}'] = {'steps_per_run': steps,
                                'restarts_per_target': restarts,
                                'targets': 3}
        t0 = time.time()
        out = subprocess.run([str(HERE / 'stage3_anneal'), str(k), str(steps),
                              str(restarts), str(res['seed'] + k)],
                             check=True, capture_output=True, text=True)
        for line in out.stdout.strip().splitlines():
            run = json.loads(line)
            x = support_to_x(run['x_support'], k)
            y = support_to_x(run['y_best_support'], k)
            rec = D.check_pair(x, y, k)
            run['exact'] = {
                'hist_dist_ordered': rec['hist_dist'],
                'hist_equal': rec['hist_equal'],
                'translate_equivalent': rec['translate_equivalent'],
                'collision': rec['collision'],
                'x_margins': rec['x_margins'],
                'y_margins': rec['y_rep_margins'],
                'half_coords': D.half_coords(x, k),
            }
            if rec['hist_equal']:
                run['exact']['layers'] = rec.get('layers')
                run['exact']['check_pair'] = rec
            y2 = support_to_x(run['y_best_smooth_support'], k)
            rec2 = D.check_pair(x, y2, k)
            run['exact_best_smooth'] = {
                'hist_dist_ordered': rec2['hist_dist'],
                'hist_equal': rec2['hist_equal'],
                'translate_equivalent': rec2['translate_equivalent'],
                'collision': rec2['collision'],
                'y_margins': rec2['y_rep_margins'],
            }
            if rec2['hist_equal']:
                run['exact_best_smooth']['layers'] = rec2.get('layers')
                run['exact_best_smooth']['check_pair'] = rec2
            res['runs'].append(run)
            log(f"k={k} {run['target']} {run['mode']} r{run['restart']} "
                f"N={run['N']} alpha={run['alpha_x']} sketch "
                f"{run['init_sketch_dist']}->{run['best_sketch_dist']} "
                f"exact_hist_dist={rec['hist_dist']} "
                f"best_smooth={run['best_smooth']} "
                f"exact_hist_dist_smooth={rec2['hist_dist']} "
                f"translate={rec['translate_equivalent']}/"
                f"{rec2['translate_equivalent']} "
                f"collision={rec['collision'] or rec2['collision']}")
        ckpt()
        log(f"k={k} done {round(time.time()-t0,1)}s")
    best = min(res['runs'], key=lambda r: r['exact']['hist_dist_ordered'])
    res['best_run'] = {kk: best[kk] for kk in
                       ('k', 'target', 'mode', 'restart', 'N', 'alpha_x',
                        'best_sketch_dist')}
    res['best_run']['exact'] = best['exact']
    res['collisions'] = [r for r in res['runs']
                         if r['exact']['collision']
                         or r['exact_best_smooth']['collision']]
    ckpt()
    log(f"STAGE3 DONE runs={len(res['runs'])} collisions="
        f"{len(res['collisions'])} best_exact_dist="
        f"{best['exact']['hist_dist_ordered']} at k={best['k']} "
        f"{best['target']}")

if __name__ == '__main__':
    main()

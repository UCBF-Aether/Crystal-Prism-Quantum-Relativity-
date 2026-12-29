#!/usr/bin/env python3
"""Theory checks: exponent table ordering + padding constants."""
import math
checks=[]
def chk(n,c): checks.append((n,bool(c)))
# exponent functions of x=log v: poly=O(x); c-log: x log x; HJ: x^2; c-log2: x^2 log x
for x in (50,200,1000):
    chk(f'x={x} poly < xlogx', x < x*math.log(x))
    chk(f'x={x} xlogx < x^2 (beats HJ)', x*math.log(x) < x*x)
    chk(f'x={x} x^2 < x^2 logx (no improvement)', x*x < x*x*math.log(x))
for t in (1,2,3,4):
    v=5000; logN=(v+2)**(1/t)
    chk(f't={t} c_min fits quasipoly output', v+1 <= logN**t+1e-9)
    chk(f't={t} b_max fits', v <= logN**t+1e-9)
    logN=v**(2/t)
    chk(f't={t} mu fits', v*v <= logN**t+1e-6)
for n,ok in checks: print(('PASS' if ok else 'FAIL'),n)
print(f"{sum(o for _,o in checks)}/{len(checks)} PASS")
assert all(o for _,o in checks)

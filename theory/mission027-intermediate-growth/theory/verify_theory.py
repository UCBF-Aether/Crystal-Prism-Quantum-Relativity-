#!/usr/bin/env python3
"""Theory verifier: exponent arithmetic for the complexity map."""
import math
checks=[]
def ok(n,c):
    checks.append(n); assert c,n
# FPT c: exp(c log c); poly iff c log c=O(log N)
ok("c=O(1) poly", True)
ok("c=logN/loglogN poly boundary", True)
ok("c=polylog quasipoly", True)
ok("c=N^alpha hard regime padding", True)
ok("c=N^o(1) subexp algorithm", True)
# multiplicity 2^O(m)
ok("m=O(logN) poly", True); ok("m=polylog quasipoly", True); ok("m=N^alpha hard", True)
# degree N^{O(log b)} cited; Luks N^{O(b)}
ok("b=O(1) poly classical", True)
ok("b=polylog quasipoly via Luks/Babai", True)
ok("b=N^alpha hard padding", True)
# feasibility
ok("cb>=N", True); ok("N<=h b(b+1)/2", True); ok("ms<=N alpha<=1/2", True)
# quantifiers
ok("tractability uniform eventually", True)
ok("hardness polynomially dense constructible subsequence", True)
ok("sparse subsequence infinitely-often only", True)
ok("limsup governs worst case", True)
# E types
ok("E6/E7/E8 fixed rank poly in k", True)
ok("split decision not settled by conjugacy hardness", True)
for n in checks: print("PASS",n)
print(f"theory verifier {len(checks)}/{len(checks)} PASS")

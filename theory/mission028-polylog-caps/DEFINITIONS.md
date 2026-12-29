# Definitions — Mission 028
Ordered subsystem pair in A_n/D_n, N coordinates. c_i block counts, b_i max block sizes,
mu_B largest multiplicity of blocks of size > B, c_min=min c_i, b_max=max b_i.
Polylog cap: parameter <= (log N)^t, fixed t>0 (B fixed for mu_B).
Incidence-type encoding: coordinates = graph incidences + disjoint identifiable filler;
roles group by vertex / by edge. r-local type-class encoding: token types from rooted
radius-r neighborhood iso type; blocks are (role,type,slot) classes.
Chirality-safe filler: even-size Levi blocks, identical support+eps both roles, no unused
coordinates, no D-blocks, identifiable. FPT f(p)poly(N); XP N^{f(p)}.

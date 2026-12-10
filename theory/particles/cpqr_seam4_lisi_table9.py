# CPQR — SEAM 4: Lisi Table 9 decoded (arXiv:0711.0770, .tex source)
# =====================================================================
# Source: lisi_src/AESToE.tex, Table 9 (label e8tmedium), lines ~1088-1160.
# The HTML alttext truncates some patterns with "..."; the .tex has them
# in full. Columns: (1/2i)w_T^3, (1/2)w_S^3, U^3, V^3, w, x, y, z | F4 | G2 | #
# Coordinate patterns: "+-1" = both signs; "+-1/2 ... even#" = the four
# (+-1/2) coords with an EVEN number of minus signs (8 combos);
# "odd#" = odd number of minus signs (8 combos); "(+-1/2) two>0" =
# the three (x,y,z) with two coordinates > 0 (3 combos, the 3 of su(3));
# "one>0" = one coordinate > 0 (3 combos, the 3-bar). Counts sum to 240.
# NOTE: these raw coordinates are Cartan-generator quantum numbers in a
# NON-orthonormal basis (the Killing form is not the identity here), so
# they are NOT vectors in R^8 with the standard dot product. Do NOT
# verify "length^2 = 2" by summing squares, and do NOT apply the
# raw->Cartan rotation matrix to them expecting Table 1's (g^3,g^8)
# eigenvalues directly — there is a sqrt(2) normalization subtlety
# between matrix components and generator eigenvalues (see below).
# The alignment to OUR standard roots needs the generator normalization
# resolved first (paper eqs 6, 12), then the F4/G2 split.

MULTIPLETS = [
    # (label, c1, c2, c3, c4, c5=w, c6=x, c7=y, c8=z, F4, G2, count)
    ("omega_L, omega_R (graviweak)", "+-1", "+-1", "0", "0", "0", "0", "0", "0", "D2_G", "1", 4),
    ("W+-, B1+- (electroweak)", "0", "0", "+-1", "+-1", "0", "0", "0", "0", "D2_ew", "1", 4),
    ("e phi (frame-Higgs)", "+-1", "+-1", "+-1", "+-1", "0", "0", "0", "0", "4x4", "1", 16),
    ("nu_eL, e_L, nu_eR, e_R", "+-1/2 even#", "+-1/2 even#", "+-1/2 even#", "+-1/2 even#", "-1/2", "-1/2", "-1/2", "-1/2", "8_S+", "l", 8),
    ("anti-nu_eL, anti-e_L, anti-nu_eR, anti-e_R", "+-1/2 even#", "+-1/2 even#", "+-1/2 even#", "+-1/2 even#", "+1/2", "+1/2", "+1/2", "+1/2", "8_S+", "l-bar", 8),
    ("u_L, d_L, u_R, d_R", "+-1/2 even#", "+-1/2 even#", "+-1/2 even#", "+-1/2 even#", "-1/2", "+-1/2 two>0", "+-1/2 two>0", "+-1/2 two>0", "8_S+", "q_I", 24),
    ("anti-u_L, anti-d_L, anti-u_R, anti-d_R", "+-1/2 even#", "+-1/2 even#", "+-1/2 even#", "+-1/2 even#", "+1/2", "+-1/2 one>0", "+-1/2 one>0", "+-1/2 one>0", "8_S+", "q_I-bar", 24),
    ("nu_muL, mu_L, nu_muR, mu_R", "+-1/2 odd#", "+-1/2 odd#", "+-1/2 odd#", "+-1/2 odd#", "-1/2", "+1/2", "+1/2", "+1/2", "8_S-", "l", 8),
    ("anti-nu_muL, anti-mu_L, anti-nu_muR, anti-mu_R", "+-1/2 odd#", "+-1/2 odd#", "+-1/2 odd#", "+-1/2 odd#", "+1/2", "-1/2", "-1/2", "-1/2", "8_S-", "l-bar", 8),
    ("c_L, s_L, c_R, s_R", "+-1/2 odd#", "+-1/2 odd#", "+-1/2 odd#", "+-1/2 odd#", "+1/2", "+-1/2 two>0", "+-1/2 two>0", "+-1/2 two>0", "8_S-", "q_I", 24),
    ("anti-c_L, anti-s_L, anti-c_R, anti-s_R", "+-1/2 odd#", "+-1/2 odd#", "+-1/2 odd#", "+-1/2 odd#", "-1/2", "+-1/2 one>0", "+-1/2 one>0", "+-1/2 one>0", "8_S-", "q_I-bar", 24),
    ("nu_tauL, tau_L, nu_tauR, tau_R", "+-1", "+-1", "+-1", "+-1", "+1", "0", "0", "0", "8_V", "1", 8),
    ("anti-nu_tauL, anti-tau_L, anti-nu_tauR, anti-tau_R", "+-1", "+-1", "+-1", "+-1", "-1", "0", "0", "0", "8_V", "1", 8),
    ("t_L, b_L, t_R, b_R", "+-1", "+-1", "+-1", "+-1", "0", "-1", "0", "0", "8_V", "q_II", 24),
    ("anti-t_L, anti-b_L, anti-t_R, anti-b_R", "+-1", "+-1", "+-1", "+-1", "0", "+1", "0", "0", "8_V", "q_II-bar", 24),
    ("g (gluons)", "0", "0", "0", "0", "0", "su(3) roots (1,-1,0) perms", "su(3) roots", "su(3) roots", "1", "A2", 6),
    ("x1 Phi (new)", "0", "0", "0", "0", "-1", "+-1", "+-1", "+-1", "1", "q_II", 6),
    ("x2 Phi (new)", "0", "0", "0", "0", "+1", "+-1", "+-1", "+-1", "1", "q_II", 6),
    ("x3 Phi (new)", "0", "0", "0", "0", "0", "+-(1,1)", "+-(1,1)", "+-(1,1)", "1", "q_III", 6),
]

TOTAL = sum(m[-1] for m in MULTIPLETS)
assert TOTAL == 240, TOTAL

# The 4+4 split, visible directly in the patterns:
#  - Graviweak (F4/so(7,1)) multiplets have w=x=y=z=0 (rows 1-3 above).
#  - The gluons (row 16) have the first four coords 0 (pure su(3)).
#  - The new fields w (u(1)) and x Phi (3x(3+3bar)) are Lisi's own
#    admission of extra structure beyond the Standard Model.
#  - Triality: 8_S+ (gen 1), 8_S- (gen 2), 8_V (gen 3). Lisi's own words:
#    "the least understood aspect of this theory" — 2nd/3rd generations
#    have correct spins/charges ONLY as triality equivalents.

# NORMALIZATION SUBTLETY (blocks a naive alignment):
# Applying the paper's raw->Cartan rotation matrix to the gluon (x,y,z)
# = (1,-1,0) gives (g^3,g^8) = (-sqrt(2), 0), but Table 1 lists the
# gluon (g^3,g^8) as (-1, 0). The matrix gives COMPONENTS in the Cartan
# basis; Table 1 gives EIGENVALUES of the generators T3, T8, whose
# Killing norm is 1/2, not 1 — hence the sqrt(2). The alignment must
# resolve this (read eqs 6, 12 for the generator definitions) before
# the shell-grouping test can run. Do not force it with a fudge factor.

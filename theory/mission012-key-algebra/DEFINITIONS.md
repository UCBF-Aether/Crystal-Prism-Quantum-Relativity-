# Definitions

Ordered admissible quadruple (a,d,e,x): a A8 (960), d D8 (135), e E6
centralizer (1,120), x A8/D8/E6. Roles fixed, never permuted.
Root color b in 0..15: bits membership in (a,d,e,x), bit values 1,2,4,8.
n(r,c)=#{s: color(s)=c, <r,s>=1}. E_b=sum_{r:color=b} sum_c n(r,c)^2.
Key K=(E_0,...,E_7), colors outside x; inner sum still over all 16 colors.
A=A_+ relation matrix <r,s>=1; P_b diagonal color projection;
D=sum_c P_c J P_c block all-ones matrix of color equivalence.

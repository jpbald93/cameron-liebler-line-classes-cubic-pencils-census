# Census of cubic pencils (session of 26 Dec, option 1)
Question: for which cubic polynomials f(s,r) over F_q (q not 1 mod 3) is N_U = #{(s,r,l): f(s,r) = U(l)} two-valued over irreducible cubics U?
Equivalences used: affine maps of (s,r); f -> y0*f (shift); field automorphisms.  NOT f -> f + const.
Five-source search (26 Dec): OpenAlex (62 hits for "Cameron-Liebler line classes classification cyclic group orbits", 25 read: none on cubic pencils or on a
 classification for the cyclic group q^2+q+1); arXiv (2 queries: known papers; cubic-surface statistics papers, none on f(x,y)=g(z) two-valued);
 GitHub: only jpbald93 repos (NEW since 24 Dec: norm-subgroups v1.0.0; parameter-half "(q^2-1)/2: uniqueness under the prescribed group, full stabiliser"
 released 26 Dec); Mathlib d7415179: no file; Zenodo: 15 records for "Cameron-Liebler" (was 13), newest = norm-subgroups paper (26 Dec), all Bald.
 => nothing found on the classification of cubic pencils.
cls.c census (two-valued cubic pencils, all coefficients, normal forms by cubic-form type 1..5):
 q=11: 450 pencils, ONE class pair (48 / 72) [coincidence (q+1)(q-3)/2 = (q+1)^2/3], D/q in {1,2,3}.
 q=17: F (16 pencils, type 3); second kind (96 type 1 + 96 type 2, D/q in {1,2}); FIRST KIND L_z from 16 type-2 pencils with D = q (e.g. s^3+3sr^2+10r). Sporadic.
 q=23: exactly E (66 type 1 + 22 type 2, D=2q) and F (22 type 3, D=3q) and complements.  q=29: same (84+28; 28); the two x=420 classes are complements.
 q=32: F (31), L_ss (93 type 1 + 31 type 2), L_2 (types 4, 5: 30752 + 984064 normal forms), complements.  q=47: E (138+46), F (46).
 Normal-form counts: E pencil appears 3x in type 1 (choice of the root), twist once in type 2; F once per shift.
DUALITY (dualcomp.py): dual of Thm 1.1 class = Omega-complement of shift by -27 for q = 5, 17, 29, 41 (q = 1 mod 4); shift by -27 for q = 11.
 PROOF (smooth case): quartic P_v(t) = v^2 d^2 t^4 + 12 v t^3 + 6 v a1 t^2 + 4 v a2 t - 3 (v = leading coeff, d^2 = a1^2 - 4 a2); t' = a2/(3t) maps roots of P_v
 to roots of P_v' iff v v' = -27/Delta^2; dual cubic has v = 1/(u3 Delta^2) => v' = -27 u3.  v d^2 t + 3 = (B-3A)^2/(A(1-A)) => criterion' = eta(3) criterion,
 eta(3) = -eta(-1).  Char 3: same with 3 -> c0: shift -c0^3, sign eta(c0) = -eta(-1); k odd, c0 = 1: self-dual exactly.
 => Remark 8.4 of cubic paper v5 ("no pencil for the dual at q = 29") is WRONG in spirit: dual = complement of the -27 shift = twisted pencil.  Fix in v6.
FINAL census (all types): clean (only E, twist, F; q=32: + L_2 types 4,5 and L_ss) for q = 23, 27, 29, 32, 41, 47, 53, 59.
 q=27 type 5 (27^6 normal forms) took ~30 min CPU: 0 two-valued.  q=59: 290 = 5*58.
 Validation: cls_full (no translation reduction) q = 5, 8, 11: same class sets.
 First kind: from cubic pencils at q = 5, 9, 17 (q=17: s(s^2+3r^2) + b r, b non-square, values q^2, q^2+q), NOT at q = 29, 41, 53.
 Not done: monodromy proof; sorting the 10^6 type 4/5 normal forms at q = 32 into affine classes; second implementation.
Written: paper/census.tex (5 pp.).  Cubic paper -> Draft v6 (Proposition 8.4 duals in odd characteristic; dualid.py, dualcomp.py).

# Pencils of plane cubics and Cameron-Liebler line classes: a census for q <= 59 - supplement

Draft v1, 26 December 2026.  Paper: `paper/census.pdf` (source `paper/census.tex`).

## What was computed
For q = 5, 8, 9, 11, 17, 23, 27, 29, 32, 41, 47, 53, 59 (all prime powers q <= 59 with q not 1 mod 3, q >= 5): every cubic polynomial
f(s,r) over F_q, in the normal forms of Lemma 2.1 of the paper, was tested for the property that
N_U = #{(s,r,l): f(s,r) = U(l)} takes exactly two values over the cubics U without a root in F_q.
Result (Theorem 1.2): for q >= 23 the two-valued polynomials are exactly the known pencils (line times conic with an Eckardt point and
its twist; the norm pencil; for q = 32 the ordinary and the supersingular pencil).  For q <= 17 there are more (Theorem 1.3).
The statement for all q >= 23 is a conjecture (Conjecture 1.4); nothing is proved beyond the reduction to normal forms.

## Files
| file | content |
| --- | --- |
| `cls.c` | the census program: `cls p k [types]` (types = digits 1..5).  One line `T ...` per two-valued polynomial: type, f2 coefficients (s^2, sr, r^2), a b d, the two values with multiplicities, R(0), hashes of the canonical weights of the class and of its complement, number of shifts, integrality flag |
| `cluster.py` | groups the output into classes; computes the parameters |
| `census_summary.txt` | the summary for all thirteen q (totals, counts by type, classes) |
| `outputs/out_PK.txt` | full outputs (P = p, K = k: `out_51` is q = 5, `out_23` is q = 8, `out_33` is q = 27, ...).  For q = 32 only the lines of types 1-3 are kept (`out_25_types123.txt`); types 4 and 5 give 1 014 816 lines, which `./cls 2 5` regenerates |
| `run_census.sh` | repeats q = 5, 8, 9, 11, 17, 23 and compares with the summary; prints `CENSUS CHECK: PASS` |
| `NOTES.md` | working notes of the session, including what did not work |
| `SHA256SUMS` | checksums |

## Checks made
Full enumeration without the translation reduction for q = 5, 8, 11: same classes.  Parameters and numbers of shifts agree with the
census of classes in the norm-subgroups preprint (obtained differently).  The known pencils are found with the gaps proved for them.
Not done: an independent implementation; any proof of completeness for q > 59.

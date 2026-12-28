# LAYER14 — restatement audit (statement by statement, against the source)

Text audited: `PAPER.md` sha256 `f06748f1da7d34708492a12c62eb80d27a1c37c4e66efa2c59bf43c2c7d66ce3`
(frozen revision r1, house format of the author's Draft v1 of 26 December 2026). Sources read: the
author's Draft v1 (`cl-cubic-pencils-census-paper.pdf`, sha256 `c716ccd7…`), the author's supplement
(`cl-cubic-pencils-census.zip`, `cls.c`, `cluster.py`, `outputs/`, `census_summary.txt`, `README.md`,
`NOTES.md`), the full text of [B26e] (AFM/PaperNormGeneral/PAPER.md, Table 2, Thm 1.7) and [B26f]
(AFM/PaperCLCubic/PAPER.md Draft v6, Prop 8.4, Rem 8.5, Thms 1.1, 1.4, 1.5, 1.7, 1.8), and the
deposited check records (`REPRO.md`, `NUMBERS.md`, `records/repro/independent/*`). Recompute, not
trust: every count below was recomputed with `check_numbers.py` (`ALL_OK`), `indep_cls.c`,
`indep_geom.py`, `indep_pencils.py`; the arithmetic was re-derived by hand where markdown permits.

Method: for each numbered statement, **S** = what the source establishes (from the source side),
**C** = comparison with the printed sentence (identical / narrower / wider / difference).

| # | statement | S (source) | C (comparison) |
|---|---|---|---|
| 1 | eq. (1): CL criterion, $\mathbf 1_{\mathcal L}(\ell)=\sum_{Q\in\ell}c(Q)$, total $x$ | [B26f, Lemma 2.1]: a function $c$ on the points whose line sums lie in $\{0,1\}$ has $\{c(\ell)=1\}$ a CL line class with parameter $\sum_Q c(Q)$; equivalences [CL82; P91; B26f, §2] | identical; cited, not claimed (gate row C2 EXISTS-FULL) |
| 2 | definitions: $R_f$, $N_U(f)$, two-valued (exactly two values $v_1<v_2$), one-valued, $\Omega$, $U_\ell$ | the program's definitions (`cls.c`: $R$ over $F^2$, $N=\Sigma_\lambda R(U(\lambda))$ over the reduced list of cubics; two-valued = exactly two values, `cnt2`, one-valued = constant, `cnt1`); the model of [B26f] | identical; the program's reduced list is a covering list, the paper states Lemma 2.2 as the covering statement (duplicates harmless) |
| 3 | **Proposition 1.1** | prose proof in the paper (6 lines); checked on all lines of PG(3,q) at q=5,8,9,11,17 by `indep_geom.py`: line sums in {0,qD}, class = {N=v1}, count = x(q²+q+1), complement = {N=v2} with parameter q²−1−x, lines through P sum 0, invariance under a norm-1 generator | identical to Draft v1 (notation only); proof re-derived by hand: Σ_{v≠0}R_f(Nv)=(q²+q+1)(q²−R_f(0)), c(P)=((q²−R_f(0))−(q−1)v₂/q)/D, total = ((q²−1)v₂−q³(q+1)+(q²+q)R_f(0))/D = formula ✓ |
| 4 | known examples (E), (F), (E₂) | [B26f] Thm 1.1 (q≡5 mod 6: line times conic, parameter (q²−1)/2 or (q+1)(q−3)/2, values q²−2q, q²), Thm 1.4 (char 3, g=s³+c₀s, −c₀ non-square), Thm 1.7 (norm pencil, x=(q+1)²/3, values q²−2q, q²+q), Thm 1.5 ((q+1)(q−2)/2, ordinary r(s²+s+r)), Thm 1.8 (supersingular s(r²+sr+1)); Rem 8.5 (twist = complement in Ω) | identical; reconstructed and matched at q=5,8,9,11,17,23,29,32 (`indep_pencils.py`): values and canonical classes equal |
| 5 | **Theorem 1.2** | the computation: `outputs/out_*.txt` + `census_summary.txt`; reproduced byte-identically on two machines; independent re-implementation agrees on all 13 q; `check_numbers.py`: the three bullets verified: q odd: 3n T1 (E) class, x=(q+1)(q−3)/2 or (q²−1)/2, n T2 twist, D/q=2; q≡2 mod 3: n T3, x=(q+1)²/3, D/q=3; q=32: 93 T1 / 31 T2 supersingular and its complement, 30752 T4 + 984064 T5 ordinary and its complement, 31 T3, D/q=2,3; n=q−1 except n=13 at q=27 | statement clarified vs Draft v1 (the Draft's compressed "for a class with n shifts there are 3n … and n …" is here split into class (E): 3n T1 and twist: n T2; the q=32 clause split); every clause verified; the Draft's bracketed Table 1 counts are totals over the complementary pair, said so in the caption |
| 6 | **Table 1** | `outputs/` and `census_summary.txt`; `check_numbers.py` reproduces all 13 rows and all 5-type lines (polynomials, two-valued, classes by parameter and shifts, bracketed type counts) | identical to Draft v1 numbers; caption clarified (brackets = totals over the pair) |
| 7 | **Theorem 1.3** | [B26e] Table 2 rows q=5,8,9,11,17 (class lists: q=5 x=12 L_z; q=8 x=27; q=9 x=40 L_z; q=11 x=48; q=17 x=108, x=144 orbits 4 and 16); the computation: q=17 first kind = 8 T2 normal forms, values (289,306), x=144, 4 shifts (`indep_geom.py` q17fk: the eight polynomials s(s²+3r²)+br, b non-square, all (289,306)); (E) class: 48 T1 + 16 T2 with D=34 and 32 T2 with D=17 (`check_numbers.py`: q17_E_split, q17_first_kind_8); q=8,11 parameter coincidences (q+1)²/3=(q+1)(q−2)/2 at 8? 27=27 ✓; =(q+1)(q−3)/2 at 11: 48=48 ✓ | identical to Draft v1; all clauses verified; the class-level statements are [B26e]'s (gate EXISTS-PARTIAL) |
| 8 | **Conjecture 1.4** | no source; new statement | Draft v1's even-q clause ("the polynomials with the counts of the two pencils") rewritten at class level and the polynomial-level even-q case said to be open at q=32 (Remark 1.6); for q odd and q≡2 mod 3 identical to Draft; not proved (stated as conjecture) |
| 9 | **Remark 1.5** | [B26e] Thm 1.7, Table 2: q=5,9 only L_z; q=17 x=144 orbits 4 (L_z), 16 (second kind); q=29,41,53 x=(q²−1)/2 base 60,84,108 = 4 + 28↔28 / 40↔40 / 52↔52; [B26f] Prop 8.4 (checked for all lines at q=5,11,17,23,29,41,53,9,27), Rem 8.5 (complement = twist; at q=17 complement is a shift of L); the census: L_z absent at 29,41,53 (not in Table 1), present at 5,9,17; hash equalities at q=17; direct shift check (q=5: y=4, q=9: y=5, q=17: y=16 for (E), y=2 for L_z); complement of (E) at q=29,41,53 is the other x=420/840/1404 class | Draft v1's sentence on q≡1 (mod 4) (false at q=17, no two-class instance at q=5,9) replaced by the three-case statement; all claims verified; the "for all lines when q≤29" phrase updated to the q-list of [B26f] Prop 8.4 |
| 10 | **Remark 1.6** | the computation q=32: `./cls 2 5 45` → 30752 T4, 984064 T5 (1,014,816 T lines, sha `b6b340ea…`, two machines), by-type split T4 15376 + T5 492032 in each orientation; T1 93, T2 31, T3 31; [B26e] q=32 two x=495 classes; [B26f] Thm 1.5 (ordinary), Thm 1.8 (supersingular), Thm 1.7 (norm); `indep_pencils.py`: ordinary = T4/T5 class, supersingular = T1 class | identical to Draft v1; clauses verified |
| 11 | **Lemma 2.1** | elementary proof: PGL₂(q) is sharply 3-transitive on P¹(F) → transitive on triples of each Galois type (three rational; one rational + one irreducible quadratic; irreducible cubic); repeated root → T4, T5; translation changes f₂ by a′∂_s f₃ + b′∂_r f₃; complement dims: 1 except T4 char 2 (2), T5 char≠3 (2), T5 char 3 (3) | identical to Draft v1; dimensions checked against the tested counts per type (q=5: 1,1,1,1,2; q=27: 1,1,1,1,3; q=32: 1,1,1,2,2) and against the independent program's own complement |
| 12 | **Lemma 2.2** | elementary proof: N_U invariant under λ→κλ+κ′; leading coefficient → 1 by κ since cubing is bijective iff gcd(3,q−1)=1 iff q≢1 (mod 3); translation kills λ² (3∤q) or λ (3|q, a≠0) | identical to Draft v1; `indep_cls.c` avoids the lemma (all monic cubics, translations only) and agrees |
| 13 | §2 Checks (1)–(3) | (1) re-done by `indep_cls.c fullquad`: q=5: 13200=25·528; q=8: 90776; q=11: 54450=121·450; same classes; (2) parameters/shifts agree with [B26e] Table 2 for q≤53 (manual comparison; not a program); (3) pencil identification (`indep_pencils.py`) | identical; the Draft's claim "(1) … multiplied by exactly q² for q=5,11" verified; for q=8 the factor is not q² (mixed dimensions) and the Draft does not claim it |
| 14 | §2 towards a proof | [B26f, §4], Props 4.4, 7.5: trace formula, Eckardt point, Steiner trihedra, W(E₆) trace values; the monodromy plan is not a result; the q=17 observation is the census | identical to Draft v1; cited discussion only |
| 15 | §3 verification | `REPRO.md`, `NUMBERS.md`, `records/repro/` | check: 21/21 hashes; run_census 56 lines PASS; 13 q byte-identical on two machines; q=32 file nuance; independent program scope; not-done list accurate |
| 16 | §4 prior art | `SCOUT.md`, `GATE.md`, `scout_raw/`, `records/rodgers_check_census.md` | counts verified 27 Dec (62, 33, 33, 18, 17, 0, 16); Rodgers thesis 0 "cubic"; "not checked thesis" replaced by the check; gate verdicts match the text |
| 17 | §5 limits | — | consistent with §3.5–3.6 and the gate |

## Changes from the author's Draft v1 (all recorded, none silent)

1. Abstract: "The known families with this group (parameters …) all come from cubic f" restricted to
   the cubic-surface families (E), (F), (E₂) of [B26f], because the first-kind family L_z (same
   parameter (q²−1)/2) is not from cubic polynomials at q = 29, 41, 53 (Remark 1.5); no citation in
   the abstract; LaTeX math.
2. Theorem 1.2: the count sentence split into the class (E) (3n T1) and its twist (n T2), and the
   q = 32 case into supersingular + complement and ordinary + complement (Draft v1 compressed these).
3. Theorem 1.3: added the two values $q^2$, $q^2+q$ for the first-kind polynomials (already stated
   in the Draft's text, kept in the bullet).
4. Conjecture 1.4: brought to the level of classes and the even-q polynomial-level case declared
   unverified at q = 32 (Remark 1.6), instead of the Draft's "polynomials with the counts of the two
   pencils".
5. Remark 1.5: the q≡1 (mod 4) sentence of the Draft v1 (false at q = 17, no two-class instance at
   q = 5, 9) replaced by the three-case statement (q=29,41,53; q=17; q=5,9); the Prop 8.4 line check
   list updated to that of [B26f] (also q=41,53).
6. §4: "Not checked: the thesis of Rodgers" replaced by the Rodgers check (thesis read; 0 "cubic";
   sporadic (27,336), (32,495) prior); references updated ([B26f] now Zenodo DOI
   10.5281/zenodo.25673978; [B26e] 10.5281/zenodo.25667539; [B26d] added; P91 and R13 titles).
7. House format: sections, canonical AI paragraph, acknowledgements, references, table caption,
   spelling; no statement of Draft v1 changed in substance except items 1–6.

## Coverage limits of this audit

The cited sources were read in the full-text versions available in the workspace ([B26e], [B26f],
[B26d] abstract/records; [CL82], [P91], [FMX15], [DDMR16], [FMRXZ21], [R12], [R13], [I25] through
the series scouts as recorded in `SCOUT.md`); [FMRXZ21] and the classical references were not re-read
line by line for this paper. The computation was re-derived for all thirteen q (reproduction) and
independently for all thirteen (census); the geometry check covers q = 5, 8, 9, 11, 17 and q = 23 (not q = 27, 32).


## Final-text reconciliation (added 27 December 2026, after the review rounds)

The audit above was made on r1/r2 (for the statements as they then stood). The final text differs in
the following audited rows; each is restated here against its source and compared:

| row | final-text check |
|---|---|
| Table 1 / Theorem 1.2 | Table 1 now prints, for every directly attained orbit, its parameter, shift size and own by-type counts (source: `check_numbers.py`, ALL_OK, compared with an explicit copy of the table), and marks complement-added entries "= complement of x"; `census_summary.txt` keeps pair totals. The sentence "bracketed counts are totals over a pair" of r1 was false for the r1 table and is removed. The bullet structure is unchanged in content and verified (`shifts`, `E_3n_T1`, `twist_n_T2`, `E_Dq2`, `F_n_T3`, `E2_T4T5_split`, `ss_T1_T2`). |
| Proposition 1.1 | "gives the class {N = v1}" defined once; complement {N = v2} with parameter q²−1−x; c(P)=−S with the preimage count stated; AA^T uniqueness in §1; one-valued construction checked (`indep_shiftcheck.log`). Identical to the source (the proof). |
| Remark 1.6 | q=32 counts per class (15376 T4 + 492032 T5 each); H(s,r)=s³+sr+r²: H=O(r/s+s,s²) (bijection {s≠0}→{y≠0}), R_H=R_O+1−q·1_{u=0}, N_U(H)=N_U(O)+q, leading forms s³/s²r; checked at q=8 and by the general argument. |
| Lemma 2.1 | Statement: "after an invertible affine substitution" (the scalar absorbed by the linear part, e³ inverse of the leading coefficient); complement dimensions and totals unchanged; checked against the tested counts. |
| Lemma 2.2 | κ∈F^*, κ'∈F; covering list (48/468 vs 32/260); unchanged. |
| Theorem 1.3 | adds the D=q justification for "more polynomials" (each q has D=q forms; displayed families have 2q or 3q); eight normal forms at q=17 checked (`indep_geom_all.log`; `check_numbers.py` q17 split 48+16+32 and 8), and one D=q form of the (E) class at q=17 line-checked (`indep_geom_17_dq.log`). |
| geometry coverage | all-lines check at q=5,8,9,11,17 and q=23 (`indep_geom_23.log`; 3 direct orbits, counts 132720/159264/106176, member/comp/throughP/inv OK); not at q=27,32. |
| §4 | search record: five topical OpenAlex queries incl. 74; 4 non-mathematical records among 33; references [AD09], [GL22], [AG25]; R13 group ¾ vs thesis ¼; gate numbering account. |
| §3.2–3.5 | reproduction record: 25 entries (22 files + 3 dirs), smoke test qualification, 12 byte-identical files + q=32 composite, exact canonical vectors (h1/h2, `indep_fp32.c` for cls fingerprints), geometry, check_numbers scope, what was not done. |

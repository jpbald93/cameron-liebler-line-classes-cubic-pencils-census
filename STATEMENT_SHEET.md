# STATEMENT_SHEET — numbered statements, sources, checks

Paper: PAPER.md (house format of the author's manuscript of 26 December 2026). Frozen revisions are
recorded in `records/frozen_revision_r1.txt` to `records/frozen_revision_r11.txt`; the text of this
sheet is the r11 text. There is **no Lean core**: no statement below has a Lean counterpart; the
"Lean" column is empty throughout. Sources: the paper's own prose proof ("prose"), the deposited
computation, the cited papers, and the independent checks in `records/repro/independent/`.

| label | statement (short) | status | Lean | source / check |
|---|---|---|---|---|
| eq. (1) | CL line class: $\mathbf 1_{\mathcal L}(\ell)=\sum_{Q\in\ell}c(Q)$, total $x$ | cited | — | [CL82; P91; B26f, §2, Lemma 2.1]; EXISTS-FULL row C2 of GATE |
| def. | two-valued / one-valued $f$; $R_f$, $N_U(f)$, $\Omega$, $U_\ell$ | definition | — | paper §1; matches the program's definitions (§2, `cls.c`) and `indep_cls.c` |
| **Prop 1.1** | two-valued $f$ gives $\{N_{U_\ell}=v_1\}$ in $\Omega$ with weight $c$, line sums 0/1, parameter $x$; complement $\{N_{U_\ell}=v_2\}$ with parameter $q^2-1-x$; one-valued → $\varnothing$ (weight without 1/q) or $\Omega$ (weight +1/q on affine points); point weight unique ($AA^{\mathrm T}$ nonsingular) | prose proof (6 lines) | — | proof in §1; checked on all lines at $q=5,8,9,11,17$ and $q=23$ (`indep_geom.py`; 3 direct orbits at 23, `indep_geom_23.log`); one-valued weights checked at q=5 (`indep_shiftcheck.py`: 806 lines sum 0; 744 of Ω sum 1, 62 sum 0); formula checked against every T line (`check_numbers.py`) |
| known examples | (E), (F), (E$_2$): polynomials, values, parameters, twist | cited | — | [B26f] Thms 1.1, 1.4, 1.5, 1.7, 1.8, Rem. 8.5; independently reconstructed and matched at all thirteen $q$ ($q=5,8,9,11,17,23,29,32,41,47,53,59$ and $q=27$; `indep_pencils.py`, shift-only at $q=8,9,27,32$ by `indep_shiftcheck.py`) |
| **Thm 1.2** | census for $q\in\{23,27,29,32,41,47,53,59\}$: only (E), twist, (F), (E$_2$) classes (at class level); normal-form counts; $n=q-1$ except $13$ at $q=27$ | computation | — | reproduced on two machines; independent re-implementation agrees on all 13 $q$; exact canonical-vector classes (`indep_exact.py`, `indep_exact32.c`, `indep_fp32.c` against the `cls.c` fingerprints, 0 collisions); `check_numbers.py` ALL_OK (counts, Table 1 entries, q17 split, q32 split, structural checks); not a proof |
| **Table 1** | counts of the census, all 13 $q$ | computation | — | `NUMBERS.md`; `numbers.json`; reproduced from `outputs/` without `cluster.py` |
| **Thm 1.3** | $q\le17$: classes are in [B26e]'s census (parameter and shifts), more two-valued polynomials than the list (e.g. $D=q$ forms); $q=17$: first kind from 8 polynomials $s(s^2+3r^2)+br$, values $q^2,q^2+q$; (E) also from 32 forms with $D=q$; $q=5,9$ single class = first kind; $q=8,11$ single pair | computation + cited | — | reproduced; `indep_geom.py` (q=17 first kind), `indep_pencils.py`, `indep_cls.c` (q=5,8,9,11,17); class-level facts in [B26e] Table 2 |
| **Conj. 1.4** | for all $q\ge23$ ($q\not\equiv1\bmod3$) every two-valued cubic gives a shift of (E) or its complement, (F), or the (E$_2$) classes or their complements | conjecture | — | stated as a conjecture; no proof; even $q$ only seen at $q=32$ (class level; Remark 1.6) |
| **Rem 1.5** | [B26e] classes = Table 1 + first kind at $q=29,41,53$; first kind not from cubic polynomials at 29,41,53 (at 5,9,17 it is); at 29,41,53 the two $x=(q^2-1)/2$ classes are the two orbits of the second kind, complements and correlation images ([B26f, Prop 8.4]); at $q=17$: $\mathcal L_z$ and (E), the complement in $\Omega$ of each is a shift of it; $q=5,9$: one class $\mathcal L_z$ | cited + census | — | [B26e] Thm 1.7, Table 2; [B26f] Prop 8.4, Rem 8.5; census (Thms 1.2, 1.3); hash equalities in `out_171.txt` / `out_291.txt` |
| **Rem 1.6** | $q=32$: ordinary class and complement from 30752 T4 + 984064 T5 forms in all (15376 + 492032 each), not sorted; supersingular 93 T1, complement 31 T2, $D=2q$; norm 31 T3, $D=3q$; explicit char-2 H(s,r)=s³+sr+r² gives the same class with leading form s³≠s²r | computation + cited | — | [B26e]; [B26f] Thms 1.5, 1.8, 1.7; `./cls 2 5 45` (sha `b6b340ea…`); `indep_cls.c`, `indep_exact32.c`, `indep_fp32.c`; H identity checked at q=8 |
| **Lemma 2.1** | normal forms of cubic polynomials (after an invertible affine substitution; the leading scalar is absorbed by the linear part): $f_3\in\{T1,\dots,T5\}$, $f_2$ in a complement of $\langle \partial_s f_3,\partial_r f_3\rangle$; dimensions | prose proof | — | proof in §2 (transitivity incl. Frobenius-compatible matchings, repeated root cases, translation); dimensions checked against the tested counts and against `indep_cls.c` (own complement) |
| **Lemma 2.2** | $N_U$ invariant under $U(\lambda)\mapsto U(\kappa\lambda+\kappa')$; reduction to $\lambda^3+a\lambda+b$ / $\lambda^3+a\lambda^2+c$ / $\lambda^3+b\lambda+c$ | prose proof | — | proof in §2; `indep_cls.c` uses the invariance (monic and translation normalisation), not the explicit reduced list, and agrees |
| §2 *Checks* (1) | without translation reduction, $f_2$ over all quadratic forms: same classes; count $\times q^2$ for $q=5,11$ | computation | — | re-done: `indep_fullquad_q*.log` (13200, 90776, 54450) |
| §2 *Checks* (2) | class parameters/shifts agree with [B26e, Table 2] | comparison, not a program | — | manual comparison in §2 text; [B26e] Table 2; q≤53 |
| §2 *Checks* (3) | the pencils of [B26f] are found with gaps $D=2q,3q$ | computation | — | `indep_pencils.py` (values and class match) |
| §2 towards a proof | trace formula, Eckardt point, (F) triangle at $f=-1/27$ with roots of $U+1/27$, $W(E_6)$, monodromy not done; $q=17$ observation | cited discussion | — | [B26f, §4, §7, Props 4.4, 7.5]; no claim |
| §3 verification | reproduced, independent re-implementation, layers, no Lean | record | — | `REPRO.md`, `NUMBERS.md`, `LAYER13_BLIND.md`, `LAYER14.md`, `LAYER15_CLAIMS.md`, `REVIEW_TRIAGE.md` |
| §4 prior art | search record, gate of 16 rows, Rodgers | record | — | `SCOUT.md`, `GATE.md`, `records/rodgers_check_census.md` |
| §5 limits | no Lean; computations finite; $q=32$ T4/T5 not sorted; etc. | record | — | matches §3.5, §3.6 |

**Not formalised (all statements).** Proposition 1.1, Theorem 1.2, Table 1, Theorem 1.3, Conjecture
1.4, Remarks 1.5–1.6, Lemmas 2.1–2.2, the method and checks of §2, and every claim of §§3–4 have no
Lean counterpart. The paper says so in §3.6 and §5.

**Internal apparatus.** Numbered statements: Proposition 1.1, Theorem 1.2, Theorem 1.3, Conjecture
1.4, Remark 1.5, Remark 1.6, Lemma 2.1, Lemma 2.2; equation (1); Table 1. Every cross-reference
("Lemma 2.1", "Table 1", "Remark 1.6", "§3.6", "§4", "§2") resolves to a printed item.

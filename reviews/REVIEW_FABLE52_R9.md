**Verdict: major revision** — I found no false numbered statement and the counts reproduce from the supplied logs, but the class-level Theorem 1.2 is not scoped against [B26e], one verification claim is contradicted by the shipped script and log, and the enumeration's key reduction is untested.

**F1 (major) — Theorem 1.2, §4, GATE row C4.** After the retreat to class level, the headline sentence "Every two-valued cubic polynomial … gives one of the classes of (E), (F), (E$_2$) … a shift … or of the complement in Ω of one" is, for $q=23,27,32,47$, a corollary of cited work. Proposition 1.1 gives a class invariant under the cyclic group, and Remark 1.5 says that by [B26e] the base classes with this group for $q\le53$ "are those of Table 1" plus $\mathcal L_z$ at $29,41,53$. This is exactly the argument Theorem 1.3 uses for $q\le17$. The census therefore adds, at class level, only: (i) $\mathcal L_z$ is not attained at $q=29,41,53$; (ii) $q=59$; (iii) which orbits are directly attained (the complement of (F) never is); (iv) the normal-form counts and $D/q$. The gate still marks C4 `NONE-FOUND` with "no verdict changed", although the claim was changed from polynomial level to class level after the freeze. **Fix:** state after Theorem 1.2 which clauses follow from [B26e]+[B26f] and which are new; re-mark C4 as `EXISTS-PARTIAL` in the concordance; reword §4 from "the census of Theorem 1.2" to the items (i)–(iv).

**F2 (minor) — §3.3, §3.5, `indep_geom.py`.** "at $q=17$ an extra representative is a $D=q$ form of the (E) class" is not supported by the supplied material. The script selects the first T2 line with $D=q$ whose `h1` was already seen, without testing which `h1`. In `indep_geom_11_17.log` the extra row is `ty=2 f2=[0,0,0] abc=[0,5,0] vals=(289,306) R0=9`, i.e. $s(s^2+3r^2)+5r$, a second first-kind polynomial. REPRO §5 itself says "one (E) and two first-kind". The cited `indep_geom_17_dq.log` is not in the packet and cannot be produced by the script as shipped (the `pick` argument is unused). **Fix:** make the selection require the (E) orbit's `h1`, ship the log, or delete the claim from §3.3, §3.5, the statement sheet and LAYER14.

**F3 (minor) — §3.3/§3.5, Lemma 2.1.** The reduction to T1–T5 with a monomial complement is "checked by no program", and `indep_cls.c` shares it. A common-mode error here would be invisible to every check, and the non-representation at $q=29,41,53$ and Table 1 rest on it. The gap is disclosed but cheap to close. **Fix:** enumerate all cubic polynomials with $f_3\ne0$ (all ten coefficients) at $q=5$ (about $10^7$) and $q=8$ (about $10^9$), and compare the class set and the two-valued total with the normal-form census.

**F4 (minor) — §3.3 "written from the definition without `cls.c`".** `indep_cls.c` reproduces `cls.c`'s `canon` loop, the FNV recurrence with the same offset `1000003`, the table-building code and the enumeration order. The paper concedes "the same algorithms" two sentences later, so the opening phrase is misleading. **Fix:** delete "without `cls.c`" and call it a re-implementation with independent field arithmetic and $U$-list only. Likewise VERIFICATION §3 "own canonical weight vectors".

**F5 (minor) — §3.1, header, VERIFICATION §5.** The paper says "frozen revisions r1–r9 (rounds 1–9 …); the final text is r9". VERIFICATION §5 lists rounds 1–8 only and calls r8 "the final text"; its §4 says "rounds r1–r9". A round-9 review of r9 cannot already be recorded in r9 as answered. **Fix:** reconcile the two records; state which revision each round reviewed and that the last round's findings are or are not yet applied.

**F6 (minor) — Proposition 1.1, proof.** "Conversely, $R_f$ constant on $F^*$ and $q\mid v$ give a one-valued $f$: then $c\equiv0$ by the uniqueness …" mixes two directions. The easy direction ($R_f$ constant on $F^*$ implies one-valued) needs no hypothesis $q\mid v$. The direction that uses uniqueness is: one-valued implies all line sums $0$, so $c\equiv0$, so $R_f(u)=v/q$ on $F^*$. **Fix:** state as "$f$ is one-valued iff $R_f$ is constant on $F^*$" with the two halves separated. The rest of the proof I checked line by line (line sums, $c(P)=-S$, total $(q^2+q)S$, formula, complement, the $+1/q$ construction); it is correct.

**F7 (minor) — §2 prose versus code.** Three sentences misdescribe the programs.
- "`cls.c` compares it by a 64-bit fingerprint, and two polynomials are put in the same class…": `cls.c` only prints `h1`,`h2`; the grouping is done by `cluster.py`.
- §3.3 "the complete canonical vectors of the 1,014,971 T lines are compared" by `indep_exact32.c`: that program re-enumerates and never reads T lines, and its `HASH_COLLISIONS` refers to its own hash. Only `indep_fp32.c` touches `cls.c`'s fingerprints.
- `indep_fp32.c` compares unscaled $V=v_2-qR_f$, which is $D$-dependent. It is valid at $q=32$ only because $D/q$ is a single value on each class, and it would report false collisions at $q\le17$. Say so.

**F8 (minor) — records inconsistent with the paper.**
- REPRO §4 says "every T line has integral weight", while the paper correctly says the flag "does not say that the weights $c(u)$ are integers". The flag only tests $q\mid v_2$ and $(D/q)\mid 2520$.
- LAYER14 row 12 says `indep_cls.c` "avoids the lemma"; the paper says it uses the invariance. Row 4 lists eight $q$ where the paper says thirteen. Neither is corrected in the reconciliation.
- The docstring of `indep_exact.py` and REPRO §9 claim class sizes are compared with the independent enumeration; the code only prints them.
- NUMBERS says `TABLE1` is "equal to the printed table", but it also carries one-valued counts that Table 1 does not print.

**F9 (minor) — Acknowledgements.** The canonical paragraph says the assistant wrote "the Lean proofs and the Python checking scripts" and that the author "checked each numbered statement against its informal counterpart by hand". There are no Lean proofs or formal counterparts here, and the paragraph omits that the census program `cls.c` and the C re-implementations, the paper's only evidence, were written by the assistant (disclosed only in §3.3). **Fix:** add the C programs to the paragraph and drop or qualify the Lean sentences.

**F10 (minor) — §2 "Towards a proof", last sentence.** "(at $q=32$, a line times a conic also gives the ordinary (E$_2$) class)" is incomplete: the supersingular representative $s(r^2+sr+1)$ is also a line times a conic. **Fix:** name both.

**F11 (minor) — §2 running times.** The §2 timing sentence omits $q=32$ (11–13 s for T4/T5 per §3.2); "a few seconds at most for $q\le29$ other than $q=27$" does not cover it. Add it.

**F12 (informational) — (A) Mathematics.** Checked with no issue:
- Lemma 2.1: PGL$_2$ transitivity by Galois type, absorption of the scalar by cubing, and the complement dimensions in characteristic 2, 3 and other (consistent with the per-type tested counts $q^4,q^5,q^6$).
- Lemma 2.2, including the characteristic-3 translation.
- The parameter formulas for (E), (F), (E$_2$), spot-checked against logged $(v_1,v_2,R_0)$ at $q=5,17,23$.
- $s^3-sr^2$ is one-valued with $R_f=q-2$ on $F^*$.
- The $q=27$ halving: $f(-s,r)=-f(s,r)$ for $g=s^3+c_0s$, so $R_f(-u)=R_f(u)$ and $39=3\cdot13$.
- The $q=17$ first-kind family: $n=s^2+3r^2$ is what `cls.c` selects; $f_{bt^2}(ts,tr)=t^3f_b$; $x=144$.
- The $q=5,8,9,11$ coincidences.
- Remark 1.6: $H=O(r/s+s,s^2)$, the bijection, $R_H=R_O+1-q\mathbf 1_{u=0}$, same weight vector, and $H$ is a T5 normal form.
- The trace formula $N_U=q^2+q(\tau-1)$.
- Conjecture 1.4 is stated as a conjecture; its even-$q$ clause is at the class level actually verified at $q=32$.

**F13 (informational) — (B) code and (D) numbers.** Checked with no issue:
- `cls.c`: the $U$ list ($\lambda^3+b\lambda+c$; in characteristic 3 the two families, with translation duplicates only in the $a=0$ family, as the paper says: 48/32 and 468/260); early stop; $d$-translation of $R$; ordering of $v_1<v_2$; $W=2520qc$; `per`; canonical form under $u\mapsto y_0u^{p^j}$; `MAXQ`.
- `cluster.py`: parameter formula and pair doubling.
- Every Table 1 entry against `census_summary.txt` and the `indep_q*` logs: row sums, per-type sums, complementary parameters summing to $q^2-1$, and normal-form totals $4q^4+q^5$, $4q^4+q^6$, $3q^4+2q^5$.
- 56 = 8+9+8+9+11+11 lines for `run_census.sh`; 22 files / 21 hashed; 16 gate rows (2 FULL, 6 PARTIAL, 8 NONE).
- Thirteen admissible $q\le59$; next ones 71, 81, 83, 89.
- No duplicate statement numbers; all internal references resolve.
- Two weak points: `namecheck.py`'s equation-(1) test is satisfied by "*Checks.* (1)", and "`REPRO.md` §2" resolves against the paper's own §2. Neither hides an actual dangling reference.
- The paper's Lemma 2.1 and [B26f, Lemma 2.1] appear in the same proof-adjacent text; harmless but confusing.

**F14 (informational) — (C) verification record.** Subject to F2, F4, F5 and F7, the §3 claims match the supplied logs: byte-identity for twelve files with the $q=32$ composite caveat; the smoke-test qualification; shift-only and Frobenius checks at $q=8,9,27,32$, which do justify "shifts" under the automorphism-inclusive canonical form; the complement-involution test honestly limited to doubly attained pairs; the not-done list. §3.6 is honest, though its "benefit small" argument is weakened by F3: the unformalised Lemma 2.1 is the one untested load-bearing step.

**F15 (informational) — (E) prior art.** Apart from F1:
- (E), (F), (E$_2$) are cited to [B26f], the class list to [B26e], the sporadic $(27,336)$, $(32,495)$ to [R12; B26e].
- The abstract's restriction to "cubic-surface families" correctly excludes the first-kind family, and Remark 1.5's non-representation at $29,41,53$ is sound because the census orbits have 28/40/52 shifts against 4 for $\mathcal L_z$.
- Search counts match SCOUT; coverage limits are stated.
- Remaining weaknesses, all disclosed: every structural input is the author's own unrefereed preprint; the identifications with [B26e] are by parameter and shift count only; topical searches read at most five hits of thousands.
- Proposition 1.1's "explicit weight" is the general form of the construction [B26f] already uses for its pencils; "generalises" would be more accurate than "not found elsewhere".
- The classification of binary cubic forms over $\mathbb F_q$ behind Lemma 2.1 is classical and could carry a reference.

**F16 (informational) — (F) presentation.** The abstract is about 330 words by my count, has no citations, and agrees with the body. All 15 references are cited and vice versa. Spelling is consistently British. No host names. The reference list is unordered ([B26e] before [B26c]; [AD09], [GL22], [AG25] appended). "arXiv:2411.16288v2" is the only version-like token and sits in the references.

**F17 (informational) — (G) $q=32$ and (H) limits.** Checked with no issue:
- The $q=32$ bullet of Theorem 1.2, Remark 1.6 and Table 1 agree: 93 T1 / 31 T2 / 31 T3, and $15376+492032$ per orientation with $30752+984064$ stated as totals over the class and its complement.
- `indep_pencils.log` and `indep_shiftcheck.log` support ordinary → T4/T5 (`b8d3e7`) and supersingular → T1 (`0c02a0`).
- `indep_exact32` and `indep_fp32` give 5+5 orbits, 6 in the union, 0 collisions.
- §5 says plainly what is computed, conjectured, not sorted, not formalised and not human-refereed.
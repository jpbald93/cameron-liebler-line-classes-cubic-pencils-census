**Verdict: minor revision** — I found no false numbered statement and the census numbers re-derive from the supplied logs, but the verification record is pinned to a different revision than the one under review, and several record and wording claims overstate or contradict what the code does.

**F1 (minor) — header, §3.1, VERIFICATION.md, STATEMENT_SHEET, SUPPLEMENT_ERRATA.** The paper says it is pinned in `records/frozen_revision_r5.txt`. VERIFICATION.md and SUPPLEMENT_ERRATA pin `frozen_revision_r3.txt`; the statement sheet "is the r3 text"; §3.1 reports reviews "on frozen revisions r1, r2 and r3"; LAYER14 refers to edits "in r4". So the r4 and r5 edits have no review or audit record, yet §3.1 says the layer records were "re-made on the final text". The blind restatement (layer 13) was made on r1 only and was "reconciled" non-blind, which §3.1 does not say. Fix: re-pin every record to r5, list the r3→r5 diff, and state that layer 13 covers r1 only (or re-run it).

**F2 (minor) — Theorem 1.2, first sentence.** "one of the classes of (E), (F), (E$_2$) …, a shift of one …, or the complement in $\Omega$ of one" does not literally cover a shift of a complement. Table 1 has exactly that: for example the 22 shifts of $x=288$ at $q=23$. Fix: "a shift of one of these classes or of the complement in $\Omega$ of one", matching Conjecture 1.4.

**F3 (minor) — Conjecture 1.4, last sentence.** "27 is the only characteristic-3 field with $q\ge23$" is false as written (81, 243, …). Fix: "in the census". Also say that the conjecture rests on one field in characteristic 2 and one in characteristic 3, and that the threshold 23 follows exceptional behaviour up to 17.

**F4 (minor) — abstract, Theorem 1.3, Remark 1.5, Check (2).** Four claims rest only on matching parameter and shift count against [B26e, Table 2]: non-representation of $\mathcal L_z$ at $q=29,41,53$, "no classes outside the known census", the second-kind identification, and the sporadic identification.
- [B26e] is an unrefereed same-author preprint, and its table is not in the deposit.
- No program holds it: `check_numbers.py` compares only against a copy of this paper's Table 1. The statement sheet and LAYER14 row 13 nonetheless attribute Check (2) to `check_numbers.py`, and the sheet has two "Checks (2)" rows.
- §5 admits "no line sets are compared directly", but the abstract states the non-representation unconditionally.

Fix: either construct $\mathcal L_z$ at $q=29,41,53$ and compare its weight vector with the census vectors directly (its unique point weight is a function of $\mathrm N v$), or word the abstract and Remark 1.5 as conditional on [B26e]. Deposit a transcription of [B26e, Table 2] and compare by program.

**F5 (minor) — §3.5, LAYER14 row 12, STATEMENT_SHEET (Lemma 2.2), `indep_cls.c` header.** §3.5 says the monic reduction is checked "by the agreement of the two programs". Both test monic $U$ only, so their agreement checks nothing about it.
- LAYER14 says `indep_cls.c` "avoids the lemma" and the sheet says it "does not use it". §3.3 says correctly that it uses the invariance.
- The `indep_cls.c` header says "minimal form under x -> kappa x + kappa' (no Lemma 2.2 assumed)", but the code quotients by translations only.

Fix: delete the parenthesis in §3.5 and correct the two records and the header comment.

**F6 (minor) — REPRO.md §4 versus §3.3.** REPRO says `indep_cls.c` has "own GF arithmetic built on the first primitive polynomial — the same field labelling as `cls.c`". The code and §3.3 use the first irreducible modulus ($x^2+1$ at $q=9$). Fix REPRO.

**F7 (minor) — §3.3, `check_numbers.py`.** The paper says it checks "every entry of Table 1 (… the $D/q$ sets)" and the structural claims.
- The $D/q$ sets are computed but never compared with a reference.
- "all with $D=2q$" is tested only as `'2' in v['D']`, not as equality with $\{2\}$.
- The docstring's "q=8,11 coincidences" check is not implemented.

The claims themselves are true (the `INDEP_CLASS` lines show `Dq=2` or `Dq=3` only for $q\ge23$). Fix the script or the sentence.

**F8 (minor) — §3.3, VERIFICATION §3, independence wording.** "A second independent script", "a third script" and "own finite fields" overstate.
- `indep_exact.py`, `indep_pencils.py` and `indep_shiftcheck.py` import `Fq`, `Fq3` and `build_f` from `indep_geom.py`.
- `Fq` calls `find_cls_mod`, which deliberately reproduces `cls.c`'s field labelling. This is necessary to read the T lines, but it is not "own".

Fix: say they share one library and `cls.c`'s labelling.

**F9 (minor) — §3.3, $q=32$ exact comparison.** "two passes …, each giving the same five classes" is wrong for the second pass. The h2 log gives the five complementary classes (660 [T3], 495 [T2: 31], 528 [T1: 93], and the two T4/T5 classes). Fix: "the five classes and, in the second pass, their five complements".

**F10 (minor) — Lemma 2.1, proof.** "the leading coefficient of $f$" is undefined for a bivariate cubic, and the scaling is done before the form is known to be a scalar multiple of T1–T5. Fix: first use $\mathrm{PGL}_2$ to get $f_3=c\,T_i$, then apply $(s,r)\mapsto(es,er)$ with $e^3=c^{-1}$. The lemma itself is correct: I checked the complement dimensions in every characteristic, and that $n$ is separable in characteristic 2 because the program's search forces $a\ne0$.

**F11 (minor) — §1, definition of $U_\ell$.** $U_\ell(\lambda)=\mathrm N(v_0+\lambda d)$ depends on the choice of $v_0$ and $d$, and is not monic. Fix: say it is defined up to $\lambda\mapsto\kappa\lambda+\kappa'$ and that $N_{U_\ell}$ is well defined by Lemma 2.2.

**F12 (minor) — §2, last paragraph.** "By Theorem 1.2 … no other two-valued polynomial of this shape gives a class other than (E) and its complement" does not follow from the statement of Theorem 1.2, which also allows (F). It follows from Table 1: a line times a conic has leading form of type T1, T2 or T4, and (F) arises only from T3. Fix: cite Table 1 and add "up to shifts".

**F13 (minor) — presentation.**
- `$cls.c$` appears twice in math mode in §2.
- "$V-\delta$" and "$L_0L_1L_2=M_1M_2M_3$" are undefined in this paper.
- "type-2" (caption, §3.2) is mixed with "T2".
- There is no author byline.
- The header labels a 40-hex truncation as "sha256"; print all 64 hex digits.
- The abstract's "the known class with parameter $(q^2-1)/2$" is ambiguous at $q=17$, where (E) has the same parameter.
- [GL21] is a 2022 volume.

**F14 (informational) — independent sources.**
- `indep_cls.c` computes `Wc[u]=q*q-W[u]`, which is the wrong complement. It is unused there (only `h1` is recorded) and corrected to `D-W` in `indep_exact32.c`; remove it.
- `seen[MAXQ*MAXQ*MAXQ/8+64]` is indexed per byte, so it overflows once $q^3>262208$ ($q\ge65$), although the guard admits $q\le127$. This is harmless for $q\le59$ but will bite at 71, 81, 83, 89.
- The extra $q=17$ representative in `indep_geom.py` is a second first-kind form. None of the 32 $D=q$ forms of (E) is checked on all lines; they are covered only by exact vector equality.

**F15 (informational) — stale or untidy records.**
- VERIFICATION layer 10 says "q ≤ 17", and LAYER14's coverage says "q ≤ 17 only"; the check now reaches 23.
- VERIFICATION cites `indep_geom_23_27.log`, which ends in a `KeyError: '27'` traceback containing a host path.
- LAYER14 contains a scratch note: "`indep_geom_23.log`? no:".
- REPRO §9 cites `indep_exact32_q32.log` (the logs are `_h1`/`_h2`) and repeats a line.
- GATE and SCOUT say the zip has "25 files"; it has 22 files and 3 directories.
- GATE's concordance says both that the labels are "the author's Draft v1 numbers" and that they were "an internal slip".
- SCOUT §1 keeps the labels 1.5/1.6/1.7 and "§3".
- LAYER15 quotes a "what is new" list that is not in the paper.
- In `namecheck.py` the equation-(1) test is vacuous: `'(1)'` matches "Check (1)".

**F16 (informational) — §4, gate timing.** "frozen before the paper was edited" omits two things GATE discloses or implies. The locators of C5, C11 and C14 were completed after the freeze. The r1 blind text is timestamped 05:29:43Z, under five minutes after `prior_art_finished_at` 05:25Z, although r1 already carries the gate's framing changes. Reconcile or disclose.

**F17 (informational) — §4, coverage.** MathSciNet and zbMATH were not searched (disclosed). All structural inputs ([B26c–f]) are the author's own Zenodo preprints of the same week; say they are unrefereed.

**F18 (informational) — Proposition 1.1.** By the stated uniqueness of the point weight, a one-valued $f$ has $c\equiv0$, so $R_f$ is constant on $F^*$, and conversely. State this: it explains the construction of $\Omega$ and gives a cheap cross-check of the one-valued counts.

**F19 (informational) — AI paragraph.** It names "Python checking scripts" only, while §3.3 says the assistant wrote `cls.c` and the C re-implementations. "against its informal counterpart" has no meaning without a formal text.

Checked, no issue:
- **(A)** Proposition 1.1 line by line: line sums, $c(P)=-S$, total $(q^2+q)S$ equal to the printed formula, complement $q^2-1-x$, the one-valued case, and $AA^{\mathrm T}=(q^2+q)I+J$. The values and parameters of (E), (F), (E$_2$) against the logs at all thirteen $q$. $s^3-sr^2$ has $R=q-2$ on $F^*$. Lemma 2.2. The $q$-lists and "71, 81, 83, 89". $n=13$ at $q=27$. The identity for $H$ in Remark 1.6, with $N_U(H)=N_U(O)+q$ and the same weight.
- **(B)** The §2 description matches `cls.c` and `cluster.py`: $U$ list (48/468 against 32/260), early stop, $d$-shift, flag, canonical form, period, and pair-doubling.
- **(C)** 21 hashes; 56 lines (8+9+8+9+11+11); twelve byte-identical files plus the $q=32$ composite; timings.
- **(D)** Every Table 1 row re-added to its "two-valued" total; normal-form totals $4q^4+q^5$, $4q^4+q^6$, $3q^4+2q^5$; all parameters and complements; line counts $x(q^2+q+1)$. All in-paper cross-references resolve, and no number is duplicated.
- **(E)** The claims match the gate verdicts; nothing marked EXISTS-FULL is claimed.
- **(F)** Abstract about 280 words, no citations; references and citations match both ways.
- **(G)** Theorem 1.2, Remark 1.6, Table 1 and the logs agree: supersingular is T1 (93) with T2 (31) for the complement; ordinary is T4/T5 with 15376 + 492032 per orientation and 30752 + 984064 in total.
- **(H)** The limits, the conjecture's status, and the absence of a Lean core are stated plainly.
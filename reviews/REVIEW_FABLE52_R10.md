**Verdict: minor revision** — I found no error in the numbered statements or in Table 1, but several sentences of the verification record are not supported by the supplied logs or overstate what was done.

**F1 (minor) — §3.1 / VERIFICATION.md §5.** "reviewed … on the frozen revisions r1–r10 (rounds 1–10 …); the final text is r10" is not supported: VERIFICATION §5 lists verdicts only for rounds 1–9 ("round 9 on r9"), while its §4 says "rounds r1–r10; all reports received". The text under review is r10, so a completed round 10 cannot be recorded in it. Fix: say "rounds 1–9 on r1–r9; r10 applies the round-9 edits", or add the round-10 block to VERIFICATION §5 and `REVIEW_TRIAGE.md` before freezing.

**F2 (minor) — §3.3, §3.5 / geometry logs.** "at $q=17$ an extra representative is a $D=q$ form of the (E) class" is not supported by the logs supplied.
- `indep_geom_11_17.log` shows four q=17 rows: (E) with D=34, two first-kind forms (`abc=[0,3,0]` and `abc=[0,5,0]`, both values (289,306)), and (F). There is no D=q form of the (E) class.
- The shipped `indep_geom.py` selects one representative per distinct `h1` plus one hard-coded D=q line of `3a950c…`, so it cannot print two first-kind rows. The log therefore comes from an earlier script version.
- REPRO §5 describes the q=17 rows as "(E) with D=34, the same class with D=q (abc=[6,5,4]), and one first-kind form", which does not match that log.
- The run that would carry the claim, `indep_geom_17_dq.log`, is not in the packet.
- None of the three geometry logs ends with the script's `GEOM_ALL_OK` line, and `indep_geom_all.log` lacks the q=11 and q=17 blocks that the `all` mode prints.

Fix: regenerate all geometry logs with the shipped script, ship `indep_geom_17_dq.log`, and correct REPRO §5.

**F3 (minor) — §3.3, "written from the definition without `cls.c`".** The source contradicts this. `canonW` in `indep_cls.c` is `canon` of `cls.c` almost line for line, including the FNV constants and the `+1000003` offset. The R-histogram and d-translation loop uses the same identifiers (`Rg`, `T32`, `sh`, `nd`). The class report groups by the 64-bit hash, not by vectors. The paper concedes "partly shared algorithms" a few lines later, but the opening sentence and the header comment "Written from scratch" overstate. Fix: delete "without `cls.c`" and "from scratch"; state that only the field arithmetic and the U-list are independent, and that the class grouping of `indep_cls.c` is itself by fingerprint, with exactness coming only from `indep_exact.py`, `indep_exact32.c` and `indep_fp32.c`.

**F4 (minor) — §3.3, q=32 exact comparison, prose versus code.**
- The paper says `indep_exact32.c` compares "the unscaled vector $V=v_2-qR_f$" and "$D-V$". The code divides both by their gcd before canonicalising, so the vectors are primitive.
- `indep_fp32.c` is the reverse: its header comment says "primitive integers", but the code uses unscaled $V$ and $D-V$, which is what the paper states for it.
- With unscaled vectors, the test "one fingerprint ↔ one vector" is valid only because every q=32 class has a single $D$ (`Dq_exact_sets`). At q=17 the same test would split the (E) class into its $D=q$ and $D=2q$ parts.

Fix: correct the description of `indep_exact32.c` and the comment in `indep_fp32.c`, and state the single-$D$ precondition.

**F5 (minor) — Theorem 1.3, last sentence.** "the $q=8$ and $q=11$ rows: (F) and (E$_2$) both map to the same fingerprint" is wrong for q=11. There is no (E$_2$) at q=11; the log shows (E) and (F) → `b7f19f`. Fix: "(F) and (E$_2$) at $q=8$, (F) and (E) at $q=11$". Also in Theorem 1.2, "The classes with $x=336$ at $q=27$" should read "The class" (there is one orbit).

**F6 (minor) — Acknowledgements and use of AI.** The paragraph does not describe this paper.
- "used to write the Lean proofs and the Python checking scripts": there are no Lean proofs here, and the C programs (`cls.c`, `indep_cls.c`, `indep_exact32.c`, `indep_fp32.c`) are omitted, although §3.3 says they "were written by the assistant".
- "checked each numbered statement against its informal counterpart": there is no formal/informal pair in this paper.
- "Every formalised statement is checked by the Lean kernel" is vacuous.

The two appended disclaimers patch the paragraph but leave it self-contradictory. Fix: if the house paragraph must stay verbatim, add one sentence saying the assistant wrote all C and Python programs, including the census program; otherwise rewrite it for a no-Lean paper.

**F7 (minor) — §3.1, "re-made on the final text in their final-text sections".** The layer records do not support "re-made".
- LAYER14 audits r1 (hash `f06748f1…`) and LAYER15 audits r2. Their appended sections are reconciliations "after the r3/r4 edits" and carry no r10 hash.
- Stale rows survive in the bodies: LAYER14 rows 5–6 ("brackets = totals over the pair", superseded) and row 4 (pencils matched at eight q; now thirteen). LAYER15's "What is new" block still lists Lemmas 2.1 and 2.2 as claims.

Fix: write "reconciled with" instead of "re-made on", and pin the reconciliation sections to the r10 hash.

**F8 (informational) — Lemma 2.1 / §3.5.** Every theorem rests on the $f_3$ reduction, which "is checked by no program"; both programs hard-code T1–T5. I checked the proof and it is correct. This covers the Frobenius-compatible projectivity, the scalar absorption by $e^3$, and the partial-derivative ranks: T2 needs $a\ne0$ in characteristic 2, T3 needs $a\ne0$ in characteristic 3, and both are forced by irreducibility. A cheap closing check: at q=5 (5¹⁰ ≈ 10⁷ polynomials), and q=8 if affordable, enumerate all ten coefficients with no normal form and confirm the same classes.

**F9 (informational) — Remark 1.5, Theorem 1.3, §5.** The non-representation of $\mathcal L_z$ at q=29,41,53 and every "first kind / second kind / sporadic" name rest on parameter and shift count taken from [B26e], an unrefereed preprint by the same author. No $\mathcal L_z$ weight vector is ever constructed. The paper discloses this. A direct check (build $\mathcal L_z$ from [FMX15] at q=17,29 and compare canonical vectors with the census) would remove the dependence. The non-representation needs only "$\mathcal L_z$ has 4 shifts", not the completeness of [B26e]; say so.

**F10 (informational) — §4, search record.** Almost all queries are keyed on the string "Cameron–Liebler". Equivalent formulations (tight sets of $Q^+(5,q)$, Boolean degree-1 functions, two-weight or two-intersection language) and MathSciNet/zbMATH were not searched; the latter omission is disclosed. The NONE-FOUND verdicts are correspondingly narrow. Add the equivalent terms to the coverage limits.

**Checked, no issue.**

- **(A) Mathematics.**
  - Proposition 1.1 holds as stated. I re-derived $S$, $c(P)=-S$, the total $(q^2+q)S$ and the parameter formula, and spot-checked the formula against the logged $R_f(0)$ at q=5,11,17,23. The complement parameter, $|\Omega|=(q^2-1)(q^2+q+1)$ and the uniqueness argument ($AA^{\mathrm T}=(q^2+q)I+J$) are correct. The one-valued case is correct, and the consequence $R_f\equiv v/q$ on $F^*$ agrees with the q=5 log.
  - Known examples: values and parameters of (E), (F), (E$_2$) agree with the logs at all thirteen q. The $s^3-sr^2$ example is correct.
  - Theorem 1.2: all bullets are correct, including $n=13$ at q=27 and $R_f(-u)=R_f(u)$.
  - Theorem 1.3: correct apart from F5. $s^2+3r^2$ is the first irreducible quadratic at q=17, and the eight non-squares form one square-multiplication orbit.
  - Conjecture 1.4 is stated as a conjecture, at class level, which is the level verified at q=32.
  - Remark 1.5 is consistent with the quoted [B26e] data and with the fingerprint pairs.
  - Remark 1.6: the identity $H=O(r/s+s,s^2)$, the count shift $R_H=R_O+1-q\mathbf 1_{u=0}$ and $N_U(H)=N_U(O)+q$ are correct.
  - Lemma 2.1 dimensions and Lemma 2.2 are correct in characteristics 2, 3 and others. The rootless-cubic counts $(q^2-1)/3$ match `nU` for $3\nmid q$, and 48/32 and 468/260 match for q=9,27.
- **(B) Prose versus code.** Field construction, complement choice, U-list (covering, with duplicates in characteristic 3), early stop, d-translation, value ordering, the 2520 flag, canonical form, period, parameter formula and the `cluster.py` doubling are all as described. MAXQ is disclosed. All Table 1 rows agree with `census_summary.txt` (after undoing the doubling), with the `indep_q*.log` files and with `TABLE1` in `check_numbers.py`. The normal-form totals $4q^4+q^5$, $4q^4+q^6$ and $3q^4+2q^5$ check.
- **(C) Verification record.** The claims of 21/21 hashes, 56 lines (6×7+14), twelve byte-identical outputs plus the q=32 composite (162+5 lines), Check (1) products, shift-only and Frobenius logs, and the q=32 five/five/six orbit structure are supported, except for F1–F4. §3.6 is honest.
- **(D) Apparatus.** The ten numbered items are unique. All cross-references resolve, including the forward reference to Lemma 2.2. The gate's "1.5/1.6/1.7" labels are explained. The statement sheet agrees with the text.
- **(E) Prior art.** Nothing marked EXISTS-FULL is claimed. The pencils are cited to [B26f], the census to [B26e], the sporadic examples to [R12; B26e]. The first-kind wording is correctly restricted to the "cubic-surface families". The counts match SCOUT.
- **(F) Presentation.** The abstract is about 320 words with no citations and agrees with the body. References and citations correspond both ways. British spelling is used; there are no host names or v-tokens.
- **(G) q=32.** Remark 1.6, the q=32 bullet and Table 1 agree. 30752 + 984064 is correctly described as the total over the class and its complement (15376 + 492032 each). The ordinary → T4/T5 and supersingular → T1 attribution is supported by `indep_pencils.log` and `indep_shiftcheck.log`.
- **(H) Limits.** These are stated plainly: no proof beyond the computation, the conjecture is a conjecture, results are class-level only, there is no Lean core, and there has been no human referee.
**Verdict: minor revision** — I found no false numbered statement and the counts reconcile with the supplement and logs, but the abstract has a mis-ordered parameter list, §3.1 misstates the review history, and several verification sentences claim more than the code does.

**F1 (minor) — Abstract.** "have parameters $(q^2-1)/2$, $(q+1)(q-3)/2$, $(q+1)(q-2)/2$ and $(q+1)^2/3$, respectively" does not match the order of the families just listed. The families are (E) and twist, norm pencil, (E$_2$); the parameters are in the order (E), (E), (E$_2$), (F). The twist's own parameter (e.g. 288 at $q=23$) is not in the list at all. Fix: reorder to match and drop "respectively", or attach each parameter to its family, and say the twist has the complementary parameter.

**F2 (minor) — §3.1.** "on the frozen revisions r1–r5 (rounds 1–6 …)" disagrees with VERIFICATION.md, which has "round 6 on r6" in §5 and "rounds r1–r7; all reports received" in §4. Six rounds cannot sit on five revisions, and the r7 round is the present one, so it cannot already be "received". Fix: state one consistent history (rounds 1–6 on r1–r6, r7 under review) in both places.

**F3 (minor) — §3.1, layer 13.** "re-made on the final text" is not true of the blind restatement. LAYER13_BLIND.md shows one restatement, from r1, followed by an assistant-written reconciliation; no second blind pass was run. Its comparison table is also internally inconsistent: it says "identical (the restatement follows the revised text)" for an r1 restatement, and attributes "[B26e]" to a writer whose text had citation keys stripped. Fix: say "blind-restated on r1; later changes reconciled by hand", and correct the table.

**F4 (minor) — Theorem 1.3, Remark 1.5, Abstract.** The names $\mathcal L_z$, "second kind" and "sporadic $(27,336)$, $(32,495)$" are attached by parameter and shift count plus the completeness of [B26e]. §5 admits "no line sets are compared directly", and [B26e] is an unrefereed preprint by the same author. The abstract and Theorem 1.3 nevertheless state "the class of the first kind … arises from cubic polynomials" and the non-representation at $q=29,41,53$ without that condition. Fix, either of:
- Mark these clauses "given [B26e, Table 2]" in the statements and the abstract.
- Remove the dependence: build $\mathcal L_z$ from [FMX15; DDMR16] at $q=5,9,17,29,41,53$ and compare weight vectors on $F^*$. Any class in $\Omega$ invariant under the norm-1 group has a weight that depends only on $\mathrm N v$, so this is a comparison of vectors of length $q-1$.

**F5 (minor) — §3.3 and §3.5, independence.** No program tests the reduction of the cubic part to T1–T5. `cls.c` and `indep_cls.c` share the type list, the first-irreducible forms, the monomial complement, the $d$-translation and the early stop; Check (1) frees $f_2$ only. §3.5 admits this, but §3.3 opens with "written from the definition without `cls.c`" and the source header says "from scratch", while the code mirrors `cls.c` down to variable names. A completeness error in the shared design would be invisible. Fix:
- Run one reduction-free enumeration: all cubic polynomials at $q=5$ ($5^{10}\approx 10^7$ coefficient vectors), and if feasible $q=8$, checking that the set of classes and the orbit-weighted counts agree with the normal-form census.
- Soften "written from the definition" to match the later sentence "independently written implementations of partly shared algorithms".

**F6 (minor) — §3.5.** "rejections in the enumeration need only the monic normalisation" is the wrong way round. A rejection (three values on tested rootless cubics) needs nothing. It is the acceptance of $f$ as two-valued that needs the list to cover every rootless cubic up to $\lambda\mapsto\kappa\lambda+\kappa'$, i.e. Lemma 2.2. Fix: reword accordingly.

**F7 (minor) — §3.3, `check_numbers.py`.** "every entry of Table 1 (… the $D/q$ sets)" overstates in three ways.
- Table 1 has no $D/q$ column; the script checks $D/q$ sets only for $q\ge 23$ (`Dq_exact_sets`) and the $q=17$ split.
- The $D/q$ sets for $q=5,8,9,11$, which carry Theorem 1.3's "each of these $q$ has two-valued polynomials with $D=q$", are compared against nothing; they are only visible in the `indep_q*.log` lines.
- The class lines of `census_summary.txt` are not parsed, only the total and per-type lines.

Fix: restrict the sentence to what is checked, or add the $D/q$ sets for $q\le 17$ to the script's expected table.

**F8 (minor) — §3.3, vacuous or unimplemented checks.**
- "the class is invariant under a generator of the norm-1 group": `indep_geom.py` tests $w(gv)=w(v)$ for a weight defined through $\mathrm N v$. That tests multiplicativity of the norm routine, not invariance of a line set.
- "for every direct orbit, the complement map lands in a computed orbit": `indep_exact.py`'s `inv_ok` only tests the involution where the complement is itself a direct vector, and is otherwise vacuous.
- The docstring of `indep_exact.py` promises a comparison of class sizes with the independent enumeration; the code only prints them.

Fix: describe these as what they are, or implement them.

**F9 (minor) — §2 against the code.**
- "`cls.c` compares it by a 64-bit fingerprint, and two polynomials are put in the same class": `cls.c` only prints the fingerprints; `cluster.py` does the grouping.
- The running-time sentence omits $q=32$ (11–13 s for T4/T5, given only in §3.2).
- §3.3 lists the scripts that "use the `cls.c` field labelling" but omits `indep_fp32.c`. That program reads `cls.c` coefficients while building its field from the first irreducible modulus. This is correct only because every irreducible quintic over $\mathbb F_2$ is primitive ($31$ is prime); say so.
- "own field arithmetic" gives tables identical to `cls.c` for all prime $q$ and for $q=8,32$; only $q=9$ (and possibly $27$) differ. One clause would make this plain.

**F10 (minor) — Proposition 1.1, presentation.** It is unclear where the statement ends. The definition of "gives", the uniqueness of the weight and the one-valued case follow the display as running text, yet the statement sheet counts them as part of the proposition. In the proof, "Conversely, a one-valued $f$ has $c\equiv0$" is not a converse, and "The set $\Omega$ is itself a class with parameter $q^2-1$" is an unattached last sentence. Fix: put the complement, uniqueness and one-valued clauses inside the statement (or in a separate corollary) and tidy the last two sentences. I checked the mathematics line by line and it is correct, including the total $(q^2+q)S=x$, $c(P)=-S$, the complement parameter $q^2-1-x$, and both one-valued constructions.

**F11 (minor) — Acknowledgements.** "was used to write the Lean proofs", "Every formalised statement is checked by the Lean kernel" and "checked each numbered statement against its informal counterpart" have no referent in a paper with no formal statements. The disclaimers that follow avoid falsehood but the paragraph reads as boilerplate. Fix: say what the author's hand check consisted of here, or cut the inapplicable sentences if the house form allows.

**F12 (informational) — Theorem 1.2 and Remark 1.6, "sporadic".** The class "sporadic $(27,336)$" is the (E) class of [B26f, Theorem 1.4] ($k=3$, $(q+1)(q-3)/2=336$), and the two $(32,495)$ classes are the two (E$_2$) pencils. Say explicitly that these literature-sporadic examples are members of the families, subject to F4. Also, Theorem 1.2 permits "the complement in $\Omega$ of one" for (F), while Conjecture 1.4 lists (F) without its complement. Both agree with Table 1 (the complement of (F) is never directly attained), but a clause in Theorem 1.2 saying so would align them.

**F13 (informational) — deposit records.**
- LAYER14 row 13 credits Check (2) to `check_numbers.py`, which holds no [B26e] data; the paper and statement sheet correctly call it a manual comparison.
- LAYER14 row 4 still lists the pencil identification at eight $q$; it was done at thirteen.
- `indep_geom_23_27.log` (superseded) contains a home-directory path and agent identifier; remove or scrub it.
- REPRO §9 has a duplicated last line.
- NUMBERS.md's command leaves `check_numbers.py` to look for `census_summary.txt` under `outputs/`, while `run_census.sh` reads it from the supplement root. State where the "explicit copy" comes from.
- GATE's "internal slip" explanation (labels 1.5/1.6/1.7 and "§3 towards a proof") cannot be checked without the draft PDF; the concordance is adequate.

**Category checks.**

**(A)** Checked, no issue beyond F1, F4, F10:
- Definitions of $R_f$, $N_U$, two-valued and one-valued; $U_\ell$ is rootless and every rootless cubic occurs.
- (E), (F), (E$_2$): values and parameters against the pencil logs at all thirteen $q$; $s^3-sr^2$ is one-valued with $R=q-2$.
- Theorem 1.2: every bullet, including $n=13$ at $q=27$. There $f(-s,r)=-f(s,r)$ for $g=s^3+c_0s$, so the symmetry $R_f(-u)=R_f(u)$ is forced.
- Theorem 1.3: $n=s^2+3r^2$ is indeed the first irreducible form at $q=17$; the eight non-squares; the 48+16+32 split; the coincidences at $q=5,8,9,11$.
- Conjecture 1.4 is labelled as a conjecture and stated at class level, which is the level verified at $q=32$.
- Remark 1.6: the identity $H=O(r/s+s,s^2)$, the bijection, and $R_H=R_O+1-q\mathbf 1_{u=0}$ hold in every characteristic-2 field.
- Lemma 2.1: transitivity on each Galois type; complement dimensions recomputed in characteristics 2, 3 and others, and they match the per-type tested counts.
- Lemma 2.2: correct, including characteristic 3.

**(B)** Checked against `cls.c` and `cluster.py`, no issue beyond F9: primitive-modulus field, U list, covering duplicates in characteristic 3 (48/468 against 32/260), $d$-translation, early stop, 2520 scaling and flag, canonical form and period, parameter formula, doubling in `cluster.py`, MAXQ. All Table 1 entries agree with `census_summary.txt` after undoing the doubling and with the `indep_q*.log` files. Normal-form totals were recomputed for all thirteen $q$.

**(C)** Checked, supported as stated: 21/21 hashes; 56 lines (recounted as 6×7+14); twelve byte-identical outputs and the $q=32$ composite (162+5 lines); thirteen independent logs; geometry counts $x(q^2+q+1)$; the §3.5 admission that the $D=q$ (E) form at $q=17$ is not covered matches the log. §3.6 is honest. Overclaims are F5, F7, F8.

**(D)** Inventory of results: Proposition 1.1, Theorems 1.2 and 1.3, Conjecture 1.4, Remarks 1.5 and 1.6, Lemmas 2.1 and 2.2, equation (1), Table 1. No duplicates; every internal reference (§1–§5, §3.1–§3.6, Checks (1)–(3)) resolves; "[B26f, Lemma 2.1]" is always bracketed and does not collide. No stale numbering in the paper; the gate's old labels are disclosed. Numbers agree with NUMBERS.md. The only inconsistencies are F2 and F3.

**(E)** Checked, no issue: nothing marked EXISTS-FULL or EXISTS-PARTIAL is claimed beyond its named new part; pencils go to [B26f], the census to [B26e], sporadic examples to [R12; B26e]. The first-kind wording is careful ("cubic-surface families"; non-representation at 29, 41, 53). Search counts match SCOUT and coverage limits are stated.

**(F)** Abstract is about 300 words with no citations. All fifteen references are cited and all citations are listed. Spelling is British; no host names or version tokens in the paper. The key [GL21] has a 2022 imprint, which is trivial.

**(G)** Checked, no issue: the bullet, Remark 1.6 and Table 1 agree. 30752+984064 are totals over the class and its complement, 15376+492032 each, per `indep_q25.log` and the exact-vector logs. Ordinary→T4/T5 and supersingular→T1 (complement T2) are supported by `indep_pencils.log` and the shift-only log.

**(H)** Checked, no issue: §5 and §3.5–3.6 state plainly what is computed, what is conjectured, the absence of Lean, and the limits (class level only, T4/T5 unsorted, no human referee).
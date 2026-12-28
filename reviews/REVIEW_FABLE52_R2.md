**Verdict: minor revision** — the census, Table 1, Proposition 1.1 and both lemmas check out against the code and logs supplied, but there is one false geometric statement, one false sentence in Conjecture 1.4, and a set of wording and record inconsistencies to fix.

**F1 (minor) — §2 "Towards a proof".** "In (F) … the fibre $f=0$ is smooth ($xyz=1/27$)" is false. On $x+y+z=1$ the cubic $xyz=1/27$ is singular at $x=y=z=1/3$, since $\partial_x\big(27xyz-(x+y+z)^3\big)=27yz-3(x+y+z)^2$ vanishes at $(1,1,1)$; this also holds in characteristic 2. The data agree: $R_f(0)=q+2$ for (F) at every $q$ logged (7, 10, 13, 19, 25, 31, 34), which is the count for a cubic with a non-split node and no rational point at infinity. No numbered result depends on it, but the geometric description is wrong. Fix: say the fibre $f=0$ is the nodal fibre of the pencil, with node at $x_0=1/3$, and check the sentence against [B26f, §7].

**F2 (minor) — Conjecture 1.4.** "The only even $q$ in the census is $q=32$" is false: $q=8$ is one of the thirteen fields. Fix: "the only even $q\ge23$ in the census".

**F3 (minor) — §2, description of the program.** "$m(s,r)=s^3+as^2r+b$" is not a form. The code uses $s^3+c_a s^2r+c_b r^3$. Fix the typo. In the same sentence "the first without a root in F" is unclear; say that both $X^2+aX+b$ and $X^3+aX^2+b$ are taken rootless, first found in the program's search order.

**F4 (minor) — Theorem 1.2 and Table 1 caption.** "a class equal to its own complement in $\Omega$ ($q=5,9,17$)" cannot be literally true: $x=(q^2-1)/2>0$ and a class is disjoint from its complement. Remark 1.5 has the correct wording ("whose complement in $\Omega$ is a shift of it"). The statement sheet repeats the error ("each self-complementary"). Fix all three places.

**F5 (minor) — Theorem 1.3, §2, §3.3 and the records.** Three scope statements about the pencil identification disagree.
- Theorem 1.3 says the classes at $q=8$ "coincide up to shift (§3.3)", but §3.3 and §2 list the shift-only check as "$q=9,27,32$". REPRO §9 and NUMBERS say $q=8,9,27,32$. Add $q=8$ to §2 and §3.3.
- §3.3 says `indep_pencils.py` verifies "at all thirteen $q$". REPRO §7 still says it was "run at $q\le32$, not at $q=41,47,53,59$", and the statement sheet lists only $q=5,8,9,11,17,23,29,32$. REPRO §9 supersedes both; correct them.
- REPRO §9 says "q = 27 added separately" without naming a log. Name it.

The supplied `indep_pencils.log` covers only eight $q$. I could not check `indep_pencils_4159.log` or `indep_shiftcheck.log`, as they were not supplied.

**F6 (minor) — §3.3.** "it does not use Lemma 2.2 (all monic cubics are enumerated)" and "no Lemma 2.2 assumed" overstate independence. Restricting to monic $U$ needs the $\lambda\mapsto\kappa\lambda$ invariance, because $N_{cU}\ne N_U$ in general, and "canonicalised under translations" is the translation invariance. Both are the first statement of Lemma 2.2. What is not used is the explicit list of reduced forms. Reword accordingly.

**F7 (minor) — Conjecture 1.4 versus Theorem 1.2 / Proposition 1.1.** "gives a class" is not defined consistently. Proposition 1.1 attaches both $\{N=v_1\}$ and its complement to $f$. Theorem 1.2 allows "the complement in $\Omega$ of one" for every family. The conjecture allows complements for (E) and (E$_2$) but not for (F). The conjecture agrees with the data only under the convention that $f$ gives $\{N=v_1\}$: no normal form has the complement of (F) as its $v_1$-class. Fix: define "the class given by $f$" as $\{N_{U_\ell}(f)=v_1\}$ once in §1 and use it in Theorems 1.2 and 1.3 and the conjecture, or add the complement of (F) to the conjecture.

**F8 (minor) — Lemma 2.1, statement.** "multiplication by a scalar (which … is absorbed by a scaling of $(s,r)$ and is counted separately in the census)" reads as a contradiction. What is true, and what the proof shows, is that the scalar on $f_3$ is absorbed by $(s,r)\mapsto(es,er)$ with $e^3=c$. So an affine substitution alone suffices, and the multiples $y_0f$ appear as separate normal forms. Reword. The complement dimensions and the transitivity of $\mathrm{PGL}_2(q)$ on each Galois type are correct in characteristics 2, 3 and others, and the totals $4q^4+q^5$, $4q^4+q^6$, $3q^4+2q^5$ reproduce the "normal forms" column for all thirteen $q$.

**F9 (minor) — §2, last sentence.** "By Theorem 1.2, for $q=23,\dots,59$ no other two-valued polynomial of this shape gives a class other than (E) and its complement" includes $q=32$. There the ordinary pencil $r(s^2+s+r)$ is a line times a conic and gives an (E$_2$) class. Restrict to the odd $q$ of Theorem 1.2.

**F10 (minor) — §3.5.** "the point–line incidence matrix $A$ satisfies $AA^{\mathrm T}=(q^2+q)I+J$ and is nonsingular": $A$ is not square. Say that $AA^{\mathrm T}$ is nonsingular, so $A$ has full row rank and the point weight of a class is unique.

**F11 (minor) — records versus text.**
- §3.2 says the supplement has "22 regular files"; GATE, SCOUT and REPRO say "25 files". The difference is probably three directory entries (the listed files do come to 22); state this.
- The paper header pins `frozen_revision_r2.txt`; the statement sheet cites "Frozen revision r1 … `frozen_revision_r1.txt`".
- GATE framing decision 2 says the census "verifies the polynomial-level statement" for odd $q\in\{23,\dots,59\}$. The paper (§1, §3.5, §5) says it is "not verified for any $q$". The paper's position is the safe one; add a line to the gate concordance.
- The verbatim README cites "Conjecture 1.4", while the gate says the draft numbered it 1.5. Note the discrepancy in REPRO §8.

**F12 (minor) — §4.** "Five further OpenAlex topical searches" lists four; the fifth (74 records) is in SCOUT row 5. Günay–Lavrauw 2021 and Asgarli–Ghioca 2025 are named but not in the reference list; add entries or mark them as search hits only. The group order for [R13] is given as $\tfrac34(q-1)(q^2+q+1)$, while the Rodgers record gives $\tfrac14(q-1)(q^2+q+1)$ for the thesis search behind the same examples. I could not confirm either; check against the source.

**F13 (minor) — Theorem 1.2.** "$R_f(-u)=R_f(u)$ for the two-valued polynomials (they are odd …)": only the displayed representatives are odd. A translated normal form need not be. The symmetry of $R_f$ for all 52 normal forms follows from the shift period 13 in the output. Say so.

**F14 (informational) — §3.2 and §2.** "the others seconds" understates the timings: REPRO gives 141 s for $q=53$, 63 s for $q=47$ and 27 s for $q=41$. The same applies to "between a second ($q\le23$) and about thirteen minutes" only in emphasis. `run_census.sh` tests only that regenerated lines are contained in `census_summary.txt`, not the converse; the byte-identical reruns cover this.

**F15 (informational) — Theorem 1.3, Remark 1.5, Theorem 1.2 (sporadic sentence).** Naming census classes as $\mathcal L_z$, "second kind", or the Rodgers examples $(27,336)$ and $(32,495)$ rests on matching parameter and shift count under the completeness of [B26e]. No line sets are compared directly, and [B26e] and [B26f] are the author's own unrefereed preprints. The inference is valid given [B26e]: at $q=17$ a 4-shift class with $x=144$ can only be $\mathcal L_z$, and at $q=29,41,53$ all census classes have $q-1$ shifts against 4 for $\mathcal L_z$. State this dependence in §5. Theorem 1.2 itself does not need [B26e].

**F16 (informational) — §3.1, Acknowledgements, Abstract.** "layer 12", "layer 13" and "signed gate" are undefined process terms. The AI paragraph's "Every formalised statement is checked by the Lean kernel" and "checked each numbered statement against its informal counterpart" are vacuous here; the added disclaimers keep it honest but awkward. The abstract uses $\Omega$ and "first kind" without definition.

**Checked, no issue:**
- **(A) Proposition 1.1.** Line sums on $\Omega$, in $\pi$ and through $P$ are right; $c(P)=-S$ with $S=((q-1)v_2/q-q^2+R_f(0))/D$; the total $(q^2+q)S$ equals the stated $x$; complement and one-valued cases hold. Spot checks at $q=5,8,17$ agree with the logs.
- **(A) Other statements.** Lemma 2.2 holds, including characteristic 3; the covering-list counts 48/32 and 468/260 are correct. The $s^3-sr^2$ counterexample, the parameter arithmetic for every Table 1 entry, and the list of thirteen $q$ and "next 71, 81, 83, 89" are correct. The identity $H=O(r/s+s,s^2)$ and its consequences in Remark 1.6 are correct.
- **(B) Prose versus code.** `cls.c` matches §2 on the $U$ list, the early stop, $R$ computed at $d=0$, the order of the two values, the flag, the canonical form under $u\mapsto y_0u^{p^j}$, the 64-bit hash, the period and MAXQ. `cluster.py` uses the Proposition 1.1 formula, and its doubling is disclosed. The argument that $\mathbb F_p$-coefficients make automorphism-equivalence a shift is sound for $q=27,32$.
- **(C) Verification record.** 21 hashes; 56 lines ($6\times7+14$); the $q=32$ composite file is disclosed; all Table 1 counts equal `census_summary.txt`, the `indep_q*` logs and `check_numbers.log`; the Check (1) figures 13200, 90776, 54450 are right; the geometry counts $x(q^2+q+1)$ are right. §3.6 is honest.
- **(D) Apparatus.** Every in-paper cross-reference resolves; no duplicate numbers; the gate concordance covers the draft numbering.
- **(E) Prior art.** Nothing marked EXISTS-FULL is claimed. The wording on the first-kind family is careful in the Abstract and Remark 1.5. The search counts match SCOUT, apart from F12.
- **(F) Presentation.** The abstract is about 265 words with no citations; every listed reference is cited; British spelling throughout; no host names.
- **(G) $q=32$.** Theorem 1.2, Remark 1.6 and Table 1 agree with each other. The figures 30752 and 984064 are totals over the pair, with 15376 and 492032 per class (`indep_q25.log`). The log supports the attribution: ordinary matches the T4/T5 class, supersingular the T1 class.
- **(H) Limits.** The paper says plainly what is computed and what is conjectured, that there is no Lean core, and what is not covered.

**Not verifiable from the material supplied:** `LAYER13_BLIND.md`, `LAYER14.md`, `LAYER15_CLAIMS.md`, `REVIEW_TRIAGE.md`, the sources of the independent programs, and the content of [B26e] and [B26f].
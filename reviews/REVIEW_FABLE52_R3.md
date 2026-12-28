**Verdict: minor revision** — I found no false numbered statement and the census numbers reproduce from the supplied logs, but several sentences misdescribe what the checks establish, one lemma is mis-stated, and the records contradict each other in places.

**F1 (minor) — §2, Lemma 2.1 statement.** "after a linear substitution and multiplication by a scalar" is wrong on both counts.
- The proof uses a translation, so the substitution is affine (the gate's row C9 says "affine").
- The scalar is not needed: the paragraph after the lemma absorbs it by $(s,r)\mapsto(es,er)$, $e^3=c$ (for T4 by $r\mapsto cr$).
- It matters because multiplying $f$ by a scalar is a shift of the class, not an equivalence of $f$. As stated, the lemma does not give that the census covers every cubic up to affine substitution.
- Fix: "Every cubic polynomial is, after an affine substitution of $(s,r)$, of the form …", with the cube-root absorption moved into the proof.

**F2 (minor) — §2, field-automorphism sentence.** "for (E) in characteristic 3 with $k$ odd under the field automorphisms and with another admissible $c_0$ a shift of the same class, by [B26f, Theorem 1.4], so at $q=9$ a field automorphism sends the class to a shift of itself" is ungrammatical, and a $k$-odd statement cannot yield a conclusion at $q=9$ ($k=2$).
- Theorem 1.2's "shift" conclusion at $q=27,32$ rests on this step, since `cls.c` classifies up to shifts and automorphisms.
- `indep_shiftcheck.log` shows one shift-only match per pencil. It does not show that every T line of a class is a shift of the pencil.
- At $q=27$ the count $39=3\cdot13$ would equally fit one normal form on three automorphism-conjugate shift orbits.
- Fix: (E), its twist and (E$_2$) have coefficients in the prime field at $q=8,27,32$ ($c_0=1$, $\nu=-1$ at $q=27$), and the (F) count is Frobenius-invariant. Hence $R_f(u^p)=R_f(u)$ and the weight vector is exactly Frobenius-invariant. State that, treat $q=9$ separately, and report a shift-only comparison over all T lines.

**F3 (minor) — §2.** "(invariance under the maps of Theorem 1.1)" does not resolve: this paper has Proposition 1.1 and no Theorem 1.1. Write "[B26f, Theorem 1.1]".

**F4 (minor) — §3.3 and statement sheet, independence overclaim.** "no Lemma 2.2 assumed" is contradicted three lines later by "it uses only the invariance of $N_U$ … (Lemma 2.2) to restrict to monic cubics". The sheet's "`indep_cls.c` does not use it" is likewise wrong.
- Both programs test monic $U$ only and share the T1–T5 design.
- The reduction to monic $U$ is therefore machine-checked only by the all-lines geometry at $q\le17$.
- The $f_3$ reduction of Lemma 2.1 is checked by no program; Check (1) frees $f_2$ only.
- Fix: delete "no Lemma 2.2 assumed", correct the sheet, and add both points to §3.5.

**F5 (minor) — §3.5, geometry check.** "the line count of $\mathrm{PG}(3,23)$ is $293090$ and was left out" gives no reason: $q=17$ ($89030$ lines, four representatives) ran in 80 s.
- As it stands Proposition 1.1 is line-checked at none of the eight fields of Theorem 1.2.
- Fix: run `indep_geom.py` at least at $q=23,27,32$, or say plainly that for $q\ge23$ the passage from two-valued $f$ to a class rests on the prose proof alone.

**F6 (minor) — AI paragraph and §3.3.** The paragraph says the assistant wrote "the Lean proofs and the Python checking scripts". This paper has no Lean, and its evidence is C code (`cls.c`, `indep_cls.c`, `indep_exact32.c`), whose authorship is not stated.
- If one assistant wrote both `cls.c` and its "independent" re-implementation, that bears on independence and must be disclosed.
- "checked each numbered statement against its informal counterpart" presupposes formal statements that do not exist.
- "Every formalised statement is checked by the Lean kernel" is vacuous here.
- Fix: adapt the paragraph to this paper and state who wrote each program.

**F7 (minor) — §4, GATE concordance, REPRO §8: stale numbering.** The accounts of the gate's "Conjecture 1.5" disagree.
- §4 and the concordance say the gate uses "the numbers of the author's original draft".
- REPRO §8 says the Draft v1 README's "Conjecture 1.4" "agrees with the paper's numbering" and that the gate's 1.5 "was a slip".
- Both cannot hold. Establish from Draft v1 which is true and correct the other record.

**F8 (minor) — GATE timing.** The header gives `prior_art_finished_at` 05:25Z and says the gate was frozen "before the reproduction runs".
- Yet verdicts C5, C11, C14 and framing decision 7 cite reproduction results ("local + two machines", "verified from the outputs").
- The $q=27$ run alone takes over ten minutes, so the verdict table was edited after the stated finish, or the timestamps are nominal.
- Fix: date the verdict table separately, or move the reproduction locators to the concordance.

**F9 (minor) — §3.1.** "reviewed independently by four model families on one frozen revision" does not say which. The text is r3, and REPRO §9 lists "post-review" additions. State the reviewed revision and whether the later edits (Remark 1.6's $H$, the exact-vector paragraphs) were re-reviewed.

**F10 (minor) — Table 1 conventions.**
- §2 says "Table 1 gives the plain counts"; the caption says the brackets "are totals over the pair". Only the caption is right for non-self-complementary classes.
- Complements are "listed by their parameter only", but $q=17$ prints "180 (16)" while $q\ge23$ prints "288; 336".
- At $q=23,47,59$ the class 288/1152/1800 is itself given directly by the T2 forms, yet appears only as an unbracketed complement.
- Fix: one convention, e.g. list every directly obtained class with its shifts and its own by-type counts, as the `INDEP_CLASS` lines do.

**F11 (minor) — §2 Checks, running times.** "a few seconds at most for $q\le29$" contradicts "$10$–$13$ minutes for $q=27$" in the same sentence. $q=32$ (11–13 s for T4/T5) is omitted, and §3.2's "the rest at most a few seconds" has the same slip. Fix the list.

**F12 (minor) — §3.5.** "The canonical vectors of `cls.c` are compared by a 64-bit fingerprint" reads as an open limitation, although §2 and §3.3 discharge it exactly. The uniqueness-of-weight argument that follows ($AA^{\mathrm T}=(q^2+q)I+J$) is correct but is not a "not checked" item. Move it to §2 and cross-refer.

**F13 (minor) — Remark 1.6.** I verified $H(s,r)=O(r/s+s,s^2)$, $R_H(u)=R_O(u)+1-q\mathbf 1_{u=0}$ and $N_U(H)=N_U(O)+q$, with the same weight and parameter. The parenthesis "the omitted loci contribute $1$ at $u=0$ and $q$ in total" is garbled.
- Correct accounting: the locus $s=0$ of $H$ gives $H(0,r)=r^2$, one point for every $u$.
- The locus $y=0$ of $O$ gives $q$ points, all at $u=0$.
- Rewrite accordingly.

**F14 (minor) — Proposition 1.1, proof.** The statement is correct: I rederived the $\Omega$ line sums, $c(P)$, the parameter formula, the complement and the one-valued case, and spot-checked the formula at $q=5,8,17,23,32$.
- The proof omits the fact that gives the formula: each $u\in F^*$ has $q^2+q+1$ preimages under $\mathrm N$ and $u=0$ only $v=0$. Add it.
- The complement is stated twice in consecutive sentences ("its complement in $\Omega$ is…", "The lines of $\Omega$ with $N_{U_\ell}(f)=v_2$ form…"). Delete one.

**F15 (minor) — Conjecture 1.4.** It is labelled a conjecture and is at class level, matching what $q=32$ verifies.
- "the class (E) or the complement in $\Omega$ of one" is ungrammatical; write "the class of (E) or its complement in $\Omega$".
- The text notes that 32 is the only even field. It should also say that 27 is the only characteristic-3 field and that 23 is simply the first admissible $q$ after the exceptional 17.

**F16 (minor) — Abstract.**
- $\Omega$ is used undefined.
- "account for the parameters $(q^2-1)/2$, …" can be read as accounting for every class with that parameter. The first-kind class at $q=29,41,53$ is not from a cubic, as the abstract itself says later. Write "have the parameters".
- The list "a line times a conic and its twist, the norm pencil" is given for all eight $q$, but there is no (F) at $q=27$ and no (E) at $q=32$. Add "where defined".
- Length (about 290 words) and absence of citations: no issue.

**F17 (minor) — deposit versus paper.** The supplement is pinned verbatim and contradicts the paper.
- README: "for q >= 23 the two-valued polynomials are exactly the known pencils" is a polynomial-level claim, refuted at $q=32$ by Remark 1.6.
- README: "Not done: an independent implementation".
- NOTES and `census_summary.txt` carry doubled counts ("16 type-2 pencils", "{1: 96, 2: 96}" at $q=17$).
- `run_census.sh` says "q = 27: about half an hour"; the `cls.c` header says "at most two values" and its output-format comment omits the fingerprint fields.
- REPRO §8 records most of this, but a reader of the deposit sees the README first. Add an errata file at the top level of the deposit and name it in §3.2.

**F18 (minor) — record inconsistencies.**
- SCOUT §5 lists Proposition 1.1 and Theorem 1.3 as "GATE `NONE-FOUND`"; the gate has both EXISTS-PARTIAL.
- The Rodgers check gives 17 `mjrodgers` repositories; SCOUT row 11 gives 16.
- REPRO §9 prints the $H$ bullet twice.
- REPRO §5 says "44208 = 144·307 (twice)" for four representatives, three of which give 44208.
- The gate and SCOUT say "25 files" for 22 files plus 3 directories.
- `indep_pencils_q27.log` is cited but was not in the material supplied; $q=27$ is supported only through `indep_shiftcheck.log`.
- §4 names Günay–Lavrauw, Asgarli–Ghioca and the Hesse pencil survey with no reference entries.
- The arXiv all-time count "33" equals the OpenAlex since-2021 count "33". I cannot check either; confirm they are not one number copied twice.

**F19 (informational) — dependence on same-author preprints.** The non-representation of $\mathcal L_z$ at $q=29,41,53$, the names "second kind" and "sporadic", and Check (2) all rest on the completeness of [B26e]. That is an unrefereed preprint by the same author dated the same week, and the match is by parameter and shift count only.
- §5 says this; Remark 1.5 should say it where the claim is made.
- The class-level content of Theorem 1.2 does not depend on it, since the pencils are rebuilt and matched at all thirteen $q$.

**F20 (informational) — house format.** The header carries "Final version", "r3", and the body uses pipeline jargon ("layer 12", "LAYER14.md", "REFRAME", "h1 class") that a reader cannot interpret. Check these against the no-version-token rule and gloss or remove them. No host names; British spelling consistent.

**Checked, no issue:**
- **(A)** Known examples: values and parameters of (E), (F), (E$_2$), and the $s^3-sr^2$ counterexample ($R_f(u)=q-2$). Lemma 2.1: transitivity on the three Galois types and the complement dimensions in characteristics 2, 3 and others, matching the tested counts $4q^4+q^5$, $4q^4+q^6$, $3q^4+2q^5$. Lemma 2.2 and its proof, including characteristic 3. Theorem 1.3: $n=s^2+3r^2$ is what `cls.c` selects at $q=17$; eight non-squares; $48+16+32$ and $8$; the coincidences at $q=5,8,9,11$. Remark 1.5 against the hash pairs in `census_summary.txt`. The trace formula $q^2+q(\tau-1)$.
- **(B)** `cls.c` and `cluster.py` match the prose on the $U$ list (48 and 468 against 32 and 260), early stop, $d$-translation, value ordering, the integrality flag, canonicalisation under $u\mapsto y_0u^{p^j}$, the period, the size limit 128 and the parameter formula. Every "tested" and "two-valued" entry of Table 1 equals `census_summary.txt` and the `indep_q*.log` files.
- **(C)** 22 files with 21 hashed; 56 compared lines ($8+9+8+9+11+11$); the smoke-test caveat; the $q=32$ composite file is described accurately; Check (1) arithmetic ($13200$, $90776$, $54450$).
- **(D)** Ten numbered items with no duplicate numbers; every internal reference resolves except the one in F3.
- **(E)** Both EXISTS-FULL rows are cited and not claimed; search counts match SCOUT; coverage limits are stated; references are all cited.
- **(G)** $30752=2\cdot15376$ and $984064=2\cdot492032$ are correctly described as pair totals; ordinary → T4/T5 and supersingular → T1 are supported by `indep_pencils.log` and `indep_exact32_q32.log`.
- **(H)** Limits are stated plainly; §3.6 is honest.
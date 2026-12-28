**Verdict: minor revision** — the class-level census and Proposition 1.1 hold up against the code and logs, but the polynomial-level wording, the scope of the pencil identification, and several record and consistency defects must be fixed.

**F1 (major) — Abstract, §1 ("The counts fit the list exactly"), §2 last sentence, §5, supplement README.** The abstract says "the only two-valued cubic polynomials are the known pencils", §1 says "and nothing else", and §2 says "By Theorem 1.2 … no other $g$ is two-valued". These are polynomial-level statements; Theorem 1.2 as stated is class-level ("gives one of the classes").
- The step from class to polynomial rests only on the unproved normal-form count for the known pencils ("three images … a twist has one normal form, and the norm pencil has one"). The gate itself (Framing decision 7) says to claim this "as arithmetic explanation, not as proof".
- That sentence also attributes the T2 and T3 counts to the symmetry group of $sr(s+r)$; they depend on the symmetry groups of the T2 and T3 forms (orders 2 and 3).
- No computation shows that the 3n T1, n T2 and n T3 forms are affine images of scalar multiples of (E), the twist and (F). Equal canonical weights show equal $R_f$ up to shift, not affine equivalence.
- §5 flags the polynomial-level gap only for q = 32, which implies it is closed for odd q.
- Fix, one of: (a) prove the three counts (stabiliser orders 2, 2, 3 and distinctness of the q−1 scalar multiples, with the q = 27 halving), which together with exhaustiveness gives the polynomial-level statement; (b) have the program generate the normal forms of the known pencils and compare them with the T lines; (c) reword the abstract, §1, §2 and the README to class level.

**F2 (major) — §3.5, §3.3, Theorem 1.2.** "the identification of the known pencils was run at $q\le32$, not at $q=41,47,53,59$" is inaccurate: `indep_pencils.log` covers q = 5, 8, 9, 11, 17, 23, 29, 32, so q = 27 was not run either.
- For five of the eight fields of Theorem 1.2 (27, 41, 47, 53, 59) the naming of the classes as (E), twist and (F) is not computed.
- It is deducible: by [B26f] the pencils are two-valued, the census is exhaustive, and each of T1, T2, T3 yields a single class. The paper never states this deduction.
- Fix: correct §3.5 and §5 to list q = 27; state the deduction in Theorem 1.2 or §2, or run `indep_pencils.py` at q = 27 (cheap) and at 41–59.

**F3 (major) — §2 description of `cluster.py`; §3.3–3.4; `census_summary.txt`; NOTES.** `cluster.py` adds every T line to both its class hash and its complement hash. Consequences:
- For self-complementary classes the "pencils by type" counts are doubled: q = 5 `{1: 312, …}` against 156; q = 9; q = 17 `{2: 16}` against the paper's eight, and `{1: 96, 2: 96}` against 48 + 48.
- For complementary pairs both lines carry the pair total, and the D/q sets are merged (q = 11: both `[1, 2, 3]`, whereas the independent log gives 72 → {1,2}).
- NOTES repeats the doubled figures ("16 type-2 pencils", "96 type 1 + 96 type 2").
- Table 1 uses the correct figures from `check_numbers.py`, but the paper never says the shipped summary differs. "`check_numbers.py` recomputes … the counts of `census_summary.txt`" and REPRO's "reproduced exactly" hold only for the per-type totals, not the class lines.
- Fix: disclose the convention and the doubling in §2 and §3, or fix `cluster.py` and regenerate the summary (`run_census.sh` compares against it); correct NOTES.

**F4 (minor) — §5.** "not determined for $q=61,64,67,71$ or beyond": 61, 64 and 67 are ≡ 1 (mod 3) and outside the paper's hypothesis. The next admissible prime powers are 71, 81, 83, 89. Replace the list.

**F5 (minor) — title block.** "pinned at `PAPER.md` sha256 `0000000`" is a placeholder, so the text is not pinned; the statement sheet points instead to `records/frozen_revision_r1.txt`. Insert the real digest or delete the sentence. "Final version" and "AFM" (unexpanded) also sit oddly with the no-version-token rule. There is no author byline.

**F6 (minor) — Remark 1.6 against Theorem 1.2 and Table 1 (q = 32).** Two conventions are mixed.
- Theorem 1.2 uses the {N = v₁} convention for T1/T2 ("supersingular class from 93 T1, its complement from 31 T2"). Remark 1.6 says "The supersingular class comes from 93 T1 and 31 T2 normal forms".
- Remark 1.6 and §1 say the ordinary class "comes from 30752+984064 normal forms". The independent log gives the split: x = 495 from T4 = 15376 and T5 = 492032, and x = 528 from the same numbers again.
- The Table 1 caption ("A class and its complement in Ω come from the same polynomials") is a third wording.
- Fix: adopt one convention and print the 15376/492032 split.
- Checked: the pair totals 30752 and 984064 are correct; the attribution supersingular = T1/T2 and ordinary = T4/T5 is supported by `indep_pencils.log` (0c02a0 rep ty=1, b8d3e7 rep ty=4); the q = 32 total 93+31+31+30752+984064 = 1014971 is correct.

**F7 (minor) — Theorem 1.3, last sentence.** "a single pair of classes is found, because the parameters of (E)/(E$_2$) and (F) coincide there" is a non sequitur: equal parameters do not give equal classes (q = 29 has two classes with x = 420). The fact, shown by `indep_pencils.log`, is that the classes themselves coincide up to shift (q = 11: (E) and (F) both b7f19f; q = 8: (F), ordinary and supersingular all a6508e; q = 5: (E), twist and (F) all 958a4e). State that.

**F8 (minor) — Abstract.** "For $q\le17$ there are more two-valued polynomials but no further classes" reads as "no classes beyond (E), (F), (E$_2$)". That is false at q = 17, where the first-kind class (x = 144, four shifts) is distinct from (E), as the next clause says. Write "no classes outside the previously known census".

**F9 (minor) — Conjecture 1.4.**
- "or their twists" for q even is undefined: the twist is defined only for q odd, via a non-square ν. Write "complements in Ω".
- "gives, up to affine substitutions and scalar multiples, only the classes" mixes polynomial-level equivalences into a class-level statement. Mirror Theorem 1.2: "a shift of one, or the complement in Ω of one".
- Checked: it is labelled a conjecture, and the even-q clause is at class level as the gate requires.
- Informational: the even-q clause rests on the single field q = 32; say so.

**F10 (minor) — §2 Check (2).** "The classes found have the parameters and the numbers of shifts of the classes in the census of [B26e]" cannot hold at q = 59, since [B26e] covers q ≤ 53 (Remark 1.5). The comparison is also by parameter and shift count, not class by class. State both limits.

**F11 (minor) — §3.6 and the AI paragraph.**
- "A Lean core would formalise restatements that the main results do not use" is wrong. Exhaustiveness of Theorems 1.2 and 1.3 depends on Lemmas 2.1 and 2.2, and every class and parameter statement depends on Proposition 1.1, which is checked on all lines only for q ≤ 17. The honest reason is cost against benefit; say that.
- "PGL₂(q) 3-transitivity" covers only T1. T2 and T3 need the free action on points of degree 2 and 3; add one line to the proof of Lemma 2.1.
- The AI paragraph says the assistant was used "to write the Lean proofs" and "Every formalised statement is checked by the Lean kernel", but there are none. If the paragraph is mandatory verbatim, add an explicit sentence that no Lean proofs exist for this paper.
- "The author reviewed the paper … by hand" sits beside "No human expert has read the paper"; clarify.

**F12 (minor) — §4, gate mapping.**
- "`NONE-FOUND` rows, and the only claims of this paper, are: … the cubic-pencil content of Theorem 1.3" — Theorem 1.3 is row C6, `EXISTS-PARTIAL`.
- The sentence omits the new parts the gate decision lists as claimed: the explicit weight and formula of C1, the non-representation at q = 29, 41, 53 of C8, and the counts of C15.
- Lemmas 2.1 and 2.2 are listed as claims while §3.6 calls them "classical algebra". The `NONE-FOUND` verdict reflects searches aimed at Cameron–Liebler, not binary cubic forms. Present them as standard, not as contributions.
- Otherwise the scoping is correct: 16 rows, REFRAME, C2 and C3 cited to [CL82; P91; B26f], census to [B26e], sporadic examples to [R12; B26e]. The first-kind wording is careful in the abstract ("cubic-surface families"), §1 and Remark 1.5.

**F13 (minor) — numbering concordance (GATE, SCOUT, README, paper).**
- GATE and SCOUT use "Conjecture 1.5", "Remark 1.6" (other classes), "Remark 1.7" (q even), "§3 towards a proof". The paper has Conjecture 1.4, Remarks 1.5 and 1.6, and the discussion in §2.
- "Remark 1.6" therefore names different statements in the gate and in the paper. The shipped README (Draft v1) already says "Conjecture 1.4", contradicting the gate's account of Draft v1.
- The q = 32 bullet of Theorem 1.2 is not in frozen row C4.
- GATE and SCOUT refer to a section "Lean decision" that does not exist (it is Framing decision 9). Framing decision 7 contains scratch text ("32 = 13·2 + 6 at q=27 no —").
- Fix: add a concordance table and clean the gate notes.
- Checked within the paper: Proposition 1.1, Theorems 1.2 and 1.3, Conjecture 1.4, Remarks 1.5 and 1.6, Lemmas 2.1 and 2.2, eq. (1), Table 1 — no duplicate numbers; every in-text reference (§2, §3, §3.5, §3.6, §4, Checks (1)–(3)) resolves; the statement sheet agrees with the text. Eq. (1) is never referenced.

**F14 (minor) — References and terminology.**
- [B26d], [DDMR16], [FMX15], [I25], [R13] are listed but never cited.
- "class of the first kind", "second kind" and $\mathcal{L}_z$ are used in Theorem 1.3 and Remark 1.5 without definition or source. Cite [FMX15; DDMR16] and [B26e] there, and cite or drop the others.
- [R12] is cited only in §4. Add it where the q = 27 (x = 336) and q = 32 (x = 495) classes appear in Theorem 1.2 or Table 1.

**F15 (minor) — Table 1 caption.** "For $q\equiv1\pmod4$ the complement has the same parameter as the class" holds only for the (E) pair, not (F) (q = 29: 300 against 540; q = 17: 108 against 180). Restrict it.

**F16 (minor) — §3.2 and deposit.**
- "(25 files, 21 in `SHA256SUMS`) … `sha256sum -c` holds for all files": it holds for the 21 listed. Four files are unpinned; name them.
- REPRO's "All shipped outputs are reproduced byte-identically" is not true of `out_25_types123.txt` (a 167-line composite; `./cls 2 5 123` gives its first 162 lines). The paper's own wording is correct; fix REPRO.
- The regenerated 1,014,816-line T4/T5 file exists only by its hash.
- The README is stale: "Not done: an independent implementation", "q = 27: about half an hour", "exactly the known pencils", and it points to the superseded `paper/census.pdf`.

**F17 (minor) — NUMBERS.md and records.**
- The q = 8 row gives D/q "1–4 (27), 1–3 (36)". The logs give x = 27: {1,2,3} and x = 36: {1,2,3,4}; the row is swapped.
- "4q⁴ + q⁵ (q ∤ 3, …)" should read 3 ∤ q, q odd.
- REPRO says "every T line has integral weight (integrality flag = 1 …)". The flag tests divisibility of 2520(v₂ − qR) by D, i.e. that the scaled hash vector is exact. The weights c(u) are not integers (D = 2q, v₂ = q² gives (q − R)/(2q)). `cluster.py` prints the same misnomer.
- The Rodgers check gives 17 `mjrodgers` repositories; SCOUT #11 gives 16.
- Record paths contain host names (`records/repro/jack/`, `john/`), contrary to the house rule if the records are deposited.

**F18 (informational) — §2 prose against `cls.c`.**
- Class identity is decided by a 64-bit FNV hash, so "exactly when these agree" holds only up to collisions. §3.5 calls the uniqueness argument "the heuristic"; uniqueness is exact (the point–line matrix has full row rank) and only the hash is heuristic.
- The integrality flag and the 2520 scaling are not described in the paper.
- In characteristic 3 the Lemma 2.2 list is not a transversal (`nU` = 48 and 468 in `cls.c` against 32 and 260 in `indep_cls.c`). The printed multiplicities n₁, n₂ are therefore list counts, and the header "irreducible cubics up to reparametrisation" is loose. Two-valuedness is unaffected.
- The code is limited to q ≤ 128 (`MAXQ`).
- Classes are merged under field automorphisms at q = 8, 9, 27, 32; say so in Theorem 1.2.
- Lemma 2.1's "multiplication by a scalar" is unnecessary for q ≢ 1 (mod 3), since cubing absorbs it. The census in fact lists each scalar multiple separately, which is what "per scalar multiple" relies on; say so.
- Checked and matching the code: field construction, normal forms and monomial complement, U list, early stop at the third value, R at d = 0 with translation, ordering v₁ < v₂, canonical form under $u\mapsto y_0u^{p^j}$, shift period, parameter formula.

**F19 (informational) — independence and unseen records.**
- `indep_cls.c` shares the Lemma 2.1 design and "the same field labelling as `cls.c`", and comes from the same author and assistant. It guards against coding errors, not against an error in the reduction. The translation reduction is tested only at q = 5, 8, 11.
- The all-lines check uses one representative, with a single D, per class, and only for q ≤ 17.
- The original Check (1) program (`cls_full`) is not shipped.
- `REVIEW_TRIAGE.md`, `LAYER13_BLIND.md`, `LAYER14.md` and `LAYER15_CLAIMS.md` were not supplied, so the §3.1 and §3.4 statements about them are unverified here.

**F20 (informational) — §4 search record.**
- The four non-mathematical hits among the 33 OpenAlex records are not mentioned.
- For the topical searches only the top five of 3174, 7123 and 24652 hits were read; the paper says only "top hits".
- zbMATH was also not searched for this question (SCOUT §4), but the paper names only MathSciNet.
- The counts 62, 33, 33, 18, 17, 16 and 0 and the dates agree with SCOUT.

**F21 (informational) — small text points.**
- Proposition 1.1: "A one-valued $f$ gives the empty class or Ω" is undefined as stated (D = 0); state the weight intended or drop it. The proof should also say explicitly that lines in π have sum 0.
- §2: "the three planes $\lambda=\theta_ic$" has a stray, undefined $c$.
- "(E) … $g$ … up to the equivalences is $s^3-3s^2+3s$" excludes $g=s^3$ without comment (the homogeneous case is one-valued).
- Remark 1.5's parenthesis "(checked for all lines at $q=5,11,17,23,\dots$)" lists fields with no two classes of parameter $(q^2-1)/2$; mark it as the scope of [B26f, Prop. 8.4].

**Checked, no issue.**
- Proposition 1.1. Line sums on Ω, on lines through P and on lines in π are as stated. The total weight is $-(q^2+q)\,c(P)$, which gives the printed formula; it reproduces x = 144 (q = 17, D = q) and x = 240 (q = 23). |Ω| = (q²−1)(q²+q+1).
- Lemma 2.1. The classification into T1–T5 is correct, including characteristic 2 and 3. The complement dimensions are right in every characteristic, and all thirteen "normal forms" totals follow from them.
- Lemma 2.2. Correct, including the characteristic 3 cases.
- Table 1. Every entry agrees with `census_summary.txt` per-type totals, `check_numbers.log` and the `indep_q*.log` files. All parameters and complements $q^2-1-x$, the values of n (13 at q = 27), and the D values are right.
- Theorem 1.3 at q = 17. Eight T2 forms $s(s^2+3r^2)+br$ with values (289, 306); class (E) from 48 T1 + 16 T2 (D = 2q) and 32 T2 (D = q).
- Verification record. 21/21 hashes; 56 compared lines (8+9+8+9+11+11); Check (1) figures 13200, 90776, 54450; all line and point counts in the geometry log; running times.
- Abstract and format. Roughly 280 words, no citations; British spelling; no host names in the paper.
- Limits. §5 says plainly that nothing is proved beyond the computation, that Conjecture 1.4 is a conjecture, and that there is no Lean core.
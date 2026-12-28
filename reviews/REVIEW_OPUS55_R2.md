**Verdict: minor revision.** The mathematics I checked is correct and the census numbers are consistent across the paper, `census_summary.txt`, `NUMBERS.md` and the independent logs; what remains is a set of record inconsistencies, one typo in the method, and a few scope and wording issues.

**F1 (minor) — §2, description of `cls.c`.**
- The paper says the program takes "$m(s,r)=s^3+as^2r+b$". The code uses `s^3 + ca s^2 r + cb r^3`.
- As printed, $m$ is not a binary cubic form, so the description does not match the program.
- Fix: write $m(s,r)=s^3+as^2r+br^3$, with $X^3+aX^2+b$ irreducible.

**F2 (minor) — §2 Check (3), §3.3 versus the deposit.**
- The paper claims the pencil identification "at all thirteen $q$". The shown `indep_pencils.log` covers $q=5,8,9,11,17,23,29,32$ only.
- `REPRO.md` contradicts itself: §7 says "run at $q\le32$, not at $q=41,47,53,59$", while §9 says these were added later.
- `STATEMENT_SHEET` ("matched at $q=5,…,32$") also omits $q=27,41,47,53,59$.
- The logs `indep_pencils_4159.log` and `indep_shiftcheck.log`, on which the $q=27$ "literal shift" claim rests, are not among the logs provided.
- Fix: ship and cite those logs, and correct REPRO §7 and the statement sheet. Otherwise restrict the paper's wording to the $q$ actually shown.

**F3 (minor) — §3.2, file count.**
- The paper says the supplement "has 22 regular files". GATE, SCOUT and REPRO all record "25 files; 21 lines in SHA256SUMS".
- Fix: reconcile the count (e.g. state what the extra three entries are), or quote the record's figure.

**F4 (minor) — Theorem 1.2, third bullet and Remark 1.6.**
- The phrase "$15376$ T4 and $492032$ T5 for each of the two classes" is ambiguous. Every one of the $1{,}014{,}816$ polynomials gives both the class and its complement.
- What the data show (indep_q25: h1 class 495 versus h1 class 528) is that half of the polynomials have $\{N=v_1\}$ equal to the ordinary class and half have it equal to the complement.
- The same remark applies to "T1 gives the class, T2 the twist".
- Fix: say "for which $\{N_{U}=v_1\}$ is the class (resp. its complement)".

**F5 (minor) — §3.1 versus §5 and the Acknowledgements.**
- §3.1 says "No human expert has read the paper". §5 and the Acknowledgements say the author checked each numbered statement by hand.
- Fix: say "no independent human referee".

**F6 (minor) — Acknowledgements.**
- The paragraph says the assistant was used "to write the Lean proofs" and that "Every formalised statement is checked by the Lean kernel". The paper has no Lean content.
- Even with the disclaimer that follows, this misleads.
- Fix: drop the Lean sentences, or keep only the final disclaimer.

**F7 (minor) — header, §3.1, §4: house format.**
- The text contains version and process tokens: "Final version", "`frozen_revision_r2`", "layer 12", "layer 13", "four model families", "task" references in the gate. The statement sheet refers to "frozen revision r1".
- Fix: remove the version and process jargon from the paper, and align the sheet's revision label with the paper.

**F8 (informational) — Theorem 1.3 and Remark 1.5, $q=5,9$.**
- At $q=5,9$ the first-kind class is also the (E) class: `indep_pencils.log` shows (E), the twist and (F) at $q=5$ all matching class 958a4e.
- The text says only "the single class found is the class of the first kind". Stating the coincidence explicitly would avoid an apparent clash with $q=17$, where (E) and $\mathcal L_z$ differ.

**F9 (informational) — Remark 1.6.**
- The identity $H(s,r)=O(r/s+s,s^2)$ and $N_U(H)=N_U(O)+q$ is proved in general in characteristic 2. I checked it: the map is a bijection from $s\ne0$ onto $y\ne0$, and $O(x,0)=0$.
- The record verifies it numerically only at $q=8$. This is fine; one proof line would make the claim self-contained.

**Checks with no issue found:**
- **Proposition 1.1.** Line sums $(v_2-N)/D$, the choice of $c(P)$, the parameter formula (e.g. $q=23$: $24\cdot460/46=240$), the complement, and the one-valued $\Omega$ case.
- **Lemma 2.1.** All complement dimensions, by characteristic.
- **Lemma 2.2.** Including the characteristic-3 translation.
- **Totals.** The normal-form total formulas.
- **Counts by $q$.**
  - $q=17$: eight non-squares, values $(289,306)$, $x=144$, four shifts, $T2$ normal form with $q_b=3$.
  - $q=27$: $n=13$ by oddness.
  - $q=8,11$: coincidences of parameters.
  - $q=32$: $93+31+31+1014816=1014971$.
- **Table 1.** Agrees with the summary and the logs.
- **Cross-references.** All resolve: Prop. 1.1, Thms 1.2 and 1.3, Conj. 1.4, Rems 1.5 and 1.6, Lemmas 2.1 and 2.2, eq. (1), Table 1, §§2–5, §3.3, §3.5, §3.6. No duplicate numbering. The gate's old numbers are explained by its concordance.
- **Prior art.** Scoping matches GATE (REFRAME). (E), (F), (E$_2$) are cited to [B26f], the class census to [B26e], the sporadic examples to [R12; B26e]. The first-kind wording is restricted correctly at $q=29,41,53$.
- **Limits.** The conjecture is labelled as such. Its even-$q$ clause is class-level, as verified at $q=32$. The no-Lean statement and the limits in §5 are stated plainly.
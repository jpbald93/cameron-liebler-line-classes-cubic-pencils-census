**Verdict: minor revision.** The mathematics I re-derived checks out, and the computations are reproduced and backed by independent logs; the remaining issues are presentation, scoping and consistency defects, with no false statement found.

**F1 (minor) — Abstract.** The abstract runs to well over 350 words. It also uses undefined terms ("the class of the first kind", "two-valued", the notation $N_U(f)$ and $\Omega$ with full set-up) and repeats material from §1, so it fails the 100–350-word house rule. Fix: cut it to a statement of the question, the q-list, the class-level result, the $q\le17$ exceptions and the conjecture. Define "first kind" in one clause, or drop the term.

**F2 (minor) — Acknowledgements.** The paragraph says the assistant was used "to write the Lean proofs" and that "Every formalised statement is checked by the Lean kernel". In a paper with no Lean object this boilerplate is confusing, and it half-contradicts §3.6. Fix: delete both sentences and keep only "No numbered result of this paper has a Lean formalisation."

**F3 (minor) — Theorem 1.3 / Remark 1.5 / §5.** "is one of the classes of the complete census of [B26e]" and the identifications of $\mathcal L_z$, "second kind" and the sporadic $(27,336)$, $(32,495)$ are made only by matching parameter and number of shifts. They also rest on unrefereed preprints of the author. §5 says this, but Theorem 1.3 states it as fact. Fix: in Theorem 1.3 write "has the parameter and number of shifts of a class of [B26e] (identification by invariants, §5)". Alternatively, compare the line sets directly at $q\le17$; `indep_geom.py` already enumerates all lines.

**F4 (minor) — §3.1, §3 generally.** The main text carries workflow internals that are not mathematics. Examples: "four model families of three vendors", "rounds 1–8, layer 12", "revisions r1–r5", "layer records". The revision numbering is also inconsistent: reviews were on r1–r5 while the final text is r8, and r6–r7 are unexplained. Fix: compress §3.1 to one paragraph stating what was independently checked. Move the review provenance to the deposit, and state which revisions r6–r8 changed.

**F5 (minor) — §4 / references.** The paper cites [GL22] (Finite Fields Appl. 78, 2022). `LAYER14.md` and `LAYER15_CLAIMS.md` cite "[GL21]", and SCOUT says "Günay–Lavrauw 2021". Fix: unify on GL22 in the records, or note that the online date is 2021.

**F6 (minor) — §3.3, independence.** The text says "independent program … written from the definition without `cls.c`". It then concedes that the period, canonical form, early rejection and FNV fingerprint recurrence "are the same algorithms", and that all code has one author. For prime $q$ (10 of the 13 fields) the field arithmetic is also identical by necessity. Fix: use "second implementation sharing the algorithmic design" in §3.3 and the abstract header. Reserve "independent" for the field construction at $q=8,9,27,32$, the cubic list, and the all-lines geometry script.

**F7 (informational) — Theorem 1.2, "$n=13$ for $q=27$".** The equivalence "period 13 ⇔ $R_f(-u)=R_f(u)$" holds because $g^{13}=-1$ in $\mathbb F_{27}^*$. One clause saying so would make the sentence self-contained.

**F8 (informational) — Conjecture 1.4.** The evidential base for the conjecture is thin, as the paper itself says: one even field and one characteristic-3 field. The paper is honest about this; no change is required beyond keeping that sentence.

Checked, with no issue found:

- **Proposition 1.1** (re-derived $c(P)=-S$, the total $(q^2+q)S$, the parameter formula, the complement, both one-valued constructions, and uniqueness from $AA^{\mathrm T}$).
- **Lemma 2.1:**
  - transitivity for each Galois type, including the free AGL₁ action on conjugate pairs;
  - complement dimensions in characteristics 2, 3 and other;
  - for T3 in characteristic 3, $a\ne0$ is forced by irreducibility.
- **Lemma 2.2.**
- **The $X^3+aX^2+b$ existence argument**, including characteristic 3.
- **Remark 1.6:** the identity $H=O(r/s+s,s^2)$ in characteristic 2 and the shift $N_U(H)=N_U(O)+q$.
- **The counts at infinity** in "towards a proof".

Also checked, with no discrepancy:

- **Prose versus `cls.c`/`cluster.py`:**
  - covering list with characteristic-3 duplicates (48/468 versus 32/260);
  - $2520$ scaling and integrality flag;
  - canonical form under $u\mapsto y_0u^{p^j}$ and its hash;
  - ordering of $v_1<v_2$;
  - MAXQ bound of 128;
  - doubled counts in `cluster.py`.
- **Numbers:** Table 1 against `census_summary.txt`, NUMBERS and `check_numbers.log`; the normal-form totals $4q^4+q^5$, $4q^4+q^6$ and $3q^4+2q^5$.
- **The $q=32$ material** (Theorem 1.2 bullet, Remark 1.6, Table 1, the 15376/492032 per orientation, `indep_exact32` and `indep_fp32`, and the ordinary = T4/T5, supersingular = T1/T2 attribution in `indep_pencils.log`).
- **The $q=17$ split** (48+16+32 and 8).
- **The reproduction record** (21 hashes, smoke test on 56 lines, 12 byte-identical outputs plus the $q=32$ composite file).
- **The numbered-statement inventory** (no duplicate numbering or unresolved cross-reference; gate labels explained).
- **Prior-art scoping:** the two EXISTS-FULL rows are cited, the EXISTS-PARTIAL rows are claimed only in their new parts, and the first-kind wording is correctly restricted.
- **The "not proved" statements in §5.**
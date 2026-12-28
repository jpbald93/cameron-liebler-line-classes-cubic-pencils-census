**Verdict: minor revision.** The mathematics I checked holds, and the census is reproduced and independently re-implemented; the remaining defects are in the verification record (contradictory independence claims, inconsistent revision pins) and in presentation.

1. **F1 (major) — §3.3 vs `REPRO.md` §4.**
   - **What is wrong.** §3.3 says the independent program's field is built on "the first irreducible modulus by a Frobenius test, not the first primitive polynomial of `cls.c`; at $q=9$ it uses a different modulus, $x^2+1$". `REPRO.md` §4 says the opposite of the same program: "own GF arithmetic built on the first primitive polynomial — the same field labelling as `cls.c`". The source `indep_cls.c` agrees with the paper.
   - **Further overstatement.** `indep_geom.py`, `indep_pencils.py`, `indep_exact.py` and `indep_shiftcheck.py` all use `find_cls_mod`, which is explicitly "Same field representation as the shipped cls.c". `indep_exact32.c` is "Derived from indep_cls.c; the enumeration is identical". The paper's §3.5 phrase "different field labellings at $q=9$" therefore applies to `indep_cls.c` alone.
   - **Why it matters.** The independence of the checks is the evidence for the census; the record contradicts itself on that point.
   - **Fix.** Correct `REPRO.md` §4. In §3.3, state per script which field labelling it uses, and which checks are derived from `indep_cls.c` or from `indep_geom.py`.

2. **F2 (major) — header, §3.1, `VERIFICATION.md`, `SUPPLEMENT_ERRATA.md`, `STATEMENT_SHEET.md`.**
   - **Inconsistent pins.** The header pins the text and the full zip hash in `records/frozen_revision_r5.txt`. `VERIFICATION.md`, `SUPPLEMENT_ERRATA.md` and `STATEMENT_SHEET.md` pin them to `frozen_revision_r3.txt`.
   - **Unreviewed final text.** §3.1 says the reviews were on r1–r3. `LAYER13_BLIND.md` mentions r4 edits. So the r5 text was not reviewed, and no record says what changed between r3 and r5.
   - **Hash abbreviation.** The zip hash in the header is "first 40 hex" of a SHA-256, which is an unusual abbreviation that invites confusion with SHA-1.
   - **Fix.** Make every record cite one frozen revision file. State explicitly which revisions were reviewed and audited, and list the r3→r5 diffs. Quote the zip hash in full or as a clearly marked prefix.

3. **F3 (minor) — `indep_geom.py` scope (§3.3).**
   - **What is wrong.** The q=17 "extra representative" was intended, per the code comment, to be a $D=q$ form of the (E) class. Because of the `seen` logic it picked a second first-kind polynomial instead (log: `ty=2 abc=[0,5,0]`).
   - **Consequence.** None of the 32 $D=q$ (E) forms at q=17 was checked on all lines. The paper's wording is accurate, but the check is weaker than the code intended.
   - **Fix.** Add a $D=q$ (E) representative, or note that the all-lines check never covers a $D\ne 2q,3q$ form of the (E) class.

4. **F4 (minor) — Theorem 1.2, $n=13$ at q=27.**
   - **What is wrong.** "where $R_f(-u)=R_f(u)$: the shift period is 13 … so the weight vector … is invariant under $u\mapsto -u$" reads as an explanation. It is only an observation from the output, and the inference runs from period to symmetry, not from a proof.
   - **Fix.** Say "observed: the shift period is 13, equivalently $R_f(-u)=R_f(u)$ for every two-valued $f$ at q=27". Give no causal "where".

5. **F5 (minor) — stale records.**
   - `STATEMENT_SHEET.md` Lemma 2.1 row still says "after an invertible affine substitution and a scalar".
   - The main body of `LAYER15_CLAIMS.md` still lists "Lemmas 2.1 and 2.2 as stated" and "the cubic-pencil content of Theorem 1.3" among the NONE-FOUND claims.
   - The `LAYER14.md` coverage limits say "the geometry check covers q ≤ 17 only", and its reconciliation table carries a "`indep_geom_23.log`? no:" draft remnant.
   - **Fix.** Update these rows, or mark them superseded inline.

6. **F6 (minor) — `indep_cls.c` comments and dead code.**
   - The header claims canonicalisation "under x → κx+κ′"; the code uses translations only. This is correct for monic $U$, but the comment is wrong.
   - `Wc = q*q - W` is the wrong complement (it should be `D - W`). It is unused, but it is misleading to anyone auditing h2-type behaviour.
   - **Fix.** Correct both.

7. **F7 (minor) — Acknowledgements.**
   - **What is wrong.** The canonical paragraph says the assistant was used "to write the Lean proofs" and that "Every formalised statement is checked by the Lean kernel". It then says no statement is formalised. This is self-contradictory boilerplate.
   - **Fix.** Drop the Lean sentences, or reduce them to "no result of this paper is formalised".

8. **F8 (informational) — references.**
   - The key [GL21] belongs to a 2022 publication; consider [GL22].
   - The title of [R13] is the generic "Cameron–Liebler line classes"; verify it against the journal.

9. **F9 (informational) — mathematics (A).**
   - **Proposition 1.1.** Re-derived:
     - $c(P)=-S$;
     - total weight $(q^2+q)S$;
     - $x=(q+1)((q-1)v_2-q(q^2-R_f(0)))/D$, which equals the printed formula;
     - complement parameter $q^2-1-x$;
     - $AA^{\mathrm T}=(q^2+q)I+J$.
   - **Lemmas.** Lemma 2.1 complement dimensions are correct: T5 has 2 or 3, T4 in characteristic 2 has 2. In characteristic 3, $a\ne0$ is forced for T3. The κ reduction in Lemma 2.2 is valid because cubing is bijective.
   - **Remark 1.6.** The $H$ identity was re-derived: $s^2((r/s+s)^2+r/s+s+s^2)=s^3+sr+r^2$ in characteristic 2.
   - **Known examples.** All values and parameters (E), (F), (E$_2$) match the logs for every q.
   - Checked: no issue.

10. **F10 (informational) — prose versus code (B), numbers (D), q=32 (G).**
    - **Table 1 consistency.** Table 1 agrees with `census_summary.txt` after undoing `cluster.py`'s doubling, and with the `indep_q*` logs.
    - **q=32 split.** The 15376 + 492032 split per orientation is consistent across Theorem 1.2, Remark 1.6, Table 1 and `indep_exact32_q32_h1.log`/`indep_exact32_q32_h2.log`. The supersingular class comes from T1 and the ordinary class from T4/T5, as in `indep_pencils.log`.
    - **Cross-references.** All resolve; numbering is unique.
    - Checked: no issue beyond F1–F6.

11. **F11 (informational) — prior art (E) and limits (H).**
    - The claims match the gate. The first-kind wording is restricted correctly: "known cubic-surface families", with non-representation at q=29, 41, 53.
    - The sporadic examples are cited to [R12; B26e].
    - Conjecture 1.4, the class-level scope, the absence of a Lean core and the coverage limits are all stated plainly.
    - Checked: no issue.
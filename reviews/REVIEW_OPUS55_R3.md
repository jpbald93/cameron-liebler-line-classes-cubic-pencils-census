**Verdict: minor revision.** The mathematics checks out (Proposition 1.1's weight, line sums and parameter formula; Lemma 2.2; the Remark 1.6 identity), and the numbers match the deposit. Several statements are mis-justified, imprecise or unsupported as worded, notably a field-automorphism argument at $q=9$ that cites a $k$-odd result.

1. **F1 (minor) — §2 "Method", Remark 1.5 (q = 9).**
   - The paper says "for (E) in characteristic 3 with $k$ odd … so at $q=9$ a field automorphism sends the class to a shift of itself". This is a non sequitur, since $q=9=3^2$ has $k=2$.
   - Remark 1.5 also says at $q=9$ the complement of $\mathcal L_z$ "is a shift of it". The data do not establish this. `cls.c`/`cluster.py` identify vectors up to shifts and field automorphisms (`complement=3c14d0`). `indep_shiftcheck.py` only matches pencils to census classes shift-only; it does not test complements.
   - Theorem 1.3 at $q=9$ is unaffected, because it claims only membership in [B26e]'s census. The two shift claims are unsupported as written.
   - Fix: cite a result valid for $k$ even, or delete the $q=9$ sentence. For Remark 1.5, either run a shift-only complement check at $q=9$ (and $q=8,27,32$), or say "a shift or Frobenius image".

2. **F2 (minor) — Lemma 2.1.**
   - The statement reads "after a linear substitution and multiplication by a scalar", but the proof (and the $f_2$ complement) uses translations, so the statement needs an affine substitution. The gate row C9 says "affine".
   - The scalar factor is redundant: the next paragraph shows it is absorbed by $(s,r)\mapsto(es,er)$.
   - Fix: "after an affine substitution", and drop or explain "multiplication by a scalar".

3. **F3 (minor) — Proposition 1.1, Theorem 1.2, Table 1 caption.**
   - Proposition 1.1 says the complement "is the class given by $f$ with the two values interchanged". Under the definition (always $\{N=v_1\}$, $v_1<v_2$), no $f$ gives a class "with values interchanged".
   - The Table 1 caption says "A class and its complement in $\Omega$ come from the same polynomials". Theorem 1.2, by contrast, attributes (E) to the $3n$ T1 forms and the twist to the $n$ T2 forms. This is consistent only if one reads "come from" as "is $\{N=v_1\}$ or $\{N=v_2\}$ of".
   - Fix: define "comes from" once. Say $f$ gives $\{N=v_1\}$ and its $\Omega$-complement is $\{N=v_2\}$, and state the bracket convention with that word.

4. **F4 (minor) — Conjecture 1.4, $q=3^k$ with $k$ even.**
   - The conjecture covers $q=81$ (the next admissible case), where the only candidate is (E).
   - The paper cites (E) in characteristic 3 only via [B26f, Thm 1.4] "with $k$ odd". It does not say whether (E) is two-valued for $k$ even, apart from $q=9$, where it is observed.
   - Fix: state what is known about (E) for $3\mid q$, $k$ even, or restrict or qualify the conjecture there.

5. **F5 (informational) — §1, counting paragraph.**
   - The symmetry-group argument is heuristic. Order 6 for T1 gives three images of (E), but the T3 order 3 yields one normal form per shift, which is not explained.
   - It is already labelled a consistency check. Fix: keep it so labelled, or drop the group orders.

6. **F6 (minor) — §3.5.**
   - The row-rank argument ($AA^{\mathrm T}=(q^2+q)I+J$) is correct, but it sits under "What was not re-run or not checked". It also has no bearing on fingerprint collisions, which are discharged exactly in §3.3.
   - Fix: move it to §1 or the proof of Proposition 1.1.

7. **F7 (minor) — Header, §3.1, §3.2 (house format).**
   - "Final version, 2026-12-27", "`frozen_revision_r3`", "layer 12/13" and "two independent machines" are version and process tokens.
   - Fix: remove them from the paper text; keep them in the deposit.

8. **F8 (minor) — Acknowledgements.**
   - "used to write the Lean proofs" and "Every formalised statement is checked by the Lean kernel" read as contradicting §3.6 (no Lean core), even with the "wider project" gloss.
   - Fix: use the canonical no-Lean variant of the AI paragraph.

9. **F9 (informational) — Supplement.**
   - The shipped README still says "for q ≥ 23 the two-valued polynomials are exactly the known pencils" (a polynomial-level claim the paper disowns) and "`./cls 2 5` regenerates". The paper uses `./cls 2 5 45`.
   - NOTES gives the doubled type counts. REPRO §8 records this, but the paper does not.
   - Fix: add one sentence in §3.2 that README/NOTES are superseded where they disagree.

10. **F10 (informational) — §3.3, $q=27$ pencil identification.**
    - The text claims `indep_pencils.py` matches "at all thirteen $q$". The supplied logs show $q=27$ only via `indep_shiftcheck.log`; `indep_pencils_q27.log` is cited but not provided.
    - Fix: deposit the log or cite the shift-check log.

11. **F11 (minor) — §4 references.**
    - Günay–Lavrauw 2021, Asgarli–Ghioca 2025 and "the Hesse pencil survey" are named without bibliographic entries.
    - Fix: add the references or drop the names.

12. **F12 (informational) — Table 1 caption.**
    - The caption says "complements are listed by their parameter only", but the $q=17$ row prints "180 (16)".
    - Fix: harmonise the row with the caption.

13. **F13 (informational) — REPRO §9.**
    - The $H(s,r)$ bullet is duplicated. Fix: delete one copy.

Category checks:
- **Proposition 1.1:** $c$, line sums, $c(P)$, the parameter formula and the one-valued case recomputed; $x=144$ verified at $q=17$ first kind. No issue beyond F3.
- **Lemma 2.2:** verified, including the characteristic-3 duplicates (48/32, 468/260). No issue.
- **Remark 1.6:** the identity $H=O(r/s+s,s^2)$, $R_H$ and $N_U(H)=N_U(O)+q$ verified. No issue.
- **Parameters and complements:** all of Table 1 checked against $(q^2-1)/2$, $(q+1)(q-3)/2$, $(q+1)(q-2)/2$, $(q+1)^2/3$ and $q^2-1-x$. No issue.
- **Prose versus code:** $f_2$ complement, U list, third-value stop, $d$-translation, 2520-scaled $W$, integrality flag, canonical form, `cluster.py` doubling. No issue.
- **Verification record:** hashes, PASS/56, byte-identity (with the $q=32$ composite file), independent counts, geometry, exact canonical vectors. No issue beyond F9–F10.
- **$q=32$:** 30752+984064 as pair totals, 15376+492032 per class; T1/T2 supersingular and T4/T5 ordinary match `indep_pencils.log`. No issue.
- **Numbering and cross-references:** all resolve; no duplicate numbers. The gate's Draft v1 numbering is handled by the concordance. No issue.
- **Prior art:** EXISTS-FULL rows cited; the first-kind wording is restricted correctly to $q=29,41,53$. No issue beyond F11.
- **Limits:** the conjecture is stated as such, the absence of Lean is stated, and the class-level versus polynomial-level scope is plain. No issue.
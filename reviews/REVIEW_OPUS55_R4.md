**Verdict: minor revision.** The mathematics I could check holds: the Proposition 1.1 derivation, the Remark 1.6 identity and the Lemma 2.1 dimensions are correct, and Table 1 matches the deposited outputs and the independent logs. Several statements are stale or mis-worded, and the verification record misdescribes one independent program.

1. **F1 (minor) — Theorem 1.2, paragraph after the bullets.**
   - **What is wrong.** The text says "In Table 1 the bracketed counts of normal forms by type are totals over a class and its complement in Ω". Table 1 actually gives plain counts per directly attained orbit, for example 240 [T1: 66] and 288 [T2: 22] at q=23, and 27 [T1: 189, T2: 126, …] at q=8 (cf. `indep_q23.log`). The supplement errata and the table caption both say Table 1 gives plain counts. The doubled totals exist only in `census_summary.txt`.
   - **Why it matters.** The sentence is a leftover from the round-1 caption convention and directly contradicts the table.
   - **Fix.** Replace it with "the bracketed counts are the plain counts of the directly attained orbit; `census_summary.txt` gives the totals over a complementary pair".

2. **F2 (minor) — Table 1 caption versus Theorem 1.2 and Remark 1.5.**
   - **What is wrong.** The caption ends "…or (at q=5,9) a shift of the orbit itself". At q=17 both x=144 orbits also contain their Ω-complements as shifts. Remark 1.5 says so, and `indep_shiftcheck.log` confirms it (True for 3a950c and 131410). Theorem 1.2 already lists q=5,9,17.
   - **Fix.** Write "(at q=5,9,17)".

3. **F3 (minor) — Remark 1.6, the H identity.**
   - **What is wrong.** The argument contains two errors.
     - "The map (s,r)↦(r/s+s,s²) is a bijection from s≠0 onto {s≠0}" is wrong. The image is the set where the second coordinate is non-zero, i.e. {r′≠0} in O's variables.
     - "the locus y=0 of O" uses an undefined variable; it means r′=0, where O(s′,0)=0 gives q points at u=0.
   - **Note.** The conclusions R_H=R_O+1−q·1_{u=0} and N_U(H)=N_U(O)+q are correct; I re-derived H=O(r/s+s,s²) in characteristic 2.
   - **Fix.** Write "a bijection of {s≠0} onto {(s′,r′): r′≠0}; the locus r′=0 of O gives q points, all at u=0".

4. **F4 (minor) — Lemma 2.1 statement versus §2 and the census.**
   - **What is wrong.** The lemma reads "after an invertible affine substitution and multiplication by a scalar". The census does not divide out scalars: a scalar multiple is a shift, counted separately. §2 explains that the leading scalar is absorbed by (s,r)↦(es,er), using that cubing is bijective.
   - **Why it matters.** As stated, the lemma permits a normalisation that the enumeration does not use. It also leaves open whether the counts n=q−1 are per scalar class.
   - **Fix.** Drop "and multiplication by a scalar". Say in the proof that the leading coefficient of f₃ is made 1 by a linear substitution, because q≢1 (mod 3).

5. **F5 (minor) — §3.3 and VERIFICATION.md/REPRO.md §4, description of `indep_cls.c`.**
   - **What is wrong.** REPRO says the program uses "own GF arithmetic built on the first primitive polynomial — the same field labelling as `cls.c`", and the paper says it "shares with `cls.c` the field labelling". The code does something else:
     - `build_field` takes the first *irreducible* modulus with non-zero constant term, by a Frobenius test, not the first primitive one.
     - At q=9 that modulus is x²+1, which is not primitive, so the labelling differs from `cls.c`. Only `indep_geom.py` uses `find_cls_mod` (primitive).
   - **Why it matters.** The record misdescribes the evidence. The true situation is a stronger independence, since the counts agree despite a different labelling and possibly different T2/T3 representatives.
   - **Fix.** Correct the description in §3.3, REPRO and VERIFICATION, or report the labelling actually used.

6. **F6 (minor) — §3.3, "`check_numbers.py` recomputes Table 1".**
   - **What is wrong.**
     - The script's `TABLE1` holds only (x, shifts) multisets and the two totals; the bracketed by-type counts of the paper's table are printed but never compared.
     - Its q=17 checks hard-code `cls.c` hash prefixes ('3a950c', '131410'), so they are not independent of `cls.c`.
   - **Fix.** Either add the by-type counts to the comparison, or narrow the sentence to "recomputes the totals, parameters and shift counts; the bracketed counts are printed in `check_numbers.log`". The log does agree with the table.

7. **F7 (informational) — `indep_exact32.c`, pass 2.**
   - **What is wrong.** In the h2 pass, `addrec` stores the h1 parameter and period with the complement vector. `indep_exact32_q32_h2.log` therefore labels the complement classes with x=363, 495, … rather than 660, 528, …. The grouping and the collision count are unaffected.
   - **Fix.** Note this in REPRO, or print q²−1−x in pass 2.

8. **F8 (informational) — §3.3 and REPRO §5, geometry representatives at q=17.**
   - **What is wrong.** The "one representative per orbit, plus one with D=q" rule picked a second first-kind polynomial. No D=q form of the (E) class was geometry-checked. This is harmless because a class is checked once, but the sentence "one representative polynomial of every directly obtained orbit" should not suggest that D=q forms of (E) were covered.

9. **F9 (minor) — Theorem 1.3, first bullet.**
   - **What is wrong.** The phrase "comes from the eight polynomials s(s²+3r²)+br" reads as an exhaustive polynomial-level statement. What was established is eight T2 *normal forms* (8 non-squares b). Affine images of these are of course also polynomials giving the class.
   - **Fix.** Say "from the eight normal forms s(s²+3r²)+br, b a non-square (and their affine images)".

10. **F10 (minor) — §3 and audit layers.**
    - **What is wrong.** `LAYER14.md` audits r1 and `LAYER15_CLAIMS.md` audits r2. The text under review is r3, which has round-3 edits (Theorem 1.2 split, Table 1 plain counts, Remark 1.6 H). Yet §3.1/§3.4 present the audit as covering "every numbered statement" of this text. F1 and F2 are exactly the kind of stale r1/r2 residue a restatement audit on r3 would catch.
    - **Fix.** Re-run layers 14 and 15 on r3, or state that they cover r1 and r2.

11. **F11 (minor) — Acknowledgements.**
    - **What is wrong.** "…used to write the Lean proofs…" and "Every formalised statement is checked by the Lean kernel" are followed by "no numbered result … has a Lean formalisation". The canonical paragraph is self-contradictory for this paper.
    - **Fix.** Delete the Lean sentences, keeping only the final disclaimer, as §3.6 already does.

12. **F12 (informational) — `cls.c` header.**
    - **What is wrong.** The header still says "takes at most two values". The paper's §2 and the errata describe the program correctly, but the shipped code comment remains misleading. The errata note is adequate if kept with the deposit.

**Category checks**

- **(A)** Checked Proposition 1.1 and its proof (I recomputed S, c(P) and x), the one-valued case, AAᵀ, and the (E)/(F)/(E₂) values against the logs. Also Lemma 2.1 transitivity and the complement dimensions in characteristics 2 and 3 (T2 needs a≠0 in characteristic 2, T3 needs a≠0 in characteristic 3, both automatic), and Lemma 2.2 in characteristic 3. No issue beyond F3, F4 and F9.
- **(B)** Checked the code against §2: the covering U-list (48/468 versus 32/260), the d-translation, the third-value stop, the 2520 flag, the canonical form u↦y₀u^{p^j}, and the period and parameter formula. No issue beyond F12.
- **(C)** Checked hashes, smoke test, byte-identity, the q=32 composite file, timings and the not-done list against REPRO and logs. No overclaim except F5, F6 and F8.
- **(D)** Numbering 1.1–1.6, 2.1, 2.2, (1) and Table 1 is unique and all references resolve. The gate's stale labels (1.5/1.6/1.7) are disclosed. Numbers agree with NUMBERS.md and `census_summary.txt`.
- **(E)** The gate scoping is respected. The first-kind wording is careful in the abstract, §1 and Remark 1.5. Known pencils are cited to [B26f], the class census to [B26e] and the sporadic examples to [R12; B26e]. No issue.
- **(F)** The abstract is in range and has no citations. References and citations match. No host names or version tokens appear. Presentation issues are F11 only.
- **(G)** The q=32 bullet, Remark 1.6, Table 1 and the pencil log are consistent (supersingular → T1 class 0c02a0, ordinary → T4/T5 class b8d3e7; 15376+492032 per orientation). No issue.
- **(H)** Limits, the conjectural status, the absence of a Lean core and the class-level scope are stated plainly in §§1, 3.5–3.6 and 5. No issue.
**Verdict: minor revision.** The mathematics and the computations check out; the remaining defects are one false sentence in the abstract, inconsistent revision provenance, contradictory boilerplate, and a few overstated verification sentences.

**F1 (minor) — Abstract.** The abstract says the known families "have, together with their complements in Ω, the parameters $(q^2-1)/2$, $(q+1)(q-3)/2$, $(q+1)(q-2)/2$ and $(q+1)^2/3$". This is false for the complements, which have parameter $q^2-1-x$. Examples: 288 at $q=23$ is $(q+1)^2/2$; 336 at $q=23$ is $(q+1)(2q-4)/3$; 528 at $q=32$. None of these is in the list. The fix is to say that the families have these parameters and their complements in Ω have $q^2-1-x$. A further presentational point: the labels (E), (F), (E$_2$) are used in the abstract but defined only in §1. Either spell them out or drop them.

**F2 (minor) — Header, §3.1, records.** The revision provenance is inconsistent across the deposit:
- The header pins `records/frozen_revision_r6.txt`.
- §3.1 says "the final text is r5" and that reviews ran on "r1–r5 (rounds 1–5)".
- VERIFICATION.md §4–5 lists rounds r1, r2, r3, with "round 3 on r3 (final)".
- VERIFICATION.md, STATEMENT_SHEET and SUPPLEMENT_ERRATA all pin r5.

This makes it impossible to tell which text the layer records certify. Reconcile to a single final revision label and a single review-round count everywhere.

**F3 (minor) — Acknowledgements.** The paragraph says the assistant was used "to write the Lean proofs". It also says "Every formalised statement is checked by the Lean kernel". The paper has no Lean object, so this contradicts §3.6. Delete the Lean sentences and keep only the final statement that no result is formalised.

**F4 (minor) — §1, counting paragraph after Table 1.** The text says "for $q$ odd with $q\ge23$ the counts $3n$ (T1) and $n$ (T2, T3)". T3 occurs only for $q\equiv2\pmod3$; at $q=27$ there are 0 T3 forms. Change to "and $n$ (T2; and T3 when $q\equiv2\pmod3$)".

**F5 (minor) — §3.5 and STATEMENT_SHEET / VERIFICATION Layer 10.** Two verification sentences overstate what was checked:
- §3.5: "the reduction of Lemma 2.2 to monic $U$ is checked by the all-lines geometry at $q\le23$". The geometry run checks only the representatives of two-valued orbits. It does not test Lemma 2.2 in general. The lemma rests on its (trivial) proof, and rejections on the monic sublist are safe anyway. Say exactly this.
- Statement sheet / VERIFICATION Layer 10: "the parameter formula … checked against every T line". `check_numbers.py` only evaluates the formula and tests that $x$ is an integer. Rephrase as an integrality check.

**F6 (informational) — §3.3, `indep_geom.py`.** The extra-representative rule at $q=17$ was meant to pick a $D=q$ form. It actually picked a second first-kind polynomial ($b=5$). The paper describes this correctly, and §3.5 discloses that the 32 $D=q$ (E) forms are uncovered. Running one such form through the all-lines check would close the gap cheaply.

**F7 (informational) — References.** The key [GL21] refers to *Finite Fields Appl.* 78 (2022). Consider using [GL22], or note that 2021 is the online date.

**F8 (informational) — §2, Remark 1.6.** I verified the $H$ identity: $O(r/s+s,s^2)=s^3+sr+r^2$ in characteristic 2, $R_H=R_O+1-q\mathbf 1_{u=0}$, $N_U(H)=N_U(O)+q$, and the weights are equal. No issue.

Checked, no issue:
- **Proposition 1.1.** The weight, $c(P)=-S$, the total, and the parameter formula all hold; I recomputed $q=23$, $x=240$. The one-valued case and $AA^{\mathrm T}=(q^2+q)I+J$ uniqueness are correct.
- **Lemma 2.1.** The $\mathrm{PGL}_2$ orbit counts are right (stabilisers of order 3 and 2). The complement dimensions are right in characteristics 2 and 3; T3 in characteristic 3 needs $a\ne0$ and has it.
- **Lemma 2.2.** Correct, including the characteristic-3 forms.
- **Code against prose.** `cls.c` matches the prose: $U$ list sizes 48/468 against 32/260, early stop at a third value, the $2520q$ scaling, the canonical form, and the period.
- **Numbers.** Table 1, `census_summary.txt` and NUMBERS.md agree. The $q=32$ split of 15376 + 492032 per orientation agrees across the paper and the logs. The ordinary (T4/T5) and supersingular (T1/T2) attribution is confirmed by `indep_pencils.log`.
- **Remarks 1.5 and 1.6.** These agree with `indep_shiftcheck.log` (complement shifts at 5, 9, 17; Frobenius check).
- **Conjecture 1.4.** Stated as a conjecture, at class level, with the characteristic-2 and characteristic-3 caveat.
- **§4.** Matches the gate verdicts. The first-kind wording is correctly restricted.
- **§3.6, §5.** Honest about what is and is not proved and computed.
- **Cross-references.** All numbered statements, §-references, Table 1 and equation (1) resolve, with no duplicate numbers. The stale gate numbering is disclosed.
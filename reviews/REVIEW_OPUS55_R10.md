**Verdict: minor revision.** The mathematics and the census numbers check out against the code, the logs and `census_summary.txt`; the remaining problems are a mis-attributed log line, a few inaccurate sentences in the verification record, a stale AI paragraph, and some scoping wording.

1. **F1 (minor) — §3.3 / §3.5, the q = 17 D = q geometry check.** The paper says that at q = 17 "an extra representative is a $D=q$ form of the (E) class" and was checked on all lines. The deposited `indep_geom_11_17.log` does contain an extra q = 17 representative, but it is `ty=2 f2=[0,0,0] abc=[0,5,0] vals=(289,306) R0=9`. That is the first-kind polynomial $s(s^2+3r^2)+5r$, not an (E) form.
   - The current `indep_geom.py` selects the extra representative by the (E) fingerprint `3a950c…`, while the first-kind class is `131410`. So this log predates the code.
   - REPRO §5 cites `abc=[6,5,4]`, which appears in no shown log. The cited `indep_geom_17_dq.log` is not in the packet.
   - Why it matters: the only line-level evidence for the D = q (E) forms is not reproducible from what is shown.
   - Fix: deposit `indep_geom_17_dq.log` and rerun or relabel `indep_geom_11_17.log`. Otherwise drop the claim.

2. **F2 (minor) — Theorem 1.3, last sentence.** "`indep_pencils.log`, the $q=8$ and $q=11$ rows: (F) and (E$_2$) both map to the same fingerprint" is wrong for q = 11. There is no (E$_2$) at odd q. The log shows that (E) and (F) both map to `b7f19f`. Fix: "at $q=8$ (F) and (E$_2$), at $q=11$ (E) and (F), map to the same fingerprint."

3. **F3 (minor) — §3.3, the q = 32 exact comparison.** The text says the first pass of `indep_exact32.c` uses "the unscaled vector $V=v_2-qR_f$". The code divides $W$ and $D-W$ by their gcd before canonicalising, so it compares primitive vectors. Only `indep_fp32.c` uses unscaled vectors. The conclusion is unaffected, but the description is inaccurate. Fix: say "primitive integer vector of $V$" for `indep_exact32.c`.

4. **F4 (minor) — Acknowledgements.** The canonical paragraph says the assistant was used "to write the Lean proofs" and that "Every formalised statement is checked by the Lean kernel." In a paper with no Lean object this is confusing, even with the later disclaimer. Fix: drop the Lean sentences, or reduce them to "No Lean formalisation exists for this paper."

5. **F5 (minor) — §3.1 vs VERIFICATION.md §5.** §3.1 claims reviews "on the frozen revisions r1–r10 (rounds 1–10)". The deposited VERIFICATION.md lists rounds only through round 9 on r9. Fix: correct the round count, or add the round-10 block to the record.

6. **F6 (minor) — header and §3.3, "independent re-implementation".** §3.3 itself concedes that the programs were written by the same assistant and share most of the algorithms: the complement choice, the histogram translation, the early stop, the canonical form and the fingerprint recurrence. The header's unqualified "independent re-implementation" overstates this. Fix: in the header, say "a separately written re-implementation (same author/assistant, partly shared algorithms)".

7. **F7 (minor) — §2, "Within the polynomials of the form line times conic".** The reduction "$g(s)-\alpha sr^2$ … (if the conic has a term in $r^2$; a direct computation from the normal forms)" is asserted without the computation. The case where the conic has no $r^2$ term is left open. Fix: give the short computation, including the excluded case, or label the reduction as a remark without proof.

8. **F8 (informational) — Theorem 1.2, sporadic identification.** At q = 27 the "sporadic" (27,336) is the (E) class of [B26f, Thm 1.4]. At q = 32 the two (32,495) classes are the (E$_2$) classes. Calling them "the sporadic examples of [R12; B26e]" while also attributing them to the [B26f] families is correct only as an identification by invariants (§5). Fix: write "which [B26f] places in the families (E), (E$_2$)" at first mention.

9. **F9 (informational) — Abstract length.** The abstract is near the 350-word ceiling. Fix: count it, and trim the parenthetical parameter list if it exceeds 350.

Checked, no issue:
- **Proposition 1.1:** $c(P)=-S$, the parameter formula (re-derived), uniqueness via $AA^{\mathrm T}=(q^2+q)I+J$, and the one-valued case.
- **Lemma 2.1:**
  - transitivity, including the stabiliser of a rational point being transitive on conjugate pairs;
  - complement dimensions in characteristics 2 and 3 and otherwise;
  - separability of $m$ in characteristic 3.
- **Lemma 2.2:** the characteristic 3 translation and the covering list (48/468 vs 32/260).
- **Remark 1.6:** the $H=O(r/s+s,s^2)$ identity and $N_U(H)=N_U(O)+q$.
- **n = 13 at q = 27:** equivalent to period 13, i.e. invariance under $u\mapsto -u$.
- **Theorem 1.2, Table 1 and Theorem 1.3 numbers:** checked against `census_summary.txt`, `check_numbers.log` and the `indep_q*` logs, including:
  - the q = 17 split 48 T1 + 16 T2 at $D=2q$ plus 32 T2 at $D=q$, and 8 first-kind forms;
  - the q = 32 split 15376 + 492032 per orientation;
  - the T1/T4 supersingular/ordinary attribution, per `indep_pencils.log`.
- **D/q invariance under scalar multiples.**
- **Prose vs code:** field, complement, U list, early stop, flag, canonical form, period, parameter formula.
- **Reproduction claims:** the 21 hashes, the 56-line smoke test, and the q = 32 composite file.
- **Cross-references and numbering:** all resolve; there are no duplicates, and the gate's stale labels are documented.
- **Prior-art scoping:** consistent with the REFRAME gate, including the careful first-kind wording at q = 29, 41, 53.
- **Limits:** §5 and §3.6 state plainly what is not proved and that there is no Lean core.
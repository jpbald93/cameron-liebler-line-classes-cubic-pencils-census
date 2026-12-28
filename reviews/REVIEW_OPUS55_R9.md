**Verdict: minor revision.** The census is reproduced and independently re-implemented, and the mathematics of Proposition 1.1 and Lemmas 2.1–2.2 checks out. One verification sentence is contradicted by its own log, and several presentation and record inconsistencies need fixing.

1. **F1 (major) — §3.3, §3.5, Table 1 caption.**
   - The text says the all-lines geometry check includes "at $q=17$ an extra representative is a $D=q$ form of the (E) class". The deposited `indep_geom_11_17.log` does not show this.
   - Its two $q=17$ type-2 representatives are `f2=[0,0,0] abc=[0,3,0]` and `abc=[0,5,0]`, both with values $(289,306)$. These are $s(s^2+3r^2)+3r$ and $s(s^2+3r^2)+5r$, i.e. two **first-kind** polynomials, not (E) forms. REPRO §5 agrees: "one (E) and two first-kind".
   - The cause is in the selection code in `indep_geom.py`. The `elif` picks the first T2 line with $D=q$ whose `h1` has already been seen. It does not restrict to the (E) fingerprint `3a950c`, so it can pick a first-kind line.
   - The cited `indep_geom_17_dq.log` is not in the packet.
   - Why it matters: §3.5 lists this as the only line-level check of a $D=q$ (E) form.
   - Fix: restrict the selection to `h1==3a950c` with $D=q$, rerun, and ship the log. Otherwise delete the claim from §3.3, §3.5 and LAYER14.

2. **F2 (minor) — Abstract.** The abstract is roughly 380–400 words, above the 350-word limit. It also repeats the full parameter list and the census list. Cut both to one sentence each.

3. **F3 (minor) — Acknowledgements.**
   - The paragraph says the assistant was used "to write the Lean proofs" and that "Every formalised statement is checked by the Lean kernel". The paper has no Lean core (§3.6).
   - The disclaimer that follows does not cure the confusion.
   - Fix: drop the Lean sentences, or state once that Lean was used only in other papers of the project.

4. **F4 (minor) — §3.1 vs VERIFICATION.md §5.**
   - The paper says the reviews covered rounds r1–r9 and that the final text is r9.
   - VERIFICATION.md lists rounds 1–8 only and calls r8 "the final text".
   - Fix: reconcile the round list and the frozen-revision pointer.

5. **F5 (minor) — §3.3 (`indep_fp32.c`).**
   - The source header says the program "reports the fingerprint->x pairing", but it never fills `x` (it is always 0).
   - The six-orbit pairing at $q=32$ therefore rests on `indep_exact32.c`'s parameters plus fingerprint equality, as the paper's last sentence implies.
   - Fix: correct the header, or make the dependence explicit.

6. **F6 (minor) — §3.3.**
   - The text says `indep_cls.c` uses "the first irreducible quadratic and cubic forms (the same choices as `cls.c`)".
   - At $q=9$ the two programs build the field with different moduli. "First" is relative to element labels, so the forms of T2 and T3 differ there.
   - The counts agree, so no result is affected, but the parenthesis is false at $q=9$. Fix: say "same rule, possibly different forms at $q=9$".

7. **F7 (minor) — Theorem 1.3, last paragraph.**
   - "the classes themselves coincide up to shift (§3.3)" is supported for $q=8$ by the (F)/(E₂) pencil log.
   - It is supported for $q=11$ only via (E)→48 and (F)→48 (b7f19f).
   - Fix: cite the specific log lines (`indep_pencils.log`, $q=8,11$).

8. **F8 (informational) — §2 "Towards a proof".** The point count $N_U=\#X-(q+1)=q^2+q(\tau-1)$ and the $q+1$ points at infinity check out, given monic $U$ and that cubing is bijective. The plane at infinity is the curve $f_3(s,r)=\lambda^3$, whose rational points are $(s:r:\lambda)$ with $\lambda=f_3(s,r)^{1/3}$, one for each $(s:r)$, hence $q+1$. No issue.

9. **F9 (informational) — Lemma 2.1, T3 in characteristic 3.** The fixed form $s^3+as^2r+br^3$ is separable only if $a\ne0$. The paper's choice via $X^3+aX^2+b$ irreducible ensures this, but the lemma should say so for $3\mid q$.

Checked: Proposition 1.1 (the weight, $c(P)=-S$, the parameter formula re-derived, the complement, the one-valued $\varnothing$/$\Omega$ case including total $q^2-1$); the complement dimensions of Lemma 2.1 in characteristic 2 and 3; Lemma 2.2; scalar invariance of $D/q$. No issue.

Checked: Table 1 and the Theorem 1.2 bullets against `census_summary.txt`, `check_numbers.log` and the `indep_q*.log` files ($3n$/$n$/$n$, $n=13$ at $q=27$, the $q=32$ split 15376+492032 per orientation, T1→supersingular and T4/T5→ordinary per `indep_pencils.log`); the $q=17$ split 48+16+32; Remark 1.5 against the shift-check log. No issue.

Checked: the prose-vs-code description of `cls.c` and `cluster.py` (the covering U list in characteristic 3, 48/468 vs 32/260; the stop at a third value; the $2520$ scaling and integrality flag; the canonical form; the doubling in `cluster.py`). No issue.

Checked: the prior-art scoping against GATE (REFRAME; C2 and C3 cited; first-kind wording restricted correctly; sporadic examples cited to [R12; B26e]); references cited vs listed; numbering, with the stale gate labels explained. No issue.

Checked: the limits statements (§3.5, §3.6, §5). Conjecture 1.4 is labelled a conjecture, is class-level, and its $q=32$ coverage is correctly scoped. No issue.
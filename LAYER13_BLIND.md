# LAYER13_BLIND — blind restatement of the numbered statements

Text: the mathematical part (definitions and the numbered statements of Proposition 1.1, Theorem
1.2, Table 1, Theorem 1.3, Conjecture 1.4, Remarks 1.5 and 1.6, Lemmas 2.1 and 2.2) was extracted
from the frozen revision r1 (`PAPER.md` sha256 `f06748f1…66ce3`) by `layer13/blind_text_r1.md`
(10,734 chars): proofs, method, verification, prior art, acknowledgements and references removed;
citation keys stripped (the text says "a line through ..." etc.).

Blind writer: `gemini-4-argon` (a model different from the assistant that wrote the paper), given
only the blind text and the instruction to restate each numbered statement as a self-contained
LaTeX proposition with all hypotheses and quantifiers explicit, to add no results and no proofs,
and to list ambiguities. Prompt `layer13/prompt_blind_argon.txt`; raw answer
`layer13/BLIND_RESTATEMENT_ARGON.raw.md` (12,207 chars, 59 s, 2026-12-27T05:29:43–05:30:42Z, no
other source or tool).

## Comparison, item by item

| item | blind restatement | comparison with the printed statement |
|---|---|---|
| Eq (1) | CL class: characteristic vector in the row space; real c with $\sum_{Q\in\ell}c(Q)=\mathbf 1_{\mathcal L}(\ell)$ and $\sum_Q c(Q)=x$ | identical |
| Prop 1.1 | all definitions ($R_f$, $N_U$, two-valued, $D$, $\Omega$, $U_\ell$), the weight c, c(P) so lines through P sum 0; four numbered conclusions: line sums 0 or 1 and the Ω formula; class $\{N_{U_\ell}=v_1\}$ with x; complement $q^2-1-x$; one-valued gives ∅ or Ω | identical to the printed statement; the blind writer made one slip (it wrote $f\in F$ for "polynomial over F") — the blind text itself has $f\in F[s,r]$ |
| Thm 1.2 | q-list, class conclusion, "via Proposition 1.1", three bullets with 3n T1 / n T2 / n T3 / q=32 counts 93, 31, 30752, 984064 and D=2q,3q; n=13 at q=27; bracketed counts totals over the pair | restatement of the r1 text; the final text differs (reconciliation below) |
| Table 1 | all 13 rows and the caption convention | identical |
| Thm 1.3 | q-list; classes in [B26e]; more polynomials than the list; q=17 first kind 8 polynomials s(s²+3r²)+br, b non-square, values q², q²+q; (E) also 32 D=q forms; q=5,9 single class first kind; q=8,11 single pair | identical |
| Conj. 1.4 | q ≥ 23, class-level statement, shifts/none; even q the two pencils or twists; "at the level of classes the list is complete" | identical |
| Rem 1.5 | [B26e] class list + L_z at 29,41,53; non-representation at 29,41,53; two orbits of the second kind, complements and correlation images; q=17 L_z and (E), complements shifts; q=5,9 single class | identical in content; restated in five numbered points |
| Rem 1.6 | q=32 ordinary from 30752+984064 T4/T5, not sorted; supersingular 93 T1 and 31 T2; norm 31 T3, D=3q | identical (pre-revision text) |
| Lemma 2.1 | f = f₃+f₂+as+br+d; T1–T5 with fixed irreducible n, m; f₂ in a fixed complement of the span of the partials | identical |
| Lemma 2.2 | invariance under U(κλ+κ'), reduction to λ³+aλ+b (3∤q) / λ³+aλ²+c, λ³+bλ+c (3∣q) | identical except that the blind writer added $\kappa\ne0$ (see Ambiguity 2) |

## Ambiguities reported by the blind writer and dispositions

1. **"f ∈ F" shorthand.** The blind text says $f\in F[s,r]$; the restatement's "$f\in F$" is the
   writer's slip. No change.
2. **κ ≠ 0 in Lemma 2.2.** Valid: a substitution needs $\kappa\in F^*$ (for $\kappa=0$ the
   invariance is false). **Applied**: Lemma 2.2 now says $\kappa\in F^*$, $\kappa'\in F$.
3. **Explicit polynomial for (F).** Valid: the text describes $R_f$ through trace and norm without
   a bivariate polynomial. **Applied**: added $f(s,r)=\mathrm{N}(x_0+se_1+re_2)-1/27$ with
   $\mathrm{Tr}\,x_0=1$ and $e_1,e_2$ a basis of $\ker\mathrm{Tr}$ (used in `indep_pencils.py`).
4. **"in the census of all classes with this group in" (Thm 1.3).** Artefact of stripping the
   citation key; the printed paper cites [B26e]. No change.
5. **Undefined "class of the first kind", "$\mathcal{L}_z$", "orbits of the second kind".** Valid
   for a reader without [B26e]. **Applied**: Theorem 1.3 and Remark 1.5 now define $\mathcal{L}_z$
   (the class of [FMX15; DDMR16] and [B26c] with parameter $(q^2-1)/2$) and the orbits of the
   second kind (the classes with parameter $(q^2-1)/2$ other than $\mathcal{L}_z$).
6. **The count depends on the choices of n, m, the complement and on d / scalar multiples.** The
   blind text contained only the statements, not §2; the paper (§2) fixes n, m (first irreducible
   without a root), the complement, and runs a, b, d over F; every scalar multiple is listed
   separately. **Applied** (clarity): §2 and Lemma 2.1 now say this explicitly (fixed forms, the
   covering list of cubics, scalar multiples counted separately).

## Additional remarks the blind writer's Ambiguity 6 led to in the paper

The revised §2 explains the covering (non-irredundant) list of cubics in characteristic 3, the
multiplicities being list counts, the 2520q scaling and the integrality flag, the shift and field
automorphism equivalence, and the invariance of the known classes under field automorphisms up to
shifts.

## Limits

The blind writer's "read only the blind text" is self-reported; its tool history is not auditable
here. The restatement is a prose/LaTeX restatement (no Lean object exists for this paper).


## Final-text reconciliation (added 27 December 2026, after the review rounds)

The blind restatement was made from r1. The statements changed afterwards, and the final text agrees
with the restatement in the following way:

- Theorem 1.2: the count bullets were split (class (E) 3n T1, twist n T2; q=32 split); Table 1 now
  lists each directly attained orbit with its own by-type counts and marks the complement-added
  entries "= complement of x" (the r1 sentence "the bracketed counts are totals over the pair" is
  superseded; it contradicted the r1 table and was replaced in r4). The restated mathematical
  content (the three bullets, n = 13 at q=27) is unchanged.
- Conjecture 1.4: rewritten at class level with "the class (E) or its complement in Omega", the
  definition of "gives a class" in Proposition 1.1, and the note on q=27, 23; content unchanged.
- Remark 1.5: L_z, the first and second kind, and the q=5,9,17 coincidences defined; content as
  restated.
- Remark 1.6: adds the characteristic-2 example H(s,r)=s^3+sr+r^2 (the blind restatement predates
  it); the q=32 counts are now "15376 T4 and 492032 T5 each for the class and its complement".
- Lemma 2.1: "after an invertible affine substitution" (no scalar; the scalar is absorbed in the
  leading form as the proof says); Lemma 2.2: kappa in F^*, kappa' in F.
All other items (Eq (1), Proposition 1.1, Theorem 1.3, Table 1 rows) are unchanged in content.

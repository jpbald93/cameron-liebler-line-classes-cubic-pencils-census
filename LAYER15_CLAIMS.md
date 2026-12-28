# LAYER15 — claim by claim against the signed prior-art gate

Text audited: `PAPER.md` sha256 from `records/frozen_revision_r2.txt` (revision r2, after the round-1 reviews); the versions audited before r2 are in round-1 triage. Signed gate: `GATE.md` (frozen 2026-12-27T05:10Z, decision REFRAME, 16 rows).
Search evidence: `SCOUT.md`, `scout_raw/`, `records/rodgers_check_census.md`.

| # | claim or statement of the paper | gate verdict (row, source) | what the paper may say — and does say |
|---|---|---|---|
| 1 | eq. (1), the CL criterion used in Proposition 1.1 | `EXISTS-FULL` (C2): [CL82; P91; B26f, Lemma 2.1]; [B26e, §1] | cited in §1 and in the proof of Prop 1.1; not claimed ("A function on the lines … is the characteristic function … [B26f, Lemma 2.1]") ✓ |
| 2 | known pencils (E), (F), (E₂): polynomials, two values, parameters, twist/complement | `EXISTS-FULL` (C3): [B26f] Thms 1.1, 1.4, 1.5, 1.7, 1.8, Rem 8.5; [B26e] Table 2 | listed as "the known examples from the cubic polynomials of [B26f]"; cited; §4 says they are EXISTS-FULL rows, not claimed ✓ |
| 3 | Proposition 1.1: explicit weight and parameter from R_f; two-valued gives a class | `EXISTS-PARTIAL` (C1): criterion classical; the explicit weight/parameter formula not located | §4: "Proposition 1.1 (the explicit weight and parameter from R_f were not found elsewhere; the criterion is classical)" ✓; no first-ness language |
| 4 | Theorem 1.2 and Table 1: census for q ∈ {23,27,29,32,41,47,53,59}, at the level of classes, with the normal-form counts | `NONE-FOUND` (C4, C5): SCOUT §0–1 (no classification of two-valued cubic pencils in OpenAlex, arXiv, GitHub, Mathlib d7415179, Zenodo; [B26e] is a class census, [B26d] enumerates q≤19) | claimed as the paper's computation ("census; computation"); the classes are attributed to [B26f]; §5 says the polynomial-level classification is not proved and fails for even q (Remark 1.6: H) ✓ |
| 5 | Theorem 1.3 (q ≤ 17): class-level facts; q=17 first kind from eight polynomials; D=q forms | `EXISTS-PARTIAL` (C6): class lists [B26e] Table 2; [B26c], [FMX15; DDMR16], [FMRXZ21]; cubic-pencil part new | §1: "gives a class that is in the census of all classes with this group in [B26e]"; the polynomial list and the 32 D=q forms are stated as computation; §4 records the split ✓ |
| 6 | Conjecture 1.4 (all q ≥ 23, a shift of (E) or its complement, (F), or the (E₂) classes or their complements; class level) | `NONE-FOUND` (C7): no earlier statement; a conjecture | "Conjecture 1.4", "No proof is attempted beyond the reduction to normal forms", §5 "is a conjecture and is not proved"; "the only even q in the census is q=32"; no priority claim ✓ |
| 7 | Remark 1.5: class list = Table 1 + L_z at 29,41,53; non-representation at 29,41,53; complement/correlation; q=17 case; q=5,9 case | `EXISTS-PARTIAL` (C8): [B26e] Thm 1.7(a), Table 2; [B26f] Prop 8.4, Rem 8.5; new: non-representation at q=29,41,53 | §4 lists the split; the text attributes the class list to [B26e], the duality to [B26f, Prop 8.4], and claims only the non-representation (from the census) ✓; "checked for all lines at q=5,11,17,23,29,41,53 and q=9,27" matches [B26f] §10.1 ✓ |
| 8 | Remark 1.6: q=32 ordinary T4/T5 counts, supersingular T1/T2, norm T3 | `EXISTS-PARTIAL` (C15): [B26e], [B26f] Thms 1.5, 1.7, 1.8; counts new | cites [B26e]; states "these were not sorted into affine classes" ✓ |
| 9 | Lemma 2.1 (normal forms) | `NONE-FOUND` (C9): elementary, standard algebra | stated with proof; no priority claim beyond the search record ✓ |
| 10 | Lemma 2.2 (cubic reductions) | `NONE-FOUND` (C10): elementary | stated with proof ✓ |
| 11 | §2 method and Checks (1)–(3) | `NONE-FOUND` (C11): computation; Check (1) re-done here | described in §2; §3.3 reports the re-done check ✓ |
| 12 | §2 towards a proof: trace formula, Eckardt point, W(E₆) | `EXISTS-PARTIAL` (C12): [B26f, §4], Props 4.4, 7.5 | cited in the text ("[B26f, §4]", "[B26f, Propositions 4.4 and 7.5]"); the monodromy computation is "not done" ✓ |
| 13 | §4 search record and Rodgers | `NONE-FOUND` (C13, R1): SCOUT; Rodgers thesis full text 0 "cubic"; the sporadic (27,336), (32,495) prior [R12; B26e] | search record with counts and coverage limits; "Morgan Rodgers' work … 0 occurrences of 'cubic' … recorded in [B26e, Table 2]"; sporadic examples "cited, not claimed" ✓ |
| 14 | §1 framing: "known cubic-surface families … come from a cubic f"; counting paragraph | `EXISTS-PARTIAL` (C14): [B26e] Table 2; arithmetic from outputs | restricted to the cubic-surface families (E),(F),(E₂) in the abstract and §1; the counting sentence for q odd ≥ 23 verified (3+1+1 per shift), q=27 half shifts, q=32 additional T4/T5 forms ✓ |
| 15 | §3–§5 verification, limits, no Lean core | records; `NONE-FOUND`-type records | §3.6 states no Lean core; §5 lists what is not claimed; §3.5 the un-run checks ✓ |

## "What is new" sentence against the gate (as of r2; superseded in part — see Final-text reconciliation)

The paper does not carry a separate "what is new" sentence; §4 ("The gate") states which rows are
`NONE-FOUND` and are the paper's claims: "the census of Theorem 1.2 and Table 1; the cubic-pencil
content of Theorem 1.3; Lemmas 2.1 and 2.2 as stated; the method of §2 and its checks; the search
record; Conjecture 1.4 (stated as a conjecture, with no claim that it is proved)". That list is
exactly the gate's `NONE-FOUND` rows; `EXISTS-FULL` rows are cited as known; `EXISTS-PARTIAL` rows
keep only their named new part. No first-ness language appears.

## Coverage limits carried from the gate

OpenAlex/arXiv indexing lags; paywalled 2025–2026 issues seen through indexing only; MathSciNet and
zbMATH not queried for this question; unindexed or private manuscripts cannot be excluded; the
claim about what is new is a statement about the sources searched (SCOUT §4), not an absolute
negative.


## Final-text reconciliation (added 27 December 2026, after the review rounds)

The gate (frozen) and this table were made before the r3/r4 edits. In the final text:
- §4's list of claims is: `NONE-FOUND` rows = the census of Theorem 1.2 and Table 1, the method of
  §2 and its checks, the search record, the statement of Conjecture 1.4; plus the named new parts
  of the `EXISTS-PARTIAL` rows = Proposition 1.1's explicit formula, the q=17 cubic-pencil analysis
  of Theorem 1.3, the non-representation at q=29,41,53 of Remark 1.5, the normal-form counts of
  Remark 1.6. Lemmas 2.1 and 2.2 are called standard reductions and not claimed as contributions.
  This matches the gate's verdicts (2 EXISTS-FULL cited; 6 EXISTS-PARTIAL; the rest NONE-FOUND).
- The gate's frozen labels "Conjecture 1.5, Remarks 1.6–1.7" are an internal slip of the sheet; the
  author's original draft and the paper number the statements Conjecture 1.4, Remarks 1.5–1.6
  (GATE concordance).
- Table 1's convention changed to plain counts per directly attained orbit (complement-added entries
  marked); no claim changed.
- All statements are at class level; the polynomial-level classification is not claimed (gate C7 /
  framing decision 2 superseded in the GATE concordance; PAPER §1, §5, Remark 1.6).
- The search counts were re-verified on 27 December (62, 33, 33, 18, 17, 0, 16; Rodgers 0 "cubic");
  the references [AD09], [GL22], [AG25] are search hits only, not prior art on the claims.
- Final novelty scoping (round 9, Fable F1; PAPER §1 "What is new here", §4, GATE concordance):
  for q = 23, 27, 32, 47 the class-level conclusion of Theorem 1.2 is a corollary of [B26e] and
  Proposition 1.1; the census adds (i) L_z not attained at q = 29, 41, 53, (ii) q = 59, (iii) the
  directly attained orbits (complement of (F) never directly attained for q >= 23), (iv) the
  normal-form counts and D/q. Gate row C4 is therefore partial (EXISTS-PARTIAL in the concordance;
  frozen verdict column unchanged).

**Verdict: minor revision** — I found no false numbered statement and every number I recomputed agrees with the deposit, but the verification record overstates or misdescribes several checks and contains internal inconsistencies that must be fixed.

**Checked without finding an error (A, B, D, G, H).**
- **Proposition 1.1.** The Ω line sums, the direction-independence of the sum through P, c(P) = −S, the total (q²+q)S and the parameter formula are correct. I re-evaluated the formula on logged data: q=23 gives 240, q=17 first kind gives 144, q=5 (F) gives 12. The one-valued construction gives parameter q²−1, and the consequence R_f(u) = v/q agrees with the q=5 log (v=15, 20, 25 with R₀=13, 9, 5).
- **Lemmas 2.1 and 2.2.** The complement dimensions hold for every type in characteristics 2, 3 and others. In characteristic 2 the irreducible quadratic automatically has a ≠ 0, and in characteristic 3 the irreducible cubic automatically has a ≠ 0, so the partials are independent where claimed. The covering-list counts 48/32 and 468/260 are consistent with the orbit arithmetic.
- **Remark 1.6.** The identity H = O(r/s+s, s²) holds in characteristic 2, with R_H = R_O + 1 − q·1_{u=0} and N_U(H) = N_U(O) + q.
- **Table 1 and the q-list.** The thirteen admissible q and the next four (71, 81, 83, 89) are right. All 13 rows match `census_summary.txt` (undoubled), the `indep_q*.log` files and the normal-form totals 4q⁴+q⁵, 4q⁴+q⁶, 3q⁴+2q⁵. All parameter identities and complement sums check.
- **q = 32 (G).** The split 2·15376 = 30752 and 2·492032 = 984064 is correctly described as class plus complement. The attribution supersingular = T1 (complement T2) and ordinary = T4/T5 is supported by `indep_pencils.log`, `indep_fp32_q32.log` and the two `indep_exact32` logs. The total 1,014,971 = 155 + 1,014,816 is right.
- **Conjecture 1.4.** It is stated as a conjecture at class level. Even q with q ≢ 1 (mod 3) forces k odd, so (E₂) is defined wherever it is invoked.
- **Prose versus `cls.c` (B).** The W scaling, the flag, the early stop, the d-translation, the value ordering, the MAXQ bound, the U list and the `cluster.py` doubling are described accurately, apart from F8.
- **Limits (H).** Sections 3.5, 3.6 and 5 say plainly what is not proved; no issue.
- **Cross-references (D).** Both inventories resolve: Proposition 1.1, Theorems 1.2–1.3, Conjecture 1.4, Remarks 1.5–1.6, Lemmas 2.1–2.2, equation (1) and Table 1. There are no duplicate numbers and no stale labels in the paper; the gate's old labels are explained in §4.

**Findings**

**F1 (minor) — §3.1, VERIFICATION §4–§5.** The review history is stated three incompatible ways. The paper says "on the frozen revisions r1–r5 (rounds 1–8 …)". VERIFICATION §4 says "rounds r1–r8; all reports received". VERIFICATION §5 lists six rounds, on r1–r6. On any reading the final text r8 has not been through a completed round. Fix: state exactly which revision each round saw, and say that r7→r8 edits were not independently reviewed (or review them).

**F2 (minor) — §3.1, LAYER13.** "It was blind-restated by an independent model" does not say the restatement was made from r1 only. Since then Table 1's convention, Theorem 1.2's bullets, Conjecture 1.4 and Remark 1.6 (the polynomial H) have changed. LAYER13's own table still records "bracketed counts totals over the pair … identical", which the final text contradicts. The "final-text reconciliation" is an author-side note, not a blind check. Fix: say "blind-restated on r1; not repeated on the final text", or repeat it.

**F3 (minor) — §3.3, independence overstated.** The paper says `indep_cls.c` was "written from the definition without `cls.c`" with "own complement of the span of the partials, own irreducible quadratic and cubic forms". The source shows otherwise:
- `find_irred_quad` and `find_irred_cubic` use the same search order as `cls.c`, so they select the same n and m.
- The complement is the same first-monomial choice.
- `canonW` and `fnv` are near-verbatim copies of `canon`, down to the constants 1469598103934665603, 1099511628211 and +1000003.
- The "own field arithmetic" differs from `cls.c` only at q=9. For the nine prime q it is integer arithmetic mod p. At q=8, 27, 32 the first irreducible modulus is also the first primitive one (x³+2x+1 at q=27; every irreducible is primitive when q−1 is prime).

The later sentence "shares … the design" partly concedes this, but the two sentences conflict. What matters is that the specific choices of n, m and the complement are never varied, and §3.5 already concedes the f₃ reduction is checked by no program. Fix: delete "own" for the forms and complement, and say the field tables coincide for 12 of 13 q. Preferably rerun one or two q with a different irreducible n, m and a different complement, and brute-force all cubic polynomials at q=5 (5¹⁰ polynomials × 8 cubics is feasible) to test Lemma 2.1 mechanically.

**F4 (minor) — Remark 1.5, Theorem 1.3, §2 Check (2), LAYER14 row 13.** The claim "By [B26e] the base classes … are those of Table 1 together with the first-kind class" is an exhaustion claim in both directions. All the names used (𝓛_z, second kind, the sporadic (27,336) and (32,495)) depend on it. It rests on a manual comparison with [B26e, Table 2]; the deposit has no transcription of that table and no script. LAYER14 row 13 attributes the agreement to `check_numbers.py`, which contains no [B26e] data. Fix: deposit the [B26e] Table 2 rows (parameter, orbit sizes) and a mechanical comparison, and correct LAYER14. In Theorem 1.2, qualify the sentence "are the sporadic examples … of [R12; B26e]" with "(identified by parameter and number of shifts; §5)", since it sits inside a theorem labelled "computation".

**F5 (minor) — §3.3, `indep_exact.py`.** The paper says the script verifies "for every direct orbit, the complement map lands in a computed orbit". The code only tests `comp.get(comp[v]) == v` when `comp[v]` is itself a direct vector. For the T3 orbits (complement not direct) nothing is tested. The docstring item "class sizes equal the independent enumeration's h1-class counts" is not coded either: the sizes are printed and compared by eye (REPRO §9 "with the same class sizes"). Fix: reword to what is tested, or add the assertions.

**F6 (minor) — §3.3 and §3.5, q=17 geometry.** `indep_geom.py` announces an extra representative "(q=17) one with D=q", but the rule `D != 2*q` on an already-seen h1 picks a second first-kind polynomial (`abc=[0,5,0]`). §3.5 discloses that no D=q form of the (E) class is covered; these 32 forms are the main new q=17 claim of Theorem 1.3. Fix: select on the (E) fingerprint with D=q and rerun (about 80 s by the log).

**F7 (informational) — §3.3, what the all-lines check tests.** Two listed outcomes are algebraic identities in the script, not independent evidence:
- "the lines of sum qD are exactly {N_{U_ℓ}=v₁}": the line sum equals q·v₂ − q·N_ℓ computed from the same table R[norm].
- "invariant under a generator of the norm-1 group": the weight is a function of N(v).

The real content is that all sums lie in {0, qD} on every line, the count x(q²+q+1), and the sums through P. The script also evaluates N_ℓ at v₀+λ³d rather than v₀+λd; this is harmless because cubing is a bijection, but should be commented. Fix: describe the check accordingly.

**F8 (minor) — §2, prose versus code.** The paragraph listing what `cls.c` prints omits the shift period `per`. Every "(shifts)" entry of Table 1 and n=13 at q=27 come from it. It is computed for multiplicative shifts only, without Frobenius. `cluster.py` assigns `per` of W to the complement class as well (`perc` is unused). Fix: add one sentence.

**F9 (minor) — NUMBERS.md, reproducibility.** The documented command passes three arguments to `check_numbers.py`. The fourth then defaults to `{BASE}/census_summary.txt`, i.e. `supplement_unpack/outputs/census_summary.txt`. But `run_census.sh` and the README place `census_summary.txt` in the supplement root, and the 22-file count fits that. As written the command should fail unless an undeclared copy exists. Fix: give the four-argument command or correct the default. Also say that "an explicit copy of the table" means the hard-coded `TABLE1` dictionary; it matches the printed table (I compared all 13 rows), but the match is manual.

**F10 (minor) — Proposition 1.1, proof text.**
- "Conversely, a one-valued f has c≡0 …" is not a converse; rephrase. Consider stating the useful corollary: f is one-valued iff R_f is constant on F*, and then q | v.
- "The set Ω is itself a class with parameter q²−1" is asserted without reason. Add: Ω is the complement of the disjoint union of the star of P and the lines of π, and P ∉ π.
- The complement statement (parameter q²−1−x) is used throughout but appears only after the proposition; move it in or cite it.

**F11 (informational) — Lemma 2.1, proof.** "forms with a repeated root give T4 and T5" omits the reason the repeated root is rational (conjugate roots have equal multiplicity and the degree is 3). "separable irreducible" is redundant over a finite field. One clause fixes each.

**F12 (minor) — deposit hygiene and stale records (F of the remit).**
- `indep_geom_23_27.log` is kept although superseded. It ends in a traceback exposing a host path and agent identifier (`/home/work/.genteam/agents/agent_r7dvtqfv8ctz/…`).
- `namecheck.py` itself ships the forbidden host names and IP addresses as string literals, and carries a stale key `GMP18`.
- LAYER14 and LAYER15 cite `[GL21]`; the paper's key is `[GL22]`.
- LAYER14 row 4 lists eight q for the pencil match; the statement sheet says thirteen.
- REPRO §4 omits the complement entries for q=53 and 59, and §9 repeats a line.

Fix: remove or redact, and align the records.

**F13 (minor) — Acknowledgements.** "was used to write the Lean proofs and the Python checking scripts" and "Every formalised statement is checked by the Lean kernel" are vacuous for this paper and have to be patched by two disclaimers. The paragraph also omits that the C census program `cls.c` and the C re-implementations were written by the assistant; that is stated only in §3.3. "checked each numbered statement against its informal counterpart by hand" has no meaning without a formal counterpart. Fix: within the canonical paragraph's constraints, name the C programs and drop or adapt the counterpart sentence.

**F14 (informational) — front matter, abstract, references.**
- The supplement is pinned by a 40-hex truncation of a SHA-256 hash, which reads as a SHA-1; give the full hash or the usual short form.
- The abstract is about 330–345 words depending on how formulas are counted. That is inside the limit but close. It has no citations and is consistent with the body, including the careful first-kind wording for q=29, 41, 53.
- The reference list is unordered: [B26e] precedes [B26c], and [AD09], [GL22], [AG25] are appended. Every entry is cited and every citation resolves.

**(C) Reproduction record.** Otherwise supported: 21/21 hashes, 56 smoke-test lines (8+9+8+9+11+11), the twelve byte-identical files and the q=32 composite. The timings quoted in §2 and §3.2 match REPRO. Check (1) totals are right: 13200 = 25·528, 54450 = 121·450, 90776 with mixed factors. The ×q² at q=5 and 11 holds for the total only because T5 has no two-valued forms there; this is worth a clause. §3.6 is honest.

**(E) Prior art.** The scoping matches the gate: 2 EXISTS-FULL rows cited, 6 EXISTS-PARTIAL rows claimed only in their named parts, 8 NONE-FOUND rows. The search counts match SCOUT. The known pencils are cited to [B26f], the class census to [B26e], and the sporadic examples to [R12; B26e]. Coverage limits are stated. No issue beyond F4.
**Verdict: minor revision.** The computation is reproduced and the mathematics of Proposition 1.1 and Lemmas 2.1–2.2 is correct, but the abstract, the Acknowledgements and two identification claims say more than the deposit supports, and several textual and record defects need correction.

**F1 (major) — Abstract vs Theorem 1.2/Remark 1.6/§5.**
- *What is wrong.* The abstract says "For q=23,27,29,32,41,47,53,59 the only two-valued cubic polynomials are the known pencils". This is a polynomial-level claim. At q=32 the 30752 T4 and 984064 T5 forms were not sorted into affine classes, and §5 says "the polynomial-level statement is not verified there".
- *Odd q.* No step checks that each two-valued T1, T2 or T3 normal form is affinely equivalent to g(s)−sr², g(s)−νsr² or the norm pencil. What is checked is that each gives the same class, and that the counts 3n, n, n fit the symmetry heuristic ("the counts fit the list exactly").
- *Why it matters.* This is the headline claim, and it contradicts the paper's own limits section.
- *Fix.* Either:
  - restate the abstract at class level ("give only the classes of the known pencils"); or
  - add a check that maps each two-valued T1/T2/T3 form to the named pencil by an explicit affine substitution. This is cheap: at most 290 forms per q.

**F2 (major) — Abstract, "For q≤17 there are more two-valued polynomials but no further classes".**
- *What is wrong.* At q=17 the first-kind class 𝓛_z (x=144, 4 shifts) is a class not given by (E), (F) or (E₂). Theorem 1.3 says only that the q≤17 classes lie in [B26e]'s census.
- *Fix.* Write "no classes outside the census of all classes with this group; at q=17 the first-kind class arises in addition to those of the known pencils".

**F3 (major) — Acknowledgements.**
- *What is wrong.* The paragraph says the assistant was used "to write the Lean proofs" and that "Every formalised statement is checked by the Lean kernel". There is no Lean core (§3.6, §5, statement sheet).
- *Why it matters.* It is a false statement about the evidence base.
- *Fix.* Delete both phrases. Use the canonical AI paragraph for a paper without formalisation.

**F4 (major) — Theorem 1.2 at q=41,47,53,59; §3.5.**
- *What is wrong.* The theorem asserts the classes found are "the classes of (E), (F), (E₂) … a shift of one, or the complement". The identification by canonical weight vector (`indep_pencils.py`) was run only for q≤32 (§3.5; REPRO §7). For q=41,47,53,59 the identification rests on equal parameters and normal-form types.
  - At q=41 and q=53 there are two distinct classes with x=(q²−1)/2.
  - [B26e] also has 𝓛_z with the same parameter.
  - So parameter matching does not identify the class.
- *Fix.* Run `indep_pencils.py` at q=41,47,53,59; it is far cheaper than the census. Otherwise restrict the class identification in Theorem 1.2 to q≤32 and state the weaker claim for the other q.

**F5 (major) — Header/house format.**
- *What is wrong.* The header has "Final version, 2026-12-27" (a version token) and "pinned at `PAPER.md` sha256 `0000000`" (a placeholder hash). It also uses internal process vocabulary ("AFM verification record", "layer 12", "layer 13", `LAYER14.md`, task names in §3).
- *Fix.*
  - Remove the version token.
  - Insert the real hash or delete the pin.
  - Move process vocabulary to the deposit.

**F6 (minor) — §3.2, "25 files, 21 in SHA256SUMS … `sha256sum -c` holds for all files".**
- *What is wrong.* Only 21 files are covered; four are unchecked.
- *Fix.* Say "for all 21 listed files" and name the four unlisted ones.

**F7 (minor) — §2, canonical hash.**
- *What is wrong.* "Two polynomials give the same class … exactly when these agree" is stated of a 64-bit FNV hash. Collisions are possible, and `cluster.py` groups by a 6-hex prefix only for display, by full hash for grouping.
- *Undocumented code behaviour.* The paper does not say:
  - that the weights are scaled by 2520·q/D;
  - that the integrality flag tests divisibility of (v₂−qR)·2520 by D;
  - that the U list of `cls.c` for p=3 contains duplicates (nU = 48 at q=9 and 468 at q=27 in `cls.c`, against 32 and 260 in `indep_cls.c`). The duplicates are harmless for the value set.
- *Fix.*
  - Say "exactly when the canonical vectors agree (compared by hash; collision probability negligible)".
  - Document the 2520 scaling and the integrality flag.
  - Note the duplicates and the difference in nU between the two implementations.

**F8 (minor) — Table 1, bracket convention.**
- *What is wrong.* The caption says bracketed counts are "totals over the pair". For classes equal (up to shift) to their own complement (q=17: "[T2: 8]" and "[T1: 48, T2: 16+32]") they are single counts. `cluster.py`/`census_summary.txt` double-count these as {2:16} and {1:96, 2:96}, which explains the stale NOTES.md figures ("16 type-2 pencils", "96 type 1 + 96 type 2").
- *Fix.* State the convention for self-complementary classes. Correct NOTES.md or flag it as superseded.

**F9 (minor) — Remark 1.6.**
- *What is wrong.* "the class of the ordinary type comes from 30752+984064 normal forms". Per `indep_q25.log` these are totals over the ordinary class (15376+492032) and its complement (15376+492032). Theorem 1.2's bullet is correct ("in all").
- *Fix.* Say "the ordinary class and its complement in Ω come from …".
- *Checked.* The T1/T2 (supersingular) versus T4/T5 (ordinary) attribution is supported by `indep_pencils.log` (0c02a0 = T1, b8d3e7 = T4).

**F10 (minor) — Proposition 1.1.**
- *Proof gap.* The proof omits lines in π, which have sum 0 because all their weights vanish.
- *One-valued case.* "A one-valued f gives the empty class or Ω" is vacuous: D is undefined and no weight is specified.
- *Fix.*
  - Add one sentence on lines in π.
  - Either define the one-valued construction or delete the clause.
- *Checked.* The weight, the parameter formula (verified, e.g. q=23, x=240), the choice of c(P) and the complement parameter q²−1−x are correct.

**F11 (minor) — Lemma 2.1.**
- *What is wrong.* "after an affine substitution and multiplication by a scalar". Scalars are absorbed by s↦as, r↦ar, since cubing is bijective. That absorption is why each class appears with all n shifts among the normal forms.
- *Fix.* State this; otherwise the reader expects scalar multiples to be identified.
- *Checked.* PGL₂ transitivity, the T4/T5 repeated-root cases and the complement dimensions (T4 char 2: 2; T5 char ≠3: 2; T5 char 3: 3; otherwise 1) are correct. The totals 4q⁴+q⁵, 4·27⁴+27⁶ and 3·32⁴+2·32⁵ agree with Table 1.

**F12 (minor) — Theorem 1.2, "n = 13 for q = 27, where R_f(−u)=R_f(u)".**
- *What is wrong.* The reason is unexplained.
- *Fix.* Add one clause: g(s)=s³+c₀s and sr² are odd, so f is odd, the weight is invariant under u↦−u, and the shift period is (q−1)/2.

**F13 (minor) — Theorem 1.3 / Remark 1.5, "class of the first kind", 𝓛_z.**
- *What is wrong.* These terms are used without definition or source.
- *Further gap.* "Every two-valued cubic … gives a class that is in the census of [B26e]" is checked by parameter and shift count only (Check 2), not by weight equality.
- *Fix.*
  - Define 𝓛_z with [FMX15; DDMR16].
  - Say how membership in [B26e] was established.

**F14 (minor) — Conjecture 1.4.**
- *What is wrong.* "the two pencils of (E₂) or their twists": twists of (E₂) are not defined anywhere.
- *Fix.* Say "or their complements in Ω".
- *Checked.* The conjecture is labelled as a conjecture and is correctly at class level for even q.

**F15 (minor) — References.**
- *What is wrong.* [B26d], [DDMR16], [FMX15], [I25] and [R13] are listed but never cited.
- *Fix.* Cite them (e.g. [FMX15; DDMR16] for 𝓛_z, [R13; I25] for the sporadic examples) or remove them.

**F16 (minor) — Supplement and records.**
- *README.* README.md says "Not done: an independent implementation" and "for q ≥ 23 the two-valued polynomials are exactly the known pencils". Both are now stale or overclaimed.
- *NUMBERS.md.* The D/q entries for q=8 are swapped: "1–4 (27), 1–3 (36)" against `check_numbers.log` (27: 1,2,3; 36: 1,2,3,4).
- *Running times.* NOTES gives q=27 as ~30 min against §2's thirteen minutes.
- *Fix.* Update all three.

**F17 (informational) — §3.3.**
- *Shared choices.* `indep_cls.c` uses "the same field labelling as `cls.c`" (first primitive polynomial), and the same type representatives and complements. It is therefore independent in code but not in every choice.
- *Unshipped data.* The 1,014,816 q=32 T4/T5 lines are not shipped, so their class membership is reproducible but not inspectable in the deposit.
- *Fix.* Say both.

**F18 (informational) — Gate numbering.**
- *What is wrong.* GATE.md and SCOUT.md use Draft v1 numbering (Conjecture 1.5, Remarks 1.6–1.7, "§3 towards a proof"). The paper uses Conjecture 1.4, Remarks 1.5–1.6 and §2.
- *Fix.* Add a concordance line in `LAYER15_CLAIMS.md` or GATE.md.

**Checked, no issue:**
- *Lemma 2.2.* Correct in characteristic 2, 3 and ≠3, and it matches the U loop of `cls.c`.
- *Known examples (E)/(F)/(E₂).* The two values and parameters agree with all logs.
- *Table 1 against data.* Every number agrees with `census_summary.txt`, `NUMBERS.md` and the `indep_q*` logs.
- *Remark 1.5.* Consistent with the data; the q=17 complement-is-a-shift statement agrees with the hashes 131410 and 3a950c.
- *Check (1).* The q² factors hold (13200, 54450), and q=8 is correctly excluded.
- *Geometry check.* The all-lines results at q≤17 support Proposition 1.1.
- *§3.6.* The no-Lean argument is honest.
- *§4 scoping.* Consistent with the signed REFRAME gate: (E)/(F)/(E₂) are cited to [B26f], the class list to [B26e], and the sporadic examples to [R12; B26e].
- *First-kind wording in the abstract.* Correctly restricted to the named families.
- *Abstract form.* No citations; length within range.
- *Internal apparatus.* Every cross-reference in the paper resolves to a printed item, and there are no duplicate numbers.
- *§5.* States plainly what is not proved.
---
paper: PaperCubicCensus
gate_version: 1
claims_frozen_at: 2026-12-27T05:10:00Z
prior_art_started_at: 2026-12-27T05:10:00Z
prior_art_finished_at: 2026-12-27T05:25:00Z
formalization_started_at: null
decision: REFRAME
---

# GATE — Pencils of plane cubics and Cameron–Liebler line classes: a census for q ≤ 59

**Input.** `cl-cubic-pencils-census-paper.pdf` (Draft v1, 26 December 2026, 5 pp, sha256
`c716ccd7…55de`) and `cl-cubic-pencils-census.zip` (25 entries: 22 files and 3 directories; sha256 `795d2799…c909`, 21 lines in
SHA256SUMS). Fresh unpack: `supplement_unpack/`; task #60, `AFM/PaperCubicCensus/`.

**Timing disclosure.** Pre-formalisation gate on a paper with **no Lean core** (see "Lean decision"
below): no `.lean` file exists and none is planned, so `formalization_started_at` is null. The gate
was frozen before any edit of the paper and before the reproduction runs. The input paper's own
search of 26 December 2026 (§4 "Record") was re-run and extended on 27 December 2026 (SCOUT.md §0);
"not found" means not found in the sources searched (SCOUT.md §4).

**Scope.** Rows follow the numbered statements of Draft v1 in printed order, plus the known
pencils it cites, the §2 computation record, the §3 discussion, and a dedicated Rodgers row. Draft
v1 is 5 pp and has no abstract-level theorem beyond Proposition 1.1, Theorem 1.2, Theorem 1.3,
Conjecture 1.5, Remarks 1.6–1.7, Lemmas 2.1–2.2.

## Claim sheet (frozen at `claims_frozen_at`)

| id | claim (with hypotheses) | Lean name (planned) | relies on |
|----|--------------------------|---------------------|-----------|
| C1 | **Proposition 1.1.** q a prime power, q ≢ 1 (mod 3), F = F_q, E = F_{q³}, N the norm, PG(3,q) = PG(E⊕F), P = ⟨(0,1)⟩, π = {t=0}, Ω = lines missing P and not in π. For f ∈ F[s,r] put R_f(u) = #{(s,r): f(s,r)=u}, N_U(f) = Σ_{λ∈F} R_f(U(λ)) over cubics U without a root in F. If f is two-valued with values v1 < v2, D = v2−v1, c(⟨(v,1)⟩) = (v2/q − R_f(Nv))/D (v ≠ 0), c(⟨(v,0)⟩) = 0, c(P) chosen so lines through P sum to 0, then every line has sum 0 or 1, {ℓ∈Ω: N_{U_ℓ}(f) = v1} is a Cameron–Liebler line class in Ω with parameter x = (q+1)((q−1)v2 + q(R_f(0)−q²))/D, the lines with value v2 form the complementary class in Ω (parameter q²−1−x), and a one-valued f gives ∅ or Ω. | — (no Lean core; see Lean decision) | C2, C9, C10 |
| C2 | **CL criterion used in the proof of Proposition 1.1.** A function c on the points whose line sums lie in {0,1} has {ℓ: Σ_{Q∈ℓ}c(Q)=1} a Cameron–Liebler line class with parameter Σ_Q c(Q) (classical row-space criterion; cited as [B26f, Lemma 2.1]). | — (cited) | [CL82], [P91], [B26f, Lemma 2.1] |
| C3 | **Known pencils (E), (F), (E₂) of [B26f].** (E) q odd: f = g(s)−sr² (g a cubic permutation polynomial, g(0)=0), values q²−2q, q², x = (q²−1)/2 (q≡1 mod 4) or (q+1)(q−3)/2 (q≡3 mod 4); twist g(s)−νsr² complementary in Ω. (F) q≡2 (mod 3): norm pencil, R_f(u) = #{trace 1, norm u+1/27}, values q²−2q, q²+q, x = (q+1)²/3. (E₂) q = 2^k, k odd: f = r(s²+s+r) (ordinary) and f = s(r²+sr+1) (supersingular), x = (q+1)(q−2)/2. | — (cited) | [B26f] Thms 1.1, 1.4, 1.5, 1.7, 1.8; [B26e] Table 2 |
| C4 | **Theorem 1.2 (census, q ∈ {23,27,29,32,41,47,53,59}).** Every two-valued cubic polynomial over F_q gives one of the classes of (E), (F), (E₂) of [B26f], a shift of one, or the complement in Ω of one. In the normal forms of Lemma 2.1: for q odd there are 3n normal forms with three rational points at infinity and n with one, all with D = 2q; for q≡2 (mod 3) there are n with no rational point at infinity, with D = 3q; n = q−1 except n = 13 for q = 27, where R_f(−u) = R_f(u). | — (computation) | C9, C10, C11; new |
| C5 | **Table 1 (census counts).** Number of normal forms tested, two-valued and one-valued counts, classes (parameters, shifts), normal forms by type T1–T5, for all thirteen q = 5, 8, 9, 11, 17, 23, 27, 29, 32, 41, 47, 53, 59. | — (computation) | supplement outputs; new |
| C6 | **Theorem 1.3 (small fields q ∈ {5,8,9,11,17}).** Every two-valued cubic gives a class in the census of [B26e], but there are more two-valued polynomials than (E), (F), (E₂) give. At q = 17: the first-kind class (parameter 144, four shifts) comes from the eight polynomials s(s²+3r²)+br, b a non-square, values q², q²+q; the (E) class comes, besides the 64 normal forms with D = 2q, from 32 normal forms with one rational point at infinity and D = q. For q = 5, 9 the single class found is the first kind; for q = 8, 11 a single pair of classes because the parameters of (E)/(E₂) and (F) coincide. | — (computation) | [B26e] Table 2; new cubic-pencil content |
| C7 | **Conjecture 1.5.** For every prime power q ≥ 23 with q ≢ 1 (mod 3), the two-valued cubic polynomials over F_q are, up to affine substitutions and scalar multiples: (E) and its twist for q odd; (F) for q≡2 (mod 3); for q even, the two pencils of (E₂) or their twists. Stated as a conjecture; no proof claimed (Draft v1 §3 gives only a normal-form reduction). | — (conjecture) | new statement |
| C8 | **Remark 1.6 (the other classes of [B26e]).** By [B26e] the classes with this cyclic group for q ≤ 53 are those of Table 1 plus the first-kind classes for q≡1 (mod 4); at q = 29, 41, 53 these do not appear in Table 1 (not given by cubic polynomials in the sense of Proposition 1.1), at q = 5, 9, 17 they do; for q≡1 (mod 4) the two classes with parameter (q²−1)/2 in Table 1 are complements in Ω and correlation images of shifts of each other ([B26f, Prop 8.4]) and are the two orbits of the second kind of [B26e]. | — (cited + census) | [B26e] Thm 1.7, Table 2; [B26f] Prop 8.4, Rem 8.5; new: non-representation at 29, 41, 53 |
| C9 | **Lemma 2.1 (normal forms).** Every cubic f ∈ F[s,r] is, after an affine substitution and a scalar multiple, f = f₃+f₂+as+br+d with f₃ one of T1 sr(s+r), T2 s·n(s,r), T3 m(s,r), T4 s²r, T5 s³ (n fixed irreducible quadratic, m fixed irreducible cubic), and f₂ in a fixed complement of span{∂f₃/∂s, ∂f₃/∂r} in the space of quadratic forms; the complement has dimension 1 except T4 in characteristic 2 and T5 in characteristic ≠ 3 (dimension 2) and T5 in characteristic 3 (dimension 3); the symmetry group of f₃ is not divided out. | — (elementary) | PGL₂(q) 3-transitivity; new as stated |
| C10 | **Lemma 2.2 (list of cubics).** N_U(f) is unchanged under U(λ) ↦ U(κλ+κ′); every cubic without a root is brought to λ³+aλ+b if 3 ∤ q, and to λ³+aλ²+c (a ≠ 0) or λ³+bλ+c if 3 ∣ q. | — (elementary) | new as stated |
| C11 | **§2 method and Checks (1)–(3).** cls.c enumerates the normal forms, computes R once per (f₃,f₂,a,b) at d = 0, evaluates N_U over the cubics of Lemma 2.2 without a root, stops at the third value; cluster.py groups by the canonical weight hash (u↦y₀u^{p^j}) and computes x by Proposition 1.1. Checks: (1) full enumeration without the translation reduction (f₂ over all quadratic forms) for q = 5, 8, 11: same classes, two-valued count multiplied by q² for q = 5, 11; (2) parameters and shifts agree with [B26e]; (3) the pencils of [B26f] appear with D = 2q, 3q. | — (computation) | supplement; reproduced here (validation (1) re-done, program not shipped) |
| C12 | **§3 towards a proof.** For smooth X_{f,U}: f(s,r) = U(λ), N_U = q²+q(τ−1) with τ the trace of Frobenius on the Picard group ([B26f, §4]); for (E) the curve f=0 is a line and a conic meeting in an Eckardt point; for (F) three conjugate lines (nine lines, a pair of Steiner trihedra); for irreducible U this forces Frobenius into a small part of W(E₆) ([B26f, Props 4.4, 7.5]); a monodromy computation is not done; the q = 17, D = q examples show a proof must use the size of q. | — (discussion) | [B26f] §4, Props 4.4, 7.5 |
| C13 | **§4 search record.** Search of 26 December 2026: OpenAlex relevance query 62 records (first 25 read); OpenAlex 33 records since 2021 with "Cameron-Liebler" in title or abstract; arXiv two queries; GitHub only the author's repositories; Mathlib commit d7415179 no file; Zenodo 15 records; "not checked: the thesis of Rodgers". | — (framing) | SCOUT.md; Rodgers thesis now read |
| C14 | **§1 framing: known families and counting sentence.** "The known families with this group (parameters (q²−1)/2, (q+1)(q−3)/2, (q+1)(q−2)/2, (q+1)²/3) all come from cubic f"; "the counts fit the list exactly": sr(s+r) has symmetry group of order 6, a polynomial of type (E) has three images (the choice of the line), a twist one, the norm pencil one, so per scalar multiple there is one pencil of type (E), one twist and (q≡2 mod 3) one norm pencil and nothing else. | — (cited + arithmetic) | [B26e] Table 2; [B26f]; counts verified from outputs |
| C15 | **Remark 1.7 (q even).** For q = 32 the class of the ordinary type comes from 30752+984064 normal forms of types T4 and T5 (repeated factor), not sorted into affine classes; the supersingular type and the norm pencil behave as for odd q. | — (computed) | [B26e] (two x=495 classes), [B26f] Thms 1.5, 1.8; counts new |
| R1 | **Rodgers check.** No publication, preprint, arXiv item, repository, Zenodo record or coauthor paper of M. Rodgers, and not his PhD thesis (full text), concerns cubic pencils or two-valued N_U. The thesis contains the sporadic examples (27,336) and two (32,495) (a dual pair) found by orbit search, and the families ½(q²−1) (q<200) and ⅓(q+1)² (q≤128); these are already recorded in [B26e] Table 2. | — (audit row) | records/rodgers_check_census.md |

## Verdicts

| id | verdict | locator | consequence |
|----|---------|---------|-------------|
| C1 | `EXISTS-PARTIAL` | SCOUT.md §0–2; criterion classical [CL82; P91; B26f Lemma 2.1]; the explicit weight c from R_f and the parameter formula x were not located in the sources searched | cite the criterion; claim the explicit two-valued translation and formula; proof is 6 elementary lines, checked here |
| C2 | `EXISTS-FULL` | [B26f, Lemma 2.1] (Cameron–Liebler [CL82], Penttila [P91]); [B26e, §1] | cite, never claim as new |
| C3 | `EXISTS-FULL` | [B26f] Thms 1.1, 1.4, 1.5, 1.7, 1.8 and §1; [B26e] Table 2; [B26f] Rem 8.5 (twist = complement) | cite; not this paper's result |
| C4 | `NONE-FOUND` | SCOUT.md §0–1: no classification of two-valued cubic pencils in OpenAlex (62 relevance; 33 CL since 2021), arXiv (33 CL entries; 18 "pencils of cubics"), GitHub, Mathlib d7415179, Zenodo (16, all author's); [B26e] lists the classes, not the cubic-pencil census; [B26d] enumerates classes for q≤19 | the paper's main claim (computation) |
| C5 | `NONE-FOUND` | same; computation reproduced in `REPRO.md`, numbers in `NUMBERS.md` | claim as the census table |
| C6 | `EXISTS-PARTIAL` | [B26e] Thm 1.7, Table 2 (q=5,8,9,11,17 rows); [B26c] / [FMX15; DDMR16] for the first-kind class L_z; [FMRXZ21] for q=8,11; the cubic-pencil analysis at q=17 (the eight polynomials, the 32 normal forms with D=q) is new | cite class-level existence; claim only the cubic-pencil part |
| C7 | `NONE-FOUND` | no earlier statement found; a conjecture must be labelled as one; its even-q clause is stronger than what q=32 verifies at class level (see Framing decisions 2) | state as a conjecture; no first-ness language beyond the search record |
| C8 | `EXISTS-PARTIAL` | [B26e] Thm 1.7(a), Table 2 (orbits 4, 28↔28 at q=29; 40↔40 at 41; 52↔52 at 53; q=17: 4,16); [B26f] Prop 8.4 and Rem 8.5 | cite the class list and duality; claim the non-representation at q=29,41,53; the q≡1 (mod 4) sentence must be corrected (Framing decisions 5) |
| C9 | `NONE-FOUND` | elementary (PGL₂(q) sharp 3-transitivity; translation); no earlier statement located; standard algebra | claim as an elementary lemma |
| C10 | `NONE-FOUND` | elementary (cubing is a bijection of F since q ≢ 1 mod 3; translation); no earlier statement located | claim as an elementary lemma |
| C11 | `NONE-FOUND` | computation record; reproduced from a fresh unpack (local + two machines, `REPRO.md`); Check (1) is not shipped and was re-implemented here | claim the method; report validation re-done |
| C12 | `EXISTS-PARTIAL` | [B26f, §4], Prop 4.4, Prop 7.5 (trace formula; Eckardt point; W(E₆) restriction); the monodromy plan is not a result | cite; keep as discussion, no claim |
| C13 | `NONE-FOUND` | re-run 27 Dec 2026: SCOUT.md §0 (OpenAlex 62 and quoted 33; arXiv 33 CL / 18 pencils of cubics; GitHub 17 repos; Mathlib d7415179; Zenodo 16). Rodgers thesis now read (R1) | replace "not checked" by the Rodgers check; record the refreshed counts |
| C14 | `EXISTS-PARTIAL` | [B26e] Table 2 confirms the class parameters; the sentence "all come from cubic f" must be restricted to the families (E),(F),(E₂) of [B26f] (L_z at q=29,41,53 is not); the counting sentence was verified from the outputs | cite; restrict wording (Framing decisions 4, 7) |
| C15 | `EXISTS-PARTIAL` | [B26e] (q=32: two classes x=495); [B26f] Thm 1.5 (ordinary class), Thm 1.8 (supersingular class), Thm 1.7 (norm); the normal-form counts are new | cite the classes; claim the counts |
| R1 | `NONE-FOUND` | `records/rodgers_check_census.md`; Rodgers thesis full text (sha256 `034fad0e…18fd`) has 0 occurrences of "cubic"; the sporadic (27,336), (32,495) are prior ([R12], [B26e]) | no Rodgers content on this question; cite [R12] for the sporadic examples |

## Decision: REFRAME

Two rows are `EXISTS-FULL` (C2, the classical CL criterion; C3, the known pencils of [B26f]).
They are cited, not claimed. Everything this paper claims as new is a `NONE-FOUND` row (C4, C5,
C9, C10, C11, C13, C7's statement) or a named new part of an `EXISTS-PARTIAL` row (C1's explicit
formula, C6's cubic-pencil analysis at q=17, C8's non-representation at q=29,41,53, C15's counts).

## Framing decisions (applied in the house-format paper)

1. **Known pencils.** (E), (F), (E₂) and their shifts/twists/complements are [B26f] (now a Zenodo
   preprint, DOI 10.5281/zenodo.25673978, 27 December 2026; the reference in Draft v1 says "Draft
   v6, unpublished"); the list of all classes with this group for q ≤ 53 is [B26e] (DOI
   10.5281/zenodo.25667539, 26 December 2026); the class enumeration for q ≤ 19 is [B26d] (DOI
   10.5281/zenodo.25546305). None is claimed new.
2. **The conjecture.** State it as a conjecture. For q odd and q≡2 (mod 3) the census verifies the
   polynomial-level statement for q ∈ {23,…,59}; for q even the measure at q=32 is at class level
   only (ordinary normal forms not sorted into affine classes), so Draft v1's "polynomials with
   the counts of the two pencils" must be replaced by an explicit class-level statement or by a
   remark that the polynomial-level even-q clause is not verified at q=32.
3. **Rodgers.** Draft v1 §4 says the thesis "was not available"; it was obtained and read (in task
   #57 and re-grepped here). Replace the sentence by the Rodgers check: no cubic-pencil content;
   the sporadic (27,336) and (32,495) (dual pair) are prior and agree with the census.
4. **Abstract.** "The known families with this group (parameters …) all come from cubic f" must
   name the families (E), (F), (E₂) of [B26f]; the first-kind family L_z (same parameter
   (q²−1)/2) is not from cubic polynomials at q=29,41,53 (Remark 1.6 itself says so).
5. **Remark 1.6.** Draft v1's sentence "For q≡1 (mod 4) the two classes with parameter
   (q²−1)/2 in the table are complements of each other in Ω … these are the two orbits of the
   second kind in [B26e]" is false at q=17 (the two x=144 classes are L_z and the (E) class, each
   self-complementary) and has no two-class instance at q=5, 9 (one class each). Restrict it to
   q=29,41,53 and state the q=17 case separately. "for all lines when q ≤ 29" is also stale:
   [B26f] Prop 8.4 is checked for all lines at q=5,11,17,23,29,41,53 (and 9,27).
6. **Theorem 1.2 counting sentence.** "for a class with n shifts there are 3n normal forms with
   three rational points at infinity and n with one" compresses two facts: the 3n T1 normal forms
   give the (E) class (3 per shift: the three factors of sr(s+r)), the n T2 normal forms give the
   twist. The bracketed counts in Table 1 are totals over the complementary pair; make this
   explicit.
7. **Counting paragraph "the counts fit the list exactly".** Verified from the outputs
   (66 = 3·22 T1 and 22 = 1·22 T2 at q=23; 84 = 3·28 and 28 at q=29; 39 = 3·13 and 13 = 1·13 at q=27). Claim as a consistency check, not as a proof.
8. **Theorem 1.3 at q=17** should name the two values q², q²+q and D=q for the first-kind
   polynomials, and note the (E) class also has 32 normal forms with D=q (already in Draft v1).
9. **Lean core.** Decided: none. The main claims are exhaustive computations (up to 7.6·10⁸ normal
   forms per field) and a conjecture; the general lemmas (2.1, 2.2) are classical algebra and
   Proposition 1.1 is a short deduction from the classical criterion [B26f, Lemma 2.1]. A Lean core
   would formalise restatements not used by the main results; stated explicitly in the paper
   (Verification / Limits).

## Not checked / gaps

- Paywalled 2025–2026 issues are seen through OpenAlex/arXiv only; MathSciNet and zbMATH were not
  searched for this question (the CL-side coverage of the series scouts is cited).
- The search cannot exclude unindexed or private manuscripts.
- [FMRXZ21], [FMX15], [DDMR16], [R12], [B26e], [B26f], [B26d], [I25] were read earlier in the
  series scouts (PaperCLCubic `scout_raw/`, PaperNormGeneral); for this gate the relevant passages
  were re-read: [B26e] Thm 1.7 and Table 2; [B26f] Props 8.4, Rem 8.5; [R12] full text grep.


## Concordance and corrections (added 27 December 2026, after the frozen sheet; no verdict changed)

- The frozen sheet labels the statements by the numbers used in its own text (with its slip for
  Conjecture/Remarks noted above). In the house-format paper the numbering is: Proposition 1.1 (C1); known pencils (C3); Theorem 1.2 and Table 1 (C4,
  C5); Theorem 1.3 (C6); Conjecture 1.4 (C7, called Conjecture 1.5 above); Remark 1.5 (C8, called
  Remark 1.6 above); Remark 1.6 (C15, called Remark 1.7 above); Lemmas 2.1 and 2.2 (C9, C10); the
  "towards a proof" discussion is §2 (called §3 above); §2 method and Checks (1)-(3) are C11.
- C4's sheet row describes Theorem 1.2 as in Draft v1; the house-format Theorem 1.2 splits the
  Draft's compressed count sentence into the class (E) (3n T1) and its twist (n T2), and the q=32
  case into supersingular + complement (93 T1, 31 T2) and ordinary + complement (30752 T4, 984064
  T5, 15376 + 492032 per class); the verdict is unchanged (NONE-FOUND).
- C4 re-scoped at the reviews (round 9, Fable): for q = 23, 27, 32, 47 the class-level conclusion
  is a corollary of [B26e] and Proposition 1.1; the census adds (i) the non-attainment of L_z at
  q = 29, 41, 53, (ii) q = 59, (iii) the directly attained orbits (the complement of (F) is never
  directly attained for q >= 23), (iv) the normal-form counts and D/q. In the gate's language C4 is
  therefore EXISTS-PARTIAL (the verdict column is left as frozen; the paper says this in §1 and §4).
- C5: Table 1 prints the two-valued counts; the one-valued counts are in `census_summary.txt` and
  `NUMBERS.md` only. Wording only.
- After the reviews (27 December 2026) the claims of the paper are exactly the NONE-FOUND rows
  (Theorem 1.2 and Table 1; the method and its checks; the search record; the statement of
  Conjecture 1.4) plus the named new parts of the EXISTS-PARTIAL rows (Proposition 1.1's explicit
  weight and formula; the q=17 cubic-pencil analysis of Theorem 1.3; the non-representation at
  q=29,41,53 of Remark 1.5; the normal-form counts of Remark 1.6). Lemmas 2.1 and 2.2 are
  standard and not claimed as contributions.
- "Lean decision": there is no Lean core (Framing decision 9).
- Timing note: the claim sheet and verdicts were frozen at 05:10-05:25Z from the search; the locator
  cells of C5, C11 and C14 (and framing decision 7) were completed after the reproduction runs
  (later on 27 December) and cite records that did not exist at the freeze; no verdict changed.
- Numbering note: the sheet's labels "Conjecture 1.5", "Remark 1.6", "Remark 1.7" were an internal
  slip of the sheet; the author's Draft v1 PDF itself numbers these statements Conjecture 1.4,
  Remark 1.5, Remark 1.6 (as does its README and this paper).
- The frozen C7 (Conjecture) and Framing decision 2 are superseded in one respect: the paper states
  Conjecture 1.4 and all theorems at the level of the classes of Proposition 1.1, and expressly does
  not claim the polynomial-level classification (PAPER.md §1, §5, Remark 1.6: explicit
  characteristic-2 counterexample; the census at q=8, 32). Nothing in the frozen sheet is evidence
  for a polynomial-level claim.
- The frozen C3 wording about "g (a cubic permutation polynomial)" is also superseded: the paper's (E)
  names the explicit polynomial g(s)=s^3-3s^2+3s (3 nmid q) or g(s)=s^3+c_0 s with -c_0 a non-square
  (3 | q), and notes that g(s)=s^3 gives the one-valued s^3-sr^2; no assertion about an arbitrary
  cubic permutation polynomial is made or verified. The gate's C3 verdict (EXISTS-FULL, cited)
  stands for the cited pencils.
- The gate's row C6 wording "the classes are in [B26e]'s census" is read as: the class given by a
  two-valued cubic is invariant under (v,t)->(av,t), N a = 1, hence is one of the classes of the
  complete census of [B26e]; the comparison made is by parameter and number of shifts.

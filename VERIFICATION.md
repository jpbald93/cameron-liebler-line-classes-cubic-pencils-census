# VERIFICATION — PaperCubicCensus

Paper: *Pencils of plane cubics and Cameron–Liebler line classes: a census for q ≤ 59* (house
format of the author's manuscript of 26 December 2026; final text pinned in
`records/frozen_revision_r11.txt`, 12 pp; no Lean core).

This record says what was checked, where the record is, and what was not done.

## 1. Prior-art gate (stage 0)

`GATE.md` (frozen 2026-12-27T05:10Z, 16 claim rows, decision **REFRAME**, `check_gate.py` PASS),
`SCOUT.md` (dated search log with raw responses in `scout_raw/`), `records/rodgers_check_census.md`.
Verdicts: 2 rows EXISTS-FULL (the classical CL criterion [CL82; P91; B26f, Lemma 2.1]; the known
pencils (E), (F), (E₂) of [B26f]), 6 EXISTS-PARTIAL (Proposition 1.1's explicit formula; Theorem 1.3's
cubic-pencil analysis; Remark 1.5's non-representation; Remark 1.6's counts; §2 towards a proof;
the framing), the rest NONE-FOUND (Theorem 1.2 and Table 1; the method and its checks; the search
record; the statement of Conjecture 1.4). The author's 26 December search was reproduced on 27
December: OpenAlex relevance 62 records (all titles read), OpenAlex quoted "Cameron-Liebler" since
2021 33 records (4 non-mathematical), arXiv 33 "Cameron-Liebler" entries and 18 "pencils of cubics",
GitHub 17 repositories and 0 Lean code hits, Mathlib `d7415179` no file (0 hits for Liebler, Eckardt,
cubic surface), Zenodo 16 records (all author). Rodgers' thesis full text: 0 occurrences of "cubic".
Coverage limits are recorded in SCOUT §4 and PAPER §4.

## 2. Supplement reproduction

`REPRO.md` §1–§2; logs in `records/repro/machine_a/`, `machine_b/`; script `records/run_full_census.sh`.

- fresh unpack of `cl-cubic-pencils-census.zip` (25 archive entries: 22 files + 3 directories);
  `sha256sum -c SHA256SUMS`: 21/21 OK on three machines;
- `run_census.sh` (smoke test, not an exact comparison): `CENSUS CHECK: PASS`, 56 lines, 3.8 s;
- full census `cls.c` rebuilt and run from the fresh unpack on two independent machines for all 13 q:
  12 shipped outputs byte-identical (`out_51, out_23, out_32, out_111, out_171, out_231, out_33,
  out_291, out_411, out_471, out_531, out_591`); q = 32: the shipped `out_25_types123.txt` is a
  composite whose first 162 lines (type 1–3 T lines and summaries) equal `./cls 2 5 123`, with the
  type 4–5 summary lines and total appended; `./cls 2 5 45` regenerates 1,014,816 T lines
  (sha256 `b6b340ea…`, identical on both machines) and the same two classes (495, 528 with T4:
  30752, T5: 984064). Timings: q = 27 744 s / 603 s; q = 59 279 / 284 s; q = 53 141 s; q = 47 63–64 s;
  q = 41 27 s; q = 29 3 s; q = 32 T4+T5 13 / 11 s; the rest ≤ 1 s.
- Check (1) of the paper (not shipped by the author): re-implemented (`indep_cls.c fullquad`):
  q = 5: 13200 = 25·528; q = 8: 90776; q = 11: 54450 = 121·450; same classes.

## 3. Independent re-implementation and independent checks

Sources and logs in `records/repro/independent/`.

- `indep_cls.c` (own field arithmetic: first irreducible modulus by a Frobenius test, not the
  primitive polynomial of `cls.c` (at q=9 a different modulus, x²+1); own covering list of all
  monic cubics without a root, reduced under translations; own complement of the partial
  span; own irreducible quadratic and cubic; R_f from the definition; own canonical weight vectors
  and shifts): reproduces the tested / two-valued / one-valued counts of every type and the class
  decomposition of Table 1 for all thirteen q (`indep_q*.log`; q = 41, 47, 53, 59 on the two
  machines). It uses the invariance of N_U (Lemma 2.2) but not the reduced list.
- Exact canonical-vector comparison (no fingerprint): `indep_exact.py` for the twelve q ≠ 32: in one dictionary, each
  `cls.c` `h1` and `h2` fingerprint maps to exactly one exact canonical vector, distinct fingerprints
  to distinct vectors, and the complement is an involution on the direct orbits (`indep_exact.log`,
  EXACT_ALL_OK). `indep_exact32.c`: the complete canonical vectors of the 1,014,971 T lines at
  q = 32 sorted lexicographically in two passes (`h1`: W; `h2`: D − W with the complementary
  parameter q²−1−x): the same 5 classes each, HASH_COLLISIONS 0, SAME_VEC_DIFF_HASH 0 (56 s each;
  `indep_exact32_q32_h1.log`, `..._h2.log`). `indep_fp32.c` reads the `cls.c` T lines and verifies
  directly that every `h1` and `h2` fingerprint maps to exactly one exact vector, distinct
  fingerprints to distinct vectors and common fingerprints of the two orientations to the same
  vector (0 collisions; `indep_fp32_q32.log`).
- `indep_geom.py` (own finite fields, own RREF line enumeration of PG(3,q), own norm): Proposition
  1.1 on **all** lines at q = 5, 8, 9, 11, 17 and q = 23 (three directly attained orbits, 293 090
  lines), for one representative of every directly obtained orbit (h1 class; complements checked
  through the lines of sum 0): line sums in {0, qD}; class = {N = v1}; count = x(q²+q+1);
  Ω-complement = {N = v2} with parameter q²−1−x; lines through P sum 0; invariance under a norm-1
  generator. (`indep_geom_11_17.log`, `indep_geom_all.log`, `indep_geom_23.log`; q = 17:
  5 220 points, 89 030 lines; q = 23: 12 720 points, 293 090 lines; an extra q = 17 run with one D = q
  form of the (E) class is `indep_geom_17_dq.log`.)
- `indep_pencils.py`: constructs (E), its twist, (F) (f = N(x₀+se₁+re₂)−1/27), and (E₂)
  (ordinary, supersingular); verifies values and canonical weight vectors equal the census classes
  at all thirteen q (`indep_pencils.log` q = 5…32, `indep_pencils_4159.log` q = 41…59,
  `indep_pencils_q27.log`), and by a shift alone at q = 8, 9, 27, 32 (`indep_shiftcheck.log`,
  SHIFT_ONLY_ALL_MATCH).
- One-valued f at q = 5 (`indep_shiftcheck.py`): the weight without 1/q has all 806 line sums 0
  (empty class); with the constant 1/q on the affine points (c(P) again) 744 = (q²−1)(q²+q+1)
  lines of Ω have sum 1 and 62 lines sum 0 (the class Ω, parameter 24).
- q = 17 first-kind polynomials: the eight non-squares b ∈ {3,5,6,7,10,11,12,14} give values
  (289, 306), R(0) = 9, x = 144, four shifts (`indep_geom_all.log`).
- H(s,r) = s³+sr+r² at q = 8: R_H = R_O + 1 − q·1_{u=0}, N_U(H) = N_U(O) + q, H = O(r/s+s, s²) for
  s ≠ 0; leading forms s³ vs s²r (verified; Remark 1.6).
- `check_numbers.py`: recomputes Table 1 (13 rows) and all per-type lines of `census_summary.txt`
  from the shipped outputs and the regenerated q = 32 T4/T5 file (`numbers.json`, `check_numbers.log`,
  ALL_OK): structural checks (3n T1, n T2, n T3, D/q, n = 13 at q = 27, q = 17 split, q = 32 counts).

## 4. Layers 10–15

There is no Lean core (see PAPER §3.6). For a paper with no Lean formalisation layers 10 and 11
have no Lean object; what stands in for them is recorded here:

- **Layer 10 (definition bridges):** the locally defined notions (R_f, N_U, two-valued /
  one-valued, the class given by f, Ω, U_ℓ) are tied to the program's definitions and to the
  classical criterion in `STATEMENT_SHEET.md`, and Proposition 1.1 is checked on all lines at
  q = 5, 8, 9, 11, 17 and q = 23; the weight, the parameter formula and the complement are evaluated for every T line and tested for
  integrality of the scaled weight $2520q\,c(u)$ (format flag only).
- **Layer 11 (name / line anchors):** `namecheck.py` checks that every bracketed reference is in
  the reference list and vice versa, that every numbered statement and section cross-reference
  resolves, that every backticked file name exists in the deposit, and that no host name, version
  token or placeholder appears in the paper.
- **Layer 12 (independent review):** four families (`gpt-6.3-astra` effort high, `claude-opus-5-5`
  effort low, `claude-fable-5-2` effort medium, `gemini-4-argon`), all with the same complete remit
  and packet, dispatched concurrently on one frozen revision; rounds r1–r10; all reports
  received (one Fable report per round; round-6 reports are listed in `REVIEW_TRIAGE.md`); every finding dispositioned in `REVIEW_TRIAGE.md` (agent-written paper and reviews:
  the reviewing is automated, no independent human referee has read the paper).
- **Layer 13 (blind restatement):** `LAYER13_BLIND.md`, `layer13/`: Argon (a model different from
  the assistant) restated the numbered statements of the r1 text from the mathematical text alone
  (not repeated on the final text); ambiguities and dispositions recorded; a final-text
  reconciliation section records the statements that changed after r1.
- **Layer 14 (restatement audit):** `LAYER14.md`: every numbered statement against its source
  (deposited computation, independent checks, [B26e], [B26f]), with the recomputations recorded;
  the final-text reconciliation section re-states the rows changed after r1.
- **Layer 15 (claim table):** `LAYER15_CLAIMS.md`: every claim against the signed gate, with the
  coverage limits; the final-text reconciliation section updates the §4 claim wording.

## 5. Reviews

`REVIEW_TRIAGE.md`: round 1 on r1 (`f06748f1…`; Argon minor, Opus minor, Fable minor, Astra major;
35 + 18 + 21 + 4 findings, all dispositioned; main edits: class-level formulation, H counterexample,
(F) geometry, definitions, exact canonical vectors, logs); round 2 on r2 (`bcabe102…`; Argon accept,
Opus minor, Fable minor, Astra major; 3 + 9 + 16 + 28 findings, all dispositioned; main edits:
"towards a proof" rewritten, exact-vector checks added, automorphism-to-shift argument, wording);
round 3 on r3 (Argon accept, Opus minor, Fable minor, Astra major; see `REVIEW_TRIAGE.md`); round 4 on r4
(Argon minor, Opus minor, Fable minor, Astra minor); round 5 on r5 (Argon accept, Opus minor, Fable minor,
Astra minor); round 6 on r6 (Argon accept, Opus minor, Astra minor, Fable minor); round 7 on r7
(Argon accept, Opus minor, Astra minor, Fable as listed); round 8 on r8 (Argon accept, Opus minor,
Astra minor, Fable minor); round 9 on r9 (the round-8 Astra/Fable items applied; Argon accept, Opus
minor, Astra minor, Fable as listed); round 10 on r10 (Argon accept with no findings; Opus minor, Astra minor,
Fable as listed; the text r11 differs from r10 only in the corrected q=11 sentence of §3.3).
Each round's verdicts, findings and dispositions are in the round's block of `REVIEW_TRIAGE.md`.

## 6. What was not done

- No Lean core: the two theorems are exhaustive computations and Conjecture 1.4 is a conjecture; a
  formalisation would be costly and of small benefit (PAPER §3.6).
- No proof of the census beyond the exhaustive computation; no monodromy computation.
- The all-lines geometry check was run at q = 5, 8, 9, 11, 17 and q = 23, not at q = 27, 32; the
  polynomial-level classification is not verified for any q (and is false for even q: Remark 1.6).
- The T4/T5 normal forms at q = 32 were not sorted into affine classes; their 1,014,816 T lines are
  not shipped (regenerated by `./cls 2 5 45`, sha256 `b6b340ea…`); the Check (1) program of the
  author is not shipped (re-implemented).
- The author's original README/NOTES are kept verbatim; their stale sentences are listed in
  REPRO §8.
- No human expert referee; the reviews are automated.

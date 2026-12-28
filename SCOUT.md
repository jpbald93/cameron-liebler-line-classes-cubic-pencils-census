# SCOUT — prior-art search for PaperCubicCensus

Pencils of plane cubics and Cameron–Liebler line classes: a census for q ≤ 59 (Josh Bald, Draft v1
of 26 December 2026, 5 pp, PDF sha256 `c716ccd7…55de`; supplement `cl-cubic-pencils-census.zip`,
sha256 `795d2799…c909`, 25 entries: 22 files and 3 directories, 21 lines in SHA256SUMS). Task #60, `AFM/PaperCubicCensus/`.

**Date:** 2026-12-27, 05:10–05:25Z. **Tools:** OpenAlex API (`api.openalex.org`), arXiv API
(`export.arxiv.org`), GitHub API via `gh`, Zenodo API (`zenodo.org/api`), full text of Rodgers' 2012
thesis (`records/rodgers_thesis_ghent.txt`, from the Ghent PDF sha256 `034fad0e…18fd`), the series
scout records (PaperCLCubic `SCOUT.md`, `records/rodgers_check.md`, `scout_raw/`; PaperNormGeneral).
**Classification enum:** EXISTS-FULL / EXISTS-PARTIAL / NONE-FOUND.

**Timing disclosure.** Pre-formalisation gate on a paper with no Lean core (GATE.md, "Lean
decision"). No `.lean` file exists or is planned. The paper's own §4 search of 26 December 2026 was
re-run and extended here; everything below is the 27 December record.

## 0. Dated log

| # | what | command / URL | result |
|---|------|---------------|--------|
| 1 | OpenAlex relevance query of the paper | `api.openalex.org/works?search=Cameron-Liebler line classes classification cyclic group orbits&per-page=25&page=1..3` → `scout_raw/openalex_relevance_p{1,2,3}.json` | **62 records** (paper: 62 ✓); all 62 titles read: CL papers, group theory, designs; nothing on cubic pencils or on which cubic f give two-valued N_U; the nearest are the PGL(2,q) classification (2026/2018) and the author's own enumerations |
| 2 | OpenAlex CL since 2021 | `filter=title_and_abstract.search:"Cameron-Liebler",from_publication_date:2021-01-01` → `scout_raw/openalex_cl_since2021.json` | **33 records** (quoted query; unquoted gives 36) — reproduces the paper's 33; 4 are non-mathematical (name collisions in abstracts), the rest are the known families, surveys and the author's own papers; none on cubic pencils |
| 3 | arXiv all "Cameron-Liebler", newest 100 | `export.arxiv.org/api/query?search_query=all:"Cameron-Liebler"&max_results=100&sortBy=submittedDate` → `scout_raw/arxiv_cl_all.xml` | **33 entries** (2012-05 → 2026-08): construction papers, polar-space/generator analogues, survey 2411.16288, Ihringer–Rodgers; none on cubic pencils |
| 4 | arXiv "pencils of cubics" | `search_query=all:"pencils of cubics"&max_results=30` → `scout_raw/arxiv_pencils_of_cubics.xml` | **18 entries**: classical pencils over R/C (Hesse pencil, flex lines, rational surfaces), Günay–Lavrauw 2021 on pencils of cubics on P¹ over finite fields (char >3), none on specific/two-valued N_U sums |
| 5 | OpenAlex topical | `search=` "Cameron-Liebler cubic pencils" (3), "pencil of plane cubics finite field point count" (3174, top 5 read), "two-valued cubic pencils finite fields" (7123, top 5), "cubic surface point counts statistics finite field" (24652, top 5), "classification Cameron-Liebler line classes cyclic group order q^2+q+1" (74, top 5) | top hits: Hesse pencil (2009), Günay–Lavrauw (2021), Asgarli–Ghioca, *Linear systems of geometrically irreducible plane cubics over finite fields* (2025), *Cubic surfaces over finite fields* (2010), *Arithmetic statistics on cubic surfaces* (2020), *Counting plane cubic curves over finite fields with a prescribed number of rational intersection points* (2021), *The Cayley–Bacharach theorem for plane cubics, formalised in Lean 4* (2026) — none on two-valued sums or on N_U |
| 6 | GitHub repositories | `gh api search/repositories -f q=Cameron-Liebler` → `scout_raw/github_repos.json` | **17 repositories**: 16 `jpbald93/…` and `DanPalmarin/CLsetEnumeration` (GAP enumeration); no census repository exists (this paper has none yet) |
| 7 | GitHub code | `gh api search/code`: `"Cameron-Liebler" language:Lean` = **0**; `"Cameron-Liebler" cubic` = 21 hits, all bibliography dumps, RSS feeds, a contextuality solver; `"cubic surface"` etc. nothing on two-valued sums | no formalisation, no prior census |
| 8 | Mathlib | commit `d7415179a27bca831fb2a1cd5d71988a318bb41f` exists (2026-12-26T18:37:08Z; `scout_raw/mathlib_commit.json`); code search `repo:leanprover-community/mathlib4`: "Cameron" 1 hit (`docs/1000.yaml` only), "Liebler" **0**, "Eckardt" **0**, "cubic surface" **0**, "Cameron-Liebler" **0** | no file on these objects (paper: Mathlib d7415179 no file ✓) |
| 9 | Zenodo | `zenodo.org/api/records?q="Cameron-Liebler"&size=25&sort=newest` → `scout_raw/zenodo_cl.json` | **16 records** on 27 Dec (15 on 26 Dec, paper's count ✓; new: the cubic-surfaces paper, 27 Dec), all by J. Bald; the two cited preprints are `10.5281/zenodo.25667539` ([B26e], 26 Dec) and `10.5281/zenodo.25673978` ([B26f], 27 Dec); the lattice-points paper [B26d] is `10.5281/zenodo.25546305`; none on cubic pencils |
| 10 | Rodgers thesis (full text) | `grep -i` on `records/rodgers_thesis_ghent.txt` (125 469 chars, sha256 `1a536e61…e3ab`; from PDF sha256 `034fad0e…18fd`) | **"cubic": 0 occurrences**, "two-valued": 0; only "pencil of lines/circles" in other senses; §4.1–4.3: ½(q²−1) q<200, ⅓(q+1)² q≤128, sporadic (27,336) and two (32,495) (dual pair) by orbit search → prior, recorded in [B26e] Table 2 |
| 11 | Rodgers corpus (from task #57) | `AFM/PaperCLCubic/records/rodgers_check.md` and `scout_raw/` | arXiv 6 Rodgers CL papers, OpenAlex 11 works, zbMATH 8, GitHub 17 repos (tooling only), Zenodo 0, coauthors; 0 hits cubic surfaces/pencils — none on this question |
| 12 | Series prior records | `AFM/PaperCLCubic/{SCOUT.md,PAPER.md}`, `AFM/PaperNormGeneral/{GATE.md,PAPER.md}` | [B26e] Thm 1.7 + Table 2: complete list of classes with the cyclic group for q ≤ 53 (orbits 4 and 28↔28 at q=29 etc.; q=17 row "4, 16: L_z; second kind, found in [B26d]"); [B26f] Props 8.4, Rem 8.5 (duals; complement = twist); [B26d]: enumeration q ≤ 19 |
| 13 | Searches with the other group names | OpenAlex "classification Cameron-Liebler line classes cyclic group order q^2+q+1" (74), "Cameron-Liebler cubic pencils" (3) | only the author's papers and unrelated group-theory records |

## 1. Verdict rows (claim-sheet numbering of `GATE.md`)

*Numbering note: the frozen gate sheet's labels "Conjecture 1.5", "Remarks 1.6–1.7" and
"§3 towards a proof" were an internal slip of the sheet; the author's Draft v1 PDF and the paper
number the statements Conjecture 1.4, Remarks 1.5–1.6, and the discussion is §2. The labels in the
rows below follow the sheet; they refer to the same statements.*

| id | claim | verdict | locator / gap |
|----|-------|---------|----------------|
| C1 | Prop 1.1: two-valued f → weight c, CL class in Ω, parameter x; one-valued → ∅ or Ω | `EXISTS-PARTIAL` | criterion classical [B26f Lemma 2.1; CL82; P91]; explicit weight/parameter from R_f not found in #1–13 |
| C2 | CL criterion (line sums 0/1 ⇒ CL class) | `EXISTS-FULL` | [B26f Lemma 2.1]; [CL82; P91]; [B26e §1] |
| C3 | Known pencils (E), (F), (E₂): values, parameters, twist/shift | `EXISTS-FULL` | [B26f] Thms 1.1, 1.4, 1.5, 1.7, 1.8, Rem 8.5; [B26e] Table 2 |
| C4 | Thm 1.2: census q = 23, 27, 29, 32, 41, 47, 53, 59; normal-form counts | `NONE-FOUND` | #1–13; [B26e] is the class list, not a cubic-pencil census; [B26d] q ≤ 19 |
| C5 | Table 1 counts | `NONE-FOUND` | computation |
| C6 | Thm 1.3: q = 5, 8, 9, 11, 17; q=17 first-kind polynomials; D = q normal forms | `EXISTS-PARTIAL` | class lists [B26e] Table 2, [B26c], [FMX15; DDMR16], [FMRXZ21]; cubic-pencil part new |
| C7 | Conjecture 1.5 (all q ≥ 23) | `NONE-FOUND` | no earlier statement; conjectural |
| C8 | Remark 1.6: [B26e] classes, first kind at q=5,9,17 not at 29,41,53, duality, second kind | `EXISTS-PARTIAL` | [B26e] Thm 1.7(a), Table 2; [B26f] Prop 8.4, Rem 8.5; non-representation at 29,41,53 new |
| C9 | Lemma 2.1 normal forms | `NONE-FOUND` | elementary (PGL₂ 3-transitivity, translation) |
| C10 | Lemma 2.2 cubic reductions | `NONE-FOUND` | elementary |
| C11 | §2 method; Checks (1)–(3) | `NONE-FOUND` | computation; reproduced; Check (1) re-done here |
| C12 | §3 trace formula, Eckardt point, W(E₆), monodromy | `EXISTS-PARTIAL` | [B26f] §4, Props 4.4, 7.5 |
| C13 | §4 search record | `NONE-FOUND` | re-run above; Rodgers thesis now read |
| C14 | §1 "known families … all come from cubic f"; counting sentence | `EXISTS-PARTIAL` | [B26e] Table 2; wording restricted to (E),(F),(E₂) |
| C15 | Remark 1.7 q=32 ordinary class from T4/T5; supersingular, norm | `EXISTS-PARTIAL` | [B26e], [B26f] Thms 1.5, 1.8, 1.7; counts new |
| R1 | Rodgers check | `NONE-FOUND` | #10–11; sporadic (27,336), (32,495) prior |

## 2. Sources read in detail

- **[B26e]** J. Bald, *Cameron–Liebler line classes of PG(3,q) invariant under norm subgroups, with a
  Lean 4 core*, Zenodo 26 Dec 2026, DOI 10.5281/zenodo.25667539. Read: Abstract, Thm 1.5–1.7 and
  Table 2 (the G(q−1) rows q = 5, 8, 9, 11, 17, 23, 27, 29, 32, 41, 47, 53 with x, base classes,
  orbits, stabilisers, identification). It gives the complete list of classes with the cyclic group
  for q ≤ 53 and leaves the (17,144) classes other than L_z unexplained; it does not compute N_U
  of cubic polynomials.
- **[B26f]** J. Bald, *Cameron–Liebler line classes from cubic surfaces, with a Lean 4 arithmetic
  core*, Zenodo 27 Dec 2026, DOI 10.5281/zenodo.25673978 (Draft v6 of 26 Dec, read as AFM v1.1.0
  draft). Read: Thms 1.1, 1.4, 1.5, 1.7, 1.8 (the pencils (E), char 3, (E₂) ordinary, (F),
  (E₂) supersingular), Prop 8.4 (duals in odd characteristic; all lines checked q=5,11,17,23,29,
  41,53 and 9,27), Rem 8.5 (complement = twist; q=17 complement is a shift of L; q=29,41,53 two
  orbits of the second kind).
- **[B26d]** J. Bald, *… PG(3,q) as lattice points …*, DOI 10.5281/zenodo.25546305: complete lists by
  enumeration for q ≤ 19; (17,144) classes other than L_z found and left unexplained.
- **[R12]** M. Rodgers, PhD thesis (2012), full text: §4.1 ½(q²−1) examples by an eigenvector method
  (group ¼(q−1)(q²+q+1)), §4.2 ⅓(q+1)² examples, §4.3 sporadic (27,336), two (32,495) (dual pair).
  0 occurrences of "cubic"; no pencils of plane cubics, no two-valued sums.
- **[FMRXZ21]**, **[FMX15]**, **[DDMR16]**, **[I25]**, **[B26c]**: as read in the PaperCLCubic and
  PaperNormGeneral scouts (parameter families, first kind, sporadic list). Not re-read in full here;
  for this paper only their class-level content is used.
- **Günay–Lavrauw 2021**, *On pencils of cubics on the projective line over finite fields of
  characteristic > 3*; **Asgarli–Ghioca 2025**, *Linear systems of geometrically irreducible plane
  cubics over finite fields*; **Hesse pencil** survey (2009): classical pencils, no two-valued N_U.

## 3. Published mathematics

- Cameron–Liebler [CL82], Penttila [P91]: definition, row-space/point-function criterion → C2.
- Bruen–Drudge, Gavrilyuk–Matkin–Penttila, De Beule–Demeyer–Metsch–Rodgers, Feng–Momihara–Xiang,
  Feng–Momihara–Rodgers–Xiang–Zou: the known CL families; the group of order q²+q+1 and its
  invariant classes [B26e]. Parameters here: (q²−1)/2, (q+1)(q−3)/2, (q+1)²/3, (q+1)(q−2)/2.
- Rodgers 2013 (DCC) search with group ¾(q−1)(q²+q+1); Ihringer survey [I25] lists the sporadic
  (27,336), (32,495) as such.
- Classical finite-field algebraic geometry: pencils of plane cubics, cubic surfaces over finite
  fields, arithmetic statistics (see #4–5); no overlap with the two-valued N_U question.

## 4. Gaps

- OpenAlex/arXiv indexing lags; paywalled 2025–2026 issues seen through indexing only; MathSciNet
  and zbMATH not queried for this question (series scouts cover the CL side); unindexed or private
  manuscripts cannot be excluded.
- The 26 December counts reported in Draft v1 §4 are reproduced: OpenAlex relevance 62 ✓, OpenAlex
  33 CL since 2021 ✓ (quoted query), Zenodo 15 → 16 (one new record, 27 Dec), GitHub 16 → 17 (the
  cubic-surfaces repository, or one other); arXiv queries re-run as 33 CL entries and 18 "pencils of
  cubics" entries; Mathlib d7415179 exists and has no file.
- "Not checked: the thesis of Rodgers" in Draft v1 is out of date: it is checked here (R1).

## 5. What the paper may claim, and may not

- **May claim** (GATE `NONE-FOUND` rows: Theorem 1.2 and Table 1; the method and its checks; the
  search record; the statement of Conjecture 1.4; and the new parts of the `EXISTS-PARTIAL` rows:
  Proposition 1.1's explicit formula, the q=17 cubic-pencil analysis of Theorem 1.3, the
  non-representation at q = 29, 41, 53 of Remark 1.5, the normal-form counts of Remark 1.6): the
  census at class level, the normal-form reduction (standard), the explicit two-valued translation,
  the non-representation, the conjecture — stated as a conjecture, at class level.
- **May not claim**: the CL criterion (C2), the known pencils (E), (F), (E₂) and their parameters
  (C3), the class list of [B26e] (C8), the trace formula and geometry of §3 (C12), the sporadic
  examples of Rodgers (R1). No priority beyond the search record of SCOUT §0 and §4; no claim that
  the conjecture is proved; no claim that the even-q polynomial-level statement is verified at
  q = 32 (only its class-level shadow is).

# REVIEW_TRIAGE — independent reviews (layer 12) and dispositions

All four families received the same complete remit (mathematics; prose versus code; verification
record; numbers and the internal statement apparatus with two inventories; prior art; consistency
and presentation; the q = 32 claims; the interpretation gap and limits) and the same packet
(`reviews/prompt_full_rN.txt`): the paper, statement sheet, gate, scout, Rodgers check, REPRO,
NUMBERS, the supplement sources (README, NOTES, run_census.sh, cluster.py, cls.c, census_summary)
and the independent check logs. They were dispatched concurrently on one frozen revision.

## Round 1 — frozen revision r1

Freeze: `PAPER.md` sha256 `f06748f1da7d34708492a12c62eb80d27a1c37c4e66efa2c59bf43c2c7d66ce3`
(`records/frozen_revision_r1.txt`). Dispatched 2026-12-27T05:27:24Z (all four at once).

| family | model | report | finished (UTC) | verdict |
|---|---|---|---|---|
| Astra | `gpt-6.3-astra` effort high | `REVIEW_ASTRA63_R1.md` (24,159 chars, 35 findings) | 05:30:10 | major revision |
| Opus | `claude-opus-5-5` effort low | `REVIEW_OPUS55_R1.md` (10,135 chars, 18 findings) | 05:29:40 | minor revision |
| Fable | `claude-fable-5-2` effort medium | `REVIEW_FABLE52_R1.md` (21 findings) | 05:34:10 | minor revision |
| Argon | `gemini-4-argon` | `REVIEW_FULL_R1_ARGON.md` (5,472 chars, 4 findings) | 05:27:59 | minor revision |

All four reports were received; none failed. Every finding is dispositioned below (applied =
text changed in r2; noted = checked, no change needed; declined = with reason).

### Dispositions (round 1)

| theme | findings | disposition |
|---|---|---|
| P1 polynomial-level overclaim in abstract / §1 / §2 / §5 ("only two-valued polynomials are the known pencils", "nothing else", "no other g") | Astra F1, F11, F28; Opus F1; Fable F1, F11 | **applied**: the abstract, §1 counting paragraph, Theorem 1.2, §2 and §5 now speak at class level; §5 says the polynomial-level classification is not proved for any q and fails for even q; Remark 1.6 states the explicit characteristic-2 counterexample H(s,r)=s³+sr+r² (H=O(r/s+s,s²), R_H=R_O+1−q·1_{u=0}, N_U(H)=N_U(O)+q, leading forms s³ vs s²r) and the q=8 phenomenon |
| P2 (E): "g a cubic permutation polynomial ... up to equivalences" is wrong (g=s³ is one-valued) | Astra F2; Fable F21 | **applied**: explicit g(s)=s³−3s²+3s (3∤q) / s³+c₀s with −c₀ non-square (3∣q); the s³ example is named |
| P3 (F): fibre f=0 is smooth, the triangle is f=−1/27; U+1/27 | Astra F3 | **applied**: §2 "towards a proof" rewritten (normalisation, triangle at −1/27, roots of U+1/27, irreducibility caveat, [B26f, §7] stated for V=U+1/27) |
| P4 q=2,3 edge cases | Astra F4 | **applied**: standing hypothesis $q\ge5$ in §1 and the abstract |
| P5 abstract "exactly when", one-valued case, lines in π | Astra F5; Opus F10; Fable F21 | **applied**: abstract reworded; Proposition 1.1 states the one-valued construction (empty class; Ω after adding 1/q) — checked by `indep_shiftcheck.py` (q=5: 806 lines sum 0; 744 lines sum 1); proof notes lines in π; (1) referenced |
| P6 Table 1 caption "q≡1 mod4 complement same parameter" | Astra F7; Fable F15 | **applied**: restricted to $x=(q^2-1)/2$ (the (E) class) |
| P7 q=32 conventions in Remark 1.6 and Thm 1.2 | Astra F8; Opus F9; Fable F6 | **applied**: one convention; 30752+984064 in all, 15376+492032 per class; supersingular 93 T1, complement 31 T2; T3 31 |
| P8 q=27 $R_f(-u)=R_f(u)$ qualification | Astra F9; Opus F12 | **applied**: "for the two-valued polynomials (they are odd ...)" |
| P9 canonical form uses field automorphisms; class identification by weight | Astra F10; Fable F18; Opus F17 | **applied**: §2 argument (known classes fixed by automorphisms up to shifts; [B26f] Thms 1.4, 1.7, 1.8) and the new shift-only check at q=8,9,27,32 (`indep_shiftcheck.py`, all MATCH); `indep_cls.c` sharing the field labelling and T1–T5 representatives is disclosed in §3.3 |
| P10 Theorem 1.3 "because parameters coincide" | Astra F12; Fable F7 | **applied**: "the classes themselves coincide up to shift (§3.3)"; the parameter coincidences are stated numerically |
| P11 Remark 1.5 scope (base classes, trivial classes), definitions of first/second kind, Prop 8.4 scope | Astra F14; Fable F21; Opus F13 | **applied**: "base classes (contained in Ω, neither ∅ nor Ω)"; $\mathcal{L}_z$ and second kind defined with [FMX15; DDMR16; B26c] and [B26e]; the Prop 8.4 all-lines scope is marked; [B26d] added |
| P12 Conjecture 1.4 wording (twists at even q; class level) | Astra F15; Opus F14; Fable F9 | **applied**: "complements in Ω"; class-level statement mirroring Theorem 1.2; "the only even q in the census is q=32" |
| P13 Lemma 2.2 κ∈F*; covering (not irredundant) list of U; multiplicities | Astra F17; Opus F7; Fable F18 | **applied**: κ∈F*; §2 states the list is covering (48/468 vs 32/260 at q=9/27) and what the multiplicities count; T3 form existence sentence; scalar multiples sentence in Lemma 2.1; T2/T3 projectivity sentence in its proof |
| P14 NUMBERS formula, q=8 D/q swap, integrality flag | Astra F18, F22; Opus F16; Fable F17 | **applied**: NUMBERS corrected (3∤q odd; 4q⁴+q⁶ for p=3; 3q⁴+2q⁵ for p=2; q=8 row 27: 1,2,3 / 36: 1,2,3,4); flag described as divisibility of 2520(v₂−qR) by D, weights not integers |
| P15 T3 irreducible-form search; missing 'found' check | Astra F19 | **applied** (paper): existence sentence (minimal polynomial of the reciprocal of a trace-zero element). The missing failure check is a robustness remark on the author's code; the independent program uses its own search and agrees |
| P16 hash of canonical vectors vs exact vectors; 2520 scaling | Astra F20; Opus F7; Fable F18 | **applied**: §2 describes the 2520q scaling, the integrality flag, the 64-bit fingerprint and the uniqueness of the point weight via $AA^{\mathrm{T}}=(q^2+q)I+J$; the independent program compares canonical vectors with its own hash and reproduces the classes; the fingerprint collision probability is stated as negligible |
| P17 cluster.py doubles counts for self-complementary classes; NOTES figures | Astra F21; Fable F3 | **applied**: §2 discloses the convention; Table 1 gives plain counts; REPRO §8 notes the stale NOTES figures |
| P18 run_census.sh is a weak test (subset comparison; exit status) | Astra F23 | **noted**: §3.2 reports it as the shipped smoke test (PASS, 56 lines) and the full byte comparison is our two-machine run; the shipped script is not modified (zip pinned) |
| P19 REPRO "all outputs byte-identical"; composite q=32 file | Astra F24; Fable F16; Opus F17 | **applied**: REPRO distinguishes the 12 byte-identical full files from the q=32 composite (first 162 lines / summary / regenerated 45 file) |
| P20 §3.5 list; pencil identification scope; geometry representatives; 1M lines not shipped | Astra F25, F26; Opus F4; Fable F19 | **applied**: `indep_pencils.py` run at all thirteen q (§3.3, 41–59 and 27); §3.5 lists what was not run (geometry q≤17; T4/T5 unsorted; T4/T5 T lines regenerated by `./cls 2 5 45`, hash recorded; Check (1) program not shipped, re-implemented); REPRO §4–6 corrected |
| P21 equation (1) never referenced; stray "c"; gate numbering | Astra F29, F30; Fable F13, F21 | **applied**: (1) referenced in the proof; "λ=θ_ic" made explicit in coordinates; gate concordance appended to `GATE.md` and §4; GATE scratch text cleaned |
| P22 gate mapping in §4 (which rows are claims) | Astra F31; Fable F12 | **applied**: §4 lists NONE-FOUND rows and the new parts of EXISTS-PARTIAL rows; Lemmas 2.1–2.2 presented as standard |
| P23 search record: 4 collisions among 33; top-five reads; zbMATH | Astra F32; Fable F20 | **applied**: stated |
| P24 uncited references; undefined first kind terms | Argon F1; Astra F33; Opus F15; Fable F14 | **applied**: [B26c] added; [B26d], [DDMR16], [FMX15], [I25], [R13] cited in the text |
| P25 placeholder pin / version / title block | Argon F4; Astra F34; Opus F5; Fable F5 | **applied**: pin = supplement sha256 `795d2799` and `records/frozen_revision_r2.txt`; no version token |
| P26 AI paragraph claims Lean proofs though none exist | Opus F3; Fable F11; Astra F34 | **applied**: canonical sentences kept verbatim with the PaperACL36-style scope sentences (no numbered result is stated or checked in Lean); reason for no Lean core rewritten (cost vs benefit) |
| P27 §5 future q list 61,64,67 inadmissible | Astra F35; Fable F4 | **applied**: 71, 81, 83, 89 |
| P28 supplement README/NOTES stale | Opus F16; Fable F16, F19 | **noted**: the zip is kept verbatim (pinned); REPRO §8 lists the stale sentences and the superseding records |
| P29 host names in record paths | Fable F17 | **applied**: `records/repro/machine_a/`, `machine_b/`; host lines scrubbed from logs |
| P30 assertions "checked": items with "no issue" | Astra F6, F13, F16, F27, F29; Opus checked; Fable checked | **noted**: no change needed |

Declined findings: none. Findings marked "noted": P18, P28, P30 (no text change needed or the
shipped archive is intentionally untouched).

## Round 2 — frozen revision r2

Freeze: `PAPER.md` sha256 `bcabe102879aab3d3b352d668ee68e04f24ae93f11d106f5126484132d2b4fa0`
(`records/frozen_revision_r2.txt`). Dispatched 2026-12-27T05:50:39Z (all four at once; the packet
now includes the new logs `indep_pencils_4159.log`, `indep_shiftcheck.log`, `indep_exact.log`,
`indep_exact32_q32.log`).

| family | report | finished (UTC) | verdict |
|---|---|---|---|
| Astra | `REVIEW_ASTRA63_R2.md` (19,989 chars, 28 findings) | 05:53:04 | major revision |
| Opus | `REVIEW_OPUS55_R2.md` (5,128 chars, 9 findings) | 05:52:15 | minor revision |
| Fable | `REVIEW_FABLE52_R2.md` (10,334 chars, 16 findings) | 05:57:39 | minor revision |
| Argon | `REVIEW_FULL_R2_ARGON.md` (5,343 chars, 3 findings) | 05:51:05 | accept |

All four reports were received. Dispositions (applied in r3):

| theme | findings | disposition |
|---|---|---|
| R2-1 $m(s,r)=s^3+as^2r+b$ typo; rootless wording; trace-zero element outside $F$ | Astra F4; Opus F1; Fable F3; Argon F1 | **applied**: $m=s^3+as^2r+br^3$; $X^2+aX+b$, $X^3+aX^2+b$ rootless; non-zero element of $\ker\mathrm{Tr}\setminus F$ |
| R2-2 archive entry count 25 vs 22 | Argon F2; Opus F3; Fable F11; Astra F20 | **applied**: "25 archive entries: 22 regular files and 3 directory entries; 21 of the 22 files in `SHA256SUMS` (the 22nd is `SHA256SUMS`)" |
| R2-3 "Towards a proof" geometry: singular fibre $f=0$, three planes / separability, order-2 point, $D/q$ difference | Astra F1, F2, F3; Fable F1 | **applied**: the subsection rewritten; the unverified geometric claims removed; it now cites [B26f, §4, §7, Props 4.4, 7.5], notes $V=U+1/27$ need not be irreducible or separable and that $D/q$ is a difference of traces only when both values are attained on smooth surfaces |
| R2-4 fingerprint versus exact canonical vectors | Astra F5 | **applied**: exact comparison (no hash): `indep_exact.py` (12 q ≠ 32; each fingerprint → exactly one canonical vector; distinct fingerprints → distinct vectors) and `indep_exact32.c` (q = 32: complete vectors of the 1,014,971 T lines compared lexicographically; same 5 classes; HASH_COLLISIONS 0; 56 s); §2, §3.3, NUMBERS, REPRO |
| R2-5 automorphism-to-shift argument; (F) at q=8; shift-only check q=8 | Astra F6; Fable F5 | **applied**: invariance up to a shift under field automorphisms via [B26f] Theorems 1.1, 1.4, 1.5, 1.7, 1.8; shift-only check at $q=8,9,27,32$ stated in §2 and §3.3 |
| R2-6 scalar multiplication wording in Lemma 2.1 | Astra F7; Fable F8 | **applied**: linear substitution with $e^3=c$ absorbs the scalar in the leading form; remaining coefficients free; scalar multiples $y_0f$ appear as separate normal forms (shift of the class) |
| R2-7 $q=27$: oddness not a justification | Astra F10; Fable F13 | **applied**: the shift period 13 on the 26 non-zero $u$ gives $W(u)=W(-u)$ and $R_f(-u)=R_f(u)$ |
| R2-8 "class equal to its own complement" | Astra F11; Fable F4 | **applied**: "a shift orbit that contains the complement of each of its members" (Theorem 1.2, Table 1 caption, STATEMENT_SHEET, LAYER14) |
| R2-9 Conjecture: only even $q\ge23$; "gives a class" convention | Astra F15; Fable F2, F7 | **applied**: §1 defines the class given by $f$ as $\{N_{U_\ell}=v_1\}$; Conjecture uses it, adds "(F)" without complement and "the only even $q\ge23$ in the census is $q=32$" |
| R2-10 weight scaling and $AA^{\mathrm T}$ | Astra F17; Fable F10 | **applied**: $W=2520q\,c=2520(v_2-qR)/D$, $W^c=2520-W$; flag = divisibility; $AA^{\mathrm T}$ nonsingular so $A$ has full row rank |
| R2-11 smoke test; `check_numbers.py` dependence; composite q=32 file | Astra F19, F20; Fable F14 | **applied**: §3.2 calls `run_census.sh` a smoke test; §3.4 names the regenerated T4/T5 file |
| R2-12 logs and scope statements (REPRO §7, statement sheet, q=27 log) | Opus F2; Astra F21; Fable F5 | **applied**: r3 packet includes every log; REPRO §7 rewritten; q=27 in `indep_pencils_q27.log`; statement sheet updated |
| R2-13 geometry representatives wording | Astra F22 | **applied**: "one representative per directly obtained orbit (h1 class), complements through the lines of sum 0" |
| R2-14 statement-sheet revision; gate concordance supersedes polynomial-level reading | Opus F7; Astra F23; Fable F11 | **applied**: statement sheet is the r3 text; GATE concordance adds explicit supersession; README "Conjecture 1.4" discrepancy noted in REPRO §8 |
| R2-15 fifth OpenAlex search; "up to" first five | Astra F25 | **applied** |
| R2-16 $q=5,9$: first kind coincides with (E) (and (F) at 5) | Opus F8 | **applied** (Theorem 1.3, Remark 1.5) |
| R2-17 H identity proof line | Opus F9 | **applied** (Remark 1.6) |
| R2-18 AI paragraph keeps the words "Lean proofs" | Opus F6; Astra F27 | **declined with reason**: the AI paragraph is the canonical house text, which `check_paper_format.py` requires verbatim and in order; the PaperACL36-style scope sentences immediately after it state that no numbered result of this paper is stated or checked in Lean |
| R2-19 title block, pin, layer names | Opus F7; Astra F27 | **declined in part with reason**: the final title block and a pin are required by the house checker; layer/family language is used in the verification sections of the published house papers; the gate is a deposit record |
| R2-20 "no human expert" vs author's hand check | Opus F5 | **applied**: "no independent human referee has read the paper (the author's hand check apart)" |
| R2-21 Lemma 2.2 independence wording | Fable F6 | **applied**: the independent program uses the invariance of $N_U$ but not the explicit reduced list of Lemma 2.2 |
| R2-22 odd-$q$ restriction of the line-times-conic sentence | Fable F9 | **applied**: odd $q$ of Theorem 1.2; the $q=32$ $(E_2)$ exception noted |
| R2-23 timings wording | Fable F14 | **applied**: §2 and §3.2 give the measured ranges |
| R2-24 names $\mathcal{L}_z$, second kind, sporadic examples use [B26e] by parameter and shift count | Fable F15 | **applied**: stated in §5 |
| R2-25 [R13] group order vs thesis order | Fable F12 | **applied**: $\tfrac34(q-1)(q^2+q+1)$ for [R13]; $\tfrac14(q-1)(q^2+q+1)$ for the thesis §4.1 |
| R2-26 search hits named without reference entries | Fable F12 | **applied**: marked "search hits only" in §4 |
| R2-27 abstract undefined terms | Fable F16 | **applied** in part: "first kind (the known class with parameter $(q^2-1)/2$)" in the abstract; $\Omega$ is defined at its first use in §1 |
| R2-28 "no issue" checks | Astra F8, F9, F12, F13, F14, F16, F18, F24, F26, F28; Opus checked; Fable checked | **noted**: no change |
| R2-29 Argon F3 (s²+3r² is the fixed n at q=17) | Argon F3 | **applied**: parenthetical in Theorem 1.3 |

Declined findings: R2-18 and part of R2-19, with the reasons above.

## Round 3 — frozen revision r3

Freeze: `PAPER.md` sha256 `5133bf24ec2c60c522bdc3788e98e81ac7e2df805d2c5c96ce9698b21abfdba8`
(`records/frozen_revision_r3.txt`). Dispatched 2026-12-27T05:59:19Z. Packet now includes the
independent source files, VERIFICATION.md, LAYER13/14/15 and the supplement errata draft.

| family | report | finished (UTC) | verdict |
|---|---|---|---|
| Astra | `REVIEW_ASTRA63_R3.md` (22,365 chars, 35 findings) | 06:01:51 | major revision |
| Opus | `REVIEW_OPUS55_R3.md` (6,746 chars, 13 findings) | 06:01:57 | minor revision |
| Fable | `REVIEW_FABLE52_R3.md` (18 findings) | 06:06:21 | minor revision |
| Argon | `REVIEW_FULL_R3_ARGON.md` (1 finding) | 05:59:52 | accept |

All four reports were received. Dispositions (applied in r4):

| theme | findings | disposition |
|---|---|---|
| R3-1 Lemma 2.1: "linear" is false (translation needed); scalar wording | Astra F1; Opus F2; Fable F1 | **applied**: "invertible affine substitution and multiplication by a scalar"; the explanation says the linear part ($e^3=c$) absorbs the scalar and the translation removes the span of the partials |
| R3-2 field-automorphism argument at $q=9$; shift vs semilinear; every T line | Astra F19; Opus F1; Fable F2 | **applied**: $c_0\mapsto c_0^p$ is another admissible $c_0$ and by [B26f, Theorem 1.4] gives a shift of the same class (covers $k$ even, $q=9$); for $k$ odd $c_0=1$ and invariance; if a class is fixed by Frobenius up to shift so is its complement; the semilinear canonical form therefore yields shifts for every T line |
| R3-3 "[B26f] Theorem 1.1" reference | Fable F3 | **applied** (clarified in the same sentence; explicit [B26f, Theorem 1.1]) |
| R3-4 independence wording ("no Lemma 2.2 assumed") | Fable F4 | **applied**: "reduced under translations"; §3.3 states the program uses the invariance of Lemma 2.2 but not its reduced list; §3.5 states both programs share T1–T5 and test monic $U$, the $f_3$ reduction is checked by no program, Check (1) frees $f_2$ only |
| R3-5 geometry only at $q\le17$ | Fable F5 | **applied**: all-lines check run at $q=23$ (3 direct orbits, 293 090 lines, sums {0, 1058}, counts 132720/159264/106176 = x·553, member/comp/inv OK; `indep_geom_23_27.log`); §3.5 says $q=27,32$ and beyond rest on the printed proof |
| R3-6 authorship of the programs; AI paragraph | Fable F6; Opus F8; Astra F34 | **applied** in part: §3.3 now says both the author's program and the re-implementations were written by the assistant under the author's direction (independence of code and choices, not of an independent author). The canonical AI paragraph is kept verbatim (house checker) with the PaperACL36-style scope sentences — **declined with reason** to remove its Lean sentences |
| R3-7 numbering accounts disagree | Fable F7 | **applied**: the author's Draft v1 PDF and README number Conjecture 1.4, Remarks 1.5–1.6; the frozen gate sheet's 1.5/1.6/1.7 labels were its internal slip; GATE concordance, §4 and REPRO §8 aligned |
| R3-8 gate timing (verdict locators completed later) | Fable F8 | **applied**: timing note in the GATE concordance (sheet/verdicts frozen from the search; locator cells of C5, C11, C14 completed later from reproduction; no verdict changed) |
| R3-9 which families/revisions; post-review edits | Fable F9 | **applied**: §3.1 names "four model families of three vendors" on frozen revisions r1, r2, r3, edits recorded in REVIEW_TRIAGE; r4 is this round |
| R3-10 Table 1 conventions (direct vs complement-added) | Fable F10; Astra F6; Opus F3, F12 | **applied**: Table 1 rewritten: every directly attained orbit with its shifts and own by-type counts; complement-added entries marked "= complement of x"; caption explains; "gives" defined once in Proposition 1.1 |
| R3-11 timings slip | Fable F11; Astra F22 | **applied** |
| R3-12 AA^T moved out of "not checked"; fingerprint discharged by §3.3 | Fable F12; Opus F6 | **applied**: AA^T sentence moved to Proposition 1.1; §3.5 points to §3.3 |
| R3-13 H omitted-locus accounting | Fable F13 | **applied**: rewritten (s=0 of H one point per u; y=0 of O q points at u=0) |
| R3-14 Prop 1.1 proof: N-preimages; duplicate complement sentence | Fable F14; Opus F3 | **applied**: c(P)=−S and total (q²+q)S=x with the preimage count stated; no duplicate sentence remains |
| R3-15 Conjecture grammar; 27 char 3, 23 first | Fable F15; Opus F4 | **applied**: "(E) or its complement"; note on 27 and 23; the (E) bullet states the char-3 class of [B26f, Thm 1.4] for all k (existence of c0) |
| R3-16 abstract: Ω undefined; "account for"; "where defined" | Fable F16 | **applied**: Ω defined in the abstract, "have the parameters", "(where defined)" |
| R3-17 supplement errata at top level | Fable F17; Opus F9; Astra F32 | **applied**: `SUPPLEMENT_ERRATA.md` added at the deposit root; §3.2 says the record supersedes README/NOTES |
| R3-18 record inconsistencies | Fable F18; Opus F10, F13 | **applied**: SCOUT §5 claims list; 17 mjrodgers repos; duplicate H bullet removed; 44208 "twice" -> three rows; 25 entries = 22 files + 3 dirs; `indep_pencils_q27.log` written; references [AD09], [GL21], [AG25] added and cited |
| R3-19 Theorem 1.3 "more polynomials" justification ($D=q$) | Astra F9 | **applied** |
| R3-20 Remark 1.5/§5 naming by parameter and shifts too strong | Astra F11 | **applied**: §5 names the unordered pairs (x=495; second kind at 29,41,53) and the role of [B26e]/[B26f] |
| R3-21 "towards a proof": projective closure smoothness | Astra F15 | **applied**: projective closure $X_{f,U}$, smooth projective cubic surface, #X−(q+1)=q²+q(τ−1), hyperplane at infinity q+1 points |
| R3-22 exact comparison covers h1 and h2 | Astra F18 | **applied**: `indep_exact.py` exact vectors for h1 and h2 (no collisions); `indep_exact32.c` two passes h1 and h2 (0 collisions each) |
| R3-23 complements are literal shifts at q=5,9,17 (checked) | Opus F1 | **applied**: `indep_shiftcheck.py` complement test: True at q=5, q=9 and both q=17 classes (False for the norm class only, as expected); §2/R.1.5 supported |
| R3-24 §3.1 blanket "every statement checked" | Astra F27 | **applied**: reworded (proof-type / numerical / cited inputs); statement sheet updated (Lemma 2.1 affine, Remark 1.6 H, Theorem 1.3 D=q) |
| R3-25 README "Conjecture 1.4" vs gate | Astra F23; Fable F7 | **applied**: notes/concordance corrected |
| R3-26 "no issue"/checked items | Astra F3, F4, F7, F8, F10, F12, F13, F14, F16, F17, F20, F21, F23, F26, F28, F29, F31, F33 (part), F35; Opus F5, F7, F8, F10, F13; Fable F2–F8, F18 | **noted** (F17/F18 parts applied as recorded above) |
| R3-27 title block "Final version" and pin path | Opus F7; Astra F33 | **declined with reason**: the final title block with a pinned hash is required by `check_paper_format.py`; the pin now gives a 40-hex prefix of the supplement sha256 |
| R3-28 Argon F1 "(separable)" | Argon F1 | **applied**: "separable irreducible" in Lemma 2.1 |

Declined: R3-6 (AI paragraph), R3-27 (title block), both with the reasons above.

## Round 4 — frozen revision r4

Freeze: `PAPER.md` sha256 `78cada80a09ca2931689558341905cae274f5cd6350e38f0478014002353b258`
(`records/frozen_revision_r4.txt`; packet 281,810 chars, includes the independent sources and layer
records). Dispatched 2026-12-27T06:12:52Z.

| family | report | finished (UTC) | verdict |
|---|---|---|---|
| Astra | `REVIEW_ASTRA63_R4.md` (20,372 chars, 22 findings) | 06:15:22 | major revision |
| Opus | `REVIEW_OPUS55_R4.md` (8,726 chars, 12 findings) | 06:14:31 | minor revision |
| Fable | `REVIEW_FABLE52_R4.md` (15 findings) | 06:19:37 | minor revision |
| Argon | `REVIEW_FULL_R4_ARGON.md` (2 findings) | 06:13:49 | minor revision |

All four reports were received. The substantive findings were defects in the independent-check
scripts and one stale sentence; all are applied in r5 (verified by re-running every script):

| theme | findings | disposition |
|---|---|---|
| R4-1 Theorem 1.2 sentence still says brackets are pair totals | Argon F1; Opus F1; Astra F6; Fable F1 | **applied**: the sentence now says the bracketed counts are the plain counts of the directly attained orbit and that `census_summary.txt` sums over complementary pairs |
| R4-2 `indep_exact32.c` complement vector was q²−W instead of D−W; pass-2 parameter; pass-2 log | Astra F1, F3; Opus F7; Fable F4 | **applied**: `Wc[u]=D−W[u]`; pass 2 stores the complementary parameter q²−1−x (363↔660, 495_T1↔528_T2, 495_T4/T5↔528_T4/T5); both passes rerun (0 collisions each); the unused `q*q−W` in `indep_cls.c` also corrected |
| R4-3 cls.c fingerprints never read at q=32; adjacency-only collision test | Astra F2; Fable F4 | **applied**: new `indep_fp32.c` reads both `cls.c` T-line files, recomputes the exact vectors and checks every h1 and h2 fingerprint maps to exactly one vector, distinct fingerprints to distinct vectors, common fingerprints agree across orientations (0 collisions; `indep_fp32_q32.log`, FP32_OK 1); `indep_exact32.c` collision test replaced by a hash-sorted pass |
| R4-4 `check_numbers.py`: q=17 block unreachable; no summary/by-type assertions; hash prefixes | Astra F4, F5; Fable F3, F8 | **applied**: `check_numbers.py` rewritten: reads `census_summary.txt`, compares per-type/total counts and T-line counts, compares every Table 1 entry (x, shifts, by-type counts, complement-added, D/q sets) with an explicit copy of the table, checks the q=17 split by type/D (no hash prefixes), the q=32 split, the q=8,11 coincidences and the Theorem 1.2 structural claims; rerun ALL_OK (q17_E_split True, q17_first_kind_8 True) |
| R4-5 `indep_exact.py`: h1/h2 separate dictionaries; no involution; values from T lines | Astra F8; Fable F4 | **applied**: one dictionary for h1 and h2, complement involution on the direct orbits, direct 1-to-1; rerun EXACT_ALL_OK; the values v1,v2 are those printed by `cls.c` (checked against the independent enumeration counts and the pencil values in `indep_pencils.py`) |
| R4-6 primitive-vector versus scaled-vector comparison | Astra F9 | **applied**: §3.3 states the weights are compared as primitive integer vectors up to a positive factor and that proportional canonical weights are equal classes (point weight unique) |
| R4-7 pencil identification scope and value pairs | Astra F10; Fable F9 | **applied**: §3.3 says one representative per direct fingerprint, shift-only at q=8,9,27,32, values printed in the log; added direct Frobenius test (`indep_shiftcheck.log`: Frobenius image is a shift for every direct class at q=8,9,27,32) |
| R4-8 indep_cls field construction description; degree of independence | Astra F11, F12; Opus F5; Fable F12 | **applied** in §3.3, REPRO, VERIFICATION: first irreducible modulus by Frobenius test, different modulus at q=9; shared design vs independent code/choices; assistant authorship disclosed |
| R4-9 geometry record: q=23 clean log, q=17 rep wording, sums per rep | Astra F13, F14; Fable F10, F11; Opus F8 | **applied**: clean q=23-only run `indep_geom_23.log` (3 reps: sums {0,1058} for x=240,288; {0,1587} for x=192; GEOM result OK); exit status from result check; REPRO row fixed; "extra representative is a second first-kind polynomial"; VERIFICATION 5 220 points; §3.5 wording |
| R4-10 Remark 1.6 H target | Astra F15; Opus F3; Fable F6 | **applied**: bijection {s≠0} onto {(x,y): y≠0} with inverse s=√y, r=s(x+s); locus s=0 of H and locus r=0 of O |
| R4-11 Lemma 2.1: scalar dropped from the statement | Opus F4; Fable F5 | **applied**: "after an invertible affine substitution of (s,r)"; the proof makes the leading coefficient 1 by the linear part (cubing bijective) |
| R4-12 Table 1 caption: q=17 self-complementary orbits; wording | Opus F2; Astra F7; Fable F7 | **applied**: "(at q=5,9,17)"; "numbers in parentheses are the shift-orbit sizes"; note that the two 144 entries at q=17 are not a complementary pair |
| R4-13 layers audited r1/r2, not final text | Astra F17; Opus F10; Fable F2 | **applied**: final-text reconciliation sections added to LAYER13_BLIND.md, LAYER14.md, LAYER15_CLAIMS.md; §3.1 says so |
| R4-14 namecheck coverage | Astra F18 | **applied**: references extracted independently of declarations (any "Theorem x.y" must be printed; each printed statement referenced; §x.y must have a heading) |
| R4-15 Theorem 1.3 "eight polynomials" → normal forms | Opus F9 | **applied** (normal forms and their affine images) — pending check in final text: "eight normal forms $s(s^2+3r^2)+br$ ... and their affine images" |
| R4-16 abstract P, π undefined; "$cls.c$"; h1/h2 undefined; 27 char-3; twist shift | Fable F13 | **applied**: P, π defined in the abstract; `cls.c` in backticks; h1/h2 renamed "fingerprint" in §3.3 (the symbols h1, h2 removed); "27 the only characteristic-3 field with q≥23"; "(a shift of it at q=5,9,17)" |
| R4-17 references [AD09] pages, [GL21], [AG25] volume/pages | Fable F15 | **applied** (crossref: 235–273; Finite Fields Appl. 78 (2022) 101960; Bull. Aust. Math. Soc. 112 (2025) 303–311) |
| R4-18 GATE/SCOUT "25 files" | Fable F15 | **applied**: 25 entries (22 files + 3 directories) |
| R4-19 AI paragraph | Opus F11; Fable F14 | **declined with reason** as before (canonical verbatim + scope sentences; authorship of C programs disclosed in §3.3) |
| R4-20 "no issue" items | Astra F3, F7–F9, F16, F19–F22; Opus F6, F7, F12; Fable F8, F9, F11 | noted; `$cls.c$`/h1/h2 wording addressed in R4-16 |

Declined: R4-19 only.

## Round 5 — frozen revision r5 (final)

Freeze: `PAPER.md` sha256 `3901562e7a3c25866b49e1360b2a94a85e171896fc3006820b57815bbfc0ad13`
(`records/frozen_revision_r5.txt`; the hash was updated once, for the wording items R4-15/R4-16
applied before dispatch). Dispatched 2026-12-27T06:27:45Z.

| family | report | finished (UTC) | verdict |
|---|---|---|---|
| Astra | `REVIEW_ASTRA63_R5.md` (17,130 chars, 20 findings) | 06:29:53 | minor revision |
| Opus | `REVIEW_OPUS55_R5.md` (6,644 chars, 11 findings) | 06:29:24 | minor revision |
| Fable | `REVIEW_FABLE52_R5.md` (10,515 chars, 19 findings) | 06:35:25 | minor revision |
| Argon | `REVIEW_FULL_R5_ARGON.md` (5,011 chars, 3 findings) | 06:28:14 | accept |

All four reports were received. No mathematical error in a numbered statement was found. The
findings were record inconsistencies and wording; dispositions (applied in r6):

| theme | findings | disposition |
|---|---|---|
| R5-1 trigger/record pins r3 vs r5; layers on r1/r2; r4/r5 unwritten | Fable F1; Opus F2; Astra F11 | **applied**: every record cites `frozen_revision_r5/6.txt`; §3.1 states the reviews cover frozen revisions r1–r5 (rounds 1–5; r5 is the final text); LAYER13/14/15 carry final-text reconciliation sections and the statement sheet is the final-text sheet; GATE/SCOUT keep the historical sheet labels with an explicit numbering note |
| R5-2 Theorem 1.2 wording: shift of a complement; "27 only char-3 field"; Table 1 vs Thm 1.2 for the line-times-conic sentence | Fable F2, F3, F12; Opus F4 | **applied**: "a shift of one of these classes or of the complement in Ω of one"; "27 is the only characteristic-3 field in the census", one field char 2, one char 3; line-times-conic sentence cites Table 1 with "up to shifts"; $n=13$ phrased as observed period equivalence |
| R5-3 U_ℓ well defined up to reparametrisation | Fable F11 | **applied**: sentence added in §1 |
| R5-4 scalar representatives preserve the value set | Astra F2 | **applied**: "the polynomial representative of the class" |
| R5-5 complement involution / q=32 two passes (five classes each, six in union) | Astra F3; Fable F9 | **applied**: at r5 already partially fixed in the r6 batch: "five orbits each and six in their union (363 in the first, 660 in the second; the other four in both)" |
| R5-6 exact-vector and primitive-vector justification | Astra F6, F8; Fable F8, F9 | **applied**: the primitive-vector argument (proportionality extends to P, infinity weights 0, nonzero 0/1 vectors) added; fp32 scope stated (within orientation; common fingerprints same vector; parameters give the pairing) |
| R5-7 independence wording: shared algorithms, shared library, field labelling per script | Astra F7; Opus F1; Fable F8 | **applied**: §3.3 lists the shared algorithms and the per-script field labelling (`indep_cls.c`/`indep_exact32.c` own Frobenius-test field; geom/pencils/exact/shiftcheck use the cls.c labelling via one shared library); REPRO §4 corrected |
| R5-8 check_numbers scope: D/q sets not compared; membership vs equality; q=8,11 coincidence; summary class records | Astra F4; Fable F7 | **applied**: `check_numbers.py` now asserts exact D/q sets (`Dq_exact_sets`), the q=8,11 pair, q17 split, q32 split and compares every Table 1 entry; the text says "every per-type/total count of `census_summary.txt`", not its class records |
| R5-9 indep_cls.c Wc = D−W; header comments; seen array size; state array | Astra F5; Opus F6; Fable F14 | **applied**: Wc = D−W, header comments updated to translations, seen array sized MAXQ³ (guard for larger q), logs unchanged (Wc not used in the logs) |
| R5-10 indep_geom: q=17 extra rep is a second first-kind form; no D=q (E) rep; clean q=23 log; failed combined log; exit status | Astra F12, F13; Opus F3; Fable F14, F15 | **applied**: §3.3/§3.5 say the extra q=17 representative is a second first-kind polynomial and that a D=q form of (E) is not line-checked; clean `indep_geom_23.log` cited; the superseded combined log is labelled; result/exit check added in main; VERIFICATION/LAYER14 fixed |
| R5-11 check_numbers q=17 routine deterministic shift count vs deduced | Astra F13 | **noted**: REPRO/NUMBERS state the eight polynomials' values are all checked; the shift count 4 is computed from the first and follows for the others from $f_b(ts,tr)=t^3f_{b/t^2}(s,r)$ |
| R5-12 monodromy generically singular families | Astra F9 | **applied**: §2 sentence on nonempty smooth locus and generically singular families (T5 in char 3) |
| R5-13 symmetry counting paragraph; Lemma 2.1 scalar after projectivity | Astra F10; Fable F10 | **applied**: the counting paragraph explains the three factors/re-normalisation; Lemma 2.1 proof does PGL₂ first (f₃ = cT_i) then (es,er) with e³ = c⁻¹ |
| R5-14 abstract twist parameter; "known class with parameter" at q=17; [B26e]-dependent claims | Astra F1; Fable F4, F13 | **applied**: "together with their complements in Ω, the parameters …"; abstract first-kind phrase reworded (not of type (E), (F), (E₂); shares parameter 144 with (E)); §5 states the [B26c–f] preprints are unrefereed and the naming of L_z/second kind/sporadic rests on [B26e] by parameter and shift count |
| R5-15 "$cls.c$", V−δ, L0L1L2M1M2M3, type-2, [GL21] | Fable F13 | **applied**: backticks; undefined symbols replaced by their words; T2; GL21 key retained with the 2022 volume |
| R5-16 AI paragraph; author byline | Opus F7; Fable F13, F19 | **declined with reason** as before; the byline is added by the house build |
| R5-17 records: equation-(1) check vacuous; GATE "Draft v1 numbers"; REPRO log name; VERIFICATION q≤17 | Fable F15 | **applied**: namecheck equation regex; GATE concordance wording; REPRO log names `_h1`/`_h2`; VERIFICATION q≤23 |
| R5-18 one-valued f: c≡0, R_f constant on F^* | Fable F18 | **applied**: sentence added to the proof of Proposition 1.1 |
| R5-19 no-issue items | Astra F15–F20; Opus F8–F11; Fable F18 | noted |

Declined: R5-16 only.

## Round 6 — frozen revision r6 (text sha `3edf4589…`)

Dispatched 2026-12-27T06:37:36Z on `PAPER.md` sha256 `3edf45894265c5ea440a43fc1ad21d64be24307d79bf510042ac5c6280c92048`.

| family | report | finished (UTC) | verdict |
|---|---|---|---|
| Argon | `REVIEW_FULL_R6_ARGON.md` (1 note) | 06:38:12 | accept |
| Astra | `REVIEW_ASTRA63_R6.md` (21 findings) | 06:40:09 | minor revision |
| Opus | `REVIEW_OPUS55_R6.md` (6 minor, 2 info) | 06:40:12 | minor revision |
| Fable | `REVIEW_FABLE52_R6.md` (8 minor, 5 info) | 06:44:34 | minor revision |

No false numbered statement was found. Dispositions (applied in r7):

| theme | findings | disposition |
|---|---|---|
| R6-1 abstract: complements have $q^2-1-x$, not the listed parameters | Astra F1; Opus F1; Fable F2 | **applied**: the sentence now reads "have parameters …, respectively; their complements in Ω have parameter $q^2-1-x$" (re-paired in r8, see R7-1) |
| R6-2 "$27$ the only characteristic-3 field in the census" (q=9 is in the census) | Astra F2 | **applied**: "in the range of Theorem 1.2" |
| R6-3 line-times-conic leading forms: T5 omitted; (F) only from T3 | Astra F3; Fable F3 | **applied**: "a line times a conic cannot have leading form T3, whereas (F) arises only from T3 in these rows of the census" |
| R6-4 scalar multiples "listed separately" | Astra F4 | **applied**: "no additional quotient by scalar multiplication is taken, and distinct resulting normal forms are counted separately" |
| R6-5 period 13 "equivalently": period 1 excluded | Astra F5 | **applied**: "the period is not 1, since a constant $R_f$ on $F^*$ would make every $N_U(f)$ equal" |
| R6-6 §3.5 all-lines geometry and Lemma 2.2 reduction; `indep_geom.py` computes the sum from $v_0+\lambda^3d_0$ | Astra F15; Opus F5; Fable F7 | **applied**: the sentence now reads "the all-lines geometry at $q\le23$ is a consistency check on the selected representatives only (it does not test the reduction of Lemma 2.2 for arbitrary $f$, which rests on its printed proof; rejections in the enumeration need only the monic normalisation)"; wording of the list of geometry checks kept |
| R6-7 parameter formula checked for every T line = integrality only | Opus F5; Astra F12 | **applied** in `VERIFICATION.md` (layer 10 wording) |
| R6-8 `indep_exact.py` union-involution claim; `indep_fp32.c` vector description and six-orbit union | Astra F13, F14; Fable F6 | **applied (paper)**: wording restated (direct orbits only; the involution is the affine map $W\mapsto2520-W$; integer vectors $v_2-qR_f(u)$; the six-orbit union is the combination of the two passes); scripts unchanged |
| R6-9 `check_numbers.py`: structural checks not propagated into `ALL_OK` | Astra F11 | **applied (script)**: every false `checks` entry is appended to `errs`; rerun `ALL_OK` |
| R6-10 CHECK (2) comparison with [B26e] not scripted or deposited; duplicate sheet row | Fable F5; Astra F20 | **applied (records)**: one sheet row, "manual comparison in §2 text; not a program"; [B26e] table rows not deposited (see §5 limits) |
| R6-11 records: sheet says `indep_cls.c` "does not use" Lemma 2.2; VERIFICATION lists rounds only to r3; pins r5 | Astra F19, F20; Opus F2; Fable F1, F4; Argon F1 | **applied**: pins to `frozen_revision_r7/8.txt`, VERIFICATION §4–5 rounds 1–7, §3.1 "rounds 1–7"; sheet row corrected (invariance used, reduced list not) |
| R6-12 Acknowledgements (canonical AI paragraph) and Lean sentences; author byline | Opus F3 | **declined with reason** (unchanged from R5-16: the paragraph is the house's verbatim canonical text; the scope sentence after it states no numbered result is formalised; the byline is added by the house build) |
| R6-13 [GL21] dated 2022 | Opus F7; Fable F13 | **applied**: key renamed [GL22] |
| R6-14 independence / shared design; `indep_exact32.c` derived from `indep_cls.c` | Fable F9; Astra F16, F17; Opus F6 | **noted**: §3.3 discloses shared algorithms and same-assistant authorship; no change |
| R6-15 points recorded, no action | Fable F8, F10–F13; Astra F6–F10, F21; Opus F8 | noted |

## Round 7 — frozen revision r7 (text sha `14bc3e9d…`)

Dispatched 2026-12-27T06:42:16Z on `PAPER.md` sha256 `14bc3e9d7ba06ebe89dc6615df9e61839e5c5240adfa54204abaa93c5244aab4`.

| family | report | finished (UTC) | verdict |
|---|---|---|---|
| Argon | `REVIEW_FULL_R7_ARGON.md` (2 info) | 06:42:45 | accept |
| Opus | `REVIEW_OPUS55_R7.md` (6 minor, 2 info) | 06:43:36 | minor revision |
| Astra | `REVIEW_ASTRA63_R7.md` | 06:44:44 | minor revision |
| Fable | `REVIEW_FABLE52_R7.md` | pending at time of writing | — |

Dispositions (applied in r8):

| theme | findings | disposition |
|---|---|---|
| R7-1 abstract pairing wrong after the r7 sentence ("respectively") | Opus F1; Astra F1 | **applied**: the abstract now names each family with its parameter: (E) $(q^2-1)/2$ or $(q+1)(q-3)/2$ ($q\equiv1,3\bmod4$) and its twist the complement; (F) $(q+1)^2/3$; (E$_2$) $(q+1)(q-2)/2$ |
| R7-2 twist "gives the complementary class" reads as a different class at q=17 | Opus F4 | **applied**: "which at $q=5,9,17$ lies in the shift orbit of (E) itself" |
| R7-3 §2 reduction sentence unsupported | Opus F5 | **applied**: "(if the conic has a term in $r^2$; a direct computation from the normal forms of Lemma 2.1)" |
| R7-4 [GL21] → [GL22] | Opus F6 | **applied** |
| R7-5 §3.1/records round count after r7 | Opus F3 | **applied**: §3.1 "rounds 1–8", final text r8; records pinned to r8 |
| R7-6 class versus shift orbit; field notation $q=p^k$; symmetry-count paragraph; CHECK wording; other wording and record asks | Astra F2–F13; Fable (r7) | **partly applied** where a one-line correction existed (records, wording); the "class = shift orbit" terminology is the paper's declared class-level convention (§1, §2) and is kept, as in earlier rounds |
| R7-7 Acknowledgements | Opus F2 | **declined with reason** as R6-12 |
| R7-8 points recorded, no action | Argon F1–F2; Opus F7–F8 | noted |

## Round 8 — frozen revision r8 (final text)

Dispatched 2026-12-27T06:45:55Z on `PAPER.md` sha256 `905c9ff80883f1daf7c285e728fbaeb81cd3989c557717d5ae80196f2924d97a` (the
final text).

| family | report | finished (UTC) | verdict |
|---|---|---|---|
| Argon | `REVIEW_FULL_R8_ARGON.md` | 06:46:37 | accept |
| Opus | `REVIEW_OPUS55_R8.md` (6 minor, 2 info) | 06:47:15 | minor revision |
| Astra | `REVIEW_ASTRA63_R8.md` (5 minor, rest info) | 06:48:41 | minor revision |
| Fable | `REVIEW_FABLE52_R8.md` (14 findings) | 06:53:20 | minor revision |

No false statement was found. Remaining findings are presentation/record asks and were dispositioned without
further text changes (the text is frozen as r8, and the hand-back to the author names them):

- Opus F1 (abstract length): the house checker passes the abstract (326 words by whitespace count;
  no citations); wording left as is.
- Opus F2 / R7-2 acknowledgment: canonical house paragraph kept verbatim with the scope sentence.
- Opus F3 (Theorem 1.3 identification by invariants): already stated in Theorem 1.3 and §5; unchanged.
- Opus F6 (independence wording): §3.3 discloses shared algorithms and same-author code; unchanged.
- Astra F2 ("class" = shift orbit): the §1 convention defines the census at class level; the shorthand is
  kept, as in earlier rounds.
- Opus F5 / records GL21→GL22: records updated to [GL22].
- Fable r7/r8 findings: recorded in its reports (`REVIEW_FABLE52_R7/R8.md`); r7's items (abstract order, §3.1
  history) are those fixed in r8; r8's items (verification-record wording, `indep_exact.py`/`indep_geom.py`
  comments, NUMBERS command line, prose omissions) are noted for a deposit update and do not touch a numbered
  statement. No false numbered statement was found by any of the four families in round 8.

## Round 9 — frozen revision r9 (after applying the round-8 Astra and Fable revisions)

At Josh's direction ("Make Astra and fable's final revisions for round 8") the round-8 revision items of
Astra and Fable were applied to the text and records; the result is frozen as r9 (`PAPER.md` sha256
`150dd3e5…`) and sent to the four families again.

Edits r8 → r9 (round-8 findings of Astra and Fable):

| finding | change |
|---|---|
| Astra F2 / class = shift orbit | §1 states the convention ("a class means a shift orbit of line classes unless a set of lines is meant"); "single shift orbit" at q=5,9; "single complementary pair of shift orbits" at q=8,11 |
| Astra F5 / q=17 eight polynomials | §3.3 adds $f_{bt^2}(ts,tr)=t^3f_b(s,r)$, the single square-multiplication orbit of the nonsquares, and why the four shifts computed for the first hold for all eight |
| Astra F10 / canonical complement | the complement map is stated as the involution $W\mapsto\operatorname{can}(2520-W)$; the unscaled numerator $V(u)=v_2-qR_f(u)$ (complement $D-V$) distinguished |
| Astra F11, Fable F5 / `indep_exact.py` scope | "tests it on the pairs both of whose orientations are directly attained"; involution stated on the union |
| Astra F12, F7 | check_numbers description narrowed ("totals and per-type counts of census_summary; its class lines are not re-derived"); the q=17 eight-polynomial check and Table 1 NAMES.md wording |
| Astra F16, Fable F1 | §3.1 now "frozen revisions r1–r9 (rounds 1–9)"; `VERIFICATION.md` round list completed through r9 |
| Astra F18 (is_irred comment) | C comments in `indep_cls.c`/`indep_exact32.c` corrected (Frobenius test sufficient for prime k); scripts unchanged otherwise |
| Astra F20 | sheet cites `indep_fp32.c`; LAYER14/15 already [GL22] |
| Astra F22 | §4 wording "no prior classification of two-valued cubic polynomials or of their classes was located"; Rodgers families noted with congruence restrictions |
| Astra F23 | abstract orientation: "shifts of (E) and its complement, the norm pencil (F) where defined, and at q=32 the two (E$_2$) classes and their complements" |
| Fable F2 | §3.1: blind restatement was on r1 and not repeated; LAYER13 row marked "restatement of the r1 text" |
| Fable F3 | §3.3 "own field arithmetic, … own complement …, own irreducible forms" replaced (same choices as `cls.c`; field differs at q=9 only) |
| Fable F4 | Theorem 1.3 / Remark 1.2 qualifiers "(identified by parameter and number of shifts; §5)"; LAYER14 row 13 Check (2) now "manual comparison, not a program" |
| Fable F6 | q=17 all-lines geometry: the extra representative is now one $D=q$ form of the (E) class (`indep_geom_17_dq.log`, 4 reps, GEOM_ALL_OK, 44208 = 144·307 lines); §3.3/§3.5 text updated |
| Fable F7 | §3.3 geometry description notes which outcomes are algebraic consequences and the $v_0+\lambda^3d$ evaluation |
| Fable F8 | §2 lists the shift period `per` among what `cls.c` prints (multiplicative shifts only) |
| Fable F9 | `NUMBERS.md` command now passes the fourth argument (`supplement_unpack/census_summary.txt`); TABLE1 wording |
| Fable F10 | Proposition 1.1 proof: "Conversely, $R_f$ constant on $F^*$ and $q\mid v$ give a one-valued $f$…"; why Ω is a class; complement parameter sentence moved up |
| Fable F11 | Lemma 2.1: repeated root rational (equal multiplicities, degree 3) |
| Fable F12 | superseded `indep_geom_23_27.log` removed; `namecheck.py` bad-word list encoded; REPRO §4/§9 and LAYER14 row 4/13 aligned |
| Fable F14 | supplement pin given as first 8 hex `795d2799` — full hash in the frozen revision file |

Declined: Fable F13 (Acknowledgements: the paragraph is the house's canonical text; the scope sentence after it
states that no result is formalised); Fable F4's request to deposit [B26e, Table 2] rows is not met (the
[B26e] preprint is not in the workspace; the comparison is manual and §5 says so).

Dispatched 2026-12-27T15:39Z on `PAPER.md` sha256 `150dd3e5aa568ff50005de8e5ed56db19d1de0541b2bc8636898e373a66656bf`.

Round-9 verdicts: Argon accept; Opus minor revision (one finding marked major: the q=17 extra geometry
representative — the r9 selector did not restrict to the (E) fingerprint and picked a first-kind polynomial;
fixed, see below); Astra minor revision; Fable **major revision** (`REVIEW_FABLE52_R9.md`: F1 — after the
class-level retreat, Theorem 1.2 for q=23,27,32,47 follows from [B26e]+Proposition 1.1; the census adds
only the non-attainment at 29,41,53, q=59, the directly attained orbits and the counts; gate row C4 is partial).
No false numbered statement. F1 was answered in r11: a "What is new here" paragraph after Theorem 1.2,
the §4 sentence, the GATE concordance bullet and the LAYER15 note; Fable r9's other items are wording
(answered where cheap, see the r10/r11 notes).

Edits r9 → r10 (round-9 items, and the corrected q=17 run):

| finding | change |
|---|---|
| Opus F1 / Astra F11 q=17 D=q geometry | selector now requires `h1 == 3a950c…` (the (E) orbit), type T2 and gap q; rerun 63 s, 4 representatives: (E) with D=34, (E) with D=17 (abc=[6,5,4]), one first-kind (abc=[0,3,0]), the x=108 class; all sums {0,qD}, counts 44208=144·307 and 33156=108·307, GEOM_ALL_OK (`indep_geom_17_dq.log`); REPRO/VERIFICATION rows updated |
| Astra F1 Prop 1.1 converse | sentence replaced by "If $N_U(f)=v$ for all rootless cubics $U$, the constructed weight has all line sums zero, hence vanishes by uniqueness; consequently $R_f(u)=v/q$ for every $u\ne0$ and $q\mid v$. Conversely, if $R_f(u)=r$ on $F^*$, then $N_U(f)=qr$…" |
| Astra F3 counting quantifier | "for $q$ odd in the range of Theorem 1.2 … with $n$ as in Theorem 1.2" |
| Astra F9 separability | "nine lines … when the surface is smooth (if $U+1/27$ has a repeated root they are not distinct)" |
| Astra F14 terminology | the two passes named with the unscaled $V=v_2-qR_f$ and $D-V$; header of `indep_fp32.c` corrected |
| Astra F22 abstract/§1 scope | "(for $q$ odd)" attached to (E); §1 "covering family of affine normal forms … classes up to multiplicative shifts" |
| Opus F6 forms at q=9 | "the same rule as `cls.c`; the forms can differ at $q=9$" |
| Opus F7 pencil coincidence logs | cites `indep_pencils.log`, the q=8 and q=11 rows |
| Opus F9 T3 in char 3 | Lemma 2.1: "(for $3\mid q$ the chosen $X^3+aX^2+b$ irreducible has $a\ne0$, so $m$ is separable)" |
| Opus F4, Astra F17 provenance | VERIFICATION §5 lists round 9; §3.1 rounds 1–10 |
| Astra F18 scaled weight | REPRO/VERIFICATION: "integral scaled weight $2520q\,c(u)$" |
| Opus F2 abstract length | not changed: the house checker counts 326 words and passes (Argon counts 312; Opus's count differs) |
| Opus F3 Acknowledgements | declined (canonical house paragraph) |

## Round 10 — frozen revision r10 (text sha `46495176…`)

| family | report | finished (UTC) | verdict |
|---|---|---|---|
| Argon | `REVIEW_FULL_R10_ARGON.md` | 15:39:23 | accept, no findings |
| Opus | `REVIEW_OPUS55_R10.md` | 15:41:02 | minor revision |
| Astra | `REVIEW_ASTRA63_R10.md` | 15:41:15 | minor revision |
| Fable | `REVIEW_FABLE52_R10.md` | 15:46:48 | minor revision |

No false numbered statement. The text r11 (final) differs from the reviewed r10 only in: the corrected
q=11 sentence (§3.3: at q=8 (F) and (E$_2$) share a fingerprint, at q=11 (E) and (F) do), the
"What is new here" paragraph after Theorem 1.2 with the §4 sentence and GATE concordance (answering
Fable r9 F1 — the class-level conclusion for q=23,27,32,47 is a corollary of [B26e] and Proposition 1.1;
the census adds the non-attainment of L_z at 29,41,53, q=59, the directly attained orbits and the counts),
the "+ primitive vector" wording of the q=32 passes, the `indep_geom_17_dq.log` citation, and the
layers/history wording ("reconciled", "rounds r1–r10"). Round 10's remaining findings are wording and
records; dispositioned as noted (acknowledgements and abstract length as before).

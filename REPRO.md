# REPRO — reproduction and independent verification record (PaperCubicCensus)

Inputs (the zip has 25 entries: 22 regular files and 3 directory entries; sha256):
- `cl-cubic-pencils-census-paper.pdf` `c716ccd703e551167de5f4b638e797651c8192384c6de5296f7f573898ce55de` (Draft v1, 26 Dec 2026, 5 pp);
- `cl-cubic-pencils-census.zip` `795d27993953f8b1e091d5ae9559056f93f5b0403d7458c5d8f66f0f3708c909` (25 archive entries: 22 files and 3 directories; 21 lines in `SHA256SUMS`).

Fresh unpack: `supplement_unpack/` (local) and `~/census_repro/unpack/` on each of two independent machines.

## 1. Checksums and the shipped smoke test

`sha256sum -c SHA256SUMS`: **21/21 OK** on the local machine, on machine A and on machine B.
`bash run_census.sh` (local, fresh unpack): `lines compared: 56`, **`CENSUS CHECK: PASS`**, 3.8 s wall.
Local regeneration of the small outputs with the rebuilt `cls` (`gcc -O3 -march=native`):
`out_51`, `out_23`, `out_32`, `out_111`, `out_171`, `out_231` are byte-identical to the shipped files.

## 2. Full census from the fresh unpack, two machines

`records/run_full_census.sh` unpacks nothing itself (runs in a fresh unpack), rebuilds `cls` with
`gcc -O3 -march=native` (machine A) and the default compiler (machine B, macOS clang), and runs all
thirteen `q` (`./cls p k`, plus `./cls 2 5 123` and `./cls 2 5 45` for `q = 32`).

| q | p k | shipped file | sha256 (shipped = regenerated) | machine A s | machine B s |
|---|---|---|---|---|---|
| 5 | 5 1 | `out_51.txt` | `77d391d5…e5829` | 0 | 0 |
| 8 | 2 3 | `out_23.txt` | `e253b2e5…84fb` | 0 | 0 |
| 9 | 3 2 | `out_32.txt` | `920584ea…2329` | 0 | 0 |
| 11 | 11 1 | `out_111.txt` | `befe3624…345c` | 0 | 0 |
| 17 | 17 1 | `out_171.txt` | `51b3ce9c…f7da` | 0 | 0 |
| 23 | 23 1 | `out_231.txt` | `90933f15…2b75` | 1 | 0 |
| 27 | 3 3 | `out_33.txt` | `9f2fffb1…f595` | 744 | 603 |
| 29 | 29 1 | `out_291.txt` | `224dd281…f859` | 3 | 3 |
| 32 | 2 5 123 | `out_25_types123.txt` | see below | 0 | 0 |
| 32 | 2 5 45 | (regenerated) | `b6b340ea…a35d` (1,014,816 T lines) | 13 | 11 |
| 41 | 41 1 | `out_411.txt` | `f022b3cc…71b2` | 27 | 27 |
| 47 | 47 1 | `out_471.txt` | `1970cc1a…4f4a` | 63 | 64 |
| 53 | 53 1 | `out_531.txt` | `b1f1fde1…5736` | 141 | 141 |
| 59 | 59 1 | `out_591.txt` | `459a2b2b…e23e` | 279 | 284 |

Twelve of the thirteen shipped outputs (q = 5, 8, 9, 11, 17, 23, 27, 29, 41, 47, 53, 59) are
reproduced **byte-identically** on both machines (the sha256 of each regenerated file equals the
shipped `SHA256SUMS` entry; machine A and machine B equal each other). For q = 32 see below (the
shipped file is a composite; its T lines are byte-identical). Logs: `records/repro/machine_a/` and
`records/repro/machine_b/` (`run_*.log`, `rc_*.txt`, `sha_check_*.log`).

**q = 32.** The shipped `outputs/out_25_types123.txt` has 167 lines: the type 1–3 blocks and their
T lines (identical to `./cls 2 5 123`, first 162 lines) followed by the type 4 and type 5 summary
lines (`30752` and `984064` two-valued) and the full total, without the 1,014,816 T lines (the README
says the program regenerates them). `./cls 2 5 45` regenerated those: 1,014,816 T lines,
sha256 `b6b340ea73c787496391c2e07bfeaa57b109deca8193b645c8e7983cd072a35d`, identical on both machines;
`cluster.py` on it gives exactly the two classes x = 495 and x = 528 with by-type counts
T4: 30752, T5: 984064. The local copy of the regenerated file is `records/repro/out_25_types45_fresh.txt`.

## 3. Validation (1) re-done (the shipped supplement does not contain the program)

The paper's Check (1) ("without the translation reduction, f2 over all quadratic forms") is claimed
in §2 and NOTES/README but no program for it is shipped. It was re-implemented independently
(`records/repro/independent/indep_cls.c fullquad`): with f2 over all three coefficients the same
classes are found, and

- q = 5: tested 5×15625, two-valued **13200 = 528·25** (per type 3900, 3200, 3100, 3000, 0 = 25× the
  normal-form counts), 1 class x = 12, shifts 4 (same class);
- q = 8: two-valued **90776** = 378·64 + 266·64 + 259·64 + 980·8 + 3143·8 (the q² factor on the
  dimension-1 types, q on T4, T5 as the dimensions require), 2 classes x = 27, 36 (same classes);
- q = 11: tested 5×11⁶, two-valued **54450 = 450·121** (per type 180·121, 170·121, 100·121, 0, 0),
  2 classes x = 48, 72 (same classes).

## 4. Independent re-implementation (written from the definition, no `cls.c`)

`records/repro/independent/indep_cls.c` (GF arithmetic with the first irreducible modulus by a Frobenius test — the same field as `cls.c` for twelve of the thirteen q, different at q=9, x²+1; the list of cubics: **all** monic cubics without a root,
reduced under translations (using the invariance of Lemma 2.2, not its reduced list); the monomial complement of the span of the
partials; the first irreducible quadratic and cubic, the same choice as `cls.c`); `indep_cls` counts tested/two-valued/one-valued per
type and canonicalises weight vectors independently (primitive vector, lexicographic minimum under
u ↦ y₀u^{p^j}, explicit period).

| q | tested | two-valued | one-valued | classes (h1) |
|---|---|---|---|---|
| 5 | 5625 | 528 | 1093 | 1: x = 12, shifts 4 |
| 8 | 77824 | 5026 | 6550 | 2: 27 (7), 36 (7) |
| 9 | 557685 | 392 | 41509 | 1: 40 (4) |
| 11 | 219615 | 450 | 16605 | 2: 48 (10), 72 (10) |
| 17 | 1753941 | 120 | 90773 | 3: 108 (16), 144 (16), 144 (4) (+ complement 180) |
| 23 | 7555707 | 110 | 297885 | 3: 192, 240, 288 (+ complement 336) |
| 27 | 389546253 | 52 | 8198780 | 2: 336 (13), 392 (13) |
| 29 | 23340273 | 140 | 743489 | 3: 300, 420 (T1: 84), 420 (T2: 28) (+ 540) |
| 32 | 70254592 | 1014971 | 1099730 | 5: 363, 495 (T1: 93), 495 (T4/T5), 528 (T2: 31), 528 (T4/T5) (+ 660) |
| 41 | 127159245 | 200 | 2928365 | 3: 588, 840 (T1: 120), 840 (T2: 40) (+ 1092) |
| 47 | 248863731 | 230 | 5034429 | 3: 768, 1056 (T1: 138), 1152 (T2: 46) (+ 1440) |
| 53 | 449757417 | 260 | 8112473 | 3: 972, 1404 (T1: 156), 1404 (T2: 52) (+ complement 1836) |
| 59 | 763393743 | 290 | 12423837 | 3: 1200, 1680 (T1: 174), 1800 (T2: 58) (+ complement 2280) |

Every count equals the shipped `census_summary.txt` (per type and total); the class parameters,
shifts and D/q values equal Table 1 (`records/repro/independent/indep_q*.log`). The q = 41, 47, 53,
59 runs were made on the two machines (41 and 53 on machine A, 47 and 59 on machine B); the other
nine on the local machine.

Structural checks from the same logs (`check_numbers.py`, output `ALL_OK`):
- q ≥ 23 odd: one h1 class with 3n T1 normal forms and x = (q+1)(q−3)/2 (q ≡ 3 mod 4) or (q²−1)/2
  (q ≡ 1 mod 4), its complement from n T2, D = 2q; n T3 with x = (q+1)²/3 and D = 3q when q ≡ 2 mod 3;
  n = q−1 except n = 13 at q = 27 (R_f(−u) = R_f(u)); shifts = n;
- q = 32: T1 93 = 3·31, T2 31, T3 31, T4 30752, T5 984064; classes 363, 495 (T1/T2), 495 (T4/T5),
  and complements; D/q = 2 or 3;
- q = 17: (E) class 3a950c: 48 T1 + 16 T2 with D = 2q (64 normal forms) and 32 T2 with D = q;
  first-kind class 131410: 8 T2 with D = q; F: 16 T3 with D = 3q;
- every T line has integral scaled weight $2520q\,c(u)$ (integrality flag = 1 everywhere) and x equals the
  Proposition 1.1 formula;
- Table 1 (13 rows) and `census_summary.txt` (all 13 q, all 5 types) reproduced exactly from the
  shipped outputs by `check_numbers.py`, without `cluster.py` (`records/repro/independent/numbers.json`).

## 5. Independent geometry check of Proposition 1.1 (all lines)

`records/repro/independent/indep_geom.py` (own finite fields, own RREF line enumeration, own norm):
for a representative of every class at q = 5, 8, 9, 11, 17 the weight of Proposition 1.1 was put on
the points of PG(E⊕F) (scaled by qD; P weight chosen so that lines through P have sum 0) and summed
over **all** lines:

| q | points | lines | reps | result |
|---|---|---|---|---|
| 5 | 156 | 806 | 1 | sums {0, 50}; 372 = 12·31 class lines; member/comp OK; P-sums {0}; invariant |
| 8 | 585 | 4745 | 2 | sums {0, 128}; 1971 = 27·73, 2628 = 36·73; OK; P-sums {0}; invariant |
| 9 | 820 | 7462 | 1 | sums {0, 162}; 3640 = 40·91; OK; P-sums {0}; invariant |
| 11 | 1464 | 16226 | 2 | sums {0, 121}; 6384 = 48·133, 9576 = 72·133; OK; P-sums {0}; invariant |
| 17 | 5220 | 89030 | 4 | sums {0, qD}; 44208 = 144·307 for three representative rows — the (E) class with D=34, the same class with D=q (abc=[6,5,4]), and one first-kind form (abc=[0,3,0]) — and 33156 = 108·307; OK; P-sums {0}; invariant |
| 23 | 12720 | 293090 | 3 | sums {0, 1058} for x=240, 288 (qD = 23·46) and {0, 1587} for x=192 (D=69); counts 132720 = 240·553, 159264 = 288·553, 106176 = 192·553; OK; P-sums {0}; invariant (`indep_geom_23.log`, clean q=23-only run) |

For every representative: the lines of sum qD are exactly {ℓ ∈ Ω : N_{U_ℓ}(f) = v₁}; the Ω-complement
is {N_{U_ℓ}(f) = v₂} with parameter q²−1−x; all lines through P have sum 0. Log: `indep_geom_11_17.log`,
`indep_geom_17_dq.log` and the run above; the q = 5, 8, 9 and q = 17 first-kind outputs are reproduced in
`records/repro/independent/indep_geom_all.log`.

**q = 17 first kind.** The eight polynomials s(s²+3r²)+br, b ∈ {3,5,6,7,10,11,12,14} (the non-squares):
each has values (289, 306) = (q², q²+q), R(0) = 9, D = 17, x = 144, and the weight vector has four
distinct shifts.

## 6. Identification of the known pencils with the census classes

`records/repro/independent/indep_pencils.py` constructs (E) = g(s)−sr² (g = s³−3s²+3s for 3∤q,
s³+c₀s for 3|q), its twist g(s)−νsr², the norm pencil f(s,r) = N(x₀+se₁+re₂)−1/27 (Tr x₀ = 1,
e₁,e₂ a basis of ker Tr), and (E₂) ordinary r(s²+s+r), supersingular s(r²+sr+1) for q = 2^k, and
compares the canonical primitive weight vector (up to u ↦ y₀u^{p^j}) with the census h1 classes:

- q = 5: (E), twist, (F) all the class x = 12; q = 8: (F) (values 48, 72), ordinary, supersingular
  all the class x = 27; q = 9: (E), twist the class x = 40; q = 11: (E) → 48, twist → 72, (F) → 48;
- q = 17: (E) and its twist → the class x = 144 (3a950c); (F) → 108 (e3ecf1);
- q = 23: (E) → 240 (9d702a), twist → 288 (4f81e9), (F) → 192 (60079a);
- q = 29: (E) → 420, twist → 420 (the other class), (F) → 300;
- q = 32: (F) → 363 (f2e6cb), ordinary → 495 (T4/T5 class b8d3e7), supersingular → 495 (T1 class 0c02a0).

All MATCH (`indep_pencils.log`, `ALL_PENCILS_MATCH`).

## 7. What was not done

- the all-lines geometry check was run at q = 5, 8, 9, 11, 17 and q = 23 (three representatives), not at q = 27, 32;
- the T4/T5 normal forms of q = 32 were not sorted into affine classes (the polynomial-level
  classification is not claimed for any q; at q = 8 and q = 32 the displayed ordinary
  representative is not the only affine class, PAPER.md Remark 1.6);
- the 1,014,816 T lines of the T4/T5 types at q = 32 are not shipped (regenerated by `./cls 2 5 45`,
  sha256 `b6b340ea…`); the Check (1) program (`cls_full`) is not shipped (re-implemented here);
- no monodromy computation; no Lean core.

## 8. The author's README and NOTES (kept verbatim; where they are superseded)

The supplement is shipped verbatim (zip sha256 `795d2799…`). Its README and NOTES predate this
verification: README says "Not done: an independent implementation" (done here, §4–§6), and its
"for q ≥ 23 the two-valued polynomials are exactly the known pencils" is a class-level statement
only (PAPER.md §5); NOTES gives about 30 minutes for q = 27 (10–13 minutes on the two machines
here, §2) and repeats the doubled type counts produced by `cluster.py`'s convention (e.g. "16
type-2 pencils" for the eight first-kind polynomials at q = 17; the doubling is explained in
PAPER.md §2 and the plain counts are in Table 1). The shipped `out_25_types123.txt` is a composite
(§2); the README's "Conjecture 1.4" agrees with the author's Draft v1 PDF and the paper (the frozen gate
sheet's labels "Conjecture 1.5", "Remarks 1.6-1.7" were an internal slip of the sheet, corrected in
the gate concordance). Check (1) ("without the translation reduction") has no shipped program and was re-implemented
(§3).

## 9. Additional independent checks (post-review, 27 December 2026)

- `records/repro/independent/indep_shiftcheck.py` (`indep_shiftcheck.log`):
  * shift-only identification (no field automorphism) of the known pencils with the census classes
    at q = 8, 9, 27, 32: all MATCH (the other q are prime, where shifts and automorphisms coincide);
  * one-valued f at q = 5: the weight without 1/q gives 806 lines of sum 0 (empty class); with the
    constant 1/q on the affine points (and c(P) again) 744 = (q²−1)(q²+q+1) lines of Ω have sum 1
    and 62 lines have sum 0 (Ω class, parameter 24); two one-valued candidates checked.
- `indep_pencils.py` at q = 27, 41, 47, 53, 59: all MATCH (`indep_pencils_4159.log` covers 41–59;
  q = 27 in `indep_pencils_q27.log`).
- Exact canonical-vector comparison (no fingerprint): `indep_exact.py` covers the twelve q ≠ 32
  (`indep_exact.log`): each `cls.c` h1 fingerprint corresponds to exactly one canonical vector and
  distinct fingerprints to distinct vectors, with the same class sizes; `indep_exact32.c` stores
  the complete canonical vectors of the 1,014,971 T lines at q = 32 and compares them
  lexicographically (`indep_exact32_q32_h1.log / _h2.log`): the same 5 h1 classes, HASH_COLLISIONS 0,
  SAME_VEC_DIFF_HASH 0, 56 s.
- Geometry logs: `indep_geom_23.log` (q=23, three representatives), `indep_geom_all.log` (q=5,8,9
  and the q=17 first-kind check), `indep_geom_11_17.log` (q=11,17; produced with the earlier selector, so its extra q=17 representative is a second first-kind
  polynomial and is superseded by the next log), `indep_geom_17_dq.log` (q=17 with one D=q form of the (E) class,
  fingerprint 3a950c…, 63 s); the failed early run used during development is not shipped.
- H(s,r) = s³+sr+r² at q = 8 (char 2): R_H(u) = R_O(u)+1−q·1_{u=0} and N_U(H) = N_U(O)+q verified;
  H(s,r) = O(r/s+s, s²) for s ≠ 0 verified; N values O: (48,64), H: (56,72).

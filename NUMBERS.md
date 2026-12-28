# NUMBERS — every number in the paper and where it comes from

All computations below are in `supplement_unpack/` (the fresh unpack of the author's zip) and
`records/repro/`. Commands are run from `AFM/PaperCubicCensus/`.

## Table 1 and `census_summary.txt`

```
python3 records/repro/independent/check_numbers.py supplement_unpack/outputs \
    records/repro/independent/numbers.json records/repro/out_25_types45_fresh.txt \
    supplement_unpack/census_summary.txt
```
prints `ALL_OK` (2026-12-27). It parses the shipped `outputs/out_*.txt` directly (no `cluster.py`),
checks every entry of its hard-coded copy of Table 1 (`TABLE1`, equal to the printed table) and the
totals and per-type lines of `census_summary.txt` (the summary's class lines are not parsed), and
checks the structural claims:

| q | normal forms tested | two-valued | one-valued | classes (parameter, shifts) | D/q |
|---|---|---|---|---|---|
| 5 | 5625 | 528 | 1093 | 12, 4 | 1, 2, 3 |
| 8 | 77824 | 5026 | 6550 | 27, 7; 36, 7 | 1, 2, 3 (27); 1, 2, 3, 4 (36) |
| 9 | 557685 | 392 | 41509 | 40, 4 | 1, 2, 3 |
| 11 | 219615 | 450 | 16605 | 48, 10; 72, 10 | 1, 2, 3 / 1, 2 |
| 17 | 1753941 | 120 | 90773 | 108, 16; 144, 16; 144, 4; 180, 16 | 3; 1,2; 1; 3 |
| 23 | 7555707 | 110 | 297885 | 192, 22; 240, 22; 288, 22; 336, 22 | 3; 2; 2; 3 |
| 27 | 389546253 | 52 | 8198780 | 336, 13; 392, 13 | 2 |
| 29 | 23340273 | 140 | 743489 | 300, 28; 420, 28 ×2; 540, 28 | 3; 2; 2; 3 |
| 32 | 70254592 | 1014971 | 1099730 | 363, 31; 495, 31 ×2; 528, 31 ×2; 660, 31 | 3; 2; 2; 2; 2; 3 |
| 41 | 127159245 | 200 | 2928365 | 588, 40; 840, 40 ×2; 1092, 40 | 3; 2; 2; 3 |
| 47 | 248863731 | 230 | 5034429 | 768, 46; 1056, 46; 1152, 46; 1440, 46 | 3; 2; 2; 3 |
| 53 | 449757417 | 260 | 8112473 | 972, 52; 1404, 52 ×2; 1836, 52 | 3; 2; 2; 3 |
| 59 | 763393743 | 290 | 12423837 | 1200, 58; 1680, 58; 1800, 58; 2280, 58 | 3; 2; 2; 3 |

Per-type counts (tested, two-valued, one-valued) for all 13 q are in
`records/repro/independent/numbers.json` (`types`) and equal `census_summary.txt` line for line.

Normal forms by type (paper Table 1 brackets; `check_numbers.py`, `ALL_OK`):

- q odd, q ≥ 23: (E) class = one h1 class with 3n type-T1 forms and x = (q+1)(q−3)/2 (q ≡ 3 mod 4)
  or (q²−1)/2 (q ≡ 1 mod 4); its complement from n type-T2 forms, x' = q²−1−x, all D/q = 2;
  (F) = n type-T3 forms, x = (q+1)²/3, D/q = 3, for q ≡ 2 (mod 3); n = q−1 except n = 13 at q = 27
  (q = 27: 39 = 3·13 T1, 13 T2; no (F)); q = 32: T1 93 = 3·31, T2 31 (supersingular), T3 31
  (norm 363), T4 30752 + T5 984064 (ordinary, 495; complements 528), D/q = 2;
- q = 17: (E) class 48 T1 + 16 T2 (D = 2q) + 32 T2 (D = q), total 96 forms; first kind 8 T2 (D = q);
  (F) 16 T3 (D = 3q).

Total normal forms: 4q⁴ + q⁵ for q odd with 3 ∤ q (T5 dim 2); 4q⁴ + q⁶ for 3 | q (T5 dim 3);
3q⁴ + 2q⁵ for q even (T1–T3 dim 1, T4 and T5 dim 2). E.g. q = 59: 4·59⁴ + 59⁵ = 763393743; q = 27:
4·27⁴ + 27⁶ = 389546253; q = 9: 4·9⁴ + 9⁶ = 557685; q = 32: 3·32⁴ + 2·32⁵ = 70254592.

## Reproduction numbers (§3.2)

- 21 lines in `SHA256SUMS`, 21/21 OK (three machines).
- `run_census.sh`: 56 lines compared, PASS (3.8 s).
- `cls.c` reruns: byte-identical for q = 5, 8, 9, 11, 17, 23, 27, 29, 41, 47, 53, 59 on two machines;
  q = 27 744 s / 603 s, q = 59 279 s / 284 s, q = 53 141 s, q = 47 63 s, q = 41 27 s, q = 29 3 s,
  q = 32 T4+T5 13 s / 11 s (1,014,816 T lines, sha256 `b6b340ea…`).

## Independent re-implementation (§3.3)

- `indep_cls.c`: tested / two-valued / one-valued per type equal the shipped values for all thirteen q
  (the q = 41, 47, 53, 59 runs were made on the two machines); class tables equal Table 1 (see
  `records/repro/independent/indep_q*.log`; summary table in REPRO §4).
- Full-quadratic validation (Check (1)): q = 5: 13200 = 25·528, q = 8: 90776 = 64·(378+266+259) + 8·(980+3143),
  q = 11: 54450 = 121·450; same classes (`indep_fullquad_q*.log`).
- Integrality flag: every T line of the census has flag 1 (all 13 q; `check_numbers.py` badw = 0);
  the flag tests exact divisibility of 2520(v₂ − qR_f(u)) by D — it does not say the weights c(u) are
  integers (they are (v₂/q − R_f(u))/D).
- Geometry (all lines): q = 5: 156 points, 806 lines, 372 = 12·31; q = 8: 585 points, 4745 lines,
  1971 = 27·73, 2628 = 36·73; q = 9: 820 points, 7462 lines, 3640 = 40·91; q = 11: 1464 points,
  16226 lines, 6384 = 48·133, 9576 = 72·133; q = 17: 5220 points, 89030 lines, 44208 = 144·307,
  33156 = 108·307; q = 23: 12720 points, 293090 lines, 132720 = 240·553, 159264 = 288·553,
  106176 = 192·553 (`indep_geom_11_17.log`, `indep_geom_all.log`, `indep_geom_23.log`).
- q = 17 first kind: 8 non-squares b ∈ {3,5,6,7,10,11,12,14}; values (289, 306) = (17², 17²+17);
  R(0) = 9; D = 17; x = 144; 4 distinct shifts (`indep_geom_all.log`).
- Pencil identification: q = 5 (12), 8 (27; (F) values (48,72)), 9 (40), 11 (48/72), 17 (144, 108),
  23 (240/288, 192), 27 (336/392), 29 (420/420, 300), 32 (363; ordinary 495 T4/T5; supersingular
  495 T1), 41 (840/840, 588), 47 (1056/1152, 768), 53 (1404/1404, 972), 59 (1680/1800, 1200)
  (`indep_pencils.log`, `indep_pencils_4159.log`, `ALL_PENCILS_MATCH`).
- Shift-only identification at q = 8, 9, 27, 32 (the fields where the field automorphism matters):
  `indep_shiftcheck.py` — see `indep_shiftcheck.log` (all MATCH).
- Exact canonical vectors: 12 q (`indep_exact.log`, EXACT_ALL_OK: h1/h2 in one dictionary, 0
  collisions, complement involution, class sizes); q = 32 (`indep_exact32_q32_h1.log`/`_h2.log`:
  5 exact classes each; h1: x=363 T3 (31), 495 T1 (93), 495 T4/T5 (15376+492032), 528 T2 (31),
  528 T4/T5 (15376+492032); h2: 660 T3, 495 T2, 495 T4/T5, 528 T1, 528 T4/T5; HASH_COLLISIONS 0;
  SAME_VEC_DIFF_HASH 0; 56 s each); `indep_fp32_q32.log`: cls.c h1/h2 fingerprints each map to one
  exact vector, 0 collisions, cross-orientation agreement (`FP32_OK 1`).
- One-valued f at q = 5: the weight without 1/q has all 806 line sums 0 (empty class); with the
  constant 1/q on the affine points (and c(P) again) all 744 = 24·31 = (q²−1)(q²+q+1) lines of Ω
  have sum 1 and the other 62 have sum 0: the class Ω (indep_shiftcheck.log).

## Search numbers (§4)

62 (OpenAlex relevance, all titles read); 33 (OpenAlex CL since 2021, quoted query; 36 unquoted);
33 (arXiv CL entries 2012–2026); 18 (arXiv "pencils of cubics"); 17 (GitHub repositories; 16 author,
1 GAP); 0 (`"Cameron-Liebler" language:Lean`); 0 (Mathlib "Liebler"/"Eckardt"/"cubic surface" at
`d7415179`); 16 (Zenodo records, all author); 0 (occurrences of "cubic" in Rodgers' thesis);
16 rows in the gate (`GATE.md`); records `SCOUT.md`, `scout_raw/`, `records/rodgers_check_census.md`.

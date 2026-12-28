# Corrections to the author's supplement (kept verbatim, pinned by sha256)

The author's `cl-cubic-pencils-census.zip` (sha256 `795d27993953f8b1e091d5ae9559056f93f5b040`...,
full hash in `records/frozen_revision_r11.txt`) is shipped verbatim for checksum reasons. Where its
README, NOTES or `run_census.sh` disagree with the verified record (`REPRO.md`, `VERIFICATION.md`,
PAPER.md), the verified record supersedes them:

- README "for q >= 23 the two-valued polynomials are exactly the known pencils": the verified
  statement is at the level of the **classes given** by the two-valued polynomials (Theorem 1.2);
  the polynomial-level classification is not claimed and is false for even q (Remark 1.6: the
  characteristic-2 polynomial H(s,r) = s^3+sr+r^2 gives the same class as r(s^2+s+r) and is not
  affine-equivalent to it). At q = 8 and q = 32 the T4 and T5 types both contribute to the ordinary
  class.
- README "Not done: an independent implementation": an independent implementation, an exact
  canonical-vector comparison and all-lines geometry checks were done for this deposit
  (`REPRO.md` §4–§6, §9).
- NOTES doubled type counts (16 type-2 pencils, 96 + 96 at q = 17) and `census_summary.txt` class
  lines: `cluster.py` adds every T line to its class and to its complementary class, so for a
  shift orbit containing its complement the counts are doubled and for a complementary pair both
  entries carry the pair totals. Table 1 of PAPER.md gives the plain counts per directly attained
  orbit.
- `run_census.sh` "q = 27: about half an hour": measured 10–13 minutes on the two machines
  (`REPRO.md` §2); the script is a smoke test (membership of regenerated lines among reference
  lines, non-empty list), not an exact comparison.
- `cls.c` header "at most two values": the census counts exactly-two (two-valued) and
  one-valued polynomials separately; the T-line prints the two values, multiplicities, R(0) and
  two 64-bit fingerprints and a shift period (as described in PAPER.md §2).
- The author's README refers to "Conjecture 1.4"; the frozen prior-art gate sheet's labels
  "Conjecture 1.5", "Remarks 1.6–1.7" were an internal slip of the sheet (the Draft v1 PDF itself
  numbers them 1.4, 1.5, 1.6).

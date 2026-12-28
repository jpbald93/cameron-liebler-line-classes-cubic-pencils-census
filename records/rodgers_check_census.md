# Rodgers check (for PaperCubicCensus)

Question: does any publication, preprint, arXiv item, thesis section, repository, Zenodo record or
coauthor paper of Morgan Rodgers concern the classification of cubic pencils / two-valued N_U sums
— i.e. the question of this paper?

Sources and findings (the corpus search is the one made for the companion paper, task #57, on
26 December 2026; re-checked here on 27 December 2026):

- Rodgers' PhD thesis (University of Colorado Denver, 2012), full text from the author's Ghent
  page `https://cage.ugent.be/~mrodgers/papers/thesis.pdf`, PDF sha256
  `034fad0ed68fcf8d46cc0441c67d39ec5f3d54847e0c25e671e8ae14790f18fd`; extracted text
  `records/rodgers_thesis_ghent.txt` (sha256 `1a536e61be046691c47c9de0fbed998134fb653bdb9f7f430a1c3374906643ab`,
  125 469 chars). Searches: "cubic" — **0 occurrences**; "two-valued"/"two valued" — 0; "normal form"
  — 0; "pencil" occurs only in "flat pencil of lines", "pencil of circles", etc. Content:
  §4.1 examples with parameter ½(q²−1) for q≡5,9 (mod 12), q<200 (eigenvector method, group
  ¼(q−1)(q²+q+1)); §4.2 examples with ⅓(q+1)² for q≡2 (mod 3), q≤128 (search); §4.3 the sporadic
  examples with parameter 336 in PG(3,27) and the two with 495 in PG(3,32) (dual pair), found by
  orbit search; tables at pp. 53–54. None of this is a cubic-pencil classification.
- Rodgers, *Cameron–Liebler line classes*, Des. Codes Cryptogr. 68 (2013) 33–37, arXiv:2006.16352:
  a search with a prescribed group of order ¾(q−1)(q²+q+1), q≡1 (mod 4); not this question.
- arXiv: 6 Cameron–Liebler entries by Rodgers (2310.14739, 1712.06176, 2006.16352, 2006.14206,
  1409.5634, 2312.02397); OpenAlex author A5085644200 (11 works); zbMATH (8 records); GitHub user
  `mjrodgers` (17 tooling repositories); Zenodo (0 Rodgers records): none concerns cubic pencils
  or two-valued N_U.
- The sporadic examples (27,336) and (32,495) are prior ([R12, §4.3]; [I25, §5.1.8]; [B26e] Table 2)
  and appear in our census (Theorem 1.2: q=27; q=32), where they are cited, not claimed.
- Record of the fuller corpus search: `AFM/PaperCLCubic/records/rodgers_check.md` and
  `AFM/PaperCLCubic/scout_raw/` (task #57, 26 December 2026).

Conclusion (gate row R1): `NONE-FOUND` — no Rodgers source contains a cubic-pencil classification
or the two-valued N_U question.

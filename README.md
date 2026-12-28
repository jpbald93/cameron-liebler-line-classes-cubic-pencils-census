# PaperCubicCensus deposit

*Pencils of plane cubics and Cameron–Liebler line classes: a census for q ≤ 59* (house format of
the author's manuscript of 26 December 2026; final text pinned in `records/frozen_revision_r11.txt`;
no Lean core; prior-art gate 16 rows, decision REFRAME).

* `PAPER.md`, `paper.pdf`, `paper.tex` — the paper (12 pp) and its LaTeX source.
* `GATE.md`, `SCOUT.md`, `scout_raw/`, `records/rodgers_check_census.md` — the stage-0 prior-art gate
  (16 claim rows, REFRAME, with a concordance of later corrections), the dated search log and its
  raw API responses, and the Rodgers check.
* `STATEMENT_SHEET.md` — the numbered statements, their status (prose / computation / cited), checks,
  and the not-formalised list (everything: no Lean core).
* `VERIFICATION.md` — what was checked: gate, fresh reproduction on two independent machines, the
  independent re-implementation and exact canonical-vector checks, all-lines geometry checks,
  layers 10–15, reviews; what was not done.
* `REPRO.md`, `records/repro/` — reproduction record: scripts, logs of the two machines (`machine_a`,
  `machine_b`), the independent programs and logs (`independent/`), `out_25_types45_fresh.txt.gz`
  (the regenerated q = 32 T4/T5 T lines; gzip of the file with sha256 `b6b340ea…`).
* `NUMBERS.md`, `numbers.json` — provenance of every number in the paper.
* `LAYER13_BLIND.md`, `layer13/` — blind restatement (independent model) and its reconciliation.
* `LAYER14.md`, `LAYER15_CLAIMS.md` — restatement audit and claim-by-claim table from the gate,
  with final-text reconciliation sections.
* `REVIEW_TRIAGE.md`, `reviews/` — four reviewer families (three vendors), all with the same full
  remit, dispatched concurrently on frozen revisions r1–r10; reports, prompts, logs and the
  disposition of every finding.
* `SUPPLEMENT_ERRATA.md` — corrections to the author's verbatim supplement.
* `supplement/` — the author's zip as received (sha256 `795d2799…`), its PDF, and an unpacked copy.
* `scripts/` — the house format checkers (`check_paper_format.py`, `build_house_paper.py`).
* `namecheck.py`, `verify.sh`, `PIN.md` — anchor checks, the self-check, and the pins.

Verify from a fresh unpack of this deposit:

```
sha256sum -c SHA256SUMS
python3 namecheck.py
python3 scripts/check_paper_format.py PAPER.md --final --pdf paper.pdf --canonical AI_USAGE_STATEMENT.md
bash verify.sh
```

Re-run the independent checks (from `records/repro/independent/`, with the unpacked supplement at
`supplement/cl-cubic-pencils-census/`): see the commands in `REPRO.md` §2–§6, §9 (the paths in the
logs are relative to `records/repro/independent/` with the supplement at `../../../supplement_unpack/`;
in this depot the unpacked supplement is `../../../supplement/cl-cubic-pencils-census/`). To run
`check_numbers.py` at q = 32 first `gunzip -k records/repro/out_25_types45_fresh.txt.gz`.

The Lean-free scope is deliberate: the two theorems are exhaustive computations and Conjecture 1.4 is
a conjecture; see `PAPER.md` §3.6 and §5.

#!/usr/bin/env python3
"""Build the frozen full-remit review prompt for PaperCubicCensus."""
from pathlib import Path
import hashlib, glob

root = Path('/home/work/.genteam/agents/agent_r7dvtqfv8ctz/AFM/PaperCubicCensus')
paper = (root / 'PAPER.md').read_text()
sheet = (root / 'STATEMENT_SHEET.md').read_text()
gate = (root / 'GATE.md').read_text()
sco = (root / 'SCOUT.md').read_text()
rod = (root / 'records/rodgers_check_census.md').read_text()
repro = (root / 'REPRO.md').read_text()
nums = (root / 'NUMBERS.md').read_text()
sup = root / 'supplement_unpack'
parts = []
for f in ('README.md', 'NOTES.md', 'run_census.sh', 'cluster.py', 'cls.c', 'census_summary.txt'):
    parts.append('\n\n--- supplement/' + f + ' ---\n' + (sup / f).read_text())
ind = ''
for p in sorted(glob.glob(str(root / 'records/repro/independent/indep_q*.log'))) + \
         sorted(glob.glob(str(root / 'records/repro/independent/indep_fullquad_q*.log'))):
    ind += '\n\n--- ' + Path(p).name + ' ---\n' + Path(p).read_text()
for nm in ('indep_geom_11_17.log', 'indep_geom_all.log', 'indep_geom_23_27.log', 'indep_pencils.log', 'indep_pencils_4159.log', 'indep_pencils_q27.log', 'indep_shiftcheck.log', 'indep_exact.log', 'indep_exact32_q32_h1.log', 'indep_exact32_q32_h2.log', 'indep_fp32_q32.log', 'indep_geom_23.log', 'check_numbers.log'):
    p = root / 'records/repro/independent' / nm
    if p.exists():
        ind += '\n\n--- ' + nm + ' ---\n' + p.read_text()
intro = (
    "You are reviewing a mathematics paper for a strict, careful referee report. "
    "Read everything below and then write the report only (no preamble).\n\n"
    "This is a full review of the current revision of the paper: the whole text below is the "
    "revision under review. The paper is a computational census with NO Lean formalisation; the "
    "computer programs are its evidence.\n\n"
    "THE PAPER (Markdown, house format):\n\n")
extra = ''
for fn in ('VERIFICATION.md', 'LAYER13_BLIND.md', 'LAYER14.md', 'LAYER15_CLAIMS.md', 'SUPPLEMENT_ERRATA.md', 'namecheck.py'):
    fp = root / fn
    if fp.exists(): extra += '\n\n--- ' + fn + ' ---\n' + fp.read_text()
indir = root / 'records/repro/independent'
for fn in ('indep_cls.c', 'indep_exact32.c', 'indep_exact.py', 'indep_geom.py', 'indep_pencils.py', 'indep_shiftcheck.py', 'check_numbers.py', 'indep_fp32.c'):
    fp = indir / fn
    if fp.exists(): extra += '\n\n--- independent source: ' + fn + ' ---\n' + fp.read_text()
what = ("\n\nEXTRA RECORDS AND INDEPENDENT SOURCES (the independent programs; layer records; supplement errata):\n" + extra +
        "\n\nSTATEMENT SHEET (numbered statements, status, checks):\n\n" + sheet +
        "\n\nPRIOR-ART GATE (signed claim sheet and verdicts):\n\n" + gate +
        "\n\nSCOUT (search log):\n\n" + sco +
        "\n\nRODGERS CHECK:\n\n" + rod +
        "\n\nREPRODUCTION RECORD (fresh unpack, two machines, independent re-implementation):\n\n" + repro +
        "\n\nNUMBERS (provenance of every number):\n\n" + nums +
        "\n\nTHE AUTHOR'S SUPPLEMENT (README, NOTES, run_census.sh, cluster.py, cls.c, census_summary.txt):\n" + ''.join(parts) +
        "\n\nINDEPENDENT CHECK LOGS (a program written from the definition without cls.c; "
        "geometry on all lines of PG(3,q); identification of the known pencils):\n" + ind + """

YOUR REMIT — check all of it, and report findings:

(A) Mathematics. Is every numbered statement TRUE as stated, with its hypotheses? Check Proposition 1.1
and its proof line by line (the weight c, the line sums, the parameter formula, the complement,
the one-valued case, the choice of c(P)); the definitions of two-valued/one-valued and N_U; the known
examples (E), (F), (E2) and their two values and parameters; Theorem 1.2 (every clause: the q-list,
the three bullets including q = 32, n = q-1 except 13 at q = 27 and R_f(-u) = R_f(u), the totals over
a class and its complement); Theorem 1.3 (the q-list, the q = 17 statements, the q = 5, 9, 8, 11
sentences); Conjecture 1.4 (is it stated as a conjecture, is its even-q clause at the level actually
verified at q = 32?); Remark 1.5 (check every claim against [B26e]'s census as quoted and against the
data: the first kind at q = 29, 41, 53; the two classes with parameter (q^2-1)/2; q = 17: L_z and (E),
second kind orbit, complement shifts; q = 5, 9); Remark 1.6; Lemma 2.1 and its proof (the PGL2
transitivity, the complement dimensions in each characteristic, the symmetry group); Lemma 2.2 and
its proof. Look for edge cases (q = 5, 8, 9, 11, 17, 27, 32, characteristic 2 and 3, q = 3^k).

(B) Prose versus code. Compare the paper's description of the method (section 2) with cls.c and
cluster.py: the field, the normal forms and the f2 complement, the reduction of the cubics U, the early
stop at the third value, R_f and d, the integrality flag, the canonical weight vector and its hash
(u -> y0 u^(p^j)), the parameter formula, the shift period. Does the paper claim any property the code
does not have, or omit something the code does (e.g. the list of U, duplicates in the U list, the order
of the two values, hash collisions, the limited size MAXQ)? Check the paper's numbers against
census_summary.txt and Table 1, and check that the independent logs support the sentences of section 3.

(C) Verification record. Are the claims of section 3 supported: the 21 hashes, run_census.sh PASS with
56 lines, byte-identical outputs on two machines for all thirteen q (the q = 32 file subtlety), the
independent re-implementation and its scope (which q; what it reproduces), the all-lines geometry check,
the pencil identification, the numbers check, the "what was not re-run" list? Is any overclaim made
for what the reproduction or the independent checks establish? Is section 3.6 (no Lean core) honest
and well argued?

(D) Numbers and the internal statement apparatus. Build two inventories: every printed numbered
result (Proposition 1.1, Theorem 1.2, Theorem 1.3, Conjecture 1.4, Remark 1.5, Remark 1.6, Lemma 2.1,
Lemma 2.2, equation (1), Table 1) and every numbered/lettered cross-reference (sections, theorems,
lemmas, remarks, table, equation); verify that each reference resolves, that no two statements share
a number, that no stale numbering survives, and that the statement sheet, the verification table and
the text agree. Check every number in the text against NUMBERS.md and the deposit.

(E) Prior art and novelty. Are the claims of section 4 correctly scoped against the signed gate
(REFRAME; two EXISTS-FULL rows cited; the rest)? Is anything claimed that the gate marks EXISTS-FULL
or EXISTS-PARTIAL? Does the paper cite the known pencils to [B26f], the class census to [B26e], the
sporadic examples to [R12; B26e]? Is the search record honest (counts, dates, coverage limits)?
In particular: is the wording about the first-kind family (parameter (q^2-1)/2) careful, given that
it is NOT from cubic polynomials at q = 29, 41, 53?

(F) Consistency and presentation. Abstract against the body (word count 100–350, no citations);
references cited in the text and vice versa; house format rules (British spelling, no machine or
host names, no version token, canonical AI paragraph); headings and numbering.

(G) The computational claims at q = 32. Are Remark 1.6 and the q = 32 bullet of Theorem 1.2
consistent with each other and with Table 1? Is the ordinary class's T4/T5 count (30752 + 984064)
correctly described as totals over the class and its complement? Is the supersingular/ordinary
attribution (T1/T2 vs T4/T5) supported by the independent pencil identification log?

(H) The interpretation gap and limits. Does the paper say plainly what is and is not proved, that
Conjecture 1.4 is a conjecture, that there is no Lean core, and what the computation does not cover?

OUTPUT FORMAT. Start with one line: "**Verdict: <accept | minor revision | major revision>**" and one
sentence. Then a numbered list of findings, each: "**F<n> (<major|minor|informational>) — <section>.**
<what is wrong> <why it matters> <the concrete fix>". Be specific and terse; quote the offending
phrase. If you find no issue in a category, say so in one line ("Checked: ...; no issue."). Do not
invent problems; do not praise.
""")
out = intro + paper + what
import sys
rnd = sys.argv[1] if len(sys.argv) > 1 else 'r1'
(root / 'reviews' / ('prompt_full_' + rnd + '.txt')).write_text(out)
print('prompt', len(out), 'chars; paper sha', hashlib.sha256(paper.encode()).hexdigest()[:16])

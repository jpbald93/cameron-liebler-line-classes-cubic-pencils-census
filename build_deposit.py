#!/usr/bin/env python3
"""Build PaperCubicCensus-deposit from AFM/PaperCubicCensus (no Lean core)."""
import os, shutil, hashlib, zipfile, re
# The public reviews folder carries referee reports, logs and triage only; reviewer briefs never ship.
import re as _re
_BRIEF_RE = _re.compile(r'^(prompt[^/]*\.(txt|sha256)|blind_prompt\.txt|PROMPT7B_OVERLAP\.txt|build_prompt[^/]*\.py|reviews_build_prompt[^/]*\.py|BRIEF\.txt)$')
def _is_review_brief(fn): return bool(_BRIEF_RE.match(fn))
def _write_review_note(dst):
    os.makedirs(dst, exist_ok=True)
    p = os.path.join(dst, 'README.md')
    if not os.path.exists(p):
        open(p, 'w', encoding='utf-8').write(
            "# Reviews\n\n"
            "The review of this paper was commissioned: the author provided the paper, and an independent referee review was commissioned for it.\n\n"
            "The referee reports from the review families are included in this folder, with the dispatch logs and timing records. "
            "The disposition of every finding is in `REVIEW_TRIAGE.md` at the repository root.\n\n"
            "The reviewer briefs are not archived in this repository.\n")
ROOT = '/home/work/.genteam/agents/agent_r7dvtqfv8ctz'
SRC = os.path.join(ROOT, 'AFM/PaperCubicCensus')
D = os.path.join(SRC, 'deposit', 'PaperCubicCensus-deposit')
if os.path.exists(D): shutil.rmtree(D)
os.makedirs(D)
FILES = ['PAPER.md', 'GATE.md', 'SCOUT.md', 'STATEMENT_SHEET.md', 'REVIEW_TRIAGE.md', 'VERIFICATION.md',
         'LAYER13_BLIND.md', 'LAYER14.md', 'LAYER15_CLAIMS.md', 'REPRO.md', 'NUMBERS.md', 'PIN.md',
         'README.md', 'SUPPLEMENT_ERRATA.md', 'namecheck.py', 'verify.sh',
         'build_deposit.py']
for f in FILES:
    p = os.path.join(SRC, f)
    if os.path.exists(p): shutil.copy2(p, os.path.join(D, f))
for f in ('paper.pdf', 'paper.tex'):
    shutil.copy2(os.path.join(SRC, f), os.path.join(D, f))

def copytree(src, dst, skip=('__pycache__', '.git', 'out_25_types45_fresh.txt', 'rodgers_thesis_ghent.pdf'), skip_ext=('__pycache__', '.pyc', '.o')):
    for root, dirs, files in os.walk(src):
        dirs[:] = [d for d in dirs if d not in ('__pycache__', '.git')]
        rel = os.path.relpath(root, src)
        t = os.path.join(dst, rel) if rel != '.' else dst
        os.makedirs(t, exist_ok=True)
        for fn in files:
            if _is_review_brief(fn): continue
            if fn in skip or fn.endswith(skip_ext): continue
            shutil.copy2(os.path.join(root, fn), os.path.join(t, fn))

copytree(os.path.join(SRC, 'scripts'), os.path.join(D, 'scripts'))
copytree(os.path.join(SRC, 'reviews'), os.path.join(D, 'reviews'))
_write_review_note(os.path.join(D, 'reviews'))
copytree(os.path.join(SRC, 'layer13'), os.path.join(D, 'layer13'))
copytree(os.path.join(SRC, 'records'), os.path.join(D, 'records'))
copytree(os.path.join(SRC, 'scout_raw'), os.path.join(D, 'scout_raw'))
# gz of the regenerated q=32 T4/T5 file
gzsrc = os.path.join(SRC, 'records/repro/out_25_types45_fresh.txt.gz')
if not os.path.exists(gzsrc):
    os.system("gzip -c '%s' > '%s'" % (os.path.join(SRC, 'records/repro/out_25_types45_fresh.txt'), gzsrc))
if os.path.exists(gzsrc):
    shutil.copy2(gzsrc, os.path.join(D, 'records/repro/out_25_types45_fresh.txt.gz'))
# supplement: zip, pdf as received, unpacked copy
supd = os.path.join(D, 'supplement'); os.makedirs(supd, exist_ok=True)
for srcp, nm in ((os.path.join(ROOT, 'work/grouping/incoming/cl-cubic-pencils-census/cl-cubic-pencils-census.zip'), 'cl-cubic-pencils-census.zip'),
                 (os.path.join(ROOT, 'work/grouping/incoming/cl-cubic-pencils-census/cl-cubic-pencils-census-paper.pdf'), 'cl-cubic-pencils-census-paper.pdf')):
    if os.path.exists(srcp): shutil.copy2(srcp, os.path.join(supd, nm))
if os.path.exists(os.path.join(SRC, 'supplement_unpack')):
    shutil.copytree(os.path.join(SRC, 'supplement_unpack'), os.path.join(supd, 'cl-cubic-pencils-census'))
shutil.copy2(os.path.join(ROOT, 'AFM/AI_USAGE_STATEMENT.md'), os.path.join(D, 'AI_USAGE_STATEMENT.md'))
def _sha(path): return hashlib.sha256(open(path,'rb').read()).hexdigest()
pin = ['# PIN — PaperCubicCensus', '',
 'No Lean core. The paper text is pinned by `records/frozen_revision_r11.txt`.', '',
 '* `PAPER.md` sha256 `%s`' % _sha(os.path.join(D, 'PAPER.md')),
 '* `paper.pdf` sha256 `%s`' % _sha(os.path.join(D, 'paper.pdf')),
 '* `paper.tex` sha256 `%s`' % _sha(os.path.join(D, 'paper.tex')),
 '* author supplement `supplement/cl-cubic-pencils-census.zip` sha256 `%s`' % _sha(os.path.join(supd, 'cl-cubic-pencils-census.zip')),
 '* `records/frozen_revision_r11.txt` sha256 `%s`' % _sha(os.path.join(D, 'records/frozen_revision_r11.txt')),
 '* the deposit is pinned by `SHA256SUMS` (all files except itself).', '']
open(os.path.join(D, 'PIN.md'), 'w').write('\n'.join(pin))

# make the checker find the canonical AI statement inside the deposit
cp = os.path.join(D, 'scripts/check_paper_format.py')
if os.path.exists(cp):
    t = open(cp, encoding='utf-8').read()
    t = t.replace("default=os.environ.get(\n        'AFM_AI_STATEMENT', '/home/work/.genteam/agents/agent_r7dvtqfv8ctz/AFM/AI_USAGE_STATEMENT.md'))",
                  "default=os.environ.get(\n        'AFM_AI_STATEMENT', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'AI_USAGE_STATEMENT.md')))")
    open(cp, 'w', encoding='utf-8').write(t)

# SHA256SUMS over every file (relative ./ paths), excluding SHA256SUMS itself
h = []
for root, dirs, files in os.walk(D):
    for fn in sorted(files):
        if fn == 'SHA256SUMS': continue
        fp = os.path.join(root, fn)
        rel = './' + os.path.relpath(fp, D)
        h.append((hashlib.sha256(open(fp, 'rb').read()).hexdigest(), rel))
h.sort(key=lambda x: x[1])
open(os.path.join(D, 'SHA256SUMS'), 'w').write(''.join('%s  %s\n' % x for x in h))
# zip the deposit (excluding nothing)
zip_path = os.path.join(SRC, 'deposit', 'PaperCubicCensus-deposit.zip')
if os.path.exists(zip_path): os.remove(zip_path)
z = zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED, compresslevel=9)
for root, dirs, files in os.walk(D):
    for fn in sorted(files):
        fp = os.path.join(root, fn)
        z.write(fp, 'PaperCubicCensus-deposit/' + os.path.relpath(fp, D))
z.close()
print('deposit files', len(h), 'zip bytes', os.path.getsize(zip_path))
print('zip sha256', hashlib.sha256(open(zip_path, 'rb').read()).hexdigest())

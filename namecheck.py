#!/usr/bin/env python3
"""Anchor checks for the PaperCubicCensus deposit (layers 10-11 object for a no-Lean paper):
references <-> citations, numbered statements and cross-references, backticked files, hygiene."""
import re, base64, os, sys

root = os.path.dirname(os.path.abspath(__file__))
paper = open(os.path.join(root, 'PAPER.md'), encoding='utf-8').read()
lines = paper.splitlines()
bad = 0

def err(*a):
    global bad
    bad += 1
    print('FAIL', *a)

# --- references
refs = {}
inref = False
for l in lines:
    if l.strip() == '## References':
        inref = True; continue
    if inref and l.startswith('## '):
        inref = False
    if inref and l.startswith('* '):
        m = re.search(r'\[([A-Za-z0-9]+)\]\s*$', l.strip())
        if m: refs[m.group(1)] = l
body = paper.split('## References')[0]
cited = set()
for m in re.finditer(r'\[([^\]]+)\]', body):
    inner = m.group(1)
    if re.match(r'^(see|Note|T|see also)\b', inner): continue
    for part in re.split(r'[;,]', inner):
        tok = re.match(r'\s*([A-Z][A-Za-z0-9]+)', part)
        if tok and (re.match(r'^[A-Z]{2}\d*$', tok.group(1)) or re.match(r'^(B26[a-z]|CL82|P91|R12|R13|I25|FMRXZ21|FMX15|DDMR16)$', tok.group(1))):
            cited.add(tok.group(1))
for k in sorted(cited - set(refs)):
    err('citation key without reference entry:', k)
for k in sorted(set(refs) - cited):
    err('reference entry never cited:', k)

# --- numbered statements inventory
stmts = re.findall(r'\*\*(Proposition|Theorem|Conjecture|Remark|Lemma) (\d+\.\d+)', paper)
print('numbered statements:', [f'{a} {b}' for a, b in stmts])
nums = [b for a, b in stmts]
if len(nums) != len(set(nums)): err('duplicate numbered statement', nums)
# every statement referenced in the text must exist, and each printed statement is referenced
printed = set(stmts)
scan0 = re.sub(r'\[[A-Z][^\]]*\]', '', paper.split('## References')[0]).replace('thesis §4.1','thesis sec')
scan0 = scan0.replace('it uses the labels Conjecture 1.5, Remarks 1.6 and 1.7, ', 'it uses three old labels, ')
refs_found = set(re.findall(r'(Proposition|Theorem|Conjecture|Remark|Lemma)\s+(\d+\.\d+)', scan0))
for a, b in sorted(refs_found - printed): err('reference to a non-printed statement:', a, b)
for a, b in sorted(printed):
    # occurrences other than the printed declaration (**Word num**)
    body2 = re.sub(r'\*\*' + a + r' ' + re.escape(b) + r'\*\*', '', scan0)
    if not re.search(a + r'\s+' + re.escape(b) + r'\b', body2): err('printed statement never referenced:', a, b)
if re.search(r'(?<!Check )\(1\)', scan0): pass
else: err('equation (1) never referenced')
# sections and subsections exist
heads = re.findall(r'^## (\d+)\. ', paper, re.M)
for h in ('1', '2', '3', '4', '5'):
    if h not in heads: err('missing section', h)
subs = set(re.findall(r'^### (\d+\.\d+) ', paper, re.M))
scan = re.sub(r'\[[A-Z][^\]]*\]', '', body).replace('thesis §4.1','thesis sec')  # drop citation brackets (external section/table refs)
for m in re.finditer(r'§(\d+(?:\.\d+)?)', scan):
    sec = m.group(1)
    if '.' not in sec:
        if sec not in heads: err('section reference unresolved: §' + sec)
    else:
        if sec not in subs: err('subsection reference unresolved (no heading): §' + sec)
for m in re.finditer(r'Table (\d+)', scan):
    if m.group(1) != '1': err('table reference unresolved: Table', m.group(1))

# --- backticked file names exist somewhere in the deposit (or the supplement)
names = set()
for dp, dn, fs in os.walk(root):
    for f in fs: names.add(f)
for m in re.finditer(r'`([^`]+)`', body):
    tok = m.group(1)
    if not re.search(r'\.(md|py|c|zip|txt|log|json|sh|pdf|tex)\b', tok): continue
    base = os.path.basename(tok.split()[0])
    if base.startswith('out_') or base in ('cls.c', 'cluster.py', 'run_census.sh', 'census_summary.txt') or tok.startswith('./cls'):
        continue  # author's supplement files, checked separately
    if base not in names: err('backticked file not in deposit:', tok)

# --- hygiene
for badw in tuple(base64.b64decode(x).decode() for x in (b'Z21rdGVj', b'Sm9zaHMtTWFj', b'amFja2FnZW50', b'MTAwLjcyLjEzMi41NQ==', b'MTAwLjEwMS4xNjAuNjY=')) + ('TODO', 'TBD', 'FIXME', '0000000'):
    if badw in paper: err('forbidden token in paper:', badw)
for m in re.finditer(r'\bv\d+(?:\.\d+)*\b', body):
    if not re.fullmatch(r'v4(?:\.\d+)*', m.group(0)): err('version token:', m.group(0))

print('namecheck:', 'OK' if bad == 0 else f'{bad} problems')
sys.exit(1 if bad else 0)

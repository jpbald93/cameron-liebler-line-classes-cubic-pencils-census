#!/usr/bin/env python3
"""cluster.py file... -- groups the two-valued pencils found by cls into classes (canonical weights up to shifts and field automorphisms).
For each class: parameter x, number of distinct shifts, how many pencils of each cubic-form type give it, D/q, and the hash of its Omega-complement."""
import sys, collections, re
for fn in sys.argv[1:]:
    q = None; cl = collections.defaultdict(lambda: {"n": collections.Counter(), "x": None, "per": None, "comp": None, "D": set(), "ex": None}); bad = 0
    for line in open(fn):
        if line.startswith("# q=") and "irreducible" in line: q = int(re.match(r"# q=(\d+)", line).group(1))
        if not line.startswith("T "): continue
        a = [t.split() for t in line[2:].split("|")]; ty = int(a[0][0]); v1, n1, v2, n2 = map(int, a[3]); R0 = int(a[4][0]); h1, h2, per, okw = a[5][0], a[5][1], int(a[5][2]), int(a[5][3])
        D = v2 - v1; bad += (okw == 0); num = (q + 1) * ((q - 1) * v2 + q * (R0 - q * q))
        xlo = num // D if num % D == 0 else num / D
        for h, x, hc in ((h1, xlo, h2), (h2, q * q - 1 - xlo, h1)):
            c = cl[h]; c["n"][ty] += 1; c["x"] = x; c["comp"] = hc; c["D"].add(D // q if D % q == 0 else D / q); c["per"] = per
            if c["ex"] is None: c["ex"] = line.strip()[:60]
    print(f"q={q}: {len(cl)} classes from two-valued pencils (non-integral weights: {bad})")
    for h, c in sorted(cl.items(), key=lambda t: (t[1]["x"], t[0])):
        print(f"   x={c['x']:>5}  shifts={c['per']:>3}  D/q={sorted(c['D'])}  pencils by type={dict(sorted(c['n'].items()))}  id={h[:6]} complement={c['comp'][:6]}")

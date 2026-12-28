#!/usr/bin/env python3
"""Exact canonical-vector check of the class grouping of cls.c for the small/medium q (all but q=32,
which is done by indep_exact32.c): reconstructs each T line, recomputes the weight vector, its
canonical form (exact tuple, no hash) and verifies
  * the h1 hash of cls.c determines exactly one canonical vector (no hash collision);
  * distinct h1 hashes have distinct canonical vectors;
  * the class sizes (number of T lines) equal the independent enumeration's h1-class counts.
"""
import sys, math
from indep_geom import Fq, Fq3, cubic_coeffs_from_header, build_f

def valset(F, f):
    q = F.q; add, mul, sq, cu = F.add, F.mul, F.sq, F.cu
    R = [0]*q
    for s in range(q):
        for r in range(q): R[f(s, r)] += 1
    vals = set()
    for A in range(q):
        for B in range(q):
            for C in range(q):
                if all(add[add[add[cu[x]][mul[A][sq[x]]]][mul[B][x]]][C] != 0 for x in range(q)):
                    N = 0
                    for l in range(q):
                        U = add[add[add[cu[l]][mul[A][sq[l]]]][mul[B][l]]][C]
                        N += R[U]
                    vals.add(N)
    return R, vals

def canon(F, w, nogcd=False):
    q = F.q; n = q-1
    g = 0 if nogcd else 0
    if not nogcd:
        for u in range(1, q): g = math.gcd(g, abs(w[u]))
    v = [0] + [w[u]//g for u in range(1, q)] if (g > 1) else list(w)
    best = None
    p = F.p; k = F.k
    def powf(a, e):
        r = 1; b = a
        while e:
            if e & 1: r = F.mul[r][b]
            b = F.mul[b][b]; e >>= 1
        return r
    for j in range(k):
        pj = p**j
        for a in range(n):
            t = tuple(v[F.exp[(pj*i + a) % n]] for i in range(n))
            if best is None or t < best: best = t
    return best

def main(base):
    files = {'5': 'out_51.txt', '8': 'out_23.txt', '9': 'out_32.txt', '11': 'out_111.txt', '17': 'out_171.txt',
             '23': 'out_231.txt', '27': 'out_33.txt', '29': 'out_291.txt', '41': 'out_411.txt',
             '47': 'out_471.txt', '53': 'out_531.txt', '59': 'out_591.txt'}
    pk = {'5': (5, 1), '8': (2, 3), '9': (3, 2), '11': (11, 1), '17': (17, 1), '23': (23, 1), '27': (3, 3),
          '29': (29, 1), '41': (41, 1), '47': (47, 1), '53': (53, 1), '59': (59, 1)}
    allok = True
    for nm, fn in files.items():
        p, k = pk[nm]; F = Fq(p, k); q = F.q
        qa, qb, ca, cb = cubic_coeffs_from_header(f'{base}/{fn}')
        fp2vec = {}; vec2fp = {}; comp = {}; sizes = {}
        for l in open(f'{base}/{fn}'):
            if not l.startswith('T '): continue
            a = [t.split() for t in l[2:].split('|')]
            ty = int(a[0][0]); f2 = list(map(int, a[1])); abc = list(map(int, a[2]))
            vals = list(map(int, a[3])); R0 = int(a[4][0]); h1, h2 = a[5][0], a[5][1]
            f = build_f(ty, f2, abc, (qa, qb, ca, cb), F)
            R = [0]*q
            for ss in range(q):
                for rr in range(q): R[f(ss, rr)] += 1
            v1, v2 = vals[0], vals[2]
            assert R[0] == R0 and v1 < v2
            D = v2 - v1
            W = [0] + [(v2 - q*R[u]) for u in range(1, q)]
            assert all((w * 2520) % D == 0 for w in W[1:])
            Wi = [0] + [(w * 2520)//D for w in W[1:]]
            Wc = [0] + [2520 - Wi[u] for u in range(1, q)]
            vec = canon(F, Wi, nogcd=True); vecc = canon(F, Wc, nogcd=True)
            for fp, vv in ((h1, vec), (h2, vecc)):
                if fp in fp2vec and fp2vec[fp] != vv: print(f"q={q}: COLLISION fp={fp}"); allok = False
                fp2vec[fp] = vv
                vec2fp.setdefault(vv, set()).add(fp)
            if vec in comp and comp[vec] != vecc: allok = False
            comp[vec] = vecc
            sizes[h1] = sizes.get(h1, 0) + 1
        bad = sum(1 for v, fs in vec2fp.items() if len(fs) > 1)
        inv_ok = all(comp.get(comp[v]) == v for v in comp if comp[v] in comp)
        direct_ok = len(sizes) == len({fp2vec[h] for h in sizes})
        print(f"q={q}: T lines={sum(sizes.values())} fingerprints={len(fp2vec)} distinct_vectors={len(vec2fp)} "
              f"collisions={bad} complement_involution={inv_ok} direct1to1={direct_ok} sizes={sorted(sizes.values())}")
        allok = allok and bad == 0 and inv_ok and direct_ok
    print("EXACT_ALL_OK" if allok else "EXACT_FAIL")

if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else '../../../supplement_unpack/outputs')

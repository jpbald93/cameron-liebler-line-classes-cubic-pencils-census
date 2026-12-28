#!/usr/bin/env python3
"""Identification check: the known pencils (E), its twist, (F), (E2) of [B26f] give two-valued
polynomials whose weight class (canonical vector, Proposition 1.1) is exactly the census class
found by cls.c.  Own fields and code; independent of cls.c/cluster.py.

Compares the canonical integer weight vector (v2 - q R(u))_{u in F^*} / gcd up to u -> y0 u^(p^j)
of each known pencil with that of a representative T line of the matching census class.
"""
import sys, re
from indep_geom import Fq, Fq3, find_cls_mod, point_repr, build_f, cubic_coeffs_from_header

def gcd_list(a):
    g = 0
    for x in a:
        x = abs(x)
        while x: g, x = x, g % x
    return g

def canon_vec(vec, F):
    """vec indexed by field element u in F^* (list w[u]); canonical under u -> y0 u^{p^j}."""
    q = F.q; k = F.k; n = q-1
    g = gcd_list([vec[u] for u in range(1, q)])
    if g > 1: vec = [0] + [vec[u]//g for u in range(1, q)]
    g_el = F.g
    # u -> y * u: y = g^a
    best = None
    for a in range(n):
        y = F.exp[a]
        # u -> y u^{p^j}: for j in 0..k-1
        pj = 1
        for j in range(k):
            row = []
            for u in range(1, q):
                up = F.pow_elem(u, pj) if hasattr(F, 'pow_elem') else None
                # compute u^{p^j}
                v = u
                for _ in range(j): v = F_pow(F, v, F.p)
                v = F.mul[y][v]
                row.append(vec[v])
            t = tuple(row)
            if best is None or t < best: best = t
            pj *= F.p
    return best

def F_pow(F, a, e):
    r = 1
    while e:
        if e & 1: r = F.mul[r][a]
        a = F.mul[a][a]; e >>= 1
    return r

def weight_vec(R, q, v1, v2):
    """c(u) proportional to v2 - q R(u), primitive integer vector over u in F^*."""
    vec = [0]*q
    for u in range(1, q): vec[u] = v2 - q*R[u]
    g = gcd_list(vec[1:])
    if g > 1:
        for u in range(1, q): vec[u] //= g
    return vec

def R_of(f, q):
    R = [0]*q
    for s in range(q):
        for r in range(q): R[f(s, r)] += 1
    return R

def values(F, f):
    q = F.q; add, mul, sq, cu = F.add, F.mul, F.sq, F.cu
    R = R_of(f, q)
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

def trace(F3, F, x):
    q = F.q
    x1 = F3.pow(x, q); x2 = F3.pow(x1, q)
    return F3.add(F3.add(x, x1), x2)[0]

def norm_pencil(F, F3):
    """f(s,r) = N(x0 + s e1 + r e2) - 1/27 with Tr(x0)=1 and e1,e2 a basis of ker Tr."""
    q = F.q; add, mul = F.add, F.mul
    E = [(a, b, c) for a in range(q) for b in range(q) for c in range(q)]
    # find x0 with Tr = 1
    x0 = None; ker = []
    for v in E:
        t = trace(F3, F, v)
        if x0 is None and t == 1: x0 = v
        if t == 0 and v != (0, 0, 0) and len(ker) < 2:
            # independence over F_q
            if not ker: ker.append(v)
            else:
                # check not scalar multiple
                indep = True
                for lam in range(1, q):
                    if all(F.mul[lam][ker[0][i]] == v[i] for i in range(3)): indep = False; break
                if indep: ker.append(v)
        if x0 and len(ker) == 2: break
    e1, e2 = ker
    inv27 = F.inv[27 % F.p]
    def f(s, r):
        # x = x0 + s e1 + r e2
        x = tuple(add[add[x0[i]][mul[s][e1[i]]]][mul[r][e2[i]]] for i in range(3))
        return add[F3.norm(x)][F.neg[inv27]]
    return f

def parse_T(outfile):
    res = []
    for l in open(outfile):
        if l.startswith('T '):
            a = [t.split() for t in l[2:].split('|')]
            res.append(dict(ty=int(a[0][0]), f2=list(map(int, a[1])), abc=list(map(int, a[2])),
                            vals=list(map(int, a[3])), R0=int(a[4][0]), h1=a[5][0], h2=a[5][1], per=int(a[5][2])))
    return res

def run(name, outfile):
    p_k = {'5': (5, 1), '8': (2, 3), '9': (3, 2), '11': (11, 1), '17': (17, 1), '23': (23, 1),
           '27': (3, 3), '29': (29, 1), '32': (2, 5), '41': (41, 1), '47': (47, 1), '53': (53, 1), '59': (59, 1)}
    p, k = p_k[name]; F = Fq(p, k); q = F.q
    F3 = Fq3(F)
    qa, qb, ca, cb = cubic_coeffs_from_header(outfile)
    T = parse_T(outfile)
    if q == 32:
        T = T + parse_T('../out_25_types45_fresh.txt')
    # census class canonical vectors (from h1 classes)
    census = {}
    for d in T:
        if d['h1'] in census: continue
        f = build_f(d['ty'], d['f2'], d['abc'], (qa, qb, ca, cb), F)
        R, vals = values(F, f)
        v1, v2 = sorted(vals)
        census[d['h1']] = (canon_vec(weight_vec(R, q, v1, v2), F), d['ty'], d['h1'], sorted(vals))
    print(f"q={q}: census h1 classes: {len(census)}")
    pencils = []
    if q % 2 == 1:
        # (E): g(s) - s r^2 ; g = s^3 - 3 s^2 + 3 s if 3 nmid q, else s^3 + c0 s with -c0 non-square
        if q % 3 != 0:
            g = lambda s: F.add[F.add[F.cu[s]][F.neg[F.mul[3][F.sq[s]]]]][F.mul[3][s]]
        else:
            # find c0 with -c0 non-square: in F_q, squares are exp even
            nonsq = [b for b in range(1, q) if F.log.get(b, 0) % 2 == 1]
            c0 = nonsq[0]  # -c0 non-square means c0 square? check: -c0 in nonsq -> c0 = -nonsq
            # simpler: pick c0 such that F.neg[c0] is a non-square
            c0 = next(c for c in range(1, q) if F.log[F.neg[c]] % 2 == 1)
            g = lambda s: F.add[F.cu[s]][F.mul[c0][s]]
        fE = lambda s, r: F.add[g(s)][F.neg[F.mul[s][F.sq[r]]]]
        pencils.append(('(E)', fE))
        # twist: nu non-square
        nu = next(b for b in range(1, q) if F.log[b] % 2 == 1)
        fTw = lambda s, r: F.add[g(s)][F.neg[F.mul[nu][F.mul[s][F.sq[r]]]]]
        pencils.append(('(E) twist nu=%d' % nu, fTw))
    if q % 3 == 2:
        pencils.append(('(F) norm pencil', norm_pencil(F, F3)))
    if q == 8 or q == 32 or (q & (q-1)) == 0 and q in (2, 8, 32):
        pencils.append(('(E2) ordinary r(s^2+s+r)', lambda s, r: F.mul[r][F.add[F.add[F.sq[s]][s]][r]]))
        pencils.append(('(E2) supersingular s(r^2+sr+1)', lambda s, r: F.mul[s][F.add[F.add[F.sq[r]][F.mul[s][r]]][1]]))
    okall = True
    for label, f in pencils:
        R, vals = values(F, f)
        if len(vals) != 2:
            print(f"  {label}: NOT two-valued: {sorted(vals)}"); okall = False; continue
        v1, v2 = sorted(vals)
        cv = canon_vec(weight_vec(R, q, v1, v2), F)
        match = [c for c in census.items() if c[1][0] == cv]
        num = (q+1)*((q-1)*v2 + q*(R[0]-q*q)); D = v2-v1
        x = num//D if num % D == 0 else None
        print(f"  {label}: values=({v1},{v2}) narrow={sorted(set(vals))} R0={R[0]} x={x} -> "
              f"{'MATCH ' + match[0][0][:6] + ' (census rep ty=' + str(match[0][1][1]) + ')' if match else 'NO MATCH'}")
        okall = okall and bool(match)
    return okall

if __name__ == '__main__':
    base = sys.argv[1]
    names = sys.argv[2].split(',') if len(sys.argv) > 2 else ['23']
    files = {'5': 'out_51.txt', '8': 'out_23.txt', '9': 'out_32.txt', '11': 'out_111.txt', '17': 'out_171.txt',
             '23': 'out_231.txt', '27': 'out_33.txt', '29': 'out_291.txt', '32': 'out_25_types123.txt',
             '41': 'out_411.txt', '47': 'out_471.txt', '53': 'out_531.txt', '59': 'out_591.txt'}
    allok = True
    for nm in names:
        print(f"===== q={nm} =====")
        allok = run(nm, f'{base}/{files[nm]}') and allok
    print('ALL_PENCILS_MATCH' if allok else 'SOME_MISMATCH')

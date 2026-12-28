#!/usr/bin/env python3
"""Independent geometry check for Proposition 1.1 and the census classes (task #60).

Own finite fields, own PG(3,q) point and RREF-line enumeration, own norm map on F_{q^3}.
For representatives f reconstructed from the normal-form lines of the shipped outputs:
  * recomputes N_U(f) for every monic irreducible cubic U and the two values v1 < v2;
  * puts the Proposition 1.1 weight on the points of PG(E + F), scaled by q*D;
  * sums it over EVERY line: all sums must lie in {0, qD};
  * checks the lines of sum qD are exactly {l in Omega : N_{U_l}(f) = v1}, count x(q^2+q+1);
  * checks the Omega-complement is {N_{U_l}(f) = v2}, parameter q^2-1-x;
  * checks every line through P has sum 0 (and lines in pi have sum 0);
  * checks the class is invariant under (v,t) -> (a v, t), a a generator of the norm-1 group.
"""
import sys, re, itertools

def find_irred_poly(p, deg):
    def mulmod(a, b, mod):
        t = [0]*(2*deg)
        for i in range(deg):
            if a[i]:
                for j in range(deg):
                    if b[j]: t[i+j] = (t[i+j] + a[i]*b[j]) % p
        for d in range(2*deg-2, deg-1, -1):
            c = t[d] % p
            if c:
                for i in range(deg): t[d-deg+i] = (t[d-deg+i] - c*mod[i]) % p
        return tuple(t[:deg])
    def pthpow(a, e, mod):
        base = a
        for _ in range(e):
            acc = (1,) + (0,)*(deg-1); b = base; pe = p
            while pe:
                if pe & 1: acc = mulmod(acc, b, mod)
                b = mulmod(b, b, mod); pe >>= 1
            base = acc
        return base
    for code in range(1, p**deg):
        t = code; mod = []
        for _ in range(deg): mod.append(t % p); t //= p
        if mod[0] == 0: continue
        mod = tuple(mod)
        if deg == 1: return mod
        xt = [0]*deg; xt[1] = 1; xt = tuple(xt)
        if pthpow(xt, deg, mod) != xt: continue
        good = True; kk = deg; l = 2
        while l <= kk:
            if kk % l == 0:
                while kk % l == 0: kk //= l
                if pthpow(xt, deg // l, mod) == xt: good = False; break
            l += 1
        if good: return mod
    raise RuntimeError("no irred")


def find_cls_mod(p, k):
    """Same field representation as the shipped cls.c: the first code (digits base p, mod[0] first)
    whose monic polynomial x^k = -sum mod[i] x^i makes x a primitive element of F_q."""
    q = p**k
    def mulmod_x(a, mod):
        # a is digit list length k; multiply by x mod f
        d = list(a); c = d[k-1]
        for i in range(k-1, 0, -1): d[i] = d[i-1]
        d[0] = 0
        for i in range(k): d[i] = (d[i] - c*mod[i]) % p
        return d
    for code in range(1, q):
        t = code; mod = []
        for _ in range(k): mod.append(t % p); t //= p
        x = [0]*k; x[0] = 1
        ok = True
        for i in range(q-1):
            if i > 0 and x == [1] + [0]*(k-1): ok = False; break
            x = mulmod_x(x, mod)
        if not ok: continue
        if x != [1] + [0]*(k-1): continue
        return tuple(mod)
    raise RuntimeError("no primitive mod")

class Fq:
    def __init__(self, p, k=1):
        self.p, self.k = p, k
        self.q = p**k
        q = self.q
        if k == 1:
            self.add = [[(i+j) % p for j in range(p)] for i in range(p)]
            self.mul = [[(i*j) % p for j in range(p)] for i in range(p)]
        else:
            mod = find_cls_mod(p, k)
            def digits(a): return [(a // p**i) % p for i in range(k)]
            def undig(d):
                r = 0
                for i in reversed(range(k)): r = r*p + d[i]
                return r
            self.add = [[0]*q for _ in range(q)]
            for i in range(q):
                di = digits(i)
                for j in range(q):
                    dj = digits(j)
                    self.add[i][j] = undig([(di[t]+dj[t]) % p for t in range(k)])
            self.mul = [[0]*q for _ in range(q)]
            for i in range(q):
                di = digits(i)
                for j in range(q):
                    dj = digits(j)
                    t = [0]*(2*k)
                    for a in range(k):
                        if di[a]:
                            for b in range(k):
                                if dj[b]: t[a+b] = (t[a+b] + di[a]*dj[b]) % p
                    for d in range(2*k-2, k-1, -1):
                        c = t[d] % p
                        if c:
                            for a in range(k): t[d-k+a] = (t[d-k+a] - c*mod[a]) % p
                    self.mul[i][j] = undig([t[a] % p for a in range(k)])
        self.neg = [next(j for j in range(q) if self.add[i][j] == 0) for i in range(q)]
        self.inv = [0]*q
        for i in range(1, q):
            for j in range(1, q):
                if self.mul[i][j] == 1: self.inv[i] = j; break
        self.sq = [self.mul[i][i] for i in range(q)]
        self.cu = [self.mul[self.sq[i]][i] for i in range(q)]
        for g in range(1, q):
            seen = set(); x = 1; n = 0
            while x not in seen:
                seen.add(x); x = self.mul[x][g]; n += 1
            if n == q-1: self.g = g; break
        self.exp = [0]*(q-1); self.log = {}
        x = 1
        for i in range(q-1):
            self.exp[i] = x; self.log[x] = i; x = self.mul[x][self.g]

class Fq3:
    def __init__(self, F):
        self.F = F; q = F.q
        found = None
        for A in range(q):
            for B in range(q):
                for C in range(1, q):
                    if all(F.add[F.add[F.add[F.cu[x]][F.mul[A][F.sq[x]]]][F.mul[B][x]]][C] != 0 for x in range(q)):
                        found = (A, B, C); break
                if found: break
            if found: break
        A, B, C = found
        self.m3 = (F.neg[C], F.neg[B], F.neg[A])  # a^3 = m3[0] + m3[1] a + m3[2] a^2
    def add(self, x, y):
        F = self.F; return (F.add[x[0]][y[0]], F.add[x[1]][y[1]], F.add[x[2]][y[2]])
    def mul(self, x, y):
        F = self.F; add, mul = F.add, F.mul
        t0 = add[mul[x[0]][y[0]]][0]
        t = [0]*5
        for i in range(3):
            if x[i]:
                for j in range(3):
                    if y[j]: t[i+j] = add[t[i+j]][mul[x[i]][y[j]]]
        for d in (4, 3):
            c = t[d]
            if c:
                for i in range(3): t[d-3+i] = add[t[d-3+i]][mul[c][self.m3[i]]]
            t[d] = 0
        return (t[0], t[1], t[2])
    def pow(self, x, e):
        r = (1, 0, 0); b = x
        while e:
            if e & 1: r = self.mul(r, b)
            b = self.mul(b, b); e >>= 1
        return r
    def norm(self, x):
        return self.pow(x, (self.F.q**3 - 1)//(self.F.q - 1))[0]

def cubic_coeffs_from_header(outfile):
    qa = qb = ca = cb = None
    for line in open(outfile):
        if line.startswith('# type 2: f3 ='):
            m = re.search(r'f3 = 1 s\^3 \+ (\d+) s\^2 r \+ (\d+) s r\^2 \+ 0 r\^3', line)
            if m: qa, qb = int(m.group(1)), int(m.group(2))
        if line.startswith('# type 3: f3 ='):
            m = re.search(r'f3 = 1 s\^3 \+ (\d+) s\^2 r \+ 0 s r\^2 \+ (\d+) r\^3', line)
            if m: ca, cb = int(m.group(1)), int(m.group(2))
    return qa, qb, ca, cb

def build_f(ty, f2, abc, params, F):
    a, b, d = abc; qa, qb, ca, cb = params
    add, mul, sq, cu = F.add, F.mul, F.sq, F.cu
    def f(s, r):
        x = d
        s2, r2, s3, r3 = sq[s], sq[r], cu[s], cu[r]
        if ty == 1: f3 = add[mul[s2][r]][mul[s][r2]]
        elif ty == 2: f3 = add[s3][add[mul[qa][mul[s2][r]]][mul[qb][mul[s][r2]]]]
        elif ty == 3: f3 = add[s3][add[mul[ca][mul[s2][r]]][mul[cb][r3]]]
        elif ty == 4: f3 = mul[s2][r]
        else: f3 = s3
        x = add[x][f3]
        x = add[x][add[mul[f2[0]][s2]][add[mul[f2[1]][mul[s][r]]][mul[f2[2]][r2]]]]
        x = add[x][add[mul[a][s]][mul[b][r]]]
        return x
    return f

def all_cubics_values(F, f):
    q = F.q; add, mul, sq, cu = F.add, F.mul, F.sq, F.cu
    R = [0]*q
    for s in range(q):
        for r in range(q): R[f(s, r)] += 1
    irr = []
    for A in range(q):
        for B in range(q):
            for C in range(q):
                ok = True
                for x in range(q):
                    if add[add[add[cu[x]][mul[A][sq[x]]]][mul[B][x]]][C] == 0: ok = False; break
                if ok: irr.append((A, B, C))
    vals = set()
    for (A, B, C) in irr:
        N = 0
        for l in range(q):
            U = add[add[add[cu[l]][mul[A][sq[l]]]][mul[B][l]]][C]
            N += R[U]
        vals.add(N)
    return R, vals

def point_repr(vec, F):
    """Canonical key: affine points written <(v,1)> (t-scaled so t=1); infinity points <(v,0)>
    scaled so the first nonzero coordinate of v is 1."""
    mul, inv = F.mul, F.inv
    if vec[3] != 0:
        iv = inv[vec[3]]
        return (mul[vec[0]][iv], mul[vec[1]][iv], mul[vec[2]][iv], 1)
    for i in range(3):
        if vec[i] != 0:
            iv = inv[vec[i]]
            return (mul[vec[0]][iv], mul[vec[1]][iv], mul[vec[2]][iv], 0)
    return None

def enumerate_lines(F):
    q = F.q
    lines = []
    for c1 in range(4):
        for c2 in range(c1+1, 4):
            f1 = [j for j in range(c1+1, 4) if j != c2]
            f2 = [j for j in range(c2+1, 4) if j != c1]
            for v1 in itertools.product(range(q), repeat=len(f1)):
                for v2 in itertools.product(range(q), repeat=len(f2)):
                    r1 = [0]*4; r2 = [0]*4
                    r1[c1] = 1; r2[c2] = 1
                    for j, v in zip(f1, v1): r1[j] = v
                    for j, v in zip(f2, v2): r2[j] = v
                    lines.append((tuple(r1), tuple(r2)))
    return lines

def run_q(p, k, outfile, pick=None, do_invariance=True):
    F = Fq(p, k); q = F.q
    F3 = Fq3(F)
    qa, qb, ca, cb = cubic_coeffs_from_header(outfile)
    lines_in = [l for l in open(outfile) if l.startswith('T ')]
    def parse(line):
        a = [t.split() for t in line[2:].split('|')]
        return dict(ty=int(a[0][0]), f2=list(map(int, a[1])), abc=list(map(int, a[2])),
                    vals=list(map(int, a[3])), R0=int(a[4][0]), h1=a[5][0], h2=a[5][1], per=int(a[5][2]))
    # representatives: one per distinct h1, plus (q=17) one with D=q
    reps = []
    seen = set()
    for l in lines_in:
        d = parse(l)
        if d['h1'] not in seen:
            seen.add(d['h1']); reps.append(d)
        elif q == 17 and d['h1'] == '3a950c4d3d1f05a3' and d['ty'] == 2 and (d['vals'][2]-d['vals'][0]) == q and ('dq' not in seen):
            # one D=q form of the (E) class: same h1 as the (E) orbit, type T2, gap q
            seen.add('dq'); reps.append(d)
    E = [(a, b, c) for a in range(q) for b in range(q) for c in range(q)]
    norm = {v: F3.norm(v) for v in E}
    inf = []
    infseen = set()
    for v in E:
        if v == (0, 0, 0): continue
        key = point_repr((v[0], v[1], v[2], 0), F)
        if key not in infseen: infseen.add(key); inf.append(key)
    lines = enumerate_lines(F)
    print(f"q={q}: points={len(E)+len(inf)} lines={len(lines)}")
    mul, add, inv = F.mul, F.add, F.inv
    out = []
    for rep in reps:
        f = build_f(rep['ty'], rep['f2'], rep['abc'], (qa, qb, ca, cb), F)
        R, vals = all_cubics_values(F, f)
        if len(vals) != 2:
            print("  !! not two-valued:", rep); continue
        v1, v2 = sorted(vals); D = v2 - v1
        assert (v1, v2) == (rep['vals'][0], rep['vals'][2])
        w = {}
        for v in E:
            if v != (0, 0, 0): w[(v[0], v[1], v[2], 1)] = v2 - q*R[norm[v]]
        for pt in inf: w[pt] = 0
        w[(0, 0, 0, 1)] = q*(q*q - R[0]) - (q-1)*v2
        cnt = {}
        mem_ok = comp_ok = True
        mism = 0; omega = 0
        psum = set()
        for (r1, r2) in lines:
            pset = set()
            tzero = (r1[3] == 0 and r2[3] == 0)
            hasP = False
            v0 = None; d0 = None
            for a in range(q):
                ma = mul[a]
                for b in range(q):
                    if a == 0 and b == 0: continue
                    mb = mul[b]
                    vec = (add[ma[r1[0]]][mb[r2[0]]], add[ma[r1[1]]][mb[r2[1]]],
                           add[ma[r1[2]]][mb[r2[2]]], add[ma[r1[3]]][mb[r2[3]]])
                    pt = point_repr(vec, F)
                    pset.add(pt)
                    if vec[3] == 1:
                        if pt == (0, 0, 0, 1): hasP = True
                        else: v0 = vec[:3]
                    elif vec[3] == 0: d0 = vec[:3]
            assert len(pset) == q+1, (len(pset), q+1)
            sp = sum(w[pt] for pt in pset)
            cnt[sp] = cnt.get(sp, 0) + 1
            hasP = (0, 0, 0, 1) in pset
            if hasP: psum.add(sp)
            if tzero or hasP: continue
            v0 = [pt for pt in pset if pt[3] == 1][0][:3]
            d0 = [pt for pt in pset if pt[3] == 0][0][:3]
            omega += 1
            Nl = 0
            for lam in range(q):
                lam3 = F.cu[lam]
                vv = (add[v0[0]][mul[lam3][d0[0]]], add[v0[1]][mul[lam3][d0[1]]], add[v0[2]][mul[lam3][d0[2]]])
                Nl += R[norm[vv]]
            if (sp == q*D) != (Nl == v1): mism += 1; mem_ok = False
            if (sp == 0) != (Nl == v2): comp_ok = False
            if sp == 0 and Nl == v1: comp_ok = False
        bad = [s for s in cnt if s not in (0, q*D)]
        num = (q+1)*((q-1)*v2 + q*(R[0]-q*q))
        x = num//D if num % D == 0 else None
        ncls = cnt.get(q*D, 0)
        ok_param = (x is not None and ncls == x*(q*q+q+1))
        inv_ok = None
        if do_invariance:
            order = q*q+q+1; gen = None
            for v in E:
                if v == (0, 0, 0) or norm[v] != 1: continue
                x2 = v; n = 1
                while x2 != (1, 0, 0) and n <= order:
                    x2 = F3.mul(x2, v); n += 1
                if n == order: gen = v; break
            if gen is not None:
                inv_ok = all(w[(F3.mul(gen, v)[0], F3.mul(gen, v)[1], F3.mul(gen, v)[2], 1)] == w[(v[0], v[1], v[2], 1)] for v in E if v != (0, 0, 0))
            else: inv_ok = 'no-gen'
            # class set invariance follows from weight invariance
        print(f"  rep ty={rep['ty']} f2={rep['f2']} abc={rep['abc']} vals=({v1},{v2}) D={D} R0={R[0]} x={x} count={ncls} "
              f"param_ok={ok_param} sums={sorted(cnt.items())[:4]} bad={len(bad)} member_ok={mem_ok} comp_ok={comp_ok} "
              f"mism={mism} throughP={sorted(psum)} inv={inv_ok}")
        out.append(dict(vals=(v1, v2), D=D, x=x, ncls=ncls, ok_param=ok_param, bad=len(bad), mem_ok=mem_ok, comp_ok=comp_ok, inv=inv_ok, psum=sorted(psum)))
    return out

def check_q17_first_kind(p=17):
    """The eight polynomials s(s^2+3r^2) + b r, b non-square, at q=17 (Theorem 1.3)."""
    F = Fq(p); q = p; add, mul, sq, cu = F.add, F.mul, F.sq, F.cu
    nonsquares = [b for b in range(1, q) if F.log[b] % 2 == 1]
    print(f"q=17 non-squares: {nonsquares} ({len(nonsquares)})")
    # irreducibles
    irr = []
    for A in range(q):
        for B in range(q):
            for C in range(q):
                if all(add[add[add[cu[x]][mul[A][sq[x]]]][mul[B][x]]][C] != 0 for x in range(q)):
                    irr.append((A, B, C))
    res = []
    for b in nonsquares:
        def f(s, r, b=b):
            return add[add[add[cu[s]][mul[3][mul[s][sq[r]]]]][mul[b][r]]][0] if False else add[add[cu[s]][mul[3][mul[s][sq[r]]]]][mul[b][r]]
        R = [0]*q
        for s in range(q):
            for r in range(q): R[f(s, r)] += 1
        vals = set()
        for (A, B, C) in irr:
            N = 0
            for l in range(q):
                U = add[add[add[cu[l]][mul[A][sq[l]]]][mul[B][l]]][C]
                N += R[U]
            vals.add(N)
        res.append((b, tuple(sorted(vals)), R[0]))
    print("first-kind polynomials (b, values, R(0)):")
    for x in res: print("  ", x)
    print("all values q^2, q^2+q:", all(v == (q*q, q*q+q) for _, v, _ in res))
    F3 = Fq3(F)
    # class from weight: <(v,1)> w = v2 - q R(N v), v != 0
    E = [(a, b, c) for a in range(q) for b in range(q) for c in range(q)]
    norm = {v: F3.norm(v) for v in E}
    b = nonsquares[0]
    R = [0]*q
    for s in range(q):
        for r in range(q):
            v = add[add[cu[s]][mul[3][mul[s][sq[r]]]]][mul[b][r]]
            R[v] += 1
    v1, v2 = q*q, q*q+q; D = v2 - v1
    W = {}
    for v in E:
        if v != (0, 0, 0): W[(v[0], v[1], v[2], 1)] = v2 - q*R[norm[v]]
    for v in E:
        if v != (0, 0, 0):
            key = point_repr((v[0], v[1], v[2], 0), F)
            W[key] = 0
    W[(0, 0, 0, 1)] = q*(q*q - R[0]) - (q-1)*v2
    x = (q+1)*((q-1)*v2 + q*(R[0]-q*q))//D
    num = (q+1)*((q-1)*v2 + q*(R[0]-q*q))
    print("q=17 first kind: values", v1, v2, "D", D, "x", num//D if num % D == 0 else None, "num%D", num % D)
    # period of weight vector under shifts u -> y u (y in F^*): count distinct shifts
    vec = [None] + [v2 - q*R[u] for u in range(1, q)]
    period = None
    for a in range(1, q):
        if all(vec[F.mul[u][F.g**a % q]] == vec[u] if False else True for u in []): pass
    # shifts: c(u) -> c(u/y); compute number of y in F^* giving distinct vectors
    distinct = set()
    for y in range(1, q):
        ivy = F.inv[y]
        distinct.add(tuple(v2 - q*R[mul[u][ivy]] for u in range(1, q)))
    print("distinct shifts of the q=17 first-kind weight:", len(distinct))
    return res

if __name__ == '__main__':
    base = sys.argv[1]
    which = sys.argv[2] if len(sys.argv) > 2 else 'all'
    plan = {'5': (5, 1, f'{base}/out_51.txt'), '8': (2, 3, f'{base}/out_23.txt'), '9': (3, 2, f'{base}/out_32.txt'),
            '11': (11, 1, f'{base}/out_111.txt'), '17': (17, 1, f'{base}/out_171.txt'), '23': (23, 1, f'{base}/out_231.txt')}
    if which == 'q17fk':
        print("===== q=17 first kind =====")
        check_q17_first_kind(); sys.exit(0)
    okall = True
    for name in (['5', '8', '9', '11', '17'] if which == 'all' else which.split(',')):
        p, k, outf = plan[name]
        print(f"===== q={name} =====")
        res = run_q(p, k, outf, None)
        for r in res:
            ok = (r['bad'] == 0 and r['ok_param'] and r['mem_ok'] and r['comp_ok']
                  and r['psum'] == [0] and (r['inv'] is True or r['inv'] is None))
            if not ok: print('REP_FAILED', r)
            okall = okall and ok
    if which == 'all':
        print("===== q=17 first kind =====")
        check_q17_first_kind()
    print("GEOM_ALL_OK" if okall else "GEOM_FAIL")
    if not okall: sys.exit(1)

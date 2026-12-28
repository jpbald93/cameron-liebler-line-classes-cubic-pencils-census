#!/usr/bin/env python3
"""Extra independent checks for PaperCubicCensus.

(1) Shift-only identification of the known pencils with the census classes (no field automorphism):
    every known pencil's canonical weight vector is a SHIFT of a census class vector, at all q
    (including q=9, 27, 32 where cls.c's canonical form also allows field automorphisms).
(2) One-valued f: the weight 1/q + (v/q - R_f(Nv))/D on the affine points (v != 0), 0 on the
    infinity points and c(P) chosen so that lines through P have sum 0, has line sums 1 on Omega,
    0 on the other lines, and total parameter q^2-1 (the class Omega); the weight without the
    constant 1/q has line sums 0 (the empty class).
"""
import sys, math
from indep_geom import Fq, Fq3, cubic_coeffs_from_header, build_f, point_repr

def prim(vec, q):
    g = 0
    for u in range(1, q):
        g = math.gcd(g, abs(vec[u]))
    return [0] + [vec[u]//g for u in range(1, q)] if g > 1 else vec

def canon_shift(vec, F):
    q = F.q; n = q-1
    v = prim(vec, q)
    best = None
    for a in range(n):
        t = tuple(v[F.exp[(i+a) % n]] for i in range(n))
        if best is None or t < best: best = t
    return best

def canon_aut(vec, F):
    q = F.q; n = q-1; k = F.k
    v = prim(vec, q)
    best = None
    def powf(a, e):
        r = 1; b = a
        while e:
            if e & 1: r = F.mul[r][b]
            b = F.mul[b][b]; e >>= 1
        return r
    for j in range(k):
        for a in range(n):
            t = []
            for i in range(n):
                e = (pow(F.p, j) * i + a) % n
                t.append(v[F.exp[e]])
            t = tuple(t)
            if best is None or t < best: best = t
    return best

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

def one_valued_test(q=5):
    F = Fq(q); add, mul, sq, cu = F.add, F.mul, F.sq, F.cu
    F3 = Fq3(F)
    E = [(a, b, c) for a in range(q) for b in range(q) for c in range(q)]
    norm = {v: F3.norm(v) for v in E}
    # find a one-valued cubic f (try a few simple normal forms)
    cands = []
    for ty in (1, 2, 3, 4, 5):
        for a in range(q):
            for b in range(q):
                for d in range(q):
                    if ty == 5: f = lambda s, r, a=a, b=b, d=d: add[add[cu[s]][mul[a][s]]][add[mul[b][r]][d]]
                    elif ty == 4: f = lambda s, r, a=a, b=b, d=d: add[mul[sq[s]][r]][add[mul[a][s]][add[mul[b][r]][d]]]
                    elif ty == 1: f = lambda s, r, a=a, b=b, d=d: add[add[mul[sq[s]][r]][mul[s][sq[r]]]][add[mul[a][s]][add[mul[b][r]][d]]]
                    else: continue
                    R, vals = valset(F, f)
                    if len(vals) == 1:
                        cands.append((ty, a, b, d, list(vals)[0], R[0]))
                        break
                if len(cands) >= 4: break
            if len(cands) >= 4: break
        if len(cands) >= 4: break
    print("one-valued candidates (ty,a,b,d,v,R0):", cands)
    # geometry check for the first two
    from indep_geom import enumerate_lines
    lines = enumerate_lines(F)
    for (ty, a, b, d, v, R0) in cands[:2]:
        f = build_f(ty, [0, 0, 0], [a, b, d], (0, 0, 0, 0), F) if ty == 1 else None
        if ty == 1:
            f = lambda s, r, a=a, b=b, d=d: add[add[mul[sq[s]][r]][mul[s][sq[r]]]][add[mul[a][s]][add[mul[b][r]][d]]]
        elif ty == 4:
            f = lambda s, r, a=a, b=b, d=d: add[mul[sq[s]][r]][add[mul[a][s]][add[mul[b][r]][d]]]
        else:
            f = lambda s, r, a=a, b=b, d=d: add[add[cu[s]][mul[a][s]]][add[mul[b][r]][d]]
        R, vals = valset(F, f)
        v = list(vals)[0]
        D = 1 if v != 0 else 1
        inf = []
        infseen = set()
        for vv in E:
            if vv == (0, 0, 0): continue
            key = point_repr((vv[0], vv[1], vv[2], 0), F)
            if key not in infseen: infseen.add(key); inf.append(key)
        # two weights: (i) w0 = v/q - R(Nv); scaled by q: v - q R; (ii) w1 = q + (v - q R) (adding 1/q -> +1 per affine point, scaled by q)
        for mode in ('empty', 'omega'):
            kadd = 1 if mode == 'omega' else 0   # D = 1: adding 1/q to c adds qD*(1/q) = 1 to the scaled weight
            w = {}
            for vv in E:
                if vv != (0, 0, 0):
                    base = v - q*R[norm[vv]]
                    w[(vv[0], vv[1], vv[2], 1)] = base + kadd
            for pt in inf: w[pt] = 0
            wP = -((q-1)*v - q*(q*q - R0) + kadd*(q-1))
            # careful: sum over lam !=0: v - q R(N(lam d)) summed over q-1 values = (q-1)v - q * sum_{u in F^*} R(u) = (q-1)v - q(q^2-R0)
            w[(0, 0, 0, 1)] = wP
            cnt = {}
            omega_ok = True
            for (r1, r2) in lines:
                pset = set()
                tzero = (r1[3] == 0 and r2[3] == 0)
                for aa in range(q):
                    for bb in range(q):
                        if aa == 0 and bb == 0: continue
                        vec = tuple(add[mul[aa][r1[i]]][mul[bb][r2[i]]] for i in range(4))
                        pset.add(point_repr(vec, F))
                hasP = (0, 0, 0, 1) in pset
                sp = sum(w[pt] for pt in pset)
                cnt[sp] = cnt.get(sp, 0) + 1
                is_omega = (not tzero) and (not hasP)
                if mode == 'omega':
                    if is_omega and sp != q: omega_ok = False
                    if (not is_omega) and sp != 0: omega_ok = False
                if mode == 'empty' and sp != 0: omega_ok = False
            tot = sum(w.values())
            print(f"  one-valued ty={ty} a={a} b={b} d={d} v={v} R0={R0} mode={mode}: sums={sorted(cnt.items())[:4]} total(scaled q)={tot} expect q*param={0 if mode=='empty' else q*(q*q-1)} ok={omega_ok}")
    return cands


def complement_shift_test():
    """For q=5,9,17: is the Omega-complement of each direct class a shift of the class itself?"""
    info={'5':(5,1,'out_51.txt'), '9':(3,2,'out_32.txt'), '17':(17,1,'out_171.txt')}
    for nm,(p,k,fn) in info.items():
        F=Fq(p,k); q=F.q
        qa,qb,ca,cb=cubic_coeffs_from_header(f'../../../supplement_unpack/outputs/{fn}')
        seen=set()
        for l in open(f'../../../supplement_unpack/outputs/{fn}'):
            if not l.startswith('T '): continue
            a=[t.split() for t in l[2:].split('|')]
            ty=int(a[0][0]); h1=a[5][0]
            if h1 in seen: continue
            seen.add(h1)
            f2=list(map(int,a[1])); abc=list(map(int,a[2])); vals=list(map(int,a[3]))
            f=build_f(ty,f2,abc,(qa,qb,ca,cb),F)
            R=[0]*q
            for ss in range(q):
                for rr in range(q): R[f(ss,rr)]+=1
            v1,v2=vals[0],vals[2]; D=v2-v1
            W=[0]+[v2-q*R[u] for u in range(1,q)]
            Wc=[0]+[D-W[u] for u in range(1,q)]
            cw=canon_shift(W,F); cwc=canon_shift(Wc,F)
            print(f"q={q} h1={h1[:6]}: complement equals a shift of the class: {cw==cwc}")

theta=0

def frob_test():
    """q=8,9,27,32: for one representative of each direct class, is the Frobenius image of the
    weight vector a shift of the weight vector itself? (W^sigma(u) = W(u^{p^{-1}}))."""
    pk={'8':(2,3,'out_23.txt'), '9':(3,2,'out_32.txt'), '27':(3,3,'out_33.txt'), '32':(2,5,'out_25_types123.txt')}
    extra={'32': [('../out_25_types45_fresh.txt', True)]}
    for nm,(p,k,fn) in pk.items():
        F=Fq(p,k); q=F.q; n=q-1
        qa,qb,ca,cb=cubic_coeffs_from_header(f'../../../supplement_unpack/outputs/{fn}')
        seen=set(); okall=True
        def scan(path):
            nonlocal okall
            for l in open(path):
                if not l.startswith('T '): continue
                a=[t.split() for t in l[2:].split('|')]
                ty=int(a[0][0]); h1=a[5][0]
                if h1 in seen: continue
                seen.add(h1)
                f2=list(map(int,a[1])); abc=list(map(int,a[2])); vals=list(map(int,a[3]))
                f=build_f(ty,f2,abc,(qa,qb,ca,cb),F)
                R=[0]*q
                for ss in range(q):
                    for rr in range(q): R[f(ss,rr)]+=1
                v1,v2=vals[0],vals[2]
                W=[0]+[v2-q*R[u] for u in range(1,q)]
                invp=pow(p,-1,n)
                def powf(a0,e):
                    r=1; b=a0
                    while e:
                        if e&1: r=F.mul[r][b]
                        b=F.mul[b][b]; e>>=1
                    return r
                Wf=[0]+[W[powf(u,invp)] for u in range(1,q)]
                ok = canon_shift(W,F)==canon_shift(Wf,F)
                okall = okall and ok
                print(f"q={q} h1={h1[:6]}: Frobenius image is a shift of the class: {ok}")
        scan(f'../../../supplement_unpack/outputs/{fn}')
        if nm in extra: scan(extra[nm][0][0])
        print(f"q={q} FROB_ALL_OK {okall}")

if __name__ == '__main__':
    complement_shift_test()
    frob_test()
    base = sys.argv[1] if len(sys.argv) > 1 else '../../../supplement_unpack/outputs'
    print("== (2) one-valued weights at q=5 ==")
    one_valued_test(5)
    print("== (1) shift-only identification of known pencils ==")
    import indep_pencils as P
    names = ['8', '9', '27', '32']
    files = {'5': 'out_51.txt', '8': 'out_23.txt', '9': 'out_32.txt', '11': 'out_111.txt', '17': 'out_171.txt',
             '23': 'out_231.txt', '27': 'out_33.txt', '29': 'out_291.txt', '32': 'out_25_types123.txt',
             '41': 'out_411.txt', '47': 'out_471.txt', '53': 'out_531.txt', '59': 'out_591.txt'}
    pk = {'5': (5, 1), '8': (2, 3), '9': (3, 2), '11': (11, 1), '17': (17, 1), '23': (23, 1), '27': (3, 3),
          '29': (29, 1), '32': (2, 5), '41': (41, 1), '47': (47, 1), '53': (53, 1), '59': (59, 1)}
    allok = True
    for nm in names:
        p, k = pk[nm]; F = Fq(p, k); q = F.q; F3 = Fq3(F)
        fn = f'{base}/{files[nm]}'
        qa, qb, ca, cb = cubic_coeffs_from_header(fn)
        census = {}
        seen_h = set()
        def scan(fn2):
            for l in open(fn2):
                if not l.startswith('T '): continue
                a = [t.split() for t in l[2:].split('|')]
                ty = int(a[0][0]); h1 = a[5][0]
                if h1 in seen_h: continue
                seen_h.add(h1)
                f2 = list(map(int, a[1])); abc = list(map(int, a[2]))
                f = build_f(ty, f2, abc, (qa, qb, ca, cb), F)
                R, vals = valset(F, f)
                v1, v2 = sorted(vals)
                w = [0] + [v2 - q*R[u] for u in range(1, q)]
                census[str(ty) + ':' + h1] = (canon_shift(w, F), canon_aut(w, F))
        scan(fn)
        if q == 32: scan('../out_25_types45_fresh.txt')
        # known pencils
        pcs = []
        if q % 2 == 1:
            if q % 3 != 0:
                g = lambda s: F.add[F.add[F.cu[s]][F.neg[F.mul[3][F.sq[s]]]]][F.mul[3][s]]
            else:
                c0 = next(c for c in range(1, q) if F.log[F.neg[c]] % 2 == 1)
                g = lambda s: F.add[F.cu[s]][F.mul[c0][s]]
            pcs.append(('(E)', lambda s, r: F.add[g(s)][F.neg[F.mul[s][F.sq[r]]]]))
            nu = next(b for b in range(1, q) if F.log[b] % 2 == 1)
            pcs.append(('twist', lambda s, r: F.add[g(s)][F.neg[F.mul[nu][F.mul[s][F.sq[r]]]]]))
        if q % 3 == 2:
            pcs.append(('(F)', P.norm_pencil(F, F3)))
        if q in (8, 32):
            pcs.append(('(E2) ord', lambda s, r: F.mul[r][F.add[F.add[F.sq[s]][s]][r]]))
            pcs.append(('(E2) ss', lambda s, r: F.mul[s][F.add[F.add[F.sq[r]][F.mul[s][r]]][1]]))
        for label, f in pcs:
            R, vals = valset(F, f)
            v1, v2 = sorted(vals)
            w = [0] + [v2 - q*R[u] for u in range(1, q)]
            cs = canon_shift(w, F)
            hit = [key for key, (csh, caut) in census.items() if csh == cs]
            hit_aut = [key for key, (csh, caut) in census.items() if caut == canon_aut(w, F)]
            print(f"  q={q} {label}: shift-only MATCH={hit} | aut MATCH={hit_aut}")
            allok = allok and bool(hit)
    print("SHIFT_ONLY_ALL_MATCH" if allok else "SOME_SHIFT_ONLY_MISMATCH")

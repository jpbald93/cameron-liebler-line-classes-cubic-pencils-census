#!/usr/bin/env python3
"""Recompute Table 1 and census_summary.txt from the shipped outputs (no cluster.py).

Compares: per-type tested/two-valued/one-valued counts and totals with census_summary.txt and
with the T lines; the directly attained classes (parameter, shifts, by-type normal-form counts,
D/q set) with Table 1 of PAPER.md; complement-added entries; structural claims of Theorem 1.2
(3n T1, n T2, n T3, D/q, n=13 at q=27, q=32 counts/split); the q=17 split (type/D counts); the
q=8,11 coincidences.  Writes numbers.json.
"""
import sys, re, json, collections

BASE = sys.argv[1] if len(sys.argv) > 1 else '../../../../supplement_unpack/outputs'
OUT = sys.argv[2] if len(sys.argv) > 2 else 'numbers.json'
EXTRA45 = sys.argv[3] if len(sys.argv) > 3 else '../out_25_types45_fresh.txt'
SUMMARY = sys.argv[4] if len(sys.argv) > 4 else f'{BASE}/census_summary.txt'

FILES = {5: 'out_51.txt', 8: 'out_23.txt', 9: 'out_32.txt', 11: 'out_111.txt', 17: 'out_171.txt',
         23: 'out_231.txt', 27: 'out_33.txt', 29: 'out_291.txt', 32: 'out_25_types123.txt',
         41: 'out_411.txt', 47: 'out_471.txt', 53: 'out_531.txt', 59: 'out_591.txt'}
# PAPER.md Table 1: q -> (polynomials, two-valued, one-valued, direct [(x, shifts, {ty: count})], comps [x])
TABLE1 = {
 5:  (5625, 528, 1093, [(12, 4, {1: 156, 2: 128, 3: 124, 4: 120})], []),
 8:  (77824, 5026, 6550, [(27, 7, {1: 189, 2: 126, 3: 70, 4: 588, 5: 1568}), (36, 7, {1: 189, 2: 140, 3: 189, 4: 392, 5: 1575})], []),
 9:  (557685, 392, 41509, [(40, 4, {1: 132, 2: 148, 3: 112})], []),
 11: (219615, 450, 16605, [(48, 10, {1: 90, 2: 80, 3: 40}), (72, 10, {1: 90, 2: 90, 3: 60})], []),
 17: (1753941, 120, 90773, [(108, 16, {3: 16}), (144, 16, {1: 48, 2: 48}), (144, 4, {2: 8})], [180]),
 23: (7555707, 110, 297885, [(192, 22, {3: 22}), (240, 22, {1: 66}), (288, 22, {2: 22})], [336]),
 27: (389546253, 52, 8198780, [(336, 13, {1: 39}), (392, 13, {2: 13})], []),
 29: (23340273, 140, 743489, [(300, 28, {3: 28}), (420, 28, {1: 84}), (420, 28, {2: 28})], [540]),
 32: (70254592, 1014971, 1099730, [(363, 31, {3: 31}), (495, 31, {1: 93}), (495, 31, {4: 15376, 5: 492032}),
                                   (528, 31, {2: 31}), (528, 31, {4: 15376, 5: 492032})], [660]),
 41: (127159245, 200, 2928365, [(588, 40, {3: 40}), (840, 40, {1: 120}), (840, 40, {2: 40})], [1092]),
 47: (248863731, 230, 5034429, [(768, 46, {3: 46}), (1056, 46, {1: 138}), (1152, 46, {2: 46})], [1440]),
 53: (449757417, 260, 8112473, [(972, 52, {3: 52}), (1404, 52, {1: 156}), (1404, 52, {2: 52})], [1836]),
 59: (763393743, 290, 12423837, [(1200, 58, {3: 58}), (1680, 58, {1: 174}), (1800, 58, {2: 58})], [2280]),
}

def parse_q(q, fn):
    lines = open(fn).read().splitlines()
    nU = None; types = {}; total = None; T = []
    for l in lines:
        if l.startswith('# q=') and 'irreducible' in l: nU = int(re.match(r'# q=(\d+): (\d+)', l).group(2))
        elif l.startswith('# type ') and 'polynomials,' in l:
            m = re.match(r'# type (\d+): (\d+) polynomials, (\d+) two-valued, (\d+) one-valued', l)
            types[int(m.group(1))] = tuple(int(m.group(i)) for i in (2, 3, 4))
        elif l.startswith('# q=') and 'total:' in l:
            m = re.match(r'# q=\d+ total: (\d+) polynomials, (\d+) two-valued, (\d+) one-valued', l)
            total = tuple(int(m.group(i)) for i in (1, 2, 3))
        elif l.startswith('T '):
            a = [t.split() for t in l[2:].split('|')]
            ty = int(a[0][0]); v1, n1, v2, n2 = map(int, a[3]); R0 = int(a[4][0])
            T.append(dict(ty=ty, v1=v1, v2=v2, R0=R0, h1=a[5][0], h2=a[5][1], per=int(a[5][2]), okw=int(a[5][3])))
    return nU, types, total, T

def parse_summary():
    d = {}
    for l in open(SUMMARY):
        m = re.match(r'^q=(\d+) total: (\d+) polynomials, (\d+) two-valued, (\d+) one-valued', l)
        if m:
            q = int(m.group(1)); d.setdefault(q, {'types': {}})
            d[q]['total'] = tuple(int(m.group(i)) for i in (2, 3, 4))
        m = re.match(r'^type (\d+): (\d+) polynomials, (\d+) two-valued, (\d+) one-valued', l)
        if m:
            d[q]['types'][int(m.group(1))] = tuple(int(m.group(i)) for i in (2, 3, 4))
    return d

def main():
    rep = {}; allok = True; summ = parse_summary()
    for q in sorted(FILES):
        path = f'{BASE}/{FILES[q]}'
        nU, types, total, T = parse_q(q, path)
        if q == 32:
            _, _, _, T45 = parse_q(32, EXTRA45); T = T + T45
        errs = []
        # summary comparison
        if q not in summ: errs.append('q not in census_summary')
        else:
            if summ[q]['total'] != total: errs.append('total != summary')
            if summ[q]['types'] != types: errs.append('types != summary')
        # T lines by type vs summary
        tcat = collections.Counter(t['ty'] for t in T)
        for ty in types:
            if tcat.get(ty, 0) != types[ty][1]: errs.append(f'T-line count ty{ty} {tcat.get(ty,0)} != summary two {types[ty][1]}')
        if len(T) != total[1]: errs.append(f'T lines {len(T)} != total two {total[1]}')
        if any(t['okw'] != 1 for t in T): errs.append('non-integral flag')
        # expected table
        P, TW, ON, direct_exp, comps_exp = TABLE1[q]
        if (P, TW, ON) != total: errs.append(f'totals {total} != table {(P,TW,ON)}')
        # direct classes by h1
        cls = collections.defaultdict(lambda: {'ty': collections.Counter(), 'x': None, 'per': None, 'D': set()})
        for t in T:
            D = t['v2'] - t['v1']
            num = (q + 1) * ((q - 1) * t['v2'] + q * (t['R0'] - q * q))
            if num % D: errs.append('non-integral x'); continue
            c = cls[t['h1']]; c['ty'][t['ty']] += 1; c['x'] = num // D; c['per'] = t['per']
            c['D'].add(str(D // q) if D % q == 0 else ('%.2f' % (D / q)))
        for v in cls.values():
            if v['x'] is not None and q in (23,27,29,32,41,47,53,59):
                pass
        got = sorted(((v['x'], v['per'], dict(sorted(v['ty'].items()))) for v in cls.values()), key=lambda t: (t[0], t[1], str(sorted(t[2].items()))))
        exp = sorted(((x, s, dict(sorted(b.items()))) for x, s, b in direct_exp), key=lambda t: (t[0], t[1], str(sorted(t[2].items()))))
        if got != exp: errs.append(f'direct classes differ:\ngot {got}\nexp {exp}')
        # complement-added entries via h2 not in h1
        comp = set()
        for t in T:
            if t['h2'] not in cls:
                # derive complement x from any line of the class
                D = t['v2'] - t['v1']; num = (q + 1) * ((q - 1) * t['v2'] + q * (t['R0'] - q * q))
                comp.add(q * q - 1 - num // D)
        if sorted(comp) != sorted(comps_exp): errs.append(f'complement-added {sorted(comp)} != {comps_exp}')
        # structural checks Thm 1.2
        checks = {}
        if q in (23, 27, 29, 32, 41, 47, 53, 59):
            n = 13 if q == 27 else q - 1
            checks['shifts'] = all(v['per'] == n for v in cls.values())
            xE = (q*q - 1)//2 if q % 4 == 1 else (q + 1)*(q - 3)//2
            if q % 2 == 1:
                eE = [v for v in cls.values() if v['x'] == xE and v['ty'].get(1, 0) > 0]
                checks['E_3n_T1'] = len(eE) == 1 and eE[0]['ty'][1] == 3*n
                eTw = [v for v in cls.values() if v['x'] == q*q - 1 - xE and v['ty'].get(2, 0) > 0]
                checks['twist_n_T2'] = len(eTw) == 1 and eTw[0]['ty'][2] == n
                checks['E_Dq2'] = all('2' in v['D'] for v in eE + eTw)
            if q % 3 == 2:
                eF = [v for v in cls.values() if v['ty'].get(3, 0) > 0]
                checks['F_n_T3'] = len(eF) == 1 and eF[0]['ty'][3] == n and eF[0]['x'] == (q+1)*(q+1)//3 and '3' in eF[0]['D']
            expD = []
            for v in cls.values():
                if v['ty'].get(1, 0) or v['ty'].get(2, 0): expD.append(v['D'] == {'2'})
                if v['ty'].get(3, 0): expD.append(v['D'] == {'3'})
                if v['ty'].get(4, 0) or v['ty'].get(5, 0): expD.append(v['D'] == {'2'})
            checks['Dq_exact_sets'] = all(expD)
            if q == 32:
                e45 = sorted((v['ty'].get(4, 0), v['ty'].get(5, 0)) for v in cls.values() if v['ty'].get(4, 0) > 0)
                checks['E2_T4T5_split'] = e45 == [(15376, 492032), (15376, 492032)]
                eT1 = [v for v in cls.values() if v['ty'].get(1, 0) > 0]
                eT2 = [v for v in cls.values() if v['ty'].get(2, 0) > 0]
                checks['ss_T1_T2'] = len(eT1) == 1 and eT1[0]['ty'][1] == 93 and len(eT2) == 1 and eT2[0]['ty'][2] == 31 and eT1[0]['x'] == 495 and eT2[0]['x'] == 528
            # exact D/q sets from the table: D/q is 2 for E/twist, 3 for F (and complements share D)
        if q in (8, 11):
            checks['small_pair'] = len(cls) == 2 and sorted(v['x'] for v in cls.values()) == ([27, 36] if q == 8 else [48, 72])
            if not checks['small_pair']: errs.append('small pair check failed')
        if q == 17:
            # (E): the x=144 direct orbit with T1 forms; first-kind: the other x=144 orbit
            dd = collections.Counter()
            for t in T:
                if t['h1'] in cls and cls[t['h1']]['x'] == 144:
                    dd[(t['h1'], t['ty'], t['v2'] - t['v1'])] += 1
            e_ok = fk_ok = False
            for h, c in cls.items():
                if c['x'] != 144: continue
                sub = {(ty, D): dd[(h, ty, D)] for (hh, ty, D) in dd if hh == h}
                if c['ty'].get(1, 0) == 48:
                    e_ok = sub == {(1, 34): 48, (2, 34): 16, (2, 17): 32}
                elif dict(c['ty']) == {2: 8}:
                    fk_ok = sub == {(2, 17): 8}
            checks['q17_E_split'] = e_ok; checks['q17_first_kind_8'] = fk_ok
            if not (e_ok and fk_ok): errs.append(f'q17 checks failed {checks}')
        for k, vv in checks.items():
            if not vv: errs.append(f'structural check failed: {k}')
        allok = allok and not errs
        rep[q] = dict(nU=nU, types=types, total=total, direct=[list(map(str, e)) for e in got], comps=sorted(comp), errs=errs, checks=checks)
        print(f"q={q}: nU={nU} tested={total[0]} two={total[1]} one={total[2]} T_lines={len(T)} direct={len(cls)} comps={sorted(comp)} errors={len(errs)}")
        if checks: print('   Thm1.2 checks:', checks)
        for e in errs: print('   ERR', e)
    json.dump(rep, open(OUT, 'w'), indent=1, default=str)
    print("ALL_OK" if allok else "SOME_FAILED")

if __name__ == '__main__':
    main()

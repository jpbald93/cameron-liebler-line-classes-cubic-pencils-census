// cls.c -- exhaustive census of cubic polynomials f(s,r) over F_q (q = p^k, q not 1 mod 3) for which
//   N_U = sum_l R_f(U(l)),  R_f(u) = #{(s,r): f(s,r) = u},  takes at most two values over all irreducible cubics U.
// Usage: cls p k [types]      types = string of digits 1..5 (default 12345)
// Normal forms: f = f3 + f2 + a s + b r + d;  f3 one representative for each GL2-type of binary cubic (up to scalars):
//   1: sr(s+r)   2: s*(irreducible quadratic)   3: irreducible cubic   4: s^2 r   5: s^3 ;
//   f2 in a complement of span(d f3/ds, d f3/dr) (the rest is removed by a translation of (s,r)); a, b, d arbitrary.
// Irreducible cubics U up to l -> kappa*l + kappa' and monic: l^3 + al + b (p != 3);  l^3 + a l^2 + c (a != 0) and l^3 + b l + c (p = 3).
// Output line for every f with exactly two values:  T type | f2 coefficients (s^2, sr, r^2) | a b d | vlo nlo vhi nhi | R0
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MAXQ 128
static int p, k, q, add_[MAXQ][MAXQ], mul_[MAXQ][MAXQ], neg_[MAXQ], ex_[MAXQ], lg_[MAXQ];
static int polymulx(int a, const int *mod) { int d[16], i, c; for (i = 0; i < k; i++) { d[i] = a % p; a /= p; }
  c = d[k-1]; for (i = k-1; i > 0; i--) d[i] = d[i-1]; d[0] = 0;
  for (i = 0; i < k; i++) d[i] = ((d[i] - c * mod[i]) % p + p) % p;      /* x^k = -sum mod[i] x^i */
  a = 0; for (i = k-1; i >= 0; i--) a = a * p + d[i]; return a; }
static void build(void) { int mod[16], i, j, t, e[MAXQ], lg[MAXQ], ok = 0; long tries, tot = 1; for (i = 0; i < k; i++) tot *= p;
  for (i = 0; i < q; i++) for (j = 0; j < q; j++) { int a = i, b = j, s = 0, m = 1, c; for (c = 0; c < k; c++) { s += ((a % p + b % p) % p) * m; a /= p; b /= p; m *= p; } add_[i][j] = s; }
  if (k == 1) { for (i = 0; i < q; i++) for (j = 0; j < q; j++) mul_[i][j] = i * j % p; }
  else { for (tries = 1; tries < tot && !ok; tries++) { long tt = tries; for (i = 0; i < k; i++) { mod[i] = tt % p; tt /= p; }
      int x = 1; ok = 1; for (i = 0; i < q - 1; i++) { e[i] = x; if (i > 0 && x == 1) { ok = 0; break; } x = polymulx(x, mod); } if (ok && x != 1) ok = 0; }
    if (!ok) { fprintf(stderr, "no primitive polynomial\n"); exit(1); }
    for (i = 0; i < q - 1; i++) lg[e[i]] = i;
    for (i = 0; i < q; i++) for (j = 0; j < q; j++) mul_[i][j] = (i && j) ? e[(lg[i] + lg[j]) % (q - 1)] : 0; }
  for (i = 0; i < q; i++) for (t = 0; t < q; t++) if (add_[i][t] == 0) neg_[i] = t;
  for (int g = 1; g < q; g++) { int x = 1, n = 0; do { ex_[n] = x; lg_[x] = n; x = mul_[x][g]; n++; } while (x != 1 && n < q); if (n == q - 1) break; } }
/* canonical form of a vector W on F^* under u -> y0 u^(p^j): minimal sequence (W(g^(p^j i + a)))_i; returns FNV hash, sets *per = number of distinct shifts */
static unsigned long long canon(const long *W, int *per) { static long best[MAXQ], cur[MAXQ]; int n = q - 1, first = 1, pj = 1; *per = n;
  for (int a = 1; a < n; a++) { int same = 1; for (int i = 0; i < n && same; i++) if (W[ex_[(i + a) % n]] != W[ex_[i]]) same = 0; if (same) { *per = a; break; } }
  for (int j = 0; j < k; j++, pj = pj * p % n) for (int a = 0; a < n; a++) { int c = 0;
      for (int i = 0; i < n; i++) { cur[i] = W[ex_[(int)(((long)pj * i + a) % n)]]; if (!first && c == 0) { if (cur[i] < best[i]) c = -1; else if (cur[i] > best[i]) { c = 1; break; } } }
      if (first || c < 0) { memcpy(best, cur, sizeof(long) * n); first = 0; } }
  unsigned long long h = 1469598103934665603ULL; for (int i = 0; i < n; i++) { h ^= (unsigned long long)(best[i] + 1000003); h *= 1099511628211ULL; } return h; }
#define A(x,y) add_[x][y]
#define M(x,y) mul_[x][y]
static int nmul(int n, int a) { int s = 0; n %= p; while (n--) s = A(s, a); return s; }          /* integer times element */
static int inv(int a) { int t; for (t = 1; t < q; t++) if (M(a, t) == 1) return t; return 0; }
static int rank3(int v[][3], int n) { int m[4][3], i, j, c, r = 0, t; memcpy(m, v, sizeof(int) * 3 * n);
  for (c = 0; c < 3 && r < n; c++) { for (i = r; i < n && !m[i][c]; i++); if (i == n) continue;
    for (j = 0; j < 3; j++) { t = m[r][j]; m[r][j] = m[i][j]; m[i][j] = t; }
    int iv = inv(m[r][c]); for (i = 0; i < n; i++) if (i != r && m[i][c]) { int fct = M(m[i][c], iv); for (j = 0; j < 3; j++) m[i][j] = A(m[i][j], neg_[M(fct, m[r][j])]); } r++; }
  return r; }
int main(int argc, char **argv) { p = atoi(argv[1]); k = atoi(argv[2]); q = 1; for (int i = 0; i < k; i++) q *= p; const char *types = argc > 3 ? argv[3] : "12345";
  if (q % 3 == 1 || q > MAXQ) { fprintf(stderr, "need q not 1 mod 3, q <= %d\n", MAXQ); return 1; } build();
  static int cube[MAXQ], sq[MAXQ]; for (int i = 0; i < q; i++) { sq[i] = M(i, i); cube[i] = M(sq[i], i); }
  /* irreducible cubics */
  int nU = 0; unsigned char *UV = malloc((size_t)2 * q * q * q + q);
  for (int a2 = 0; a2 < (p == 3 ? q : 1); a2++) for (int b = 0; b < q; b++) for (int c = 0; c < q; c++) { if (p == 3 && a2 && b) continue;
    int ok = 1; unsigned char *row = UV + (size_t)nU * q;
    for (int l = 0; l < q; l++) { int v = A(A(A(cube[l], M(a2, sq[l])), M(b, l)), c); if (!v) { ok = 0; break; } row[l] = v; } if (ok) nU++; }
  printf("# q=%d: %d irreducible cubics up to reparametrisation\n", q, nU);
  /* irreducible quadratic and cubic forms */
  int qa = 0, qb = 0, ca = 0, cb = 0, found = 0;
  for (int a = 0; a < q && !found; a++) for (int b = 1; b < q && !found; b++) { int ok = 1; for (int x = 0; x < q; x++) if (A(A(sq[x], M(a, x)), b) == 0) { ok = 0; break; } if (ok) { qa = a; qb = b; found = 1; } }
  found = 0; for (int a = 0; a < q && !found; a++) for (int b = 1; b < q && !found; b++) { int ok = 1; for (int x = 0; x < q; x++) if (A(A(cube[x], M(a, sq[x])), b) == 0) { ok = 0; break; } if (ok) { ca = a; cb = b; found = 1; } }
  /* type 3 form: s^3 + ca s^2 r + cb r^3 (irreducible x^3 + ca x^2 + cb);  type 2: s (s^2 + qa s r + qb r^2) */
  static int T3[MAXQ * MAXQ], T32[MAXQ * MAXQ], Rg[MAXQ]; long total = 0, two = 0, one = 0;
  for (const char *tp = types; *tp; tp++) { int ty = *tp - '0', c30 = 0, c21 = 0, c12 = 0, c03 = 0;
    if (ty == 1) { c21 = 1; c12 = 1; } else if (ty == 2) { c30 = 1; c21 = qa; c12 = qb; } else if (ty == 3) { c30 = 1; c21 = ca; c03 = cb; } else if (ty == 4) c21 = 1; else c30 = 1;
    for (int s = 0; s < q; s++) for (int r = 0; r < q; r++) T3[s * q + r] = A(A(M(c30, cube[s]), M(c21, M(sq[s], r))), A(M(c12, M(s, sq[r])), M(c03, cube[r])));
    int V[4][3] = {{nmul(3, c30), nmul(2, c21), c12}, {c21, nmul(2, c12), nmul(3, c03)}}, nv = 2, comp[3], nc = 0, rk = rank3(V, 2);
    if (rk < 2) { if (rank3(V, 1) == 0) { memcpy(V[0], V[1], sizeof V[0]); } nv = rk; }                 /* keep independent rows only */
    for (int m = 0; m < 3; m++) { int W[4][3]; memcpy(W, V, sizeof(int) * 3 * nv); W[nv][0] = W[nv][1] = W[nv][2] = 0; W[nv][m] = 1;
      if (rank3(W, nv + 1) > nv) { memcpy(V[nv], W[nv], sizeof V[0]); nv++; comp[nc++] = m; } }
    long nf2 = 1; for (int i = 0; i < nc; i++) nf2 *= q; long cnt2 = 0, cnt1 = 0, cntf = 0;
    printf("# type %d: f3 = %d s^3 + %d s^2 r + %d s r^2 + %d r^3; f2 in span of monomials", ty, c30, c21, c12, c03); for (int i = 0; i < nc; i++) printf(" %s", comp[i] == 0 ? "s^2" : comp[i] == 1 ? "sr" : "r^2"); printf("\n");
    for (long e = 0; e < nf2; e++) { int f2[3] = {0, 0, 0}; long ee = e; for (int i = 0; i < nc; i++) { f2[comp[i]] = ee % q; ee /= q; }
      for (int s = 0; s < q; s++) for (int r = 0; r < q; r++) T32[s * q + r] = A(T3[s * q + r], A(A(M(f2[0], sq[s]), M(f2[1], M(s, r))), M(f2[2], sq[r])));
      for (int a = 0; a < q; a++) for (int b = 0; b < q; b++) { memset(Rg, 0, sizeof(int) * q);
          for (int s = 0; s < q; s++) { int as = M(a, s); const int *row = T32 + s * q; for (int r = 0; r < q; r++) Rg[A(A(row[r], as), M(b, r))]++; }
          for (int d = 0; d < q; d++) { cntf++; int nd = neg_[d], v1 = -1, v2 = -1, n1 = 0, n2 = 0, bad = 0; const int *sh = add_[nd];
            for (int i = 0; i < nU && !bad; i++) { const unsigned char *row = UV + (size_t)i * q; int N = 0; for (int l = 0; l < q; l++) N += Rg[sh[row[l]]];
              if (N == v1) n1++; else if (N == v2) n2++; else if (v1 < 0) { v1 = N; n1 = 1; } else if (v2 < 0) { v2 = N; n2 = 1; } else bad = 1; }
            if (bad) continue; if (v2 < 0) { cnt1++; continue; } cnt2++;
            if (v1 > v2) { int t = v1; v1 = v2; v2 = t; t = n1; n1 = n2; n2 = t; }
            { long W[MAXQ], Wc[MAXQ]; int D = v2 - v1, per, perc, okw = 1;
              for (int u = 1; u < q; u++) { long num = ((long)v2 - (long)q * Rg[sh[u]]) * 2520; if (num % D) okw = 0; W[u] = num / D; Wc[u] = 2520 - W[u]; }
              unsigned long long h1 = canon(W, &per), h2 = canon(Wc, &perc);
              printf("T %d | %d %d %d | %d %d %d | %d %d %d %d | %d | %016llx %016llx %d %d\n", ty, f2[0], f2[1], f2[2], a, b, d, v1, n1, v2, n2, Rg[nd], h1, h2, per, okw); } } } }
    printf("# type %d: %ld polynomials, %ld two-valued, %ld one-valued\n", ty, cntf, cnt2, cnt1); total += cntf; two += cnt2; one += cnt1; }
  printf("# q=%d total: %ld polynomials, %ld two-valued, %ld one-valued\n", q, total, two, one); return 0; }

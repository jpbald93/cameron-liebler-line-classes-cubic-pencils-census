// indep_exact32.c -- variant of indep_cls.c that stores the complete canonical weight vector of every
// two-valued polynomial and groups classes by exact vector comparison (no hashing), for q = 32.
// (Derived from indep_cls.c; the enumeration is identical.)
// indep_cls.c -- independent re-implementation of the census of two-valued cubic polynomials
// Written from scratch for the AFM check of "Pencils of plane cubics and Cameron-Liebler line
// classes: a census for q <= 59" (task #60).  Independent choices:
//   * own field construction (irreducibility by Frobenius test, generator by power order);
//   * own list of cubics: all monic cubics x^3+A x^2+B x+C without a root, reduced under translations x -> x + kappa' only (the invariance of Lemma 2.2 is used; no reduced list assumed);
//   * own complement of span{d f3/ds, d f3/dr} (first independent monomials), own quadratic/cubic
//     forms for T2, T3 (lexicographically first irreducible);
//   * R_f computed directly from the definition for each (f2,a,b) over all (s,r);
//   * two-valuedness tested against every canonical cubic; class canonical vector over
//     u -> y0 u^(p^j) by explicit lexicographic minimum; shifts by explicit period.
// Usage: indep_cls p k [fullquad]
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#define MAXQ 128
static int p,k,q;
static int add_[MAXQ][MAXQ], mul_[MAXQ][MAXQ], neg_[MAXQ], inv_[MAXQ];
static int exp_[MAXQ], log_[MAXQ];
static int pw[MAXQ][64]; /* powers x^e for field elements */

static int A(int a,int b){ return add_[a][b]; }
static int M(int a,int b){ return mul_[a][b]; }
static int sg(int a,int b){ return add_[a][neg_[b]]; }
static int ipow(int a,long e){ int r=1; while(e){ if(e&1) r=M(r,a); a=M(a,a); e>>=1; } return r; }

/* ---- polynomial arithmetic over F_p to test irreducibility of the modulus ---- */
static int poly_mulmod(const int *a,const int *b,int *r,const int *mod){
  int t[32]; memset(t,0,sizeof(int)*2*k);
  for(int i=0;i<k;i++) if(a[i]) for(int j=0;j<k;j++) if(b[j]) t[i+j]=(t[i+j]+a[i]*b[j])%p;
  for(int d=2*k-2; d>=k; d--) if(t[d]) { int c=t[d]; for(int i=0;i<k;i++) t[d-k+i]=(t[d-k+i]-c*mod[i])%p; }
  for(int i=0;i<k;i++){ r[i]=t[i]%p; if(r[i]<0) r[i]+=p; }
  return 0;
}
/* x^{p^e} mod f, where f: x^k = -mod[0..k-1] (mod as negative coeffs) */
static void frob_pow(int *r, int e, const int *mod){
  int x[16]={0}, t[16]={0}; memset(x,0,sizeof x); if(k==1) x[0]=0; else x[1]=1; /* x mod f (-mod0 - mod1 x...) */
  if(k==1) { x[0]=(p-mod[0])%p; }
  /* base: x mod f = (for k>1 just x; for k=1: -mod0) */
  int cur[16]; memset(cur,0,sizeof cur); cur[0]=1; /* 1 */
  /* compute x^{p^e} = (x^{p})^{p^{e-1}} via repeated p-th powering by p-fold multiplication */
  /* simpler: multiply cur by x, p^e times is too large; do p-th powering: */
  int base[16]; memcpy(base,x,sizeof base); /* x */
  for(int s=0;s<e;s++){
    /* raise base to p: p-fold product (p <= 59, k <= 5): do binary exponentiation with exp p */
    int acc[16]; memset(acc,0,sizeof acc); acc[0]=1;
    int bcopy[16]; memcpy(bcopy,base,sizeof bcopy);
    int pe=p;
    while(pe){ if(pe&1){ int t2[16]; poly_mulmod(acc,bcopy,t2,mod); memcpy(acc,t2,sizeof acc);} int t2[16]; poly_mulmod(bcopy,bcopy,t2,mod); memcpy(bcopy,t2,sizeof bcopy); pe>>=1; }
    memcpy(base,acc,sizeof base);
  }
  memcpy(r,base,sizeof base);
}
static int is_irred(int *mod){
  /* monic poly x^k + mod[k-1]x^{k-1}+...+mod[0] given as negative coeffs: x^k = -sum mod[i] x^i */
  /* check x^{p^k} = x mod f and x^{p^{k/l}} != x for each prime l | k; sufficient here because every k used is prime (2, 3, 5) */
  int r[16]; frob_pow(r,k,mod);
  int xm[16]; memset(xm,0,sizeof xm); if(k==1) xm[0]=(p-mod[0])%p; else xm[1]=1;
  for(int i=0;i<k;i++) if(r[i]!=xm[i]) return 0;
  int kk=k;
  for(int l=2;l<=kk;l++) if(kk%l==0){
    while(kk%l==0) kk/=l;
    int rr[16]; frob_pow(rr,k/l,mod);
    int same=1; for(int i=0;i<k;i++) if(rr[i]!=xm[i]) { same=0; break; }
    if(same) return 0; /* x^{p^{k/l}} = x => reducible (for k/l proper divisor) */
  }
  if(k==1) return 1;
  return 1;
}
static int mod_k[16];
static void build_field(void){
  if(k==1){
    for(int i=0;i<q;i++) for(int j=0;j<q;j++){ add_[i][j]=(i+j)%p; mul_[i][j]=(i*j)%p; }
  } else {
    int found=0;
    for(int code=1; code<q && !found; code++){
      int t=code; for(int i=0;i<k;i++){ mod_k[i]=t%p; t/=p; }
      if(mod_k[0]==0) continue; /* constant term nonzero */
      if(is_irred(mod_k)) found=1;
    }
    if(!found){ fprintf(stderr,"no irred\n"); exit(1); }
    /* digit representation: element a = sum a_i p^i; add componentwise; mul poly mod */
    for(int i=0;i<q;i++) for(int j=0;j<q;j++){
      int a=i,b=j,s=0,m=1; for(int c=0;c<k;c++){ s+=((a%p+b%p)%p)*m; a/=p; b/=p; m*=p; } add_[i][j]=s;
    }
    for(int i=0;i<q;i++) for(int j=0;j<q;j++){
      int a[16],b[16]; int ta=i,tb=j; for(int c=0;c<k;c++){ a[c]=ta%p; ta/=p; b[c]=tb%p; tb/=p; }
      int t[32]; memset(t,0,sizeof(int)*(2*k));
      for(int x=0;x<k;x++) if(a[x]) for(int y=0;y<k;y++) if(b[y]) t[x+y]=(t[x+y]+a[x]*b[y])%p;
      for(int d=2*k-2; d>=k; d--) if(t[d]){ int c=t[d]; for(int x=0;x<k;x++) t[d-k+x]=(t[d-k+x]-c*mod_k[x])%p; }
      int r=0; for(int x=k-1;x>=0;x--){ int v=t[x]%p; if(v<0) v+=p; r=r*p+v; } mul_[i][j]=r;
    }
  }
  for(int i=0;i<q;i++) for(int t2=0;t2<q;t2++) if(add_[i][t2]==0) neg_[i]=t2;
  for(int i=0;i<q;i++) for(int t2=0;t2<q;t2++) if(mul_[i][t2]==1) inv_[i]=t2;
  /* primitive element */
  int gfound=0;
  for(int g=1; g<q && !gfound; g++){
    int seen[MAXQ]; memset(seen,0,sizeof seen); int x=1,n=0,ok=1;
    do { if(seen[x]){ ok=0; break; } seen[x]=1; exp_[n++]=x; x=M(x,g); } while(x!=1);
    if(ok && n==q-1){ gfound=g; for(int i=0;i<q-1;i++) log_[exp_[i]]=i; }
  }
  if(!gfound){ fprintf(stderr,"no generator\n"); exit(1); }
}

/* canonical cubics: monic cubics without a root, reduced under translations x -> x + kappa (lexicographic minimum) */
static int is_cubic_noroot(int a,int b,int c){
  for(int x=0;x<q;x++){ int v=A(A(A(M(x,M(x,x)),M(a,M(x,x))),M(b,x)),c); if(v==0) return 0; }
  return 1;
}
static long key3(int a,int b,int c){ return ((long)a*q+b)*q+c; }
static int *Uvals; static int nU;
static void build_U(void){
  static unsigned char seen[MAXQ*MAXQ*MAXQ/8+64];
  memset(seen,0,sizeof seen);
  Uvals = malloc((size_t)q*q*q*q*sizeof(int)); /* upper bound */
  nU=0;
  for(int a=0;a<q;a++) for(int b=0;b<q;b++) for(int c=0;c<q;c++){
    if(!is_cubic_noroot(a,b,c)) continue;
    long best=-1;
    /* quotient only by translations x -> x + kp: a monic cubic cannot be rescaled without
       changing N_U; every cubic without a root has a monic reparametrisation, and translations
       are the residual equivalence among monic cubics. */
    for(int kp=0;kp<q;kp++){
      int A2=A(M(3%p,kp), a);
      int B2=A(A(M(3%p,M(kp,kp)), M(2%p,M(a,kp))), b);
      int C2=A(A(A(M(M(kp,kp),kp), M(a,M(kp,kp))), M(b,kp)), c);
      long ky=key3(A2,B2,C2); if(best<0 || ky<best) best=ky;
    }
    int A2=(int)(best/((long)q*q)), B2=(int)((best/q)%q), C2=(int)(best%q);
    if(!seen[best]){ seen[best]=1;
      int *row = Uvals + (size_t)nU*q;
      for(int x=0;x<q;x++) row[x]=A(A(A(M(x,M(x,x)),M(A2,M(x,x))),M(B2,x)),C2);
      nU++;
    }
  }
  printf("# indep: q=%d nU=%d\n", q, nU);
}
static int find_irred_quad(void){
  for(int a=0;a<q;a++) for(int b=1;b<q;b++){ int ok=1; for(int x=0;x<q;x++) if(A(A(M(x,x),M(a,x)),b)==0){ ok=0; break; } if(ok) return a*q+b; }
  return -1;
}
static int find_irred_cubic(int *ca,int *cb){
  for(int a=0;a<q;a++) for(int b=1;b<q;b++){ int ok=1; for(int x=0;x<q;x++) if(A(A(M(x,M(x,x)),M(a,M(x,x))),b)==0){ ok=0; break; } if(ok){ *ca=a; *cb=b; return 1; } }
  return 0;
}
static int rank_rows(int (*V)[4], int n){ /* rows length 4: coefficient vectors in F^4; returns rank */
  int m[6][4]; for(int i=0;i<n;i++) for(int j=0;j<4;j++) m[i][j]=V[i][j];
  int r=0;
  for(int c=0;c<4 && r<n;c++){
    int piv=-1; for(int i=r;i<n;i++) if(m[i][c]){ piv=i; break; }
    if(piv<0) continue;
    for(int j=0;j<4;j++){ int t=m[r][j]; m[r][j]=m[piv][j]; m[piv][j]=t; }
    int iv=inv_[m[r][c]];
    for(int i=0;i<n;i++) if(i!=r && m[i][c]){ int f=M(m[i][c],iv); for(int j=0;j<4;j++) m[i][j]=A(m[i][j], neg_[M(f,m[r][j])]); }
    r++;
  }
  return r;
}

typedef struct { uint64_t h; long x; int shifts, ty, dq; short vec[64]; int vlen; } Rec;
static Rec *recs=NULL; static long nrecs=0, caprecs=0;
static uint64_t fnv(const int *v, int n){ uint64_t h=1469598103934665603ULL; for(int i=0;i<n;i++){ h ^= (uint64_t)(v[i]+1000003); h *= 1099511628211ULL; } return h; }
static void canonW(const int *W, int *per, uint64_t *h, int *out){
  int n=q-1; int first=1; static int best[MAXQ], cur[MAXQ];
  *per=n;
  for(int a=1;a<n;a++){ int same=1; for(int i=0;i<n && same;i++) if(W[exp_[(i+a)%n]]!=W[exp_[i]]) same=0; if(same){ *per=a; break; } }
  int pj=1;
  for(int j=0;j<k;j++, pj=(pj*p)%n){
    for(int a=0;a<n;a++){ int c=0;
      for(int i=0;i<n;i++){ cur[i]=W[exp_[(int)(((long)pj*i+a)%n)]]; if(!first && c==0){ if(cur[i]<best[i]) c=-1; else if(cur[i]>best[i]){ c=1; break; } } }
      if(first||c<0){ memcpy(best,cur,sizeof(int)*n); first=0; }
    }
  }
  *h=fnv(best,n);
  if(out) for(int i=0;i<n;i++) out[i]=best[i];
}
static void addrec(uint64_t h, long x, int shifts, int ty, int dq, const int *vec, int vlen){
  if(nrecs==caprecs){ caprecs=caprecs?caprecs*2:1024; recs=realloc(recs,caprecs*sizeof(Rec)); }
  Rec r; r.h=h; r.x=x; r.shifts=shifts; r.ty=ty; r.dq=dq; r.vlen=vlen>
64?64:vlen;
  for(int i=0;i<r.vlen;i++) r.vec[i]=(short)vec[i]; recs[nrecs++]=r;
}
static int cmp_rec(const void*a,const void*b){
  const Rec *x=a,*y=b; int n=x->vlen<y->vlen?x->vlen:y->vlen;
  for(int i=0;i<n;i++){ if(x->vec[i]!=y->vec[i]) return x->vec[i]-y->vec[i]; }
  if(x->vlen!=y->vlen) return x->vlen-y->vlen;
  if(x->ty!=y->ty) return x->ty-y->ty; return 0;
}
static int cmp_hash(const void*a,const void*b){
  const Rec *x=a,*y=b; if(x->h<y->h) return -1; if(x->h>y->h) return 1; return cmp_rec(a,b);
}
static void report_classes(void){
  qsort(recs,nrecs,sizeof(Rec),cmp_rec);
  int ncl=0; long collisions=0, samevec_diffhash=0;
  for(long i=0;i<nrecs;){
    long j=i; int cnt[6]={0,0,0,0,0,0}; int dmask=0;
    while(j<nrecs && recs[j].vlen==recs[i].vlen && memcmp(recs[j].vec,recs[i].vec,sizeof(short)*recs[i].vlen)==0){
      if(recs[j].h!=recs[i].h) samevec_diffhash++;
      cnt[recs[j].ty]++; if(recs[j].dq>=1 && recs[j].dq<31) dmask |= (1<<recs[j].dq); j++;
    }
    if(j<nrecs && recs[j].h==recs[i].h) collisions++;
    ncl++;
    char db[64]; int dp=0;
    for(int b=1;b<31;b++) if(dmask&(1<<b)) db[dp++]= '0'+b;
    db[dp]=0;
    printf("EXACT_CLASS x=%ld shifts=%d Dq=%s T1=%d T2=%d T3=%d T4=%d T5=%d size=%ld\n", recs[i].x, recs[i].shifts, db, cnt[1],cnt[2],cnt[3],cnt[4],cnt[5], j-i);
    i=j;
  }
  qsort(recs,nrecs,sizeof(Rec),cmp_hash);
  for(long i=1;i<nrecs;i++){
    if(recs[i].h==recs[i-1].h && (recs[i].vlen!=recs[i-1].vlen || memcmp(recs[i].vec,recs[i-1].vec,sizeof(short)*recs[i].vlen)!=0)) collisions++;
    if(recs[i].h!=recs[i-1].h && recs[i].vlen==recs[i-1].vlen && memcmp(recs[i].vec,recs[i-1].vec,sizeof(short)*recs[i].vlen)==0) samevec_diffhash++;
  }
  printf("EXACT_NCLASSES %d\n", ncl);
  printf("HASH_COLLISIONS %ld\n", collisions);
  printf("SAME_VEC_DIFF_HASH %ld\n", samevec_diffhash);
}

static int mode_fullquad=0;
static int pass=1;
static void run_type(int ty){
  int c30=0,c21=0,c12=0,c03=0;
  if(ty==1){ c21=1; c12=1; }
  else if(ty==2){ int qq=find_irred_quad(); int qa=qq/q, qb=qq%q; c30=1; c21=qa; c12=qb; }
  else if(ty==3){ int ca,cb; find_irred_cubic(&ca,&cb); c30=1; c21=ca; c03=cb; }
  else if(ty==4){ c21=1; }
  else if(ty==5){ c30=1; }
  /* partials: row s: (3c30, 2c21, c12, 0), row r: (c21, 2c12, 3c03, 0) in basis s^2, sr, r^2 */
  int V[4][4]; memset(V,0,sizeof V);
  int P[2][4] = {{0,0,0,0},{0,0,0,0}};
  P[0][0]=M(3%p,c30); P[0][1]=M(2%p,c21); P[0][2]=c12;
  P[1][0]=c21; P[1][1]=M(2%p,c12); P[1][2]=M(3%p,c03);
  int nv=0;
  if(rank_rows(P,1)>0){ for(int j=0;j<4;j++) V[nv][j]=P[0][j]; nv++; }
  if(rank_rows(P,2)>nv){ for(int j=0;j<4;j++) V[nv][j]=P[1][j]; nv++; }
  int comp[3], nc=0;
  if(mode_fullquad){ nc=3; comp[0]=0; comp[1]=1; comp[2]=2; }
  else {
    for(int m=0;m<3;m++){ int W[5][4]; memset(W,0,sizeof W); for(int i=0;i<nv;i++) for(int j=0;j<4;j++) W[i][j]=V[i][j]; W[nv][m]=1;
      if(rank_rows(W,nv+1)>nv){ for(int j=0;j<4;j++) V[nv][j]=W[nv][j]; nv++; comp[nc++]=m; }
    }
  }
  long nf2=1; for(int i=0;i<nc;i++) nf2*=q;
  /* f3 table */
  int ftab[MAXQ*MAXQ];
  for(int s=0;s<q;s++) for(int r=0;r<q;r++)
    ftab[s*q+r]=A(A(M(c30,M(s,M(s,s))), M(c21,M(M(s,s),r))), A(M(c12,M(s,M(r,r))), M(c03,M(r,M(r,r)))));
  long cntf=0,cnt2=0,cnt1=0;
  int Rg[MAXQ], T32[MAXQ*MAXQ];
  for(long e=0;e<nf2;e++){
    int f2[3]={0,0,0}; long ee=e; for(int i=0;i<nc;i++){ f2[comp[i]]=ee%q; ee/=q; }
    for(int s=0;s<q;s++) for(int r=0;r<q;r++)
      T32[s*q+r]=A(ftab[s*q+r], A(A(M(f2[0],M(s,s)), M(f2[1],M(s,r))), M(f2[2],M(r,r))));
    for(int a=0;a<q;a++) for(int b=0;b<q;b++){
      memset(Rg,0,sizeof(int)*q);
      for(int s=0;s<q;s++){ int as_=M(a,s); const int*row=T32+s*q; for(int r=0;r<q;r++) Rg[A(A(row[r],as_),M(b,r))]++; }
      for(int d=0;d<q;d++){
        cntf++;
        int nd=neg_[d]; const int*sh=add_[nd];
        int v1=-1,v2=-1,bad=0;
        for(int i=0;i<nU && !bad;i++){
          const int*row=Uvals+(size_t)i*q; int N=0;
          for(int l=0;l<q;l++) N+=Rg[sh[row[l]]];
          if(N==v1) ; else if(N==v2) ; else if(v1<0) v1=N; else if(v2<0) v2=N; else bad=1;
        }
        if(bad) continue;
        if(v2<0){ cnt1++; continue; }
        cnt2++;
        {
          int lo=v1, hi=v2, t;
          if(lo>hi){ t=lo; lo=hi; hi=t; }
          int D=hi-lo, R0=Rg[nd];
          long num=(long)(q+1)*((long)(q-1)*hi + (long)q*(R0-(long)q*q));
          long x = (num % D == 0) ? num/D : -999999;
          int W[MAXQ], Wc[MAXQ];
          for(int u=1;u<q;u++){ W[u]=hi - q*Rg[sh[u]]; Wc[u]=D - W[u]; }
          int g=0; for(int u=1;u<q;u++){ int v=W[u]<0?-W[u]:W[u]; while(v){ int t=g%v; g=v; v=t; } }
          if(g>1) for(int u=1;u<q;u++) W[u]/=g;
          g=0; for(int u=1;u<q;u++){ int v=Wc[u]<0?-Wc[u]:Wc[u]; while(v){ int t=g%v; g=v; v=t; } }
          if(g>1) for(int u=1;u<q;u++) Wc[u]/=g;
          int per, perc; uint64_t h1,h2;
          int vecW[64];
          if(pass==1){ canonW(W,&per,&h1,vecW); addrec(h1, x, per, ty, D/q, vecW, q-1); }
          else { canonW(Wc,&perc,&h2,vecW); addrec(h2, q*q-1-x, perc, ty, D/q, vecW, q-1); }
        }
      }
    }
  }
  printf("INDEP_TOTAL type %d tested=%ld two=%ld one=%ld\n", ty, cntf, cnt2, cnt1);
}
int main(int argc,char**argv){
  if(argc<3){ fprintf(stderr,"usage: %s p k [fullquad]\n",argv[0]); return 1; }
  pass = (argc>3) ? atoi(argv[3]) : 1;
  p=atoi(argv[1]); k=atoi(argv[2]); q=1; for(int i=0;i<k;i++) q*=p;
  mode_fullquad = (argc>3 && strcmp(argv[3],"fullquad")==0);
  if(q>MAXQ-1){ fprintf(stderr,"q too large\n"); return 1; }
  build_field();
  build_U();
  for(int ty=1;ty<=5;ty++) run_type(ty);
  report_classes();
  return 0;
}

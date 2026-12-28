// indep_fp32.c -- reads the cls.c T lines for q=32 (types 1-3 file and types 4-5 file),
// reconstructs each polynomial, recomputes R and the exact canonical weight vectors for the direct
// and the complement orientation (primitive integers, exact tuples), and checks that every cls.c
// h1 and h2 fingerprint maps to exactly one exact vector and that distinct fingerprints map to
// distinct vectors (no collisions).  The fingerprint->parameter pairing itself is not computed
// here: it follows from the common fingerprints and the parameters printed by indep_exact32.c.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#define MAXQ 64
static int p=2,k=5,q=32;
static int add_[MAXQ][MAXQ], mul_[MAXQ][MAXQ], neg_[MAXQ], inv_[MAXQ], exp_[MAXQ];
static int A(int a,int b){ return add_[a][b]; }
static int M(int a,int b){ return mul_[a][b]; }
static int sg(int a,int b){ return add_[a][neg_[b]]; }
static int is_irred_mod(const int *mod){ /* for p=2,k=5 only: x^{2^5}=x and x^{2^1}!=x */
  int r[8]; int cur[8]={1,0,0,0,0,0,0,0}; int base[8]={0,1,0,0,0,0,0,0};
  /* x^{32}: square base 5 times modulo f; check x^{2}=x? */
  int x2[8]; { int b[8]={0,1,0,0,0,0,0,0}; int t[12]={0}; for(int i=0;i<k;i++) for(int j=0;j<k;j++) t[i+j]^=b[i]&b[j]; for(int d=2*k-2;d>=k;d--) if(t[d]) for(int i=0;i<k;i++) t[d-k+i]^=mod[i]; for(int i=0;i<k;i++) x2[i]=t[i]; }
  int x[8]={0,1,0,0,0,0,0,0};
  { int same=1; for(int i=0;i<k;i++) if(x2[i]!=x[i]) same=0; if(same) return 0; }
  int b[8]={0,1,0,0,0,0,0,0};
  for(int e=0;e<5;e++){ int t[12]={0}; for(int i=0;i<k;i++) for(int j=0;j<k;j++) t[i+j]^=b[i]&b[j]; for(int d=2*k-2;d>=k;d--) if(t[d]) for(int i=0;i<k;i++) t[d-k+i]^=mod[i]; for(int i=0;i<k;i++) b[i]=t[i]; }
  for(int i=0;i<k;i++) if(b[i]!=x[i]) return 0;
  return 1;
}
static void build(void){
  int mod[16]={0},found=0;
  for(int code=1; code<q && !found; code++){ int t=code; for(int i=0;i<k;i++){ mod[i]=t%p; t/=p; } if(mod[0]==0) continue; if(is_irred_mod(mod)) found=1; }
  for(int i=0;i<q;i++) for(int j=0;j<q;j++){ int a=i,b=j,s=0,m=1; for(int c=0;c<k;c++){ s+=((a%p+b%p)%p)*m; a/=p; b/=p; m*=p; } add_[i][j]=s; }
  for(int i=0;i<q;i++) for(int j=0;j<q;j++){
    int a[16],b[16]; int ta=i,tb=j; for(int c=0;c<k;c++){ a[c]=ta%p; ta/=p; b[c]=tb%p; tb/=p; }
    int t[32]={0}; for(int x=0;x<k;x++) if(a[x]) for(int y=0;y<k;y++) if(b[y]) t[x+y]=(t[x+y]+a[x]*b[y])%p;
    for(int d=2*k-2; d>=k; d--) if(t[d]){ int c=t[d]; for(int x=0;x<k;x++) t[d-k+x]=(t[d-k+x]-c*mod[x])%p; }
    int r=0; for(int x=k-1;x>=0;x--){ int v=t[x]%p; if(v<0) v+=p; r=r*p+v; } mul_[i][j]=r;
  }
  for(int i=0;i<q;i++) for(int t=0;t<q;t++) if(add_[i][t]==0) neg_[i]=t;
  for(int i=0;i<q;i++) for(int t=0;t<q;t++) if(mul_[i][t]==1) inv_[i]=t;
  int gfound=0;
  for(int g=1;g<q && !gfound;g++){ int seen[MAXQ]={0},x=1,n=0,ok=1; do{ if(seen[x]){ok=0;break;} seen[x]=1; exp_[n++]=x; x=M(x,g);}while(x!=1); if(ok&&n==q-1) gfound=1; }
}
static void canon(const int *W, int *out){ /* lexicographically least under u->g^a u^{p^j} */
  static int best[MAXQ], cur[MAXQ]; int n=q-1, first=1; int pj=1;
  for(int j=0;j<k;j++, pj=(pj*p)%n) for(int a=0;a<n;a++){ int c=0;
    for(int i=0;i<n;i++){ cur[i]=W[exp_[(int)(((long)pj*i+a)%n)]]; if(!first&&c==0){ if(cur[i]<best[i]) c=-1; else if(cur[i]>best[i]){ c=1; break; } } }
    if(first||c<0){ memcpy(best,cur,sizeof(int)*n); first=0; }
  }
  for(int i=0;i<n;i++) out[i]=best[i];
}
typedef struct { uint64_t fp; int x; int ty; int vec[64]; int count; } Ent;
static Ent e1[64], e2[64]; static int n1=0,n2=0; static int coll1=0, coll2=0, same1=0, same2=0;
static void addent(Ent *E, int *n, uint64_t fp, int x, int ty, int *vec, int *coll, int *same){
  for(int i=0;i<*n;i++){ if(E[i].fp==fp){ if(memcmp(E[i].vec,vec,sizeof(int)*(q-1))!=0) (*coll)++; E[i].count++; return; } }
  for(int i=0;i<*n;i++){ if(memcmp(E[i].vec,vec,sizeof(int)*(q-1))==0 && E[i].fp!=fp) (*same)++; }
  E[*n].fp=fp; E[*n].x=x; E[*n].ty=ty; memcpy(E[*n].vec,vec,sizeof(int)*(q-1)); E[*n].count=1; (*n)++;
}
static int qa=0,qb=0,ca=0,cb=0;
static int fval(int ty,int f2_0,int f2_1,int f2_2,int a,int b,int s,int r){
  int s2=M(s,s), r2=M(r,r), s3=M(s2,s), r3=M(r2,r), f3;
  if(ty==1) f3=A(M(s2,r),M(s,r2));
  else if(ty==2) f3=A(s3,A(M(qa,M(s2,r)),M(qb,M(s,r2))));
  else if(ty==3) f3=A(s3,A(M(ca,M(s2,r)),M(cb,r3)));
  else if(ty==4) f3=M(s2,r);
  else f3=s3;
  int x=A(f3,A(A(M(f2_0,s2),M(f2_1,M(s,r))),M(f2_2,r2)));
  return A(x,A(M(a,s),M(b,r)));
}
static void process(const char *fn){
  FILE *f=fopen(fn,"r"); if(!f){ perror(fn); exit(1); }
  char line[1024];
  while(fgets(line,sizeof line,f)){
    if(strncmp(line,"# type 2: f3 =",14)==0){ sscanf(strstr(line,"f3 ="),"f3 = 1 s^3 + %d s^2 r + %d s r^2 + 0 r^3",&qa,&qb); }
    if(strncmp(line,"# type 3: f3 =",14)==0){ sscanf(strstr(line,"f3 ="),"f3 = 1 s^3 + %d s^2 r + 0 s r^2 + %d r^3",&ca,&cb); }
    if(strncmp(line,"T ",2)!=0) continue;
    int ty, f0,f1,f2, a,b,d, v1,n1_,v2,n2_, R0, per, okw; unsigned long long h1,h2;
    if(sscanf(line,"T %d | %d %d %d | %d %d %d | %d %d %d %d | %d | %llx %llx %d %d",&ty,&f0,&f1,&f2,&a,&b,&d,&v1,&n1_,&v2,&n2_,&R0,&h1,&h2,&per,&okw)!=16){ fprintf(stderr,"bad line: %s\n",line); continue; }
    int Rg[MAXQ]={0}, R[MAXQ]={0};
    for(int s=0;s<q;s++) for(int r=0;r<q;r++) Rg[fval(ty,f0,f1,f2,a,b,s,r)]++;
    for(int u=0;u<q;u++) R[u]=Rg[A(u,neg_[d])];
    int D=v2-v1;
    int W[MAXQ], Wc[MAXQ], cw[MAXQ], cwc[MAXQ];
    for(int u=1;u<q;u++){ W[u]=v2-q*R[u]; Wc[u]=D-W[u]; }
    canon(W,cw); canon(Wc,cwc);
    addent(e1,&n1,h1,0,ty,cw,&coll1,&same1);   /* x filled later */
    addent(e2,&n2,h2,0,ty,cwc,&coll2,&same2);
    e1[n1-1].x = 0;
  }
  fclose(f);
}
int main(int argc,char**argv){
  build();
  for(int i=1;i<argc;i++) process(argv[i]);
  printf("FP32 h1: distinct fingerprints=%d col=%d samevec_diffhash=%d total=%d\n",n1,coll1,same1,0);
  for(int i=0;i<n1;i++) printf("  h1 fp=%016llx count=%d\n",(unsigned long long)e1[i].fp,e1[i].count);
  printf("FP32 h2: distinct fingerprints=%d col=%d samevec_diffhash=%d\n",n2,coll2,same2);
  for(int i=0;i<n2;i++) printf("  h2 fp=%016llx count=%d\n",(unsigned long long)e2[i].fp,e2[i].count);
  int cross=0, crossn=0;
  for(int i=0;i<n2;i++) for(int j=0;j<n1;j++) if(e2[i].fp==e1[j].fp){ crossn++; if(memcmp(e2[i].vec,e1[j].vec,sizeof(int)*(q-1))!=0) cross++; }
  printf("FP32 cross-orientation common fingerprints=%d vector-mismatch=%d\n", crossn, cross);
  printf("FP32_OK %d\n", (coll1==0 && coll2==0 && same1==0 && same2==0 && cross==0) ? 1 : 0);
  return 0;
}

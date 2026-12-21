/* hyp: exhaustive hyperplane test of a product span over F2.
 * Input: a valid scheme of length r for <3,2,m> (text "A B [C]"), its product span R (dim r) and
 * path space V (dim k = r - 3m).  For every nonzero phi in V* (2^k - 1 of them) decide whether the
 * hyperplane H = Pi^{-1}(ker phi) of R (it contains tau(E)) is spanned by the rank-one tensors in H,
 * i.e. whether R contains a scheme of length r-1 with path space ker phi.
 * Criterion: G_A = A (x) Y_A are the rank-one groups (Y_A = {B : z(A,B) in V}), K = relations among
 * their generators.  With Act = {A : phi|G_A != 0} and psi: K -> F2^Act, k -> (phi(k_A))_A,
 * H is spanned  <=>  rank psi = |Act| - 1.   (Sum of G_A cap ker phi has dim N - |Act| - dim ker psi.)
 * usage: hyp m file [lo hi]   (phi range [lo,hi) for splitting; default all).  Prints hits. */
#include <stdio.h>
#include <stdlib.h>
#include "common.h"
#define MW 8                       /* mask words: up to 512 generators */
typedef struct { uint64_t w[MW]; } mask;
static int R, K;                   /* r, dim V */
static vec Zb[64]; static uint32_t Zm[64]; static int Zh[64]; /* echelon of V with coords */
static vec ech[W*64]; static uint32_t echm[W*64]; static int echhas[W*64];
static int coords(vec v,int *ok){ uint32_t c=0; for(;;){ int h=vtop(&v); if(h<0) break; if(!echhas[h]){ *ok=0; return 0;} vxor(&v,&ech[h]); c^=echm[h]; } *ok=1; return c; }
static vec reduceV(vec v){ for(int b=W*64-1;b>=0;b--) if(echhas[b] && vget(&v,b)) vxor(&v,&ech[b]); return v; }
static int NG; static int gA[512]; static uint64_t gB[512]; static uint32_t gam[512];
static int NK; static int ne; static int eK[8192], eA[8192]; static uint32_t eG[8192];
int main(int argc,char**argv){
  M=atoi(argv[1]); FILE*f=fopen(argv[2],"r"); char line[512]; int tA[256]; uint64_t tB[256]; R=0;
  while(fgets(line,sizeof line,f)){ if(line[0]=='#') continue; int A; unsigned long long B; if(sscanf(line,"%d %llu",&A,&B)==2){ tA[R]=A; tB[R]=B; R++; } }
  fclose(f);
  /* V basis */
  K=0; for(int t=0;t<R;t++){ vec z; pathvec(tA[t],tB[t],&z); vec v=z; uint32_t c=0;
    for(;;){ int h=vtop(&v); if(h<0) break; if(!echhas[h]){ echhas[h]=1; ech[h]=v; echm[h]=c^(1u<<K); K++; break;} vxor(&v,&ech[h]); c^=echm[h]; } }
  /* note: echm[h] are coords w.r.t. the chosen basis vectors (the independent z's in order) */
  vec X[256]; for(int t=0;t<R;t++) prodvec(tA[t],tB[t],&X[t]);
  int rx=rankv(X,R); fprintf(stderr,"r=%d rankX=%d dimV=%d  span cap tau = %d (need %d)\n",R,rx,K,rx-K,3*M);
  if(rx!=R || rx-K!=3*M){ fprintf(stderr,"not a valid independent scheme\n"); return 1; }
  /* groups */
  NG=0; int gstart[64],gend[64];
  for(int A=1;A<64;A++){ gstart[A]=NG; int n=2*M; vec piv[W*64]; uint64_t pm[W*64]; int ph[W*64]={0};
    for(int b=0;b<n;b++){ vec z; pathvec(A,1ULL<<b,&z); vec v=reduceV(z); uint64_t c=1ULL<<b;
      for(;;){ int h=vtop(&v); if(h<0){ /* kernel element */ int ok; vec zz; pathvec(A,c,&zz); uint32_t g=coords(zz,&ok); if(!ok){fprintf(stderr,"coord fail\n");return 1;}
            gA[NG]=A; gB[NG]=c; gam[NG]=g; NG++; break; }
        if(!ph[h]){ ph[h]=1; piv[h]=v; pm[h]=c; break;} vxor(&v,&piv[h]); c^=pm[h]; } }
    gend[A]=NG; }
  fprintf(stderr,"generators N=%d\n",NG); if(NG>512){ fprintf(stderr,"too many\n"); return 1; }
  /* relations */
  { static vec piv[W*64]; static mask pm[W*64]; static int ph[W*64]; NK=0; ne=0; int span=0;
    for(int g=0;g<NG;g++){ vec v; prodvec(gA[g],gB[g],&v); mask c; memset(&c,0,sizeof c); c.w[g>>6]|=1ULL<<(g&63);
      for(;;){ int h=vtop(&v); if(h<0){ /* relation c */
            for(int A=1;A<64;A++){ uint32_t G=0; for(int q=gstart[A];q<gend[A];q++) if(c.w[q>>6]>>(q&63)&1) G^=gam[q]; if(G){ eK[ne]=NK; eA[ne]=A; eG[ne]=G; ne++; } }
            NK++; break; }
        if(!ph[h]){ ph[h]=1; piv[h]=v; pm[h]=c; span++; break;} vxor(&v,&piv[h]); for(int k=0;k<MW;k++) c.w[k]^=pm[h].w[k]; } }
    fprintf(stderr,"span of rank-ones = %d (must be r), relations NK=%d entries=%d\n",span,NK,ne);
    if(span!=R) return 1; }
  if(argc>3 && !strcmp(argv[3],"dump")){ /* block data: every phi with |Act| <= amax */
    int amax=atoi(argv[4]); uint64_t rows[4096]; printf("N %d NK %d k %d\n",NG,NK,K);
    for(uint64_t ph=1; ph<(1ULL<<K); ph++){ uint32_t p=(uint32_t)ph; uint64_t act=0;
      int a=0; for(int g=0;g<NG;g++) if(__builtin_parity(p&gam[g]) && !(act>>gA[g]&1)){ act|=1ULL<<gA[g]; if(++a>amax) break; }
      if(a>amax) continue;
      memset(rows,0,sizeof(uint64_t)*NK);
      for(int q=0;q<ne;q++) if(__builtin_parity(p&eG[q])) rows[eK[q]]|=1ULL<<eA[q];
      uint64_t pv[64]={0}; int rk=0;
      for(int k=0;k<NK;k++){ uint64_t x=rows[k]; while(x){ int h=63-__builtin_clzll(x); if(!pv[h]){ pv[h]=x; rk++; break;} x^=pv[h]; } }
      printf("%u %llx %d",p,(unsigned long long)act,rk); for(int h=63;h>=0;h--) if(pv[h]) printf(" %llx",(unsigned long long)pv[h]); printf("\n"); }
    return 0; }
  if(argc>3 && !strcmp(argv[3],"dump2")){ /* codim-2 block data: ordered pairs (phi1,phi2) != (0,0) with
       sum_A c_A <= cmax, c_A = dim of the image of G_A under (phi1,phi2).  Output per entry:
       phi1 phi2 C nlab {A code}... rank {row as two 64-bit words}...  code: image of G_A as a subspace of
       F2^2 = bitmask of the nonzero vectors it contains (1=(1,0),2=(0,1),4=(1,1)).  Row bit 2A+j. */
    int cmax=atoi(argv[4]); printf("N %d NK %d k %d\n",NG,NK,K);
    /* both phi1 and phi2 must activate at most cmax groups (C >= |Act(phi_j)|): list them first */
    static uint32_t L[1<<20]; int nL=0; L[nL++]=0;
    for(uint64_t ph=1; ph<(1ULL<<K); ph++){ uint32_t p=(uint32_t)ph; uint64_t act=0; int a=0;
      for(int g=0;g<NG;g++) if(__builtin_parity(p&gam[g]) && !(act>>gA[g]&1)){ act|=1ULL<<gA[g]; if(++a>cmax) break; }
      if(a<=cmax){ if(nL>=(1<<20)){ fprintf(stderr,"L overflow\n"); return 1; } L[nL++]=p; } }
    fprintf(stderr,"dump2: %d functionals with |Act| <= %d\n",nL-1,cmax);
    for(int i1=0;i1<nL;i1++) for(int i2=0;i2<nL;i2++){ uint64_t p1=L[i1], p2=L[i2]; if(!p1&&!p2) continue;
      int img[64]={0}; int C=0; int over=0;
      for(int g=0;g<NG;g++){ int v=__builtin_parity((uint32_t)p1&gam[g]) | __builtin_parity((uint32_t)p2&gam[g])<<1; if(!v) continue;
        int A=gA[g]; int old=img[A]; int nw=old; /* add vector v (1,2,3) to span */
        int bit = v==1?1:(v==2?2:4);
        if(!(old&bit)){ if(old==0) nw=bit; else nw=7; }
        if(nw!=old){ int co=old==0?0:(old==7?2:1), cn=nw==7?2:1; C+=cn-co; img[A]=nw; if(C>cmax){ over=1; break; } } }
      if(over) continue;
      /* rows of psi': for each relation k, bits 2A+j = phi_j(k_A) */
      uint64_t R0[512],R1[512]; memset(R0,0,8*NK); memset(R1,0,8*NK);
      for(int q=0;q<ne;q++){ int b0=__builtin_parity((uint32_t)p1&eG[q]), b1=__builtin_parity((uint32_t)p2&eG[q]); int A=eA[q];
        int pos0=2*A, pos1=2*A+1;
        if(b0){ if(pos0<64) R0[eK[q]]^=1ULL<<pos0; else R1[eK[q]]^=1ULL<<(pos0-64); }
        if(b1){ if(pos1<64) R0[eK[q]]^=1ULL<<pos1; else R1[eK[q]]^=1ULL<<(pos1-64); } }
      /* reduce rows (128-bit) */
      uint64_t P0[128],P1[128]; int has[128]={0}; int rk=0;
      for(int k=0;k<NK;k++){ uint64_t x0=R0[k],x1=R1[k]; for(;;){ int h = x1? 64+63-__builtin_clzll(x1) : (x0? 63-__builtin_clzll(x0) : -1); if(h<0) break;
          if(!has[h]){ has[h]=1; P0[h]=x0; P1[h]=x1; rk++; break;} x0^=P0[h]; x1^=P1[h]; } }
      int nl=0; for(int A=1;A<64;A++) if(img[A]) nl++;
      printf("%llu %llu %d %d",(unsigned long long)p1,(unsigned long long)p2,C,nl);
      for(int A=1;A<64;A++) if(img[A]) printf(" %d %d",A,img[A]);
      printf(" %d",rk); for(int h=127;h>=0;h--) if(has[h]) printf(" %llx %llx",(unsigned long long)P0[h],(unsigned long long)P1[h]); printf("\n"); }
    return 0; }
  if(argc>3 && !strcmp(argv[3],"codim2")){ /* fixed phi: is ker phi cap ker psi spanned for some psi? */
    uint32_t p1=(uint32_t)strtoull(argv[4],0,10); long h2=0; int cmax=NK+2;
    for(uint64_t q=1;q<(1ULL<<K);q++){ uint32_t p2=(uint32_t)q; if(p2==p1) continue;
      int img[64]={0}; int C=0, over=0, u=0;
      for(int g=0;g<NG;g++){ int v=__builtin_parity(p1&gam[g]) | __builtin_parity(p2&gam[g])<<1; if(!v) continue;
        int A=gA[g]; int old=img[A]; int bit=v==1?1:(v==2?2:4); int nw=old;
        if(!(old&bit)) nw = old==0 ? bit : 7;
        if(nw!=old){ C += (nw==7?2:1) - (old==0?0:(old==7?2:1)); img[A]=nw; if(C>cmax){ over=1; break; } } }
      if(over) continue;
      for(int A=1;A<64;A++) u|=img[A]; if(u==0||u==1||u==2||u==4) continue;
      uint64_t R0[512],R1[512]; memset(R0,0,8*NK); memset(R1,0,8*NK);
      for(int qq=0;qq<ne;qq++){ int b0=__builtin_parity(p1&eG[qq]), b1=__builtin_parity(p2&eG[qq]); int A=eA[qq];
        if(b0){ int pos=2*A; if(pos<64) R0[eK[qq]]^=1ULL<<pos; else R1[eK[qq]]^=1ULL<<(pos-64); }
        if(b1){ int pos=2*A+1; if(pos<64) R0[eK[qq]]^=1ULL<<pos; else R1[eK[qq]]^=1ULL<<(pos-64); } }
      uint64_t P0[128],P1[128]; int has[128]={0}; int rk=0;
      for(int k=0;k<NK;k++){ uint64_t x0=R0[k],x1=R1[k]; for(;;){ int h = x1? 64+63-__builtin_clzll(x1) : (x0? 63-__builtin_clzll(x0) : -1); if(h<0) break;
          if(!has[h]){ has[h]=1; P0[h]=x0; P1[h]=x1; rk++; break;} x0^=P0[h]; x1^=P1[h]; } }
      if(rk==C-2){ h2++; if(h2<=5) printf("HIT2 phi=%u psi=%u\n",p1,p2); } }
    printf("# codim2 phi=%u hits=%ld\n",p1,h2); return 0; }
  uint64_t lo=1, hi=1ULL<<K; if(argc>4){ lo=strtoull(argv[3],0,10); hi=strtoull(argv[4],0,10); if(lo==0) lo=1; }
  long hits=0; uint64_t rows[4096];
  for(uint64_t ph=lo; ph<hi; ph++){ uint32_t p=(uint32_t)ph; uint64_t act=0; int a=0;
    for(int g=0;g<NG;g++) if(__builtin_parity(p&gam[g]) && !(act>>gA[g]&1)){ act|=1ULL<<gA[g]; if(++a>NK+1) break; }
    if(a-1>NK) continue;
    memset(rows,0,sizeof(uint64_t)*NK);
    for(int q=0;q<ne;q++) if(__builtin_parity(p&eG[q])) rows[eK[q]]|=1ULL<<eA[q];
    /* rank of rows (63-bit) */
    uint64_t pv[64]={0}; int rk=0;
    for(int k=0;k<NK && rk<a-1;k++){ uint64_t x=rows[k]; while(x){ int h=63-__builtin_clzll(x); if(!pv[h]){ pv[h]=x; rk++; break;} x^=pv[h]; } }
    if(rk==a-1){ hits++; if(hits<=20) printf("HIT phi=%u act=%d\n",p,a); }
  }
  printf("# m=%d r=%d k=%d range [%llu,%llu) hits=%ld\n",M,R,K,(unsigned long long)lo,(unsigned long long)hi,hits);
  return 0;
}

/* ls: local search on lists of r rank-one products for <3,2,m> over F2.
 * Error e = 3m - (rank X - rank Z) (number of output dimensions not reached).
 * Moves: flip one bit of A_t or B_t; replace a term by a random one; add another term's factor.
 * Annealing at temperature T with restarts to the best state.  Writes a list with e = 0 as text.
 * usage: ls m r seed seconds T [start.txt]   (start: lines "A B" in decimal; extra/missing terms random) */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <time.h>
#include "common.h"
static uint64_t s[2];
static inline uint64_t rnd(void){ uint64_t s1=s[0]; const uint64_t s0=s[1]; s[0]=s0; s1^=s1<<23; s[1]=s1^s0^(s1>>17)^(s0>>26); return s[1]+s0; }
static int R; static int Aa[128]; static uint64_t Bb[128]; static vec X[128],Z[128];
static uint64_t BMASK;
static int err(void){ return 3*M-(rankv(X,R)-rankv(Z,R)); }
static void setterm(int t,int A,uint64_t B){ Aa[t]=A; Bb[t]=B; prodvec(A,B,&X[t]); pathvec(A,B,&Z[t]); }
static void randterm(int t){ int A; uint64_t B; do A=rnd()&63; while(!A); do B=rnd()&BMASK; while(!B); setterm(t,A,B); }
int main(int argc,char**argv){
  M=atoi(argv[1]); R=atoi(argv[2]); s[0]=atoll(argv[3])*0x9E3779B97F4A7C15ULL+1; s[1]=0x1234567ULL^s[0]; for(int i=0;i<20;i++) rnd();
  double secs=atof(argv[4]), T=atof(argv[5]); BMASK=(1ULL<<(2*M))-1;
  int n0=0;
  if(argc>6){ FILE*f=fopen(argv[6],"r"); int A; unsigned long long B; while(n0<R && fscanf(f,"%d %llu",&A,&B)==2){ setterm(n0,A,B); n0++; } fclose(f); }
  for(int t=n0;t<R;t++) randterm(t);
  int e=err(), best=e; int bA[128]; uint64_t bB[128]; memcpy(bA,Aa,sizeof Aa); memcpy(bB,Bb,sizeof Bb);
  fprintf(stderr,"start e=%d\n",e);
  clock_t c0=clock(); long it=0, lastimp=0;
  while(1){
    if((it&1023)==0 && (double)(clock()-c0)/CLOCKS_PER_SEC>secs) break;
    it++;
    int t=rnd()%R; int oA=Aa[t]; uint64_t oB=Bb[t]; int nA=oA; uint64_t nB=oB;
    int mv=rnd()%16;
    if(mv<3) nA^=1<<(rnd()%6);
    else if(mv<13) nB^=1ULL<<(rnd()%(2*M));
    else if(mv<14){ int u=rnd()%R; nA^=Aa[u]; }
    else if(mv<15){ int u=rnd()%R; nB^=Bb[u]; }
    else { nA=rnd()&63; nB=rnd()&BMASK; }
    if(!nA||!nB) continue;
    setterm(t,nA,nB);
    int ne=err(); int d=ne-e;
    if(d<=0 || (T>0 && (double)(rnd()>>11)/9007199254740992.0 < exp(-d/T))){ e=ne;
      if(e<best){ best=e; lastimp=it; memcpy(bA,Aa,sizeof Aa); memcpy(bB,Bb,sizeof Bb); fprintf(stderr,"it %ld e=%d\n",it,e); if(e==0) break; } }
    else setterm(t,oA,oB);
    if(it-lastimp>2000000){ for(int u=0;u<R;u++) setterm(u,bA[u],bB[u]); e=best; lastimp=it; }
  }
  printf("# m=%d r=%d best_e=%d iters=%ld\n",M,R,best,it);
  for(int t=0;t<R;t++) printf("%d %llu\n",bA[t],(unsigned long long)bB[t]);
  return 0;
}

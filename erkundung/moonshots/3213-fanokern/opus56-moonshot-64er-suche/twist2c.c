/* twist2c: codimension-2 test for all twisted column block sums (see twistc.c for codimension 1).
 * For a pair (phi1,phi2) the subspace H = ker phi1 cap ker phi2 (codim 2, contains tau(E)) is spanned by
 * rank-one tensors iff rank psi' = sum_A c_A - 2, where c_A = dim I_A, I_A = (phi1,phi2)(G_A) in F2^2,
 * psi': K -> (+)_A F2^2, k -> (phi1(k_A),phi2(k_A)), and sum_A I_A = F2^2.  Relations lie inside blocks,
 * so I_A = sum_i I_A^(i) and Im psi' = sum_i Im_i after relabelling by the twists.
 * usage: twist2c perm.txt CMAX dump2_1 dump2_2 ...   (dump2 = output of "hyp m file dump2 CMAX") */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#define NG 1008
static int perm[NG][64];
typedef struct { int C, nl, rk; unsigned char lab[64], code[64]; uint64_t r0[16], r1[16]; unsigned long long p1,p2; } ent;
static int nb; static ent *E[16]; static int ne[16], maxr[16], order[16]; static long nodes=0, hits=0; static int choice[16][3];
static inline int cdim(int c){ return c==0?0:(c==7?2:1); }
static inline int cadd(int a,int b){ int u=a|b; return (u==1||u==2||u==4||u==0)?u:7; }
static void permrow(int g,uint64_t a0,uint64_t a1,uint64_t *b0,uint64_t *b1){ *b0=0;*b1=0;
  for(int pos=0;pos<128;pos++){ int bit = pos<64 ? (a0>>pos&1) : (a1>>(pos-64)&1); if(!bit) continue; int A=pos>>1, j=pos&1; int np=2*perm[g][A]+j; if(np<64) *b0|=1ULL<<np; else *b1|=1ULL<<(np-64); } }
static int addrow(uint64_t *P0,uint64_t *P1,unsigned char *has,int rk,uint64_t x0,uint64_t x1){
  for(;;){ int h = x1? 64+63-__builtin_clzll(x1) : (x0? 63-__builtin_clzll(x0) : -1); if(h<0) return rk; if(!has[h]){ has[h]=1; P0[h]=x0; P1[h]=x1; return rk+1; } x0^=P0[h]; x1^=P1[h]; } }
static void rec(int pos,unsigned char *code,int C,uint64_t *P0,uint64_t *P1,unsigned char *has,int rk){
  nodes++;
  if(pos==nb){ int u=0; for(int A=1;A<64;A++) u|=code[A]; int full = (u!=1&&u!=2&&u!=4&&u!=0);
    if(full && rk==C-2){ hits++; if(hits<=20){ printf("HIT"); for(int q=0;q<nb;q++) printf(" [b%d p=(%llu,%llu) g=%d]",choice[q][0],E[choice[q][0]][choice[q][1]].p1,E[choice[q][0]][choice[q][1]].p2,choice[q][2]); printf("\n"); } } return; }
  int i=order[pos]; int rem=0; for(int q=pos+1;q<nb;q++) rem+=maxr[order[q]];
  int gmax = pos==0?1:NG;
  for(int e=0;e<ne[i];e++){ ent *x=&E[i][e];
    for(int g=0;g<gmax;g++){
      unsigned char c2[64]; memcpy(c2,code,64); int C2=C;
      for(int q=0;q<x->nl;q++){ int A=perm[g][x->lab[q]]; int o=c2[A], n=cadd(o,x->code[q]); C2+=cdim(n)-cdim(o); c2[A]=n; }
      if(C2-2>rk+x->rk+rem) continue;
      uint64_t Q0[128],Q1[128]; unsigned char h2[128]; memcpy(Q0,P0,sizeof Q0); memcpy(Q1,P1,sizeof Q1); memcpy(h2,has,128); int rk2=rk;
      for(int j=0;j<x->rk;j++){ uint64_t b0,b1; permrow(g,x->r0[j],x->r1[j],&b0,&b1); rk2=addrow(Q0,Q1,h2,rk2,b0,b1); }
      if(C2-2>rk2+rem) continue;
      choice[pos][0]=i; choice[pos][1]=e; choice[pos][2]=g; rec(pos+1,c2,C2,Q0,Q1,h2,rk2); } }
}
int main(int argc,char**argv){
  FILE*f=fopen(argv[1],"r"); for(int g=0;g<NG;g++){ perm[g][0]=0; for(int A=1;A<64;A++) if(fscanf(f,"%d",&perm[g][A])!=1) return 1; } fclose(f);
  int CM=atoi(argv[2]); nb=argc-3;
  for(int b=0;b<nb;b++){ f=fopen(argv[3+b],"r"); static char line[1<<16]; int N,NK,k; if(!fgets(line,sizeof line,f)) return 1; sscanf(line,"N %d NK %d k %d",&N,&NK,&k);
    int cap=1024; E[b]=malloc(sizeof(ent)*cap); ne[b]=0; maxr[b]=0;
    while(fgets(line,sizeof line,f)){ ent x; memset(&x,0,sizeof x); char*p=line; int n;
      if(sscanf(p,"%llu %llu %d %d%n",&x.p1,&x.p2,&x.C,&x.nl,&n)<4) continue; p+=n;
      for(int q=0;q<x.nl;q++){ int A,c; sscanf(p,"%d %d%n",&A,&c,&n); p+=n; x.lab[q]=A; x.code[q]=c; }
      sscanf(p,"%d%n",&x.rk,&n); p+=n; if(x.rk>16){ fprintf(stderr,"rank too big\n"); return 1; }
      for(int j=0;j<x.rk;j++){ unsigned long long a,c; sscanf(p,"%llx %llx%n",&a,&c,&n); p+=n; x.r0[j]=a; x.r1[j]=c; }
      if(x.C>CM) continue;
      if(ne[b]==cap){ cap*=2; E[b]=realloc(E[b],sizeof(ent)*cap); } E[b][ne[b]++]=x; if(x.rk>maxr[b]) maxr[b]=x.rk; }
    fclose(f); fprintf(stderr,"block %d: %s NK=%d entries(C<=%d)=%d maxrank=%d\n",b,argv[3+b],NK,CM,ne[b],maxr[b]); }
  for(int b=0;b<nb;b++) order[b]=b;
  for(int a=0;a<nb;a++) for(int c=a+1;c<nb;c++) if(ne[order[c]]>ne[order[a]]){ int t=order[a]; order[a]=order[c]; order[c]=t; }
  unsigned char code[64]={0}; uint64_t P0[128]={0},P1[128]={0}; unsigned char has[128]={0};
  rec(0,code,0,P0,P1,has,0);
  printf("# CMAX=%d nodes=%ld hits=%ld\n",CM,nodes,hits); return 0;
}

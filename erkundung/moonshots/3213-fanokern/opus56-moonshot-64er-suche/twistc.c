/* twistc: C version of the search in twist.py (same criterion, same pruning).
 * usage: twistc perm.txt U blockdump1 blockdump2 ...   (blockdump = output of "hyp m file dump 64")
 * Searches all tuples (entry_i with |Act_i| <= U, twist g_i; g of the first block in the order = id)
 * with rank(sum g_i Im_i) = |U_i g_i Act_i| - 1.  Prints hits (block, phi, twist index) and counts. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#define NG 1008
static int perm[NG][64];
typedef struct { uint32_t phi; uint64_t act; int rk; uint64_t rows[64]; } ent;
static int nb; static ent *E[16]; static int ne[16]; static int NKb[16], maxr[16]; static int order[16];
static uint64_t *pmA[16]; static uint64_t *pmR[16]; /* [e*NG+g], rows [(e*NG+g)*maxrows + j] */
static int maxrows=64; static long nodes=0, hits=0; static FILE *hf=0; static int choice[16][3];
static inline uint64_t pmask(int g,uint64_t x){ uint64_t y=0; while(x){ int A=__builtin_ctzll(x); x&=x-1; y|=1ULL<<perm[g][A]; } return y; }
static int addrows(uint64_t *pv,int rk,const uint64_t *rows,int n){ for(int j=0;j<n;j++){ uint64_t x=rows[j]; while(x){ int h=63-__builtin_clzll(x); if(!pv[h]){ pv[h]=x; rk++; break;} x^=pv[h]; } } return rk; }
static void rec(int pos,uint64_t uni,uint64_t *pv,int rk){
  nodes++;
  if(pos==nb){ if(uni && rk==__builtin_popcountll(uni)-1){ hits++;
      if(hf){ for(int b=0;b<nb;b++) for(int q=0;q<nb;q++) if(choice[q][0]==b) fprintf(hf,"%u %d%c",E[b][choice[q][1]].phi,choice[q][2],b==nb-1?'\n':' '); } if(hits<=20){ printf("HIT"); for(int q=0;q<nb;q++) printf(" [b%d phi=%u g=%d]",choice[q][0],E[choice[q][0]][choice[q][1]].phi,choice[q][2]); printf("\n"); } } return; }
  int i=order[pos]; int rem=0; for(int q=pos+1;q<nb;q++) rem+=maxr[order[q]];
  int gmax = pos==0?1:NG;
  for(int e=0;e<ne[i];e++){ int lim=rk+rem+1+E[i][e].rk;
    int gm = (E[i][e].act && uni) ? gmax : 1;   /* twists matter only relative to earlier active blocks */
    for(int g=0;g<gm;g++){ uint64_t am=pmA[i][(long)e*NG+g]; uint64_t u2=uni|am; if(__builtin_popcountll(u2)>lim) continue;
      uint64_t pv2[64]; memcpy(pv2,pv,sizeof pv2); int rk2=addrows(pv2,rk,&pmR[i][((long)e*NG+g)*(maxr[i]?maxr[i]:1)],E[i][e].rk);
      if(__builtin_popcountll(u2)>rk2+rem+1) continue;
      choice[pos][0]=i; choice[pos][1]=e; choice[pos][2]=(pos==0?0:g); rec(pos+1,u2,pv2,rk2); } }
}
int main(int argc,char**argv){
  FILE*f=fopen(argv[1],"r"); for(int g=0;g<NG;g++){ perm[g][0]=0; for(int A=1;A<64;A++) if(fscanf(f,"%d",&perm[g][A])!=1) return 1; } fclose(f);
  int U=atoi(argv[2]); nb=argc-3;
  for(int b=0;b<nb;b++){ f=fopen(argv[3+b],"r"); char line[8192]; int N,NK,k; if(!fgets(line,sizeof line,f)) return 1; sscanf(line,"N %d NK %d k %d",&N,&NK,&k); NKb[b]=NK;
    int cap=1024; E[b]=malloc(sizeof(ent)*cap); ne[b]=0; maxr[b]=0;
    while(fgets(line,sizeof line,f)){ ent x; memset(&x,0,sizeof x); char*p=line; int n; unsigned long long a;
      if(sscanf(p,"%u %llx %d%n",&x.phi,&a,&x.rk,&n)<3) continue; p+=n; x.act=a;
      for(int j=0;j<x.rk;j++){ unsigned long long r; sscanf(p,"%llx%n",&r,&n); p+=n; x.rows[j]=r; }
      if(__builtin_popcountll(x.act)>U) continue;
      if(ne[b]==cap){ cap*=2; E[b]=realloc(E[b],sizeof(ent)*cap); } E[b][ne[b]++]=x; if(x.rk>maxr[b]) maxr[b]=x.rk; }
    fclose(f);
    if(getenv("ZERO")){ ent z; memset(&z,0,sizeof z); if(ne[b]==cap){ cap*=2; E[b]=realloc(E[b],sizeof(ent)*cap); } E[b][ne[b]++]=z; }
    pmA[b]=malloc(sizeof(uint64_t)*(long)ne[b]*NG); pmR[b]=malloc(sizeof(uint64_t)*(long)ne[b]*NG*(maxr[b]?maxr[b]:1));
    for(int e=0;e<ne[b];e++) for(int g=0;g<NG;g++){ pmA[b][(long)e*NG+g]=pmask(g,E[b][e].act); for(int j=0;j<E[b][e].rk;j++) pmR[b][((long)e*NG+g)*E[b][e].rk+j]=pmask(g,E[b][e].rows[j]); }
    fprintf(stderr,"block %d: %s NK=%d entries(|Act|<=%d)=%d maxrank=%d\n",b,argv[3+b],NK,U,ne[b],maxr[b]); }
  /* fix the pmR layout: stride per entry is its own rk; recompute with uniform stride maxr */
  for(int b=0;b<nb;b++){ int s=maxr[b]?maxr[b]:1; free(pmR[b]); pmR[b]=malloc(sizeof(uint64_t)*(long)ne[b]*NG*s);
    for(int e=0;e<ne[b];e++) for(int g=0;g<NG;g++) for(int j=0;j<E[b][e].rk;j++) pmR[b][((long)e*NG+g)*s+j]=pmask(g,E[b][e].rows[j]); }
  for(int b=0;b<nb;b++) order[b]=b;
  for(int a=0;a<nb;a++) for(int c=a+1;c<nb;c++) if(ne[order[c]]<ne[order[a]]){ int t=order[a]; order[a]=order[c]; order[c]=t; }
  if(getenv("HITS")) hf=fopen(getenv("HITS"),"w");
  uint64_t pv[64]={0}; rec(0,0,pv,0); if(hf) fclose(hf);
  printf("# U=%d nodes=%ld hits=%ld\n",U,nodes,hits); return 0;
}

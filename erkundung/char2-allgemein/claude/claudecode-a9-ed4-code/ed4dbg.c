/* ed4gen.c -- generate solutions of the system ED4 (chatgpt-a9-ep5.md, section 2) for ONE defect line H (m = 1)
 * over GF(2^k), by linear algebra + enumeration of the H-normal n = (1,n1,n2).
 *   gcc -O2 -o ed4gen ed4gen.c ;  ./ed4gen k seed number_of_point_sets
 * For random points (X=(1,1,0), B1..B3, P4,Q4,P5,Q5) and each n the program computes
 *   G1 = {g in (+)G_P : sum n_E(P) g_P = 0, Z(g) in F^3 (x) nu}        (kernel, expected dim 2)
 *   U1 = {u : sum n_E(P) u_P = 0, Z(u) in F^3 (x) nu, sum t.. V(u)=0}   (kernel, expected dim 1)
 * and asks for g in G1 with u = kappa * T g for a diagonal T of the shape (a,b,b,b,t4,t5,t6,t7).
 * Output lines "SOL k px1 py1 ... px7 py7 n1 n2 c0..c8 t0..t7" (field elements as integers). */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
static int K, Q, *EX, *LG;
static const int POLY[17] = {0,0,0,0,0x13,0x25,0x43,0x83,0x11D,0,0x409,0,0x1053,0,0,0,0x1100B};
static void finit(int k){K=k;Q=1<<k;EX=malloc(sizeof(int)*2*Q);LG=malloc(sizeof(int)*Q);int x=1;
  for(int i=0;i<Q-1;i++){EX[i]=x;LG[x]=i;x<<=1;if(x&Q)x^=POLY[k];}
  if(x!=1){fprintf(stderr,"not primitive\n");exit(1);} for(int i=Q-1;i<2*Q;i++)EX[i]=EX[i-(Q-1)];}
static inline int mul(int a,int b){return(a&&b)?EX[LG[a]+LG[b]]:0;}
static inline int inv(int a){return EX[(Q-1)-LG[a]];}
static uint64_t RS=88172645463325252ULL;
static inline uint64_t rnd64(void){RS^=RS<<13;RS^=RS>>7;RS^=RS<<17;return RS;}
static inline int frnd(void){return (int)((rnd64()>>20)&(uint64_t)(Q-1));}
static int rref(int M[][9],int r,int c,int*piv){int rk=0;
  for(int col=0;col<c&&rk<r;col++){int p=-1;for(int i=rk;i<r;i++)if(M[i][col]){p=i;break;} if(p<0)continue;
    if(p!=rk)for(int k=0;k<c;k++){int t=M[p][k];M[p][k]=M[rk][k];M[rk][k]=t;}
    int iv=inv(M[rk][col]);for(int k=0;k<c;k++)M[rk][k]=mul(M[rk][k],iv);
    for(int i=0;i<r;i++)if(i!=rk&&M[i][col]){int f=M[i][col];for(int k=0;k<c;k++)M[i][k]^=mul(f,M[rk][k]);}
    piv[rk]=col;rk++;} return rk;}
static int kernel(int M[][9],int r,int out[][9]){ /* returns dim; M destroyed */
  int piv[9],rk=rref(M,r,9,piv);int isp[9]={0};for(int i=0;i<rk;i++)isp[piv[i]]=1;int n=0;
  for(int f=0;f<9;f++)if(!isp[f]){memset(out[n],0,sizeof(int)*9);out[n][f]=1;for(int i=0;i<rk;i++)out[n][piv[i]]=M[i][f];n++;}
  return n;}
static void cross(const int*u,const int*v,int*w){w[0]=mul(u[1],v[2])^mul(u[2],v[1]);w[1]=mul(u[2],v[0])^mul(u[0],v[2]);w[2]=mul(u[0],v[1])^mul(u[1],v[0]);}
static int dotp(const int*u,const int*v){return mul(u[0],v[0])^mul(u[1],v[1])^mul(u[2],v[2]);}
static long cs[8],cf[6],cm[8],czero[10],cdg[10],cdu[10];
static const int LINEOF[8]={-1,0,1,2,3,3,4,4}, LA[5]={0,0,0,4,6}, LB[5]={1,2,3,5,7};
int main(int argc,char**argv){
  finit(atoi(argv[1]));RS^=(uint64_t)atoll(argv[2])*0x9E3779B97F4A7C15ULL;for(int i=0;i<20;i++)rnd64();
  long nsets=atol(argv[3]);long nsol=0,ndeg=0;
  for(long set=0;set<nsets;set++){
    int P[8][3];P[0][0]=1;P[0][1]=1;P[0][2]=0;
    int bad=0;for(int i=1;i<8;i++){P[i][0]=1;P[i][1]=frnd();P[i][2]=frnd();if(!P[i][1])bad=1;}
    if(bad)continue;
    for(int i=0;i<8&&!bad;i++)for(int j=i+1;j<8;j++)if(P[i][1]==P[j][1]&&P[i][2]==P[j][2])bad=1;
    if(bad)continue;
    int nl[5][3],nu[5][3];
    for(int L=0;L<5;L++){cross(P[LA[L]],P[LB[L]],nl[L]);for(int r=0;r<3;r++)nu[L][r]=mul(nl[L][r],nl[L][r]);
      if(!nl[L][2])bad=1;}
    if(bad)continue;
    for(int L=0;L<5&&!bad;L++)for(int i=0;i<8;i++){int on=dotp(nl[L],P[i])==0;int exp=(i==LA[L]||i==LB[L]);if(on!=exp)bad=1;}
    if(bad)continue;
    /* distinct Lambda normals (and != E) */
    for(int L=0;L<5&&!bad;L++){if(!nl[L][0]&&!nl[L][2])bad=1;for(int M=L+1;M<5;M++){int c[3];cross(nl[L],nl[M],c);if(!c[0]&&!c[1]&&!c[2])bad=1;}}
    if(bad)continue;
    /* coordinates: m<7 -> point m+1 direction nu_L ; m=7,8 -> X with (1,1,0),(0,0,1) */
    int own[9],h[9][3];
    for(int m=0;m<7;m++){own[m]=m+1;for(int r=0;r<3;r++)h[m][r]=nu[LINEOF[m+1]][r];}
    own[7]=0;h[7][0]=1;h[7][1]=1;h[7][2]=0;own[8]=0;h[8][0]=0;h[8][1]=0;h[8][2]=1;
    /* Y direct sum: rank of the 9 vectors P (x) h */
    {int M[9][9];for(int m=0;m<9;m++)for(int a=0;a<3;a++)for(int b=0;b<3;b++)M[m][3*a+b]=mul(P[own[m]][a],h[m][b]);
     int piv[9];if(rref(M,9,9,piv)<9)continue;}
    int xs[8];for(int i=0;i<8;i++)xs[i]=P[i][1];
    for(int n1=0;n1<Q;n1++)for(int n2=0;n2<Q;n2++){
      int n[3]={1,n1,n2};int cP[8];int ok=1;
      for(int i=0;i<8;i++){int v=dotp(n,P[i]);if(!v){ok=0;break;}cP[i]=mul(xs[i],inv(v));}
      if(!ok)continue;
      int nu_[3]={1,mul(n1,n1),mul(n2,n2)};
      int w[2][3]={{nu_[1],1,0},{nu_[2],0,1}};
      int M[12][9];
      for(int m=0;m<9;m++){int o=own[m];
        for(int r=0;r<3;r++)M[r][m]=mul(xs[o],h[m][r]);                       /* E1 */
        for(int k=0;k<2;k++){int hw=dotp(h[m],w[k]);for(int r=0;r<3;r++)M[3+3*k+r][m]=mul(mul(cP[o],hw),P[o][r]);} /* Z w_k = 0 */
        for(int r=0;r<3;r++)M[9+r][m]=mul(mul(xs[o],cP[o]),h[m][r]);          /* V */
      }
      int Ma[12][9];memcpy(Ma,M,sizeof(M));
      int G[9][9],U[9][9];
      int dg=kernel(Ma,9,G);cdg[dg]++;if(dg!=2)continue;
      memcpy(Ma,M,sizeof(M));int du=kernel(Ma,12,U);cdu[du]++;if(du!=1)continue;
      int*u=U[0];
      {int D=mul(G[0][7],G[1][8])^mul(G[0][8],G[1][7]);
       if(D==0){ cs[0]++; int sg2,tg2; /* g' = s G0 + t G1 with X-part zero */
         if(G[0][7]||G[1][7]){sg2=G[1][7];tg2=G[0][7];} else {sg2=G[1][8];tg2=G[0][8];}
         if(!sg2&&!tg2){sg2=1;tg2=0;}
         int gp[9];for(int m=0;m<9;m++)gp[m]=mul(sg2,G[0][m])^mul(tg2,G[1][m]);
         int zl=(!gp[0]&&!gp[1]&&!gp[2]); int l1=(mul(gp[0],u[1])^mul(gp[1],u[0]))==0; int l2=(mul(gp[1],u[2])^mul(gp[2],u[1]))==0;
         if(zl)cs[1]++; else { if(l1&&l2&&(u[7]||u[8])&&cs[5]<3){fprintf(stderr,"HIT n=(%d,%d)\nG0:",n1,n2);for(int m=0;m<9;m++)fprintf(stderr," %d",G[0][m]);fprintf(stderr,"\nG1:");for(int m=0;m<9;m++)fprintf(stderr," %d",G[1][m]);fprintf(stderr,"\nu :");for(int m=0;m<9;m++)fprintf(stderr," %d",u[m]);fprintf(stderr,"\ngp:");for(int m=0;m<9;m++)fprintf(stderr," %d",gp[m]);fprintf(stderr,"\n");}cs[2]+=l1;cs[3]+=l2;cs[4]+=(l1&&l2); if(l1&&l2&&(u[7]||u[8]))cs[5]++;} 
         /* is gp proportional to u? */ 
       }}
      int rows[3][2];int pr[3][2]={{0,1},{1,2},{7,8}};
      for(int e=0;e<3;e++){int i=pr[e][0],j=pr[e][1];
        rows[e][0]=mul(u[i],G[0][j])^mul(u[j],G[0][i]);rows[e][1]=mul(u[i],G[1][j])^mul(u[j],G[1][i]);}
      {int nz=0;for(int m=0;m<9;m++)if(!u[m])nz++;czero[nz]++;}
      {int m01=mul(rows[0][0],rows[1][1])^mul(rows[0][1],rows[1][0]);int m02=mul(rows[0][0],rows[2][1])^mul(rows[0][1],rows[2][0]);int m12=mul(rows[1][0],rows[2][1])^mul(rows[1][1],rows[2][0]);cm[(m01==0)+(m02==0)*2+(m12==0)*4]++;}
      int sg=-1,tg=-1;
      for(int e=0;e<3;e++)if(rows[e][0]||rows[e][1]){sg=rows[e][1];tg=rows[e][0];break;}
      if(sg>=0){continue;}   /* unique (trivial) solution g ~ u, i.e. T = identity: no admissible T */
      ndeg++; if(ndeg<=3){fprintf(stderr,"DEG n=(%d,%d)\nG0:",n1,n2);for(int m=0;m<9;m++)fprintf(stderr," %d",G[0][m]);fprintf(stderr,"\nG1:");for(int m=0;m<9;m++)fprintf(stderr," %d",G[1][m]);fprintf(stderr,"\nu :");for(int m=0;m<9;m++)fprintf(stderr," %d",u[m]);fprintf(stderr,"\n");}
      sg=frnd();do{tg=frnd();}while(!tg);                       /* all of G1 is compatible: choose g in G1 at random */
      int good=1;
      int g[9];for(int m=0;m<9;m++)g[m]=mul(sg,G[0][m])^mul(tg,G[1][m]);
      for(int m=0;m<7;m++)if(!g[m]||!u[m]){good=0;}
      if(!good){cf[0]++;continue;}
      if(!g[7]&&!g[8]){cf[1]++;continue;}
      int rX=g[7]?mul(u[7],inv(g[7])):mul(u[8],inv(g[8]));
      if(!rX){cf[2]++;continue;}
      int t[8];t[0]=1;for(int m=0;m<7;m++)t[m+1]=mul(mul(u[m],inv(g[m])),inv(rX));
      if(t[1]==1){cf[3]++;continue;}                       /* a != b */
      if(t[4]==t[5]||t[6]==t[7]){cf[4]++;continue;}        /* distinct theta on single edges */
      nsol++;
      printf("SOL %d",K);for(int i=1;i<8;i++)printf(" %d %d",P[i][1],P[i][2]);
      printf(" %d %d",n1,n2);for(int m=0;m<9;m++)printf(" %d",g[m]);for(int i=0;i<8;i++)printf(" %d",t[i]);printf("\n");fflush(stdout);
    }
  }
  for(int i=0;i<10;i++)fprintf(stderr,"dimG1=%d:%ld dimU1=%d:%ld\n",i,cdg[i],i,cdu[i]);for(int i=0;i<10;i++)if(czero[i])fprintf(stderr,"u zeros=%d:%ld\n",i,czero[i]);for(int i=0;i<8;i++)fprintf(stderr,"minor pattern %d: %ld\n",i,cm[i]);for(int i=0;i<5;i++)fprintf(stderr,"fail %d: %ld\n",i,cf[i]);for(int i=0;i<6;i++)fprintf(stderr,"cs%d: %ld\n",i,cs[i]);fprintf(stderr,"sets %ld solutions %ld degenerate %ld\n",nsets,nsol,ndeg);return 0;}

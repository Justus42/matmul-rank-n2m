// Enumerate Omega configurations for class beta=(5,5,11) (colours 0,1 rigid) per placement,
// subject to: n0 basis of (A(x)H)/B0, n1 basis of (A(x)G)/B1 (with local Gradsatz pruning),
// then the kernel test: exists graph-type K' (dim 1 or 2) with dim(J cap A(x)K') >= 3.
#include <bits/stdc++.h>
using namespace std;
typedef unsigned long long u64;
static inline int dot(int f,int p){return __builtin_popcount(f&p)&1;}
struct Cand{int p,q,x,y,t0,t1;unsigned n0,n1,loc;u64 J;unsigned al,be;};
int M0[5],M1[5],PK[2];
int hp[2][7],hk[2][7],off[2][7],pkidx[2][2];
int a_[8],b_[8];
vector<Cand> C;
vector<pair<int,vector<int>>> groups;
long long nconf=0,nhit=0,njinj=0;
FILE* out;
int placement_id; int capped=0; long long nodes=0; clock_t tstart; double cap=60;
void annih(int P,int&f1,int&f2){int c=0;for(int f=1;f<8;f++)if(!dot(f,P)){if(c==0)f1=f;else f2=f;c++;}}
unsigned emb(int c,int j,int a){ if(hk[c][j]<0){int f1,f2;annih(hp[c][j],f1,f2);return (unsigned)(dot(f1,a)|dot(f2,a)<<1)<<off[c][j];} return (unsigned)a<<off[c][j];}
struct Ech{unsigned short v[16];};
struct E21{unsigned v[21];};
static inline bool ins21(E21&E,unsigned v){for(int b=20;b>=0;b--) if(v>>b&1){ if(E.v[b]) v^=E.v[b]; else {E.v[b]=v;return true;}} return false;}
static inline bool ins(Ech&E,unsigned v){for(int b=15;b>=0;b--) if(v>>b&1){ if(E.v[b]) v^=E.v[b]; else {E.v[b]=v;return true;}} return false;}
static inline int rk(const vector<unsigned>&vs){unsigned e[32]={0};int r=0;for(unsigned v:vs){for(int b=31;b>=0;b--)if(v>>b&1){if(e[b])v^=e[b];else{e[b]=v;r++;break;}}}return r;}
const u64 M14=(1ull<<14)-1;
static inline bool gt(u64 k){return (k&127)&&(k>>7);}
vector<int> chosen;

long long npassA=0,npassB=0;
bool sidetest(bool beta){
  // vectors v_i in 21 bits (row r = bits 7r..7r+6). Annihilator Psi: functionals f (21 bits) with f.v_i=0.
  unsigned V[16]; for(int i=0;i<16;i++) V[i]=beta?C[chosen[i]].be:C[chosen[i]].al;
  // compute basis of annihilator by brute: solve linear system; use gaussian on 16x21
  unsigned M[16]; for(int i=0;i<16;i++)M[i]=V[i];
  int pivcol[16]; int r=0;
  for(int c=0;c<21&&r<16;c++){int pr=-1;for(int i=r;i<16;i++)if(M[i]>>c&1){pr=i;break;} if(pr<0)continue; swap(M[r],M[pr]); for(int i=0;i<16;i++) if(i!=r&&(M[i]>>c&1)) M[i]^=M[r]; pivcol[r]=c; r++;}
  if(r<16) return false;
  vector<unsigned> psi; bool isp[21]={0}; for(int i=0;i<16;i++)isp[pivcol[i]]=1;
  for(int f=0;f<21;f++) if(!isp[f]){ unsigned v=1u<<f; for(int i=0;i<16;i++) if(M[i]>>f&1) v|=1u<<pivcol[i]; psi.push_back(v);} // kernel vectors of M^T? 
  // psi entries are vectors z with M z... we need functionals g with g.V_i=0: g = z where z in nullspace of matrix rows V_i: z s.t. popcount(V_i & z) even.
  // the construction above gives nullspace of the row-reduced M (same as of V). verify:
  for(unsigned z:psi) for(int i=0;i<16;i++) if(__builtin_popcount(V[i]&z)&1){fprintf(stderr,"psi err\n");exit(1);}
  // column map: for u in F2^7 and row r: col(r,u) = (psi_k . (u<<7r))_k
  unsigned col[3][128];
  for(int rr=0;rr<3;rr++) for(int u=0;u<128;u++){unsigned c=0; for(size_t k=0;k<psi.size();k++) if(__builtin_popcount(psi[k]&((unsigned)u<<(7*rr)))&1) c|=1u<<k; col[rr][u]=c;}
  auto rk=[&](vector<unsigned> v){unsigned e[8]={0};int R=0;for(unsigned x:v){for(int b=7;b>=0;b--)if(x>>b&1){if(e[b])x^=e[b];else{e[b]=x;R++;break;}}}return R;};
  vector<int> good; for(int u=1;u<128;u++) if(rk({col[0][u],col[1][u],col[2][u]})<=2) good.push_back(u);
  set<int> gs(good.begin(),good.end());
  for(size_t i=0;i<good.size();i++)for(size_t j=i+1;j<good.size();j++){int u1=good[i],u2=good[j]; if(!gs.count(u1^u2))continue; if(rk({col[0][u1],col[1][u1],col[2][u1],col[0][u2],col[1][u2],col[2][u2]})<=2) return true;}
  return false;
}


static int kerdim_mod(const vector<u64>& vecs, const vector<u64>& sub, vector<unsigned>* masks){
  // T-masks (over 16 vecs) with sum in span(sub); returns dimension
  u64 e[64]={0};
  for(u64 v:sub){for(int b=63;b>=0;b--)if(v>>b&1){if(e[b])v^=e[b];else{e[b]=v;break;}}}
  u64 ev[64]={0}; unsigned em[64]={0}; int d=0;
  for(size_t i=0;i<vecs.size();i++){ u64 v=vecs[i]; for(int b=63;b>=0;b--) if(v>>b&1&&e[b]) v^=e[b];
    unsigned m=1u<<i; bool placed=false;
    for(int b=63;b>=0;b--) if(v>>b&1){ if(ev[b]){v^=ev[b];m^=em[b];} else {ev[b]=v;em[b]=m;placed=true;break;} }
    if(!placed){ d++; if(masks) masks->push_back(m);} }
  return d;
}
int LAM[16];
static int lamsum(unsigned T){int s=0;for(int i=0;i<16;i++) if(T>>i&1) s^=LAM[i];return s;}
static int dim_lam0(const vector<unsigned>& ms){ // dim of {T in span(ms): lam(T)=0}
  vector<u64> v; for(unsigned m:ms) v.push_back(lamsum(m)); vector<u64> none; return kerdim_mod(v,none,nullptr); }
long long nfull=0;
bool fulltest(u64 K){
  u64 k[3]={K&M14,(K>>14)&M14,(K>>28)&M14};
  vector<u64> J,AL,BE,N0,N1; for(int i:chosen){J.push_back(C[i].J);AL.push_back(C[i].al);BE.push_back(C[i].be);N0.push_back(C[i].n0);N1.push_back(C[i].n1);}
  for(int i=0;i<16;i++){auto&c=C[chosen[i]]; LAM[i]=c.t0^c.t1;}
  vector<u64> AK,AH,AG; for(int a=0;a<3;a++)for(int r=0;r<3;r++){AK.push_back(k[a]<<(14*r));AH.push_back((k[a]&127)<<(7*r));AG.push_back((k[a]>>7)<<(7*r));}
  vector<unsigned> D; int dD=kerdim_mod(J,AK,&D);
  if(dD<4) return false;
  if(PK[0]==PK[1] && dD<5) return false;
  for(unsigned T:D) if(lamsum(T)) return false;
  if(kerdim_mod(AL,AH,nullptr)!=dD) return false;
  if(kerdim_mod(BE,AG,nullptr)!=dD) return false;
  // C0 cap Lambda0: classes of A(x)U_H in color 0 quotient
  for(int c=0;c<2;c++){
    vector<u64> cls; for(int a=0;a<3;a++){ int u=c?(k[a]>>7):(k[a]&127); for(int r=0;r<3;r++){ unsigned v=0; for(int j=0;j<7;j++) if(u>>j&1) v^=emb(c,j,1<<r); cls.push_back(v);} }
    vector<unsigned> ms; kerdim_mod(c?N1:N0,cls,&ms);
    if(dim_lam0(ms)!=dD) return false;
  }
  nfull++; return true;
}

bool jtest(){
  if(!sidetest(false)) return false; npassA++; if(!sidetest(true)) return false; npassB++;
  // J injective?
  {u64 e[64]={0};for(int i:chosen){u64 v=C[i].J;bool ok=false;for(int b=63;b>=0;b--)if(v>>b&1){if(e[b])v^=e[b];else{e[b]=v;ok=true;break;}} if(!ok) return false;}}
  njinj++;
  // gray code
  map<u64,int> r1; map<u64,int> r2; // r2 key: packed sorted triple
  u64 s=0; u64 Js[16]; for(int i=0;i<16;i++)Js[i]=C[chosen[i]].J;
  for(unsigned g=1;g<(1u<<16);g++){
    int bit=__builtin_ctz(g); s^=Js[bit];
    u64 a=s&M14,b=(s>>14)&M14,c=(s>>28)&M14;
    if(!(a==0||b==0||c==0||a==b||a==c||b==c||(a^b)==c)) continue;
    u64 n1=0,n2=0; u64 rows[3]={a,b,c};
    for(int i=0;i<3;i++) if(rows[i]){ if(!n1) n1=rows[i]; else if(rows[i]!=n1 && !n2) n2=rows[i]; }
    if(!n2){ if(gt(n1)) r1[n1]++; }
    else { u64 t[3]={n1,n2,n1^n2}; sort(t,t+3); if(gt(t[0])&&gt(t[1])&&gt(t[2])) r2[t[0]|t[1]<<14|t[2]<<28]++; }
  }
  bool hit=false;
  for(auto&kv:r1) if(kv.second>=15){}
  set<u64> cand; for(auto&kv:r2) cand.insert(kv.first);
  vector<u64> ks; for(auto&kv:r1) ks.push_back(kv.first);
  for(size_t i=0;i<ks.size();i++)for(size_t j=i+1;j<ks.size();j++){u64 t[3]={ks[i],ks[j],ks[i]^ks[j]};sort(t,t+3);if(gt(t[0])&&gt(t[1])&&gt(t[2]))cand.insert(t[0]|t[1]<<14|t[2]<<28);}
  for(u64 K:cand){ int tot=r2.count(K)?r2[K]:0; for(int i=0;i<3;i++){u64 k=(K>>(14*i))&M14; auto it=r1.find(k); if(it!=r1.end()) tot+=it->second;} if(tot>=15 && fulltest(K)){hit=true; fprintf(out,"H %d d2 %llu %d\n",placement_id,K,tot);} }
  if(hit){ fprintf(out,"C %d",placement_id); for(int i:chosen){auto&c=C[i]; fprintf(out," %d,%d,%d,%d",c.p,c.q,c.x,c.y);} fprintf(out,"\n"); }
  return hit;
}
int extras1(const int*cnt,int ny0){int s=ny0;for(int q=1;q<8;q++) s+=max(0,cnt[q]-2*b_[q]);return s;}
void rec(size_t gi,Ech B0,Ech B1,E21 A,E21 Bt,int extras0,int*cnt,int ny0);
void sel(size_t gi,int start,Ech B0,Ech B1,E21 A,E21 Bt,vector<int>&cur,int*cnt,int ny0,int need,int maxs,int extras0){
  auto&g=groups[gi].second; int p=groups[gi].first;
  if((int)cur.size()>=need){
    bool ok=true;
    if(p){vector<unsigned> l;for(int i:cur)l.push_back(C[i].loc); ok=rk(l)==need;}
    if(ok){ size_t old=chosen.size(); for(int i:cur)chosen.push_back(i); rec(gi+1,B0,B1,A,Bt,extras0+(int)cur.size()-need,cnt,ny0); chosen.resize(old);}
  }
  if((int)cur.size()==maxs) return;
  for(int i=start;i<(int)g.size();i++){
    if((int)g.size()-i < need-(int)cur.size()) break;
    Cand&c=C[g[i]];
    Ech nb0=B0; if(!ins(nb0,c.n0)) continue;
    Ech nb1=B1; if(!ins(nb1,c.n1)) continue;
    E21 na=A; if(!ins21(na,c.al)) continue; E21 nbt=Bt; if(!ins21(nbt,c.be)) continue;
    int cnt2[8]; memcpy(cnt2,cnt,sizeof cnt2); int ny2=ny0;
    if(c.y) cnt2[c.q]++; else ny2++;
    if(extras1(cnt2,ny2)>2) continue;
    cur.push_back(g[i]); sel(gi,i+1,nb0,nb1,na,nbt,cur,cnt2,ny2,need,maxs,extras0); cur.pop_back();
  }
}
void rec(size_t gi,Ech B0,Ech B1,E21 A,E21 Bt,int extras0,int*cnt,int ny0){
  if(capped) return; if(((++nodes)&4095)==0 && (double)(clock()-tstart)/CLOCKS_PER_SEC>cap){capped=1;return;}
  if(gi==groups.size()){ if(chosen.size()==16){nconf++; if(jtest())nhit++;} return; }
  int p=groups[gi].first; int need=p?2*a_[p]:0; int maxs=need+(2-extras0);
  vector<int> cur; sel(gi,0,B0,B1,A,Bt,cur,cnt,ny0,need,maxs,extras0);
}
int main(int argc,char**argv){ if(argc>5) cap=atof(argv[5]);
  // args: placements file, first index, last index (exclusive), output file
  ifstream in(argv[1]); int lo=atoi(argv[2]),hi=atoi(argv[3]); out=fopen(argv[4],"w");
  string line; int idx=0;
  while(getline(in,line)){
    if(idx<lo||idx>=hi){idx++;continue;}
    placement_id=idx; idx++;
    istringstream ss(line); for(int i=0;i<5;i++)ss>>M0[i]; for(int i=0;i<5;i++)ss>>M1[i]; ss>>PK[0]>>PK[1];
    for(int c=0;c<2;c++){int*M=c?M1:M0; for(int j=0;j<5;j++){hp[c][j]=M[j];hk[c][j]=-1;} hp[c][5]=PK[0];hk[c][5]=0;hp[c][6]=PK[1];hk[c][6]=1; int o=0; for(int j=0;j<7;j++){off[c][j]=o;o+=hk[c][j]<0?2:3;} pkidx[c][0]=5;pkidx[c][1]=6;}
    memset(a_,0,sizeof a_);memset(b_,0,sizeof b_); for(int j=0;j<7;j++){a_[hp[0][j]]++;b_[hp[1][j]]++;}
    C.clear();
    for(int p=1;p<8;p++)for(int q=1;q<8;q++){ if(p==q)continue;
      vector<int> xs={0},ys={0};
      for(int m=1;m<128;m++){bool ok=true;for(int j=0;j<7;j++)if(m>>j&1&&hp[0][j]!=p)ok=false; if(ok)xs.push_back(m);}
      for(int m=1;m<128;m++){bool ok=true;for(int j=0;j<7;j++)if(m>>j&1&&hp[1][j]!=q)ok=false; if(ok)ys.push_back(m);}
      for(int xm:xs)for(int ym:ys){ if(!xm||!ym)continue;
        int t0=(xm>>5&1)|(xm>>6&1)<<1, t1=(ym>>5&1)|(ym>>6&1)<<1;
        unsigned n0=0,n1=0;
        for(int j=0;j<7;j++) if(xm>>j&1) n0^=emb(0,j,q);
        for(int i=0;i<2;i++) if(t1>>i&1) n0^=emb(0,pkidx[0][i],PK[i]);
        for(int j=0;j<7;j++) if(ym>>j&1) n1^=emb(1,j,p);
        for(int i=0;i<2;i++) if(t0>>i&1) n1^=emb(1,pkidx[1][i],PK[i]);
        if(!n0||!n1) continue;
        int l2=p^q; u64 J=0; for(int r=0;r<3;r++) if(l2>>r&1) J|=(u64)(xm|ym<<7)<<(14*r);
        unsigned loc=0; if(xm){int f1,f2;annih(p,f1,f2);int li=0;for(int j=0;j<7;j++) if(hp[0][j]==p){ if(xm>>j&1) loc^=(unsigned)(dot(f1,q)|dot(f2,q)<<1)<<(2*li); li++;}}
        unsigned al=0,be=0; for(int r=0;r<3;r++) if(l2>>r&1){al|=(unsigned)xm<<(7*r);be|=(unsigned)ym<<(7*r);}
        C.push_back({p,q,xm,ym,t0,t1,n0,n1,loc,J,al,be});
      }}
    groups.clear();
    for(int p=1;p<8;p++) if(a_[p]){vector<int> g; for(int i=0;i<(int)C.size();i++) if(C[i].p==p&&C[i].x) g.push_back(i); groups.push_back({p,g});}
    {vector<int> g; for(int i=0;i<(int)C.size();i++) if(!C[i].x) g.push_back(i); groups.push_back({0,g});}
    long long c0=nconf,h0=nhit; auto t=clock(); tstart=t; capped=0;
    Ech E0; memset(&E0,0,sizeof E0); int cnt[8]={0}; chosen.clear();
    E21 Z; memset(&Z,0,sizeof Z); rec(0,E0,E0,Z,Z,0,cnt,0);
    fprintf(out,"P %d conf %lld hit %lld capped %d time %.2f\n",placement_id,nconf-c0,nhit-h0,capped,(double)(clock()-t)/CLOCKS_PER_SEC); fflush(out);
  }
  fprintf(out,"TOTAL conf %lld passA %lld passB %lld jinj %lld hit %lld\n",nconf,npassA,npassB,njinj,nhit); fclose(out);
}

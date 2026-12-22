// Enumerate Omega configurations for class beta=(5,5,11) (colours 0,1 rigid) per placement,
// subject to: n0 basis of (A(x)H)/B0, n1 basis of (A(x)G)/B1 (with local Gradsatz pruning),
// then the kernel test: exists graph-type K' (dim 1 or 2) with dim(J cap A(x)K') >= 3.
#include <bits/stdc++.h>
using namespace std;
typedef unsigned long long u64;
static inline int dot(int f,int p){return __builtin_popcount(f&p)&1;}
struct Cand{int p,q,x,y,t0,t1;unsigned n0,n1,loc;u64 J;};
int M0[5],M1[5],PK[2];
int hp[2][7],hk[2][7],off[2][7],pkidx[2][2];
int a_[8],b_[8];
vector<Cand> C;
vector<pair<int,vector<int>>> groups;
long long nconf=0,nhit=0,njinj=0;
FILE* out;
int placement_id;
void annih(int P,int&f1,int&f2){int c=0;for(int f=1;f<8;f++)if(!dot(f,P)){if(c==0)f1=f;else f2=f;c++;}}
unsigned emb(int c,int j,int a){ if(hk[c][j]<0){int f1,f2;annih(hp[c][j],f1,f2);return (unsigned)(dot(f1,a)|dot(f2,a)<<1)<<off[c][j];} return (unsigned)a<<off[c][j];}
struct Ech{unsigned short v[16];};
static inline bool ins(Ech&E,unsigned v){for(int b=15;b>=0;b--) if(v>>b&1){ if(E.v[b]) v^=E.v[b]; else {E.v[b]=v;return true;}} return false;}
static inline int rk(const vector<unsigned>&vs){unsigned e[32]={0};int r=0;for(unsigned v:vs){for(int b=31;b>=0;b--)if(v>>b&1){if(e[b])v^=e[b];else{e[b]=v;r++;break;}}}return r;}
const u64 M14=(1ull<<14)-1;
static inline bool gt(u64 k){return (k&127)&&(k>>7);}
vector<int> chosen;
bool jtest(){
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
  for(auto&kv:r1) if(kv.second>=7){hit=true; fprintf(out,"H %d d1 %llu\n",placement_id,kv.first);}
  set<u64> cand; for(auto&kv:r2) cand.insert(kv.first);
  vector<u64> ks; for(auto&kv:r1) ks.push_back(kv.first);
  for(size_t i=0;i<ks.size();i++)for(size_t j=i+1;j<ks.size();j++){u64 t[3]={ks[i],ks[j],ks[i]^ks[j]};sort(t,t+3);if(gt(t[0])&&gt(t[1])&&gt(t[2]))cand.insert(t[0]|t[1]<<14|t[2]<<28);}
  for(u64 K:cand){ int tot=r2.count(K)?r2[K]:0; for(int i=0;i<3;i++){u64 k=(K>>(14*i))&M14; auto it=r1.find(k); if(it!=r1.end()) tot+=it->second;} if(tot>=7){hit=true; fprintf(out,"H %d d2 %llu %d\n",placement_id,K,tot);} }
  if(hit){ fprintf(out,"C %d",placement_id); for(int i:chosen){auto&c=C[i]; fprintf(out," %d,%d,%d,%d",c.p,c.q,c.x,c.y);} fprintf(out,"\n"); }
  return hit;
}
int extras1(const int*cnt,int ny0){int s=ny0;for(int q=1;q<8;q++) s+=max(0,cnt[q]-2*b_[q]);return s;}
void rec(size_t gi,Ech B0,Ech B1,int extras0,int*cnt,int ny0);
void sel(size_t gi,int start,Ech B0,Ech B1,vector<int>&cur,int*cnt,int ny0,int need,int maxs,int extras0){
  auto&g=groups[gi].second; int p=groups[gi].first;
  if((int)cur.size()>=need){
    bool ok=true;
    if(p){vector<unsigned> l;for(int i:cur)l.push_back(C[i].loc); ok=rk(l)==need;}
    if(ok){ size_t old=chosen.size(); for(int i:cur)chosen.push_back(i); rec(gi+1,B0,B1,extras0+(int)cur.size()-need,cnt,ny0); chosen.resize(old);}
  }
  if((int)cur.size()==maxs) return;
  for(int i=start;i<(int)g.size();i++){
    if((int)g.size()-i < need-(int)cur.size()) break;
    Cand&c=C[g[i]];
    Ech nb0=B0; if(!ins(nb0,c.n0)) continue;
    Ech nb1=B1; if(!ins(nb1,c.n1)) continue;
    int cnt2[8]; memcpy(cnt2,cnt,sizeof cnt2); int ny2=ny0;
    if(c.y) cnt2[c.q]++; else ny2++;
    if(extras1(cnt2,ny2)>2) continue;
    cur.push_back(g[i]); sel(gi,i+1,nb0,nb1,cur,cnt2,ny2,need,maxs,extras0); cur.pop_back();
  }
}
void rec(size_t gi,Ech B0,Ech B1,int extras0,int*cnt,int ny0){
  if(gi==groups.size()){ if(chosen.size()==16){nconf++; if(jtest())nhit++;} return; }
  int p=groups[gi].first; int need=p?2*a_[p]:0; int maxs=need+(2-extras0);
  vector<int> cur; sel(gi,0,B0,B1,cur,cnt,ny0,need,maxs,extras0);
}
int main(int argc,char**argv){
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
      for(int xm:xs)for(int ym:ys){ if(!xm&&!ym)continue;
        int t0=(xm>>5&1)|(xm>>6&1)<<1, t1=(ym>>5&1)|(ym>>6&1)<<1;
        unsigned n0=0,n1=0;
        for(int j=0;j<7;j++) if(xm>>j&1) n0^=emb(0,j,q);
        for(int i=0;i<2;i++) if(t1>>i&1) n0^=emb(0,pkidx[0][i],PK[i]);
        for(int j=0;j<7;j++) if(ym>>j&1) n1^=emb(1,j,p);
        for(int i=0;i<2;i++) if(t0>>i&1) n1^=emb(1,pkidx[1][i],PK[i]);
        if(!n0||!n1) continue;
        int l2=p^q; u64 J=0; for(int r=0;r<3;r++) if(l2>>r&1) J|=(u64)(xm|ym<<7)<<(14*r);
        unsigned loc=0; if(xm){int f1,f2;annih(p,f1,f2);int li=0;for(int j=0;j<7;j++) if(hp[0][j]==p){ if(xm>>j&1) loc^=(unsigned)(dot(f1,q)|dot(f2,q)<<1)<<(2*li); li++;}}
        C.push_back({p,q,xm,ym,t0,t1,n0,n1,loc,J});
      }}
    groups.clear();
    for(int p=1;p<8;p++) if(a_[p]){vector<int> g; for(int i=0;i<(int)C.size();i++) if(C[i].p==p&&C[i].x) g.push_back(i); groups.push_back({p,g});}
    {vector<int> g; for(int i=0;i<(int)C.size();i++) if(!C[i].x) g.push_back(i); groups.push_back({0,g});}
    long long c0=nconf,h0=nhit; auto t=clock();
    Ech E0; memset(&E0,0,sizeof E0); int cnt[8]={0}; chosen.clear();
    rec(0,E0,E0,0,cnt,0);
    fprintf(out,"P %d conf %lld hit %lld time %.2f\n",placement_id,nconf-c0,nhit-h0,(double)(clock()-t)/CLOCKS_PER_SEC); fflush(out);
  }
  fprintf(out,"TOTAL conf %lld jinj %lld hit %lld\n",nconf,njinj,nhit); fclose(out);
}

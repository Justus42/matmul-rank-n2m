// Stage A: supports of the unique group relation M (weight m) of the twelve
// inactive Omega in the saturated H6 situation (kappa0 = 12, s_* = 0).
// A support is a multiset of m oriented lines (p, q, p+q).  Conditions:
// every colour-point group met by the support is met at least twice (K4),
// at least six distinct lines (Satz D), n_c >= 3 points per colour,
// sum_c n_c <= LIM (the group words of M are independent local relations;
// LIM = 11 for s_* = 0, LIM = 12 for s_* = 1, third argument, default 11),
// raw K4 (cross classes q_i (x) a_i independent modulo the endpoint tensors in the
// formal space of the support modulo the group sums of M).
// Output: one canonical representative per GL3(F2) x S3 orbit.
// Copied from ../opus-14-3-h6-saettigt/src/stage_a.cpp; only LIM is new.
// usage: stage_a m outfile [LIM]
#include <bits/stdc++.h>
using namespace std;
typedef unsigned __int128 u128;
int OT[42][3]; int m; int LIM=11;
vector<array<int,42>> TR;
int matap(const int*M,int v){int r=0;for(int j=0;j<3;j++)if(v>>j&1)r^=M[j];return r;}
set<vector<int>> res; long long leaves=0, passK4=0;
int cnt[3][8];
// raw K4 test
bool k4raw(const vector<int>&ms){
  int n=ms.size();
  // relation rows: group sums
  vector<uint32_t> rel;
  for(int c=0;c<3;c++)for(int p=1;p<8;p++){uint32_t r=0;bool any=false;
    for(int i=0;i<n;i++) if(OT[ms[i]][c]==p){any=true; if(c==0) r^=1u<<(2*i); else if(c==1) r^=1u<<(2*i+1); else r^=(3u<<(2*i));}
    if(any) rel.push_back(r);}
  // echelon of rel
  vector<uint32_t> piv(32,0);
  auto red=[&](uint32_t v){for(int b=31;b>=0;b--) if((v>>b&1)&&piv[b]) v^=piv[b]; return v;};
  for(auto r:rel){r=red(r); if(r){int b=31-__builtin_clz(r); piv[b]=r;}}
  // tensor p⊗v : 3 blocks of 32 bits => u128 (use 96 bits)
  auto ten=[&](int p,uint32_t v){v=red(v);u128 t=0;for(int j=0;j<3;j++) if(p>>j&1) t|=((u128)v)<<(32*j); return t;};
  vector<u128> pv(96,0);
  auto ins=[&](u128 t)->bool{for(int b=95;b>=0;b--){ if(!((t>>b)&1)) continue; if(pv[b]) t^=pv[b]; else {pv[b]=t; return true;} } return false;};
  for(int i=0;i<n;i++){int p=OT[ms[i]][0],q=OT[ms[i]][1],r=OT[ms[i]][2];
    uint32_t a=1u<<(2*i), b=1u<<(2*i+1);
    ins(ten(p,a)); ins(ten(q,b)); ins(ten(r,a|b));}
  int cr=0;
  for(int i=0;i<n;i++){int q=OT[ms[i]][1]; uint32_t a=1u<<(2*i); if(ins(ten(q,a))) cr++;}
  return cr==n;
}
vector<int> canon(const vector<int>&ms){
  vector<int> best;
  for(auto&T:TR){vector<int> k; for(int i:ms) k.push_back(T[i]); sort(k.begin(),k.end()); if(best.empty()||k<best) best=k;}
  return best;
}
vector<int> cur;
void dfs(int start){
  int n=cur.size();
  if(n==m){
    for(int c=0;c<3;c++)for(int p=1;p<8;p++) if(cnt[c][p]==1) return;
    set<int> lines; for(int i:cur){int l=(1<<OT[i][0])|(1<<OT[i][1])|(1<<OT[i][2]); lines.insert(l);} if(lines.size()<6) return;
    int nc[3]={0,0,0}; for(int c=0;c<3;c++)for(int p=1;p<8;p++) if(cnt[c][p]) nc[c]++;
    if(nc[0]+nc[1]+nc[2]>LIM||min({nc[0],nc[1],nc[2]})<3) return;
    leaves++;
    if(!k4raw(cur)) return;
    passK4++;
    res.insert(canon(cur));
    return;
  }
  int rem=m-n;
  for(int i=start;i<42;i++){
    int nc[3]={0,0,0}; int need=0;
    for(int c=0;c<3;c++){cnt[c][OT[i][c]]++; int s=0,d=0; for(int p=1;p<8;p++){ if(cnt[c][p]) d++; if(cnt[c][p]==1) s++;} nc[c]=d; need=max(need,s);}
    if(nc[0]+nc[1]+nc[2]<=LIM && max({nc[0],nc[1],nc[2]})<=m/2 && need<=rem-1){cur.push_back(i); dfs(i); cur.pop_back();}
    for(int c=0;c<3;c++) cnt[c][OT[i][c]]--;
  }
}
int main(int argc,char**argv){
  m=atoi(argv[1]); if(argc>3) LIM=atoi(argv[3]);
  int k=0; for(int p=1;p<8;p++)for(int q=1;q<8;q++) if(p!=q){OT[k][0]=p;OT[k][1]=q;OT[k][2]=p^q;k++;}
  map<array<int,3>,int> idx; for(int i=0;i<42;i++) idx[{OT[i][0],OT[i][1],OT[i][2]}]=i;
  int perms[6][3]={{0,1,2},{0,2,1},{1,0,2},{1,2,0},{2,0,1},{2,1,0}};
  for(int a=1;a<8;a++)for(int b=1;b<8;b++){if(b==a)continue;for(int c=1;c<8;c++){if(c==a||c==b||c==(a^b))continue; int M[3]={a,b,c};
    for(int s=0;s<6;s++){array<int,42> T; for(int i=0;i<42;i++){int l[3];for(int j=0;j<3;j++) l[j]=matap(M,OT[i][j]); array<int,3> nl={l[perms[s][0]],l[perms[s][1]],l[perms[s][2]]}; T[i]=idx[nl];} TR.push_back(T);} }}
  memset(cnt,0,sizeof cnt);
  dfs(0);
  printf("m=%d leaves=%lld passK4raw=%lld classes=%zu\n",m,leaves,passK4,res.size());
  FILE*f=fopen(argv[2],"w");
  for(auto&v:res){for(int i:v) fprintf(f,"%d ",i); fprintf(f,"\n");}
  fclose(f);
}

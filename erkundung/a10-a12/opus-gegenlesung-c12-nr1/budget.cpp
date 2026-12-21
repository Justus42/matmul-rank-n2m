// Independent counter-check of the rank budget of the binary H channels
// (chatgpt-c12-nr1-rest.md, section 4, equations (3) and (4)).
// Reads all FOUR lines of projection.out, so every one of the nine patterns is
// tested directly, without the symmetry reduction used by h3.cpp.
// Exact: ranks over F2(z) are computed at a generator of GF(2^13) (see gf.h).
#include "gf.h"
using namespace std;
struct Place{ int a,b,d,eta,role; }; // eta: 3 label bits (2 projected + 1 extra kernel bit)
int bit(int v,int i){return v>>i&1;}
struct Pattern{ int x,y; vector<Place> active; vector<Place> inactive; string name; };
int idxOfM(int m){ if(m==0)return 0; if(m==160)return 1; if(m==1)return 2; if(m==161)return 3; assert(0); }
long long cnt_trials[8],cnt_init[8],cnt_one[8],cnt_need[8];
vector<vector<G>> momentRows(const Pattern&P,const vector<Place>&S){
  int n=S.size(); vector<vector<G>> R;
  for(int j=0;j<3;j++)for(int k=0;k<3;k++){ vector<G> r(n);
    for(int i=0;i<n;i++){ const Place&p=S[i];
      G A=lin(bit(p.a,j),bit(p.b,j)), f=lin(bit(P.x,k),bit(P.y,k));
      r[i]=(bit(p.eta,k)?A:0)^(bit(p.d,j)?f:0); }
    R.push_back(r); }
  for(int j=0;j<3;j++)for(int k=j+1;k<3;k++){ vector<G> r(n);
    for(int i=0;i<n;i++){ const Place&p=S[i];
      G fj=lin(bit(P.x,j),bit(P.y,j)), fk=lin(bit(P.x,k),bit(P.y,k));
      r[i]=(bit(p.eta,j)?fk:0)^(bit(p.eta,k)?fj:0); }
    R.push_back(r); }
  return R;
}
void maskRows(vector<vector<G>>&R,const vector<Place>&S,int mask){
  int n=S.size(); vector<G> r0(n,0); for(int i=0;i<n;i++) if(mask>>i&1) r0[i]=1; R.push_back(r0);
  for(int j=0;j<3;j++){ vector<G> r(n,0); for(int i=0;i<n;i++) if(mask>>i&1) r[i]=lin(bit(S[i].a,j),bit(S[i].b,j)); R.push_back(r);} }
// all targets nonzero on the kernel?
bool alive(const vector<vector<G>>&R,const vector<Place>&S){
  int n=S.size(); auto K=gkernel(R,n); if(K.empty()) return false;
  for(int i=0;i<n;i++){ bool nz=false; for(auto&w:K) if(w[i]) {nz=true;break;} if(!nz) return false; }
  for(int role=0;role<4;role++){ bool nz=false; for(auto&w:K){ G s=0; for(int i=0;i<n;i++) if(S[i].role==role) s^=w[i]; if(s){nz=true;break;} } if(!nz) return false; }
  return true;
}
int rk2(vector<int> v,int n){ int r=0; for(int c=0;c<n;c++){ int p=-1; for(int i=r;i<(int)v.size();i++) if(v[i]>>c&1){p=i;break;} if(p<0)continue; swap(v[p],v[r]); for(int i=0;i<(int)v.size();i++) if(i!=r&&(v[i]>>c&1)) v[i]^=v[r]; r++;} return r; }
void evaluate(const Pattern&P,const vector<Place>&S){
  int n=S.size(); cnt_trials[n]++;
  auto R=momentRows(P,S); if(!alive(R,S)) return; cnt_init[n]++;
  int need=n-4; // required binary rank s-4, psi is one of them
  int psi=0; for(int i=0;i<n;i++) if(S[i].role<4) psi|=1<<i;
  // psi must be automatically compatible (sanity): adding its rows changes nothing
  { auto R2=R; maskRows(R2,S,psi); assert(grank(R2)==grank(R)); }
  if(need<=1){ if(n>=5) cnt_need[n]++; return; }
  vector<int> singles;
  for(int a=1;a<(1<<n);a++){ if(rk2({psi,a},n)<2) continue; auto R2=R; maskRows(R2,S,a); if(alive(R2,S)) singles.push_back(a); }
  if(!singles.empty()) cnt_one[n]++;
  if(need==2){ if(!singles.empty()) cnt_need[n]++; return; }
  bool found=false;
  for(size_t i=0;i<singles.size()&&!found;i++)for(size_t j=i+1;j<singles.size()&&!found;j++){
    if(rk2({psi,singles[i],singles[j]},n)<3) continue;
    auto R2=R; maskRows(R2,S,singles[i]); maskRows(R2,S,singles[j]); if(alive(R2,S)) found=true; }
  if(found) cnt_need[n]++;
}
int main(int argc,char**argv){
  check_field();
  // sanity: (1,A) on the four roles of the standard form has rank 3 (text, section 4)
  set<string> seen; vector<Pattern> pats;
  ifstream in(argv[1]); string line;
  while(getline(in,line)){
    if(line.rfind("FOUR ",0)!=0) continue;
    istringstream ss(line); string w; int type,mx,my,AP,An,DP,Dn,Dc,N; ss>>w>>type>>mx>>my>>AP>>An>>DP>>Dn>>Dc>>N;
    vector<array<int,4>> st; string tok; while(ss>>tok){ array<int,5> v; char c; istringstream ts(tok); ts>>v[0]>>c>>v[1]>>c>>v[2]>>c>>v[3]>>c>>v[4]; st.push_back({v[0],v[1],v[2],v[3]}); }
    sort(st.begin(),st.end());
    string key=to_string(mx)+" "+to_string(my)+" "+to_string(N); for(auto&s:st) key+=" "+to_string(s[0])+","+to_string(s[1])+","+to_string(s[2])+","+to_string(s[3]);
    if(!seen.insert(key).second) continue;
    Pattern P; P.name=key; int xb=idxOfM(mx), yb=idxOfM(my);
    // extend by one kernel bit (bit 2) so that x,y become independent
    if(xb==0){P.x=xb|4;P.y=yb;} else if(yb==0){P.x=xb;P.y=4;} else {assert(xb==yb);P.x=xb;P.y=yb|4;}
    int r=0; for(auto&s:st){ P.active.push_back({s[0],s[1],s[2],s[3],r}); r++; }
    for(int a=1;a<8;a++)for(int b=1;b<8;b++) if(a!=b && !__builtin_parity(a&N) && !__builtin_parity(b&N)) P.inactive.push_back({a,b,0,0,4});
    assert(P.inactive.size()==6);
    pats.push_back(P);
  }
  printf("patterns %zu\n",pats.size());
  for(auto&P:pats){
    memset(cnt_trials,0,sizeof cnt_trials);memset(cnt_init,0,sizeof cnt_init);memset(cnt_one,0,sizeof cnt_one);memset(cnt_need,0,sizeof cnt_need);
    vector<Place> types; for(auto p:P.active){ types.push_back(p); p.eta|=4; types.push_back(p);} for(auto p:P.inactive){ types.push_back(p); p.eta=4; types.push_back(p);} 
    int T=types.size(); assert(T==20);
    for(int n=4;n<=7;n++){
      vector<int> c(n,0);
      function<void(int,int)> rec=[&](int k,int lo){
        if(k==n){ int have=0; for(int i:c) if(types[i].role<4) have|=1<<types[i].role; if(have!=15) return;
          vector<Place> S; for(int i:c) S.push_back(types[i]); evaluate(P,S); return; }
        for(int i=lo;i<T;i++){ c[k]=i; rec(k+1,i);} };
      rec(0,0);
    }
    printf("pattern [%s] x=%d y=%d\n",P.name.c_str(),P.x,P.y);
    for(int n=4;n<=7;n++) printf("  s=%d multisets %lld pass(3) %lld one-extra-mask %lld budget-reached %lld\n",n,cnt_trials[n],cnt_init[n],cnt_one[n],(n>=6?cnt_need[n]:cnt_init[n]));
  }
}

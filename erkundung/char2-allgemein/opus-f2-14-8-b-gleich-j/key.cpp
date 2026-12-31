#include "base.hpp"
bool WEAK=false,NOB=false,NOJ=false,NON=false,STRICT=false;
// modes: 31 u3 b0 | 40 u4 b0 | 41 u4 b1 | 32 u3 b1=j | 42 u4 b2=j
// STRICT (counter-check, deliberately false here): demand b<=j(U)-1 also in modes 32/42
int bmax(int mode){int b=mode==42?2:(mode==41||mode==32)?1:0;return (STRICT&&(mode==32||mode==42))?b-1:b;}
int jmax(int mode){return (mode==31||mode==32)?1:2;}
int umax(int mode){return (mode==31||mode==32)?3:4;}
int fm(int a,int b){int c=0;while(b){if(b&1)c^=a;a<<=1;if(a&8192)a^=0x201b;b>>=1;}return c;}
int fi(int a){int r=1,n=8190;while(n){if(n&1)r=fm(r,a);a=fm(a,a);n>>=1;}return r;}
struct GF{
 int a[12][12]={},n,r=0;
 GF(int N):n(N){}
 void add(array<int,12>x){for(int i=0;i<n;i++)if(x[i]){
  if(a[i][i]){int k=x[i];for(int j=i;j<n;j++)x[j]^=fm(k,a[i][j]);}
  else{int k=fi(x[i]);for(int j=i;j<n;j++)a[i][j]=fm(k,x[j]);r++;return;}
 }}
};
struct R{int a,key;V p;};
struct S{
 int u,mode;vector<R> rows;vector<V> target;long long nodes=0;int bbad=0,jbad=0,nbad=0;
 vector<int> ks,wit;
 map<int,vector<int>> groups;
 set<vector<int>> seen;
 bool local(const vector<int>& gen,const vector<int>& sp){
  int m=gen.size();if(!m)return false;
  IntBas I;for(int j=0;j<m;j++)I.add(gen[j],1ull<<j);
  IntBas B;GF G(3*m);
  IntBas NN[8];
  bool active=false;
  for(int k:sp){auto it=groups.find(k);if(it==groups.end())continue;U c;assert(I.solve(k,c));
   for(int i:it->second){int a=rows[i].a,n=cross(a&7,a>>3);if(!n)continue;
    int a0=a&7,a1=a>>3;
    for(int p=1;p<8;p++)if(p!=n)NN[p].add(c);
    for(int v:{a0,a1}){U rr=0;for(int j=0;j<3;j++)if(v>>j&1)rr|=c<<(m*j);B.add(rr);}
    array<int,12>x{};for(int j=0;j<3;j++)for(int l=0;l<m;l++)if(c>>l&1)x[j*m+l]=(a0>>j&1)|((a1>>j&1)<<1);
    G.add(x);
    if(k>>6)active=true;
   }
  }
  if(!active)return false;
  // thresholds: b<=BMAX(mode), j<=JMAX(mode); switches NOB/NOJ/NON disable a filter (counter-checks)
  if(!WEAK && !NOB && 3*m-B.rk>bmax(mode)){bbad++;return false;}
  if(!NOJ && 3*m-G.r>jmax(mode)){jbad++;return false;}
  if(!NON)for(int p=1;p<8;p++)if(NN[p].rk<m){nbad++;return false;}
  return true;
 }
 bool rec(vector<int>gen,vector<int>sp,Bas B){
  nodes++;
  if(!seen.insert(sp).second)return false;
  V miss;bool pass=true;
  for(V t:target)if(!B.has(t)){miss=B.red(t);pass=false;break;}
  if(pass&&local(gen,sp)){wit=sp;return true;}
  if((int)gen.size()==u)return false;
  vector<int> piv;
  if(pass){for(int k:ks)if(!binary_search(sp.begin(),sp.end(),k))piv.push_back(k);}
  else{
   // choose a missing target bit giving the fewest key groups
   int best=INT_MAX;
   vector<pair<int,V>> rr;
   for(int k:ks)if(!binary_search(sp.begin(),sp.end(),k)){
    V v;for(int i:groups[k]){V r=B.red(rows[i].p);for(int j=0;j<4;j++)v.a[j]|=r.a[j];}rr.push_back({k,v});
   }
   for(int j=0;j<204;j++)if(miss.a[j/64]>>(j%64)&1){
    vector<int>p;for(auto [k,v]:rr)if(v.a[j/64]>>(j%64)&1)p.push_back(k);
    if((int)p.size()<best){best=p.size();piv=move(p);}
   }
  }
  for(int k:piv){
   auto nsp=sp;auto ng=gen;ng.push_back(k);Bas C=B;
   for(int l:sp){int v=l^k;nsp.push_back(v);auto it=groups.find(v);if(it!=groups.end())for(int i:it->second)C.add(rows[i].p);}
   sort(nsp.begin(),nsp.end());if(rec(move(ng),move(nsp),C))return true;
  }
  return false;
 }
 bool run(){
  for(int i=0;i<(int)rows.size();i++)groups[rows[i].key].push_back(i);
  for(auto [k,v]:groups)if(k)ks.push_back(k);
  Bas B;for(int i:groups[0])B.add(rows[i].p);
  return rec({}, {0},B);
 }
};
int main(int argc,char**argv){
 string arg=argc>1?argv[1]:"";WEAK=arg=="weak-b";NOB=arg=="no-b";NOJ=arg=="no-j";NON=arg=="no-n";STRICT=arg=="strict-b";
 ifstream in("full.in");int ns;in>>ns;vector<Shape> shapes;vector<vector<Model>> models;
 for(int i=0;i<ns;i++){
  Shape sh;int nm;in>>sh.name>>sh.s>>sh.n>>nm;sh.f=7-sh.s;sh.pts.resize(sh.s);sh.ids.resize(sh.s);for(int &x:sh.pts)in>>x;for(int &x:sh.ids)in>>x;
  shapes.push_back(sh);vector<Model> mm;
  for(int j=0;j<nm;j++){int nx,nr;in>>nx>>nr;vector<U>rr(nr);for(auto&x:rr)in>>x;mm.emplace_back(sh,nx,rr);}
  models.push_back(move(mm));
 }
 int nc;in>>nc;vector<vector<InputRow>> all;vector<array<int,3>> header;
 for(int i=0;i<nc;i++){int si,m,k,nr;in>>si>>m>>k>>nr;header.push_back({si,m,k});vector<InputRow>R(nr);for(auto&row:R){in>>row.a>>row.b;row.w.resize(k);for(int&x:row.w)in>>x;}all.push_back(move(R));}
 ifstream rf("refine.in");int n;rf>>n;map<pair<int,int>,array<long long,7>>stats;
 for(int t=0;t<n;t++){
  int idx,mid,mi,ll;rf>>idx>>mid>>mi>>ll;auto [si,mode,k]=header[idx];auto &M=models[si][mi];auto&R=all[idx];vector<int>key(R.size());for(int&x:key)rf>>x;
  if(WEAK && (si!=0 || mode!=32))continue;
  S s;s.mode=mode;s.u=umax(mode);s.target=M.target;
  for(int i=0;i<(int)R.size();i++){RDat d;V p;if(rowdata(M,R[i],k,d)&&d.calc(ll,k,M.f,p))s.rows.push_back({R[i].a,key[i],p});}
  bool ok=s.run();auto &ct=stats[{si,mode}];ct[0]++;ct[1]+=ok;ct[2]+=s.nodes;ct[3]+=s.bbad;ct[4]+=s.jbad;ct[5]+=s.nbad;ct[6]=max(ct[6],s.nodes);
  if(ok){cout<<"PASS "<<idx<<" "<<mid<<" "<<mi<<" "<<ll<<" key";for(int k:s.wit)cout<<" "<<k;cout<<"\n";if(WEAK){cout<<"MUTANT witness found\n";return 0;}}
 }
 if(WEAK){cout<<"MUTANT no witness\n";return 1;}
 for(auto [sm,ct]:stats){cout<<"SUMMARY "<<shapes[sm.first].name<<" "<<sm.second;for(auto x:ct)cout<<" "<<x;cout<<"\n";}
}

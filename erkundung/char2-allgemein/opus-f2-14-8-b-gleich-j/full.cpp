#include "base.hpp"
int main(int argc,char**argv){
 ifstream in("full.in");int ns;in>>ns;vector<Shape> shapes;vector<vector<Model>> models;
 for(int i=0;i<ns;i++){
  Shape sh;int nm;in>>sh.name>>sh.s>>sh.n>>nm;sh.f=7-sh.s;sh.pts.resize(sh.s);sh.ids.resize(sh.s);for(int &x:sh.pts)in>>x;for(int &x:sh.ids)in>>x;
  shapes.push_back(sh);vector<Model> mm;
  for(int j=0;j<nm;j++){int nx,nr;in>>nx>>nr;vector<U>rr(nr);for(auto&x:rr)in>>x;mm.emplace_back(sh,nx,rr);}
  models.push_back(move(mm));
 }
 int nc;in>>nc;map<pair<int,int>,array<long long,4>>stats;
 for(int idx=0;idx<nc;idx++){
  int si,mode,k,nr;in>>si>>mode>>k>>nr;vector<InputRow>R(nr);for(auto&row:R){in>>row.a>>row.b;row.w.resize(k);for(int&x:row.w)in>>x;}
  if(argc>1&&idx%stoi(argv[1])!=stoi(argv[2]))continue;
  auto &cnt=stats[{si,mode}];cnt[0]++;
  assert(k<=16 && (k&(k-1))==0);
  for(int j=0;j<(int)models[si].size();j++){
   Model &M=models[si][j];cnt[1]++;
   if(nr<M.rt)continue;
   vector<RDat>list;for(auto &r:R){RDat d;if(rowdata(M,r,k,d))list.push_back(move(d));}
   if((int)list.size()<M.rt)continue;
   int size=1;for(int u=0;u<M.f;u++)size*=k;
   for(int ll=0;ll<size;ll++){
    cnt[2]++;
    // compact elimination: need only basis of <=63 rows, allocate once per loop.
    Bas B;for(auto&d:list){V p;if(d.calc(ll,k,M.f,p))B.add(p);}
    if(B.rk<M.rt)continue;
    bool ok=true;for(auto t:M.target)if(!B.has(t)){ok=false;break;}
    if(ok){cnt[3]++;cout<<"PASS "<<idx<<" "<<shapes[si].name<<" "<<mode<<" "<<j<<" "<<ll<<" rank "<<B.rk<<" target "<<M.rt<<"\n";}
   }
  }
  if(cnt[0]%20==0){cerr<<"progress "<<idx<<" "<<shapes[si].name<<" "<<mode<<" "<<cnt[0]<<" "<<cnt[2]<<" "<<cnt[3]<<endl;}
 }
 for(auto [sm,ct]:stats){cout<<"SUMMARY "<<shapes[sm.first].name<<" "<<sm.second;for(auto x:ct)cout<<" "<<x;cout<<"\n";}
}

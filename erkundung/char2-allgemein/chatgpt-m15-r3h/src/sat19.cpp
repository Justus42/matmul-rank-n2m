#include "coupled.h"
template<class Fn> vector<U> constrain(vector<U> bs,Fn fn){
 array<U,3> fb{};vector<U> out;for(U b:bs){int z=fn(b);while(z){int k=31-__builtin_clz(z);if(fb[k]){z^=fn(fb[k]);b^=fb[k];}else{fb[k]=b;break;}}if(!z)out.push_back(b);}return out;
}
int main(int argc,char**argv){
 ifstream f(argv[1]);string line;long long tests=0,passed=0,maxsig=0;map<int,int> hist;
 while(getline(f,line)){if(line.empty())continue;istringstream is(line);string tag,sep;int B,l,W,gap,k;is>>tag>>B>>l>>W>>gap>>k;assert(tag=="PASS"&&B==26&&l==1);vector<int>S(k);for(int&x:S)is>>x;is>>sep;vector<U>T(3);for(U&t:T)is>>t;string wd;int xx;is>>wd>>xx>>wd>>xx>>wd>>xx>>wd;assert(wd=="wp");array<unsigned,8> wp{};for(int p=1;p<8;p++)is>>wp[p];
 int cost=0;for(int p=1;p<8;p++)cost+=__builtin_ctz(__builtin_popcount(wp[p]));assert(cost==1);
 Rel R=rel(T);Bin X(18);for(U t:T)X.add(t);vector<V> goals;for(int p=0;p<3;p++)for(U x:X.ker())goals.push_back(target(p,x));
 array<vector<U>,8> Yp;array<vector<U>,64> O;
 array<vector<U>,8> labels;int I=0,puresum=0;Bin all(6);
 for(int p=1;p<8;p++){Bin L(6);for(U t:T){U z=0;for(int i=0;i<3;i++)if(p>>i&1)z^=(t>>(6*i))&63;L.add(z);all.add(z);}labels[p]=L.ker();puresum+=labels[p].size();
  auto rem=[&](int w){int z=w;for(int j=0;j<8;j++)if(wp[p]>>j&1)z=min(z,w^j);return z;};Yp[p]=constrain(local(p,T),[&](U b){return rem(ylabel(p,b));});
 }
 auto ii=all.ker();assert(ii.size()==1&&puresum==27);I=ii[0];
 for(int a=1;a<64;a++)if(cross(a&7,a>>3))O[a]=local(a,T);
 for(int p=1;p<8;p++){
 // choose polynomial representatives for each independent nonpure w direction
 array<U,3> fb{};vector<pair<int,U>> rep{{0,0}};
 for(U b:Yp[p]){int z=ylabel(p,b);while(z){int j=31-__builtin_clz(z);if(fb[j]){z^=ylabel(p,fb[j]);b^=fb[j];}else{fb[j]=b;break;}}}
 vector<int> wbs;for(U b:fb)if(b){int n=rep.size(),w=ylabel(p,b);wbs.push_back(w);for(int i=0;i<n;i++)rep.push_back({rep[i].first^w,rep[i].second^b});}
 assert(rep.size()==(size_t)__builtin_popcount(wp[p]));
 set<vector<int>> seen;
 for(int F=1;F<64;F++)if(__builtin_parity(F&I)){
  vector<int> evals;for(U a:labels[p])evals.push_back(__builtin_parityll(F&a));if(!seen.insert(evals).second)continue;
  for(int pol=0;pol<(1<<(2*wbs.size()));pol++){
   auto fn=[&](U b){int w=ylabel(p,b),j=0;while(rep[j].first!=w)j++;b^=rep[j].second;int i=__builtin_ctz(p);int s=__builtin_parityll(F&(b>>(6*i)))|(__builtin_parityll(F&(b>>(18+6*i)))<<1);for(int z=0;z<(int)wbs.size();z++)if(j>>z&1)s^=(pol>>(2*z))&3;return s;};
   auto restricted=constrain(Yp[p],fn);Big EY,Y;for(int q=1;q<8;q++)for(U b:(q==p?restricted:Yp[q]))for(int c=1;c<=3;c++){int a=(c&1?q:0)|(c&2?q<<3:0);EY.add(eps(a,b));Y.add(prod(a,b));}
   // One constant xi direction, all raw signatures in a common line.
   Big base=Y;map<V,Big> groups;
   for(int a=1;a<64;a++)if(!O[a].empty()){
    auto ft=[&](U b){V x=red(eps(a,b),EY);x[3]^=xi(a,b,R);return x;};
    map<int,pair<V,U>,greater<int>> fs;
    for(U b:O[a]){V x=ft(b);while(!zero(x)){int j=lead(x);auto it=fs.find(j);if(it==fs.end()){fs[j]={x,b};break;}x=x^it->second.first;b^=it->second.second;}if(zero(x))base.add(prod(a,b));}
    vector<pair<V,U>> vals{{V{},0}};for(auto [j,pair]:fs){int sz=vals.size();for(int i=0;i<sz;i++)vals.push_back({vals[i].first^pair.first,vals[i].second^pair.second});}for(auto [v,b]:vals)if(!zero(v)&&(sigxi(v)==0||sigxi(v)==S.back()))groups[v].add(prod(a,b,1));
   }
   tests++;maxsig=max(maxsig,(long long)groups.size());bool ok=false;
   vector<V> keys;for(auto &[v,g]:groups)keys.push_back(v);
   auto ch=[&](vector<V> vv){if(none_of(vv.begin(),vv.end(),[](V v){return sigxi(v)!=0;}))return false;
     Big all=base;for(int j=0;j<(int)vv.size();j++){auto it=groups.find(vv[j]);if(it!=groups.end())for(V x:it->second.a)if(!zero(x)){bool b=(x[3]>>24)&1;x[3]&=~(1ull<<24);if(b)x[3]^=U(j+1)<<24;all.add(x);}}for(V goal:goals)if(!all.has(goal))return false;return true;};
   for(V v:keys){if(ch({v})){ok=true;break;}for(V w:keys)if(v<w){V t=v^w;if(ch({v,w,t})){ok=true;break;}}if(ok)break;}
   hist[EY.rank]++;
   if(ok){passed++;cout<<line<<" cut "<<p<<' '<<F<<' '<<pol<<"\n";}
  }
 }
 }
}
 cerr<<"saturation tests "<<tests<<" pass "<<passed<<" maxsig "<<maxsig<<" EY hist";for(auto [k,v]:hist)cerr<<' '<<k<<':'<<v;cerr<<"\n";
}

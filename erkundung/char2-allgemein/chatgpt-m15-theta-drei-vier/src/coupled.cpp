#include "core.h"
V red(V x,const Big&B){for(int i=255;i>=0;i--)if((x[i/64]>>(i%64)&1)&&B.a[i][i/64])x=x^B.a[i];return x;}
bool zero(V x){return !(x[0]|x[1]|x[2]|x[3]);}
int lead(V x){for(int i=3;i>=0;i--)if(x[i])return 64*i+63-__builtin_clzll(x[i]);return -1;}
void put(V &x,int k,U b){int q=k/64,r=k%64;x[q]^=b<<r;if(r>46)x[q+1]^=b>>(64-r);}
V eps(int a,U b){V x{};U b0=b&((1ull<<18)-1),b1=b>>18;for(int i=0;i<3;i++){if(a>>i&1){put(x,18*i,b0);put(x,54+18*i,b1);}if(a>>(i+3)&1){put(x,54+18*i,b0);put(x,108+18*i,b1);}}return x;}
int sigxi(V f){return int(f[3]&127);}
struct Case{int B,l,W,gap;vector<int>S;vector<U>T;};
int main(int argc,char**argv){
 int r=atoi(argv[1]),u=atoi(argv[2]),d=18-r,onlyB=atoi(argv[4]);ifstream f(argv[3]);int B,l,W,gap,k;string sep;
 map<pair<vector<U>,int>,vector<Case>> cases;
 while(f>>B>>l>>W>>gap>>k){vector<int>S(k);for(int&x:S)f>>x;f>>sep;vector<U>T(d);for(U&t:T)f>>t;if(B==onlyB)cases[{T,W}].push_back({B,l,W,gap,S,T});}
 long long attempts=0,cap=0,npass=0,maxsig=0,ndone=0; const long long CAP=200000; 
 for(auto [key,cs]:cases){
 auto [T,W]=key;Rel R=rel(T);Bin X(18);for(U t:T)X.add(t);vector<V> goals;for(int p=0;p<3;p++)for(U x:X.ker())goals.push_back(target(p,x));
 Big EY,Y,Pure; vector<pair<int,vector<U>>> OM;
 for(int a=1;a<64;a++){auto L=local(a,T);if(cross(a&7,a>>3)){OM.push_back({a,L});continue;}
 // restrict entire linear right space to W, which is either line or plane in F2^3
 vector<pair<int,U>> basis;array<U,3> fb{};
 auto rem=[&](int s){int best=s;for(int w=0;w<8;w++)if(W>>w&1)best=min(best,s^w);return best;};
 for(U b:L){int s=rem(ylabel(a,b));while(s){int j=31-__builtin_clz(s);if(!fb[j]){fb[j]=b;break;}b^=fb[j];s^=rem(ylabel(a,fb[j]));}if(!s){EY.add(eps(a,b));Y.add(prod(a,b));}}
 }
 // quotient signature := projected raw path mod universal Y span, plus polynomial xi.
 Big base=Y;map<V,Big> groups; // compressed product basis for each exact signature
 for(auto [a,L]:OM){map<int,pair<V,U>,greater<int>> fs;auto feature=[&](U b){V x=red(eps(a,b),EY);x[3]^=xi(a,b,R);return x;};
 for(U b:L){V x=feature(b);while(!zero(x)){int j=lead(x);auto it=fs.find(j);if(it==fs.end()){fs[j]={x,b};break;}x=x^it->second.first;b^=it->second.second;}if(zero(x))base.add(prod(a,b));}
 // If individual feature rank makes enumeration excessive, do not claim exclusion.
 if(fs.size()>18){cap++;cout<<"CAP local "<<onlyB<<' '<<W;for(U t:T)cout<<' '<<t;cout<<"\n";goto nextmodel;}
 vector<pair<V,U>> vals{{V{},0}};for(auto [j,p]:fs){int sz=vals.size();for(int i=0;i<sz;i++)vals.push_back({vals[i].first^p.first,vals[i].second^p.second});}
 for(auto [v,b]:vals)if(!zero(v)){bool keep=false;for(auto C:cs)if(binary_search(C.S.begin(),C.S.end(),sigxi(v))){keep=true;break;}if(!keep)continue;groups[v].add(prod(a,b,sigxi(v)));}
 }
 maxsig=max(maxsig,(long long)groups.size());
 {vector<V> keys;for(auto &p:groups)keys.push_back(p.first);
 for(auto C:cs){vector<V> vv;for(auto v:keys)if(binary_search(C.S.begin(),C.S.end(),sigxi(v)))vv.push_back(v);
 // Need exact span of polynomial features S: no dropping its nonzero directions.
 auto check=[&](vector<V> vs){
   vector<int> xs;for(auto v:vs)xs.push_back(sigxi(v));if(subspace(xs)!=C.S)return false;
   Big span=base;for(auto v:vs){auto it=groups.find(v);if(it!=groups.end())for(auto p:it->second.a)if(!zero(p))span.add(p);}
   for(V t:goals)if(!span.has(t))return false;
   return true;
 };
 bool positive=false,hit=false;long long n=0;set<vector<V>> seen;
 for(auto v:vv){if(++n>CAP){hit=true;break;}if(check({v})){positive=true;break;}
 if(u==2)for(auto w:vv)if(v<w){V t=v^w;vector<V> S{v,w,t};sort(S.begin(),S.end()); // choose at least two occurring vectors, normalize duplicates
 if(!seen.insert(S).second)continue;if(++n>CAP){hit=true;break;}if(check(S)){positive=true;break;}}
 if(positive||hit)break;}
 attempts+=n;
 if(positive||hit){cap+=hit;npass+=positive;cout<<(positive?"PASS ":"CAP ")<<C.B<<' '<<C.l<<' '<<C.W<<' '<<C.gap<<' '<<C.S.size();for(int x:C.S)cout<<' '<<x;cout<<" |";for(U t:T)cout<<' '<<t;cout<<" sig "<<vv.size()<<" nodes "<<n<<" EY "<<EY.rank<<"\n";}
 }
 }
 nextmodel: ndone++;
 }
 cerr<<"r "<<r<<" u "<<u<<" B "<<onlyB<<" groups "<<cases.size()<<" done "<<ndone<<" maxsig "<<maxsig<<" nodes "<<attempts<<" positive "<<npass<<" CAP "<<cap<<"\n";
}

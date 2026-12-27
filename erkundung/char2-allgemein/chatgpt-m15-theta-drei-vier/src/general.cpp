#include "core.h"
V red(V x,const Big&B){for(int i=255;i>=0;i--)if((x[i/64]>>(i%64)&1)&&B.a[i][i/64])x=x^B.a[i];return x;}
bool zero(V x){return !(x[0]|x[1]|x[2]|x[3]);}
int lead(V x){for(int i=3;i>=0;i--)if(x[i])return 64*i+63-__builtin_clzll(x[i]);return -1;}
void put(V &x,int k,U b){int q=k/64,r=k%64;x[q]^=b<<r;if(r>46)x[q+1]^=b>>(64-r);}
V eps(int a,U b){V x{};U b0=b&((1ull<<18)-1),b1=b>>18;for(int i=0;i<3;i++){if(a>>i&1){put(x,18*i,b0);put(x,54+18*i,b1);}if(a>>(i+3)&1){put(x,54+18*i,b0);put(x,108+18*i,b1);}}return x;}
int sigxi(V f){return int(f[3]&127);}
V epsprod(V prod){
 V x{};
 for(int ai=0;ai<6;ai++)for(int j=0;j<36;j++){int k=36*ai+j;if(!(prod[k/64]>>(k%64)&1))continue;int p=ai%3;int r=(j<18)?1:0;int b=j%18;put(x,(ai/3+r)*54+p*18+b,1);}
 return x;
}
V sumcolor(V x){
 // coefficients in basis z0*z1, z0*(z0+z1), z1*(z0+z1).
 // sum = middle coefficient (all three basis vectors have middle coefficient one).
 V y{};for(int j=0;j<54;j++){int k=54+j;if(x[k/64]>>(k%64)&1)y[j/64]^=1ull<<(j%64);}return y;
}
struct Case{int B,l,W,gap;vector<int>S;vector<U>T;};
int main(int argc,char**argv){
 int r=atoi(argv[1]),u=atoi(argv[2]),d=18-r,onlyB=atoi(argv[4]);ifstream f(argv[3]);int B,l,W,gap,k;string sep; bool support=argc>5; int budget=support?atoi(argv[5]):99, lneed=argc>6?atoi(argv[6]):0;
 map<pair<vector<U>,array<unsigned,8>>,vector<Case>> cases;
 string line;
 while(getline(f,line)){istringstream is(line);if(support){string tag;is>>tag;if(tag!="PASS"){cerr<<"upstream CAP or bad row\n";return 4;}}
 if(!(is>>B>>l>>W>>gap>>k))continue;vector<int>S(k);for(int&x:S)is>>x;is>>sep;vector<U>T(d);for(U&t:T)is>>t;if(B!=onlyB||(lneed&&l!=lneed)||gap>2*budget)continue;
 array<unsigned,8> wp{};
 if(!support){for(int p=1;p<8;p++)wp[p]=W;cases[{T,wp}].push_back({B,l,W,gap,S,T});continue;}
 auto rec=[&](auto&&self,int p,int rest)->void{
 if(p==8){cases[{T,wp}].push_back({B,l,W,gap,S,T});return;}
 unsigned X=0;for(int w=0;w<8;w++)if((W>>w&1)&&!__builtin_parity(w&p))X|=1u<<w;
 vector<unsigned> opt{1};for(int w=1;w<8;w++)if(X>>w&1)opt.push_back(1u|(1u<<w));if(__builtin_popcount(X)==4)opt.push_back(X);
 for(unsigned m:opt){int cost=__builtin_ctz(__builtin_popcount(m));if(cost>rest)continue;wp[p]=m;self(self,p+1,rest-cost);}
 };
 rec(rec,1,budget);
 }
 long long attempts=0,cap=0,npass=0,maxsig=0,ndone=0; const long long CAP=200000; 
 for(auto [key,cs]:cases){
 auto [T,wp]=key; int W=cs.front().W;Rel R=rel(T);Bin X(18);for(U t:T)X.add(t);vector<V> goals;for(int p=0;p<3;p++)for(U x:X.ker())goals.push_back(target(p,x));
 Big EY,Y,Pure, P3; vector<pair<int,vector<U>>> OM;
 for(int a=1;a<64;a++){auto L=local(a,T);if(cross(a&7,a>>3)){OM.push_back({a,L});continue;}
 // restrict entire linear right space to W, which is either line or plane in F2^3
 vector<pair<int,U>> basis;array<U,3> fb{};
 array<U,3> f0{};for(U b:L){int s=ylabel(a,b);while(s){int j=31-__builtin_clz(s);if(!f0[j]){f0[j]=b;break;}b^=f0[j];s^=ylabel(a,f0[j]);}if(!s){Pure.add(prod(a,b));P3.add(eps(a,b));}}
 auto rem=[&](int s){int point=(a&7)?a&7:a>>3;int best=s;for(int w=0;w<8;w++)if(wp[point]>>w&1)best=min(best,s^w);return best;};
 for(U b:L){int s=rem(ylabel(a,b));while(s){int j=31-__builtin_clz(s);if(!fb[j]){fb[j]=b;break;}b^=fb[j];s^=rem(ylabel(a,fb[j]));}if(!s){EY.add(eps(a,b));Y.add(prod(a,b));}}
 }
 // quotient signature := projected raw path mod universal Y span, plus polynomial xi.
 Big base;map<V,Big> groups; // compressed product basis for each exact signature
 for(auto [a,L]:OM){map<int,pair<V,U>,greater<int>> fs;auto feature=[&](U b){V x=red(eps(a,b),EY);x[3]^=xi(a,b,R);return x;};
 for(U b:L){V x=feature(b);while(!zero(x)){int j=lead(x);auto it=fs.find(j);if(it==fs.end()){fs[j]={x,b};break;}x=x^it->second.first;b^=it->second.second;}if(zero(x))base.add(prod(a,b));}
 // If individual feature rank makes enumeration excessive, do not claim exclusion.
 if(fs.size()>18){cap++;cout<<"CAP local "<<onlyB<<' '<<W;for(U t:T)cout<<' '<<t;cout<<"\n";goto nextmodel;}
 vector<pair<V,U>> vals{{V{},0}};for(auto [j,p]:fs){int sz=vals.size();for(int i=0;i<sz;i++)vals.push_back({vals[i].first^p.first,vals[i].second^p.second});}
 for(auto [v,b]:vals)if(!zero(v)){bool keep=false;for(auto C:cs)if(binary_search(C.S.begin(),C.S.end(),sigxi(v))){keep=true;break;}if(!keep)continue;groups[v].add(prod(a,b,1));}
 }
 maxsig=max(maxsig,(long long)groups.size());
 {vector<V> keys;for(auto &p:groups)keys.push_back(p.first);
 for(auto C:cs){vector<V> vv;for(auto v:keys)if(binary_search(C.S.begin(),C.S.end(),sigxi(v)))vv.push_back(v);
 // Need exact span of polynomial features S: no dropping its nonzero directions.
 auto check=[&](vector<V> vs){
   vector<int> xs;for(auto v:vs)xs.push_back(sigxi(v));if(subspace(xs)!=C.S)return false;
   Big span=base;map<V,int> labels;labels[V{}]=0;int next=1;
   for(auto v:vs)if(!labels.count(v)){auto prev=labels;for(auto [x,j]:prev)labels[x^v]=j|next;next*=2;}
   for(auto v:vs){auto it=groups.find(v);if(it!=groups.end())for(auto p:it->second.a)if(!zero(p)){bool parity=(p[3]>>24)&1;p[3]&=~(1ull<<24);if(parity)p[3]^=U(labels[v])<<24;span.add(p);}}
   Big total=span;for(auto p:Y.a)if(!zero(p))total.add(p);for(V t:goals)if(!total.has(t))return false;
   // O0 is exact kernel of signature-coordinate map on the universal product span.
   Big O0;for(int j=0;j<216;j++)if(!zero(span.a[j]))O0.add(span.a[j]);
   // Z0 = kernel epsilon on O0. Ecap = epsilon(O0) intersect maximal pure E.
   Big epsbasis, Z0;array<V,256> lift{};
   for(V p:O0.a)if(!zero(p)){V x=epsprod(p);while(!zero(x)){int k=lead(x);if(zero(lift[k])){lift[k]=p;epsbasis.add(x);break;}x=x^epsprod(lift[k]);p=p^lift[k];}if(zero(x))Z0.add(p);}
   Big Dmax=Z0; // add maximal pure target directions, not entire pure Y
   // pure Y span intersection ker epsilon
   array<V,256> lp{};
   for(V p:Y.a)if(!zero(p)){V x=epsprod(p);while(!zero(x)){int k=lead(x);if(zero(lp[k])){lp[k]=p;break;}x=x^epsprod(lp[k]);p=p^lp[k];}if(zero(x))Dmax.add(p);}
   Big Ecap, SC;array<V,256> el{};
   for(V e:epsbasis.a)if(!zero(e)){V x=red(e,P3);while(!zero(x)){int k=lead(x);if(zero(el[k])){el[k]=e;break;}x=x^red(el[k],P3);e=e^el[k];}if(zero(x)){Ecap.add(e);SC.add(sumcolor(e));}}
   int price=Dmax.rank+SC.rank+2*budget+(r==14?3:0);
   if(price<3*r)return false;
   return true;
 };
 bool positive=false,hit=false;long long n=0;set<vector<V>> seen;
 auto visit=[&](auto&&self,vector<V> S,int depth)->void{
   if(positive||hit)return;
   if(depth){if(++n>CAP){hit=true;return;}vector<V> nonzero;for(V x:S)if(!zero(x))nonzero.push_back(x);if(check(nonzero)){positive=true;return;}}
   if(depth==u)return;
   for(V v:vv){if(binary_search(S.begin(),S.end(),v))continue;vector<V> N=S;for(V x:S)N.push_back(x^v);sort(N.begin(),N.end());if(!seen.insert(N).second)continue;self(self,N,depth+1);if(positive||hit)return;}
 };
 visit(visit,vector<V>{V{}},0);
 attempts+=n;
 if(positive||hit){cap+=hit;npass+=positive;cout<<(positive?"PASS ":"CAP ")<<C.B<<' '<<C.l<<' '<<C.W<<' '<<C.gap<<' '<<C.S.size();for(int x:C.S)cout<<' '<<x;cout<<" |";for(U t:T)cout<<' '<<t;cout<<" sig "<<vv.size()<<" nodes "<<n<<" EY "<<EY.rank<<" wp ";for(int p=1;p<8;p++)cout<<wp[p]<<' ';cout<<"\n";}
 }
 }
 nextmodel: ndone++;
 }
 cerr<<"r "<<r<<" u "<<u<<" B "<<onlyB<<" groups "<<cases.size()<<" done "<<ndone<<" maxsig "<<maxsig<<" nodes "<<attempts<<" positive "<<npass<<" CAP "<<cap<<"\n";
}

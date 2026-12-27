#include "coupled.h"
template<class Fn> vector<U> constrain(vector<U> bs,Fn fn){array<U,3> fb{};vector<U> out;for(U b:bs){int z=fn(b);while(z){int k=31-__builtin_clz(z);if(fb[k]){z^=fn(fb[k]);b^=fb[k];}else{fb[k]=b;break;}}if(!z)out.push_back(b);}return out;}
U embed(int p,U eta){U x=0;for(int i=0;i<3;i++)if(p>>i&1)x|=eta<<(6*i);return x;}
V pairprod(int p,U eta,int c){U x=embed(p,eta);return c==0?prod(p,x<<18):c==1?prod(p,x|(x<<18)):prod(p<<3,x|(x<<18));}
V paireps(int p,U eta,int c){U x=embed(p,eta);return c==0?eps(p,x<<18):c==1?eps(p,x|(x<<18)):eps(p<<3,x|(x<<18));}
V tau(int p,U eta){U x=embed(p,eta);return prod(p,x<<18)^prod(p<<3,x);}
vector<V> vecs(const Big&B){vector<V>v;for(auto x:B.a)if(!zero(x))v.push_back(x);return v;}
void add(Big&b,const vector<V>&x){for(V v:x)b.add(v);}
bool cover(const Big&B,const vector<V>&goal){for(V v:goal)if(!B.has(v))return false;return true;}
struct Cand{V P,E;int xi;};
struct Decomp{array<U,3> sub;};
map<int,vector<Decomp>> cache;
vector<U> maskbasis(U mask){Bin b(6);vector<U>v;for(int x=1;x<64;x++)if(mask>>x&1){int r=b.rank();b.add(x);if(b.rank()>r)v.push_back(x);}return v;}
int dim(U mask){return __builtin_ctzll(__builtin_popcountll(mask));}
vector<Decomp>& decomps(int d){
 if(cache.count(d))return cache[d];set<U> ss{1};int N=1<<d;
 for(int k=1;k<N;k++){vector<U> tmp(ss.begin(),ss.end());for(U m:tmp)if(!(m>>k&1)){U t=m;for(int j=0;j<N;j++)if(m>>j&1)t|=1ull<<(j^k);ss.insert(t);}}
 vector<U> S(ss.begin(),ss.end());auto &out=cache[d];
 for(U a:S)for(U b:S)if((a&b)==1){int k=dim(a)+dim(b);if(k>d)continue;U ab=0;for(int x=0;x<N;x++)if(a>>x&1)for(int y=0;y<N;y++)if(b>>y&1)ab|=1ull<<(x^y);
 for(U c:S)if(dim(c)==d-k&&(ab&c)==1)out.push_back({{a,b,c}});}
 return out;
}
struct TesterTwo{
 vector<Cand> OM;vector<V> goals;long long ns=0,nt=0;
 bool operator()(Big Y,Big EY){
  // use complete actual signed products; no arbitrary quotient representatives
  map<V,vector<V>> groups;Big base=Y;
  for(auto c:OM){V v=red(c.E,EY);v[3]^=c.xi;if(zero(v))base.add(c.P);else groups[v].push_back(c.P);}
  Big goal;for(V g:goals)goal.add(red(g,base));vector<V> gv=vecs(goal);
  vector<V> keys;vector<vector<V>> G;map<V,int> idx;
  // signed group bases; each vector's marker is 1. Reduce modulo fixed base
  for(auto &[v,ps]:groups){Big B;for(V p:ps){p=red(p,base);p[3]^=1ull<<24;B.add(p);}idx[v]=keys.size();keys.push_back(v);G.push_back(vecs(B));}
  ns+=keys.size();nt++;
  auto ck=[&](int i,int j,int k){
   if(G[i].size()+(j>=0?G[j].size():0)+(k>=0?G[k].size():0)<gv.size())return false;
   Big B;int ids[3]={i,j,k};for(int c=0;c<3;c++)if(ids[c]>=0)for(V v:G[ids[c]]){bool bit=v[3]>>24&1;v[3]&=~(1ull<<24);if(bit)v[3]^=U(c+1)<<24;B.add(v);}
   return cover(B,gv);
  };
  for(int i=0;i<(int)keys.size();i++)if(sigxi(keys[i])){
   if(ck(i,-1,-1))return true;
   for(int j=0;j<(int)keys.size();j++)if(i!=j){if(sigxi(keys[j])&&j<i)continue;V v=keys[i]^keys[j];int k=idx.count(v)?idx[v]:-1;if(ck(i,j,k))return true;}
  }
  return false;
 }
};
struct Tester{
 int u=1; vector<Cand> OM;vector<V> goals;long long ns=0,nt=0;
 bool operator()(Big Y,Big EY){
  // use complete actual signed products; no arbitrary quotient representatives
  map<V,vector<V>> groups;Big base=Y;
  for(auto c:OM){V v=red(c.E,EY);v[3]^=c.xi;if(zero(v))base.add(c.P);else if(sigxi(v)) groups[v].push_back(c.P);}
  Big goal;for(V g:goals)goal.add(red(g,base));vector<V> gv=vecs(goal);
  ns+=groups.size();nt++;
  for(auto &[v,ps]:groups){if(ps.size()<gv.size())continue;Big B;for(V p:ps){p=red(p,base);p[3]^=1ull<<24;B.add(p);}if(B.rank>=gv.size() && cover(B,gv))return true;}
  return false;
 }
};

int main(int argc,char**argv){int nr=atoi(argv[1]);int epsilon=nr==11?4:3;int u=nr==11?1:2;assert(nr==11||nr==17);ifstream f(argv[2]);string line;vector<U>T{81,1024,16544};Rel R=rel(T);Bin X(18);for(U t:T)X.add(t);Tester one;TesterTwo two;
for(int p=0;p<3;p++)for(U x:X.ker())one.goals.push_back(target(p,x));for(int a=1;a<64;a++)if(cross(a&7,a>>3)){auto bs=local(a,T);vector<U> xs{0};for(U b:bs){int n=xs.size();for(int i=0;i<n;i++)xs.push_back(xs[i]^b);}for(U b:xs)if(b){int s=xi(a,b,R);if(s==0||s==6)one.OM.push_back({prod(a,b),eps(a,b),s});}}two.goals=one.goals;two.OM=one.OM;
array<vector<U>,8> labs,LB;Big pure;
for(int p=1;p<8;p++){Bin L(6);for(U t:T){U z=0;for(int i=0;i<3;i++)if(p>>i&1)z^=(t>>(6*i))&63;L.add(z);}labs[p]=L.ker();for(U b:labs[p])pure.add(tau(p,b));LB[p]=local(p,T);}assert(pure.rank==26);
int n=0,dead=0;long long tests=0;
while(getline(f,line)){if(line.empty())continue;n++;istringstream is(line);string tag,sep;int B,l,W,gap,k;is>>tag>>B>>l>>W>>gap>>k;assert(tag=="PASS"&&B==26);vector<int>S(k);for(int&x:S)is>>x;assert(S==vector<int>({0,6}));is>>sep;vector<U>TT(3);for(U&t:TT)is>>t;assert(TT==T);string wd;int xx;is>>wd>>xx>>wd>>xx>>wd>>xx>>wd;assert(wd=="wp");array<unsigned,8> wp{};int cost=0;for(int p=1;p<8;p++){is>>wp[p];cost+=dim(wp[p]);}assert(cost<=epsilon);int slack=epsilon-cost;
array<vector<V>,8> Y,E;vector<int> ps;for(int p=1;p<8;p++){auto rem=[&](int w){int z=w;for(int j=0;j<8;j++)if(wp[p]>>j&1)z=min(z,w^j);return z;};auto yp=constrain(LB[p],[&](U b){return rem(ylabel(p,b));});for(U b:yp)for(int c=1;c<=3;c++){int a=(c&1?p:0)|(c&2?p<<3:0);Y[p].push_back(prod(a,b));E[p].push_back(eps(a,b));}if(wp[p]==1&&labs[p].size()<=4)ps.push_back(p);}
sort(ps.begin(),ps.end(),[&](int a,int b){return make_pair(labs[a].size(),a)<make_pair(labs[b].size(),b);});
// Each additional exceptional block can hide at most one more ordinary point.
// Test an enclosing choice of exceptional points. A positive relaxed support suffices
// to keep the mark; a bound is never counted as exclusion.
int ordinary=0;for(int p=1;p<8;p++)if(wp[p]==1)ordinary|=1<<p;
vector<int> extras;for(int ex=0;ex<256;ex+=2)if(!(ex&~ordinary)&&__builtin_popcount(ex)==min(slack,__builtin_popcount(ordinary)))extras.push_back(ex);
// Favor cheap cases first; no impact on completeness.
auto choices=[&](int p){vector<pair<vector<V>,vector<V>>> out;auto bs=labs[p];vector<U> lv{0};for(U b:bs){int k=lv.size();for(int i=0;i<k;i++)lv.push_back(lv[i]^b);}for(auto d:decomps(bs.size())){Big a,b;for(int c=0;c<3;c++)for(U j:maskbasis(d.sub[c])){a.add(pairprod(p,lv[j],c));b.add(paireps(p,lv[j],c));}out.push_back({vecs(a),vecs(b)});}return out;};
auto check=[&](Big a,Big b){tests++;return u==1?one(a,b):two(a,b);};
int supports=0,status=0,skip=0;long long start=tests;cout<<"mark "<<n<<" slack "<<slack;
for(int ex:extras){vector<int> sel;for(int p:ps)if(!(ex>>p&1))sel.push_back(p);if(sel.size()>2)sel.resize(2);supports++;
 Big yy=pure,ee;for(int p=1;p<8;p++)if(find(sel.begin(),sel.end(),p)==sel.end()){add(yy,Y[p]);add(ee,E[p]);}
 if(sel.empty()){status=check(yy,ee)?1:0;if(status)break;continue;}
 // First choice cached only in its own local color-product span; actual E quotient recomputed.
 auto C1=choices(sel[0]);vector<pair<vector<V>,vector<V>>> C2;if(sel.size()==2)C2=choices(sel[1]);else C2.push_back({{}, {}});
 vector<int> left,right;Big y1=yy,e1=ee;if(sel.size()==2){add(y1,Y[sel[1]]);add(e1,E[sel[1]]);}
 // Search left-to-right lazily; memoize which right choices pass individual test.
 vector<int> ok2(C2.size(),-1);Big y2=yy,e2=ee;add(y2,Y[sel[0]]);add(e2,E[sel[0]]);
 auto tryrange=[&](size_t ni,size_t nj){for(size_t i=0;i<ni;i++){if(tests-start>3000){status=2;break;}Big a=y1,b=e1;add(a,C1[i].first);add(b,C1[i].second);if(!check(a,b))continue;
  for(size_t j=0;j<nj;j++){if(tests-start>3000){status=2;break;}
   if(ok2[j]<0){if(sel.size()==1)ok2[j]=1;else{Big c=y2,d=e2;add(c,C2[j].first);add(d,C2[j].second);ok2[j]=check(c,d);}}if(!ok2[j])continue;
   Big c=yy,d=ee;add(c,C1[i].first);add(d,C1[i].second);add(c,C2[j].first);add(d,C2[j].second);if(check(c,d)){status=1;cout<<" witness "<<ex<<':'<<sel[0]<<':'<<i;if(sel.size()==2)cout<<':'<<sel[1]<<':'<<j;break;}
  }if(status)break;
 }};
 tryrange(min(size_t(256),C1.size()),min(size_t(256),C2.size()));if(!status)tryrange(C1.size(),C2.size());
 if(status)break;
}
bool fall=status==0;dead+=fall;cout<<" supports "<<supports<<'/'<<extras.size()<<" tests "<<tests-start<<" status "<<status<<" excluded "<<fall<<"\n"<<flush;}
cerr<<"nr "<<nr<<" marks "<<n<<" excluded "<<dead<<" rest "<<n-dead<<" tests "<<tests<<"\n";
}

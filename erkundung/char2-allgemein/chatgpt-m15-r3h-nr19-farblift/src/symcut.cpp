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
struct Tester{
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
int main(int argc,char**argv){
 ifstream f(argv[1]);string line;long long marks=0,total=0,positive=0;int mode=argc>2?atoi(argv[2]):0;
 map<vector<int>,long long> hist;
 vector<U>T{81,1024,16544};Rel R=rel(T);Bin X(18);for(U t:T)X.add(t);Tester test;
 for(int p=0;p<3;p++)for(U x:X.ker())test.goals.push_back(target(p,x));
 for(int a=1;a<64;a++)if(cross(a&7,a>>3)){auto bs=local(a,T);vector<U> xs{0};for(U b:bs){int n=xs.size();for(int i=0;i<n;i++)xs.push_back(xs[i]^b);}for(U b:xs)if(b){int s=xi(a,b,R);if(s==0||s==6)test.OM.push_back({prod(a,b),eps(a,b),s});}}
 // independently certify that all eight shears preserve local linear spaces and xi.
 for(int a=1;a<64;a++){auto L=local(a,T);Bin lb(36);for(U b:L)lb.add(b);int r=lb.rank();for(int sf=0;sf<8;sf++)for(U b:L){U x=b;for(int k=0;k<36;k+=6)if(__builtin_parityll((b>>k)&sf))x^=8ull<<k;Bin C=lb;C.add(x);assert(C.rank()==r);assert(xi(a,x,R)==xi(a,b,R));}}
 cerr<<"OM terms "<<test.OM.size()<<" decomps";for(int d=0;d<=4;d++)cerr<<' '<<d<<':'<<decomps(d).size();cerr<<'\n';
 set<vector<V>> done;
 while(getline(f,line)){if(line.empty())continue;marks++;istringstream is(line);string tag,sep;int B,l,W,gap,k;is>>tag>>B>>l>>W>>gap>>k;assert(tag=="PASS"&&B==26&&l==1);vector<int>S(k);for(int&x:S)is>>x;is>>sep;vector<U>TT(3);for(U&t:TT)is>>t;assert(TT==T);string wd;int xx;is>>wd>>xx>>wd>>xx>>wd>>xx>>wd;assert(wd=="wp");array<unsigned,8> wp{};int special=0;for(int p=1;p<8;p++){is>>wp[p];if(wp[p]>1)special=p;}is>>wd>>xx>>xx>>wd;assert(wd=="cut");int pc,F,pol;is>>pc>>F>>pol;
 array<vector<U>,8> Yp;array<vector<U>,8> labels;
 array<vector<V>,8> Yfull,Efull;Big pure;
 for(int p=1;p<8;p++){Bin L(6);for(U t:T){U z=0;for(int i=0;i<3;i++)if(p>>i&1)z^=(t>>(6*i))&63;L.add(z);}if(p==pc)L.add(F);labels[p]=L.ker();
 auto rem=[&](int w){int z=w;for(int j=0;j<8;j++)if(wp[p]>>j&1)z=min(z,w^j);return z;};Yp[p]=constrain(local(p,T),[&](U b){return rem(ylabel(p,b));});
 if(p==pc){U rep=0;for(U b:Yp[p])if(ylabel(p,b)){rep=b;break;}Yp[p]=constrain(Yp[p],[&](U b){int w=ylabel(p,b);if(w)b^=rep;int i=__builtin_ctz(p);int s=__builtin_parityll(F&(b>>(6*i)))|(__builtin_parityll(F&(b>>(18+6*i)))<<1);return w?s^pol:s;});}
 for(U b:Yp[p])for(int c=1;c<=3;c++){int a=(c&1?p:0)|(c&2?p<<3:0);Yfull[p].push_back(prod(a,b));Efull[p].push_back(eps(a,b));}
 for(U lab:labels[p])pure.add(tau(p,lab));}
 assert(pure.rank==26);
 // Exact orbit reduction by shears of constant label 3.
 // Keep full local Y spaces, label spaces, and exceptional point in canonical key.
 static map<vector<U>,int> orbit;vector<U> best;int bestf=0;
 auto form=[&](vector<U> bs,int n){Bin B(n);for(U b:bs)B.add(b); // canonical basis: reduce lower pivots
   for(int i=0;i<n;i++)if(B.a[i])for(int j=0;j<i;j++)if(B.a[j]&&(B.a[i]>>j&1))B.a[i]^=B.a[j];return B.a;};
 auto shear=[&](U x,int sf,int n){for(int k=0;k<n;k+=6)if(__builtin_parityll((x>>k)&sf))x^=8ull<<k;return x;};
 for(int sf=0;sf<8;sf++){vector<U> key{U(special)};for(int p=1;p<8;p++){vector<U> v,w;for(U l:labels[p])v.push_back(shear(l,sf,6));for(U b:Yp[p])w.push_back(shear(b,sf,36));v=form(v,6);w=form(w,36);key.insert(key.end(),v.begin(),v.end());key.insert(key.end(),w.begin(),w.end());}
  if(best.empty()||key<best){best=key;bestf=sf;}}
 if(orbit.count(best)){cout<<"orbit "<<marks<<" representative "<<orbit[best]<<" normalizer "<<bestf<<"\n";continue;}
 orbit[best]=marks;cout<<"representative "<<marks<<" normalizer "<<bestf<<"\n"<<flush;
 vector<int> ps;for(int p=1;p<8;p++)if(p!=special)ps.push_back(p);sort(ps.begin(),ps.end(),[&](int a,int b){return labels[a].size()<labels[b].size();});
 // choose smallest one or two points, recursive exact colour splits with rest relaxed
 if(mode==0)ps.resize(1);else if(mode==1)ps.resize(2);else if(mode==2)ps.resize(3);
 // deduplicate actual local-cut instances (pure fixed, Y E quotient and label basis)
 Big base=pure,EY;for(int q=1;q<8;q++)if(find(ps.begin(),ps.end(),q)==ps.end()){add(base,Yfull[q]);add(EY,Efull[q]);}
 vector<V> key=vecs(base),e=vecs(EY);key.push_back(V{});key.insert(key.end(),e.begin(),e.end());key.push_back(V{});for(int p:ps){V v{};v[0]=p;for(U l:labels[p])v[0]=(v[0]<<6)|l;key.push_back(v);}
 done.insert(key);
 long long n=0,pass=0;vector<int> tried(ps.size()),alive(ps.size());bool CAP=false;
 vector<vector<pair<Big,Big>>> choices(ps.size());
 bool impossible=false;
 for(int level=0;level<(int)ps.size();level++){
   int p=ps[level],d=labels[p].size();vector<U> labs{0};for(U l:labels[p]){int k=labs.size();for(int i=0;i<k;i++)labs.push_back(labs[i]^l);}
   Big Y=base,E=EY;for(int q:ps)if(q!=p){add(Y,Yfull[q]);add(E,Efull[q]);}
   for(auto dec:decomps(d)){Big YY,EE;for(int c=0;c<3;c++)for(U j:maskbasis(dec.sub[c])){YY.add(pairprod(p,labs[j],c));EE.add(paireps(p,labs[j],c));}
     Big UY=Y,UE=E;add(UY,vecs(YY));add(UE,vecs(EE));n++;tried[level]++;if(test(UY,UE)){alive[level]++;choices[level].push_back({YY,EE});}}
   if(choices[level].empty()){impossible=true;break;}
 }
 long long joined=0;
 if(!impossible){
 vector<pair<Big,Big>> suffix(ps.size()+1);for(int j=(int)ps.size()-1;j>=0;j--){suffix[j]=suffix[j+1];add(suffix[j].first,Yfull[ps[j]]);add(suffix[j].second,Efull[ps[j]]);}
 auto dfs=[&](auto&&self,int level,Big Y,Big E)->void{
  if(level==(int)ps.size()){pass++;return;}
  if(CAP)return;
  for(auto &ch:choices[level]){Big YY=Y,EE=E;add(YY,vecs(ch.first));add(EE,vecs(ch.second));Big UY=YY,UE=EE;add(UY,vecs(suffix[level+1].first));add(UE,vecs(suffix[level+1].second));joined++;if(level==0||test(UY,UE))self(self,level+1,YY,EE);if(joined>200000){CAP=true;return;}}
 };
 dfs(dfs,0,base,EY);
 }
 total+=n+joined;positive+=pass;cout<<"case "<<marks<<" p";for(int p:ps)cout<<' '<<p;cout<<" tested "<<n<<" joined "<<joined<<" pass "<<pass<<" CAP "<<CAP<<" levels";for(int j=0;j<(int)ps.size();j++)cout<<' '<<tried[j]<<':'<<alive[j];cout<<"\n"<<flush;

 }
 cerr<<"input "<<marks<<" distinct "<<done.size()<<" tests "<<total<<" positives "<<positive<<" calls "<<test.nt<<" sig "<<test.ns<<'\n';
}

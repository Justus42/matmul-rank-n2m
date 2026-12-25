#include <bits/stdc++.h>
using namespace std;
using U=uint64_t;
struct Lin {array<int,32>b{};int d=0;bool add(int v){while(v){int i=31-__builtin_clz((unsigned)v);if(b[i])v^=b[i];else{b[i]=v;d++;return true;}}return false;}};
int pc(unsigned n){return __builtin_popcount(n);}
int tn(int p,int k){int v=0;for(int j=0;j<3;j++)if(p>>j&1)v^=k<<(2*j);return v;}
int raw(int p,int q,int x,int y){return tn(p,x) | (tn(p,y)<<6) | (tn(q,x)<<12) | (tn(q,y)<<18);}
int slot(int p,int l){return l ? 1<<(3*(p-1)+l-1):0;}
int closemask(int m){for(int p=0;p<7;p++)if(pc((m>>(3*p))&7)>=2)m|=7<<(3*p);return m;}
int totalLabel(int r){int v=0;for(int j=0;j<7;j++)v^=(r>>(2*j))&3;return v;}
int relProj(int r,int p){return (r>>(2*(p-1)))&3;}
vector<int> span(const vector<int>& a){Lin B;vector<int>s{0};for(int v:a)if(B.add(v)){int n=s.size();for(int i=0;i<n;i++)s.push_back(s[i]^v);}return s;}
U bitsetspan(const vector<int>& a){U v=0;for(int x:span(a))v|=U(1)<<x;return v;}
int rankv(const vector<int>& vs){Lin b;for(int v:vs)b.add(v);return b.d;}
int dim(U m){return __builtin_ctzll((unsigned long long)__builtin_popcountll(m));}
vector<int> bits(U x){vector<int>a;while(x){int i=__builtin_ctzll(x);x&=x-1;a.push_back(i);}return a;}
int labelmask(int m){int v=1;for(int j=0;j<7;j++)v|=((m>>(3*j))&7)<<1;return v;}
using Graph=array<U,4>;
struct Model {
 Graph g{};int k=0,ker=0,im=0;
 array<int,4> lk{},ld{},li{}; // on each K line: kernel dim, total dim, image bitset
 bool full=false;
};
vector<U> pure;
bool unpruned=false;
ofstream cert;
map<tuple<int,int,int>,long long> hist;
map<U,vector<U>> purecache;
vector<U> minpure(U need){
 auto it=purecache.find(need);if(it!=purecache.end())return it->second;
 vector<U> out;for(U s:pure){if((s&need)!=need)continue;bool small=false;for(U t:out)if((s&t)==t){small=true;break;}if(!small||unpruned)out.push_back(s);}
 return purecache[need]=out;
}
void initpure(){
 set<U> pp;for(int p=0;p<8;p++)for(int q=0;q<8;q++)for(int r=0;r<8;r++){
 vector<int>a; if(p)a.push_back(tn(p,1)); if(q)a.push_back(tn(q,2));if(r)a.push_back(tn(r,3));
 U s=bitsetspan(a);bool good=true;for(int k=1;k<4;k++){int n=0;for(int P=0;P<8;P++)n+=(s>>tn(P,k))&1;if(n>2)good=false;}
 if(good)pp.insert(s);
 }
 pure.assign(pp.begin(),pp.end());sort(pure.begin(),pure.end(),[](U a,U b){return make_pair(dim(a),a)<make_pair(dim(b),b);});
}
Graph graph(const vector<int>& vs){Graph g{};for(int v:span(vs))g[v>>6]|=U(1)<<(v&63);return g;}
bool graphok(const Graph&g){for(int i=0;i<4;i++)for(int j=i+1;j<4;j++)if(g[i]&g[j])return false;return true;}
Model mkmodel(Graph g,bool full){
 Model a;a.g=g;a.full=full;int n=0;for(int l=0;l<4;l++){n+=__builtin_popcountll(g[l]);if(g[l])a.im|=1<<l;}
 a.k=__builtin_ctz(n);a.ker=dim(g[0]);
 for(int k=1;k<4;k++){int m=0,n0=0;for(int l=0;l<4;l++){int n=0;for(int p=0;p<8;p++)n+=(g[l]>>tn(p,k))&1;if(n)a.li[k]|=1<<l;m+=n;if(!l)n0=n;}
 a.lk[k]=__builtin_ctz(n0);a.ld[k]=__builtin_ctz(m);}
 return a;
}
int purecost(int r){
 vector<int> ps;for(int p=1;p<8;p++)if(!relProj(r,p))ps.push_back(p|8);
 return ps.size()-rankv(ps);
}
using Lkey=tuple<int,int,int,int>; // closed mask, D dim, gap, max total kern
map<Lkey,vector<Model>> locals;
long long localgen=0;
const vector<Model>& models(int L,int D,int gap,int budget){
 Lkey key{L,D,gap,budget};auto it=locals.find(key);if(it!=locals.end())return it->second;
 ++localgen;
 vector<int> gens;for(int p=1;p<8;p++){int m=(L>>(3*(p-1)))&7;if(m==7){gens.push_back(1<<(2*(p-1)));gens.push_back(2<<(2*(p-1)));}else for(int l=1;l<4;l++)if(m>>(l-1)&1)gens.push_back(l<<(2*(p-1)));}
 vector<int> rels;for(int r:span(gens))if(!totalLabel(r))rels.push_back(r);
 Lin rb;vector<int> basis;for(int r:rels)if(rb.add(r))basis.push_back(r);
 // Ordered coordinate representation of relation space.
 vector<int> R(1<<basis.size());for(int i=1;i<(int)R.size();i++){int j=__builtin_ctz(i);R[i]=R[i^(1<<j)]^basis[j];}
 map<Graph,bool> all;
 for(int h=0;h<(int)R.size();h++){
  bool full=h!=0;int cap=min(budget,D-(full?11:6));if(cap<0)continue;
  bool good=true;vector<int> cheap;int J=0;
  for(int i=0;i<(int)R.size();i++){
    if(pc(i&h)%2){if(purecost(R[i])>gap){good=false;break;}}
    else{cheap.push_back(R[i]);for(int p=1;p<8;p++)J|=slot(p,relProj(R[i],p));}
  }
  if(!good)continue;J=closemask(J);
  // choose basis of cheap subspace; other constraints linear
  Lin cb;vector<int>C;for(int r:cheap)if(cb.add(r))C.push_back(r);
  vector<pair<int,int>> js;for(int p=1;p<8;p++){int m=(J>>(3*(p-1)))&7;if(m==7){js.push_back({p,1});js.push_back({p,2});}else for(int l=1;l<4;l++)if(m>>(l-1)&1)js.push_back({p,l});}
  // Each of the 7 point coefficient spaces injects in K. Enough space?
  if(!js.empty()&&cap==0)continue;
  vector<int> vs;int ks[8][4]={};
  function<void(int,Lin,Lin)> dfs=[&](int at,Lin tg,Lin gg){
   if(tg.d>cap||tg.d!=gg.d)return;
   if(at==(int)js.size()){
    vector<int> needs;for(int r:C){int t=0;for(int p=1;p<8;p++){int l=relProj(r,p);if(l)t^=tn(p,ks[p][l]);}needs.push_back(t);}
    U need=bitsetspan(needs);
    for(U B:minpure(need)){
     vector<int> w=vs;for(int t:bits(B))if(t)w.push_back(t);
     Graph g=graph(w);if(!graphok(g))continue;
     int n=0;for(U y:g)n+=__builtin_popcountll(y);
     if(__builtin_ctz(n)>cap)continue;
     Model a=mkmodel(g,full);if(a.lk[1]>1||a.lk[2]>1||a.lk[3]>1)continue;
     auto it=all.find(g);if(it==all.end())all[g]=full;else it->second=it->second&&full;
    }
    return;
   }
   auto [p,l]=js[at];
   for(int k=1;k<4;k++){
    if(l==2&&ks[p][1]==k)continue;
    int t=tn(p,k),v=t|(l<<6);
    Lin nt=tg,ng=gg;nt.add(t);ng.add(v);
    if(nt.d>cap||nt.d!=ng.d)continue;
    ks[p][l]=k;if(l==2&&ks[p][1])ks[p][3]=ks[p][1]^k;
    vs.push_back(v);dfs(at+1,nt,ng);vs.pop_back();
    if(l==2&&ks[p][1])ks[p][3]=0;ks[p][l]=0;
   }
  };
  dfs(0,Lin(),Lin());
 }
 vector<Model> out;for(auto [g,f]:all)out.push_back(mkmodel(g,f));
 // exact redundancy: if a graph is contained in another, only the smaller lower model is needed.
 sort(out.begin(),out.end(),[](const Model&a,const Model&b){return make_pair(a.k,a.g)<make_pair(b.k,b.g);});
 vector<Model> small;for(auto &a:out){bool red=false;for(auto &b:small){if(b.k>=a.k)break;bool incl=true;for(int l=0;l<4;l++)if((a.g[l]&b.g[l])!=b.g[l])incl=false;if(incl){red=true;break;}}if(!red||unpruned)small.push_back(a);}
 // Saturation is valid for a smaller successful lower-model too; never discard all candidates.
 return locals.emplace(key,move(small)).first->second;
}
int classes(const array<const Model*,3>&a,const vector<int>& cm,int line){
 int n=0;for(int x:cm){bool ok=true;for(int c=0;c<3;c++){int m=line?a[c]->li[line]:a[c]->im; if(!(m>>(x>>(2*c)&3)&1))ok=false;}n+=ok;}
 return n;
}
int labof(const Model&a,int x){for(int l=0;l<4;l++)if(a.g[l]>>x&1)return l;return -1;}
int zerocount(array<const Model*,3> a,const vector<int>&cm){
 int count=0;
 for(int p=1;p<8;p++)for(int q=1;q<8;q++)if(p!=q)for(int x=0;x<4;x++)for(int y=0;y<4;y++)if(x||y){
 int l=labof(*a[0],tn(p,x)),m=labof(*a[1],tn(q,y)),n=labof(*a[2],tn(p^q,x^y));
 if(l<0||m<0||n<0)continue;
 int z=l|(m<<2)|(n<<4);
 if(find(cm.begin(),cm.end(),z)!=cm.end())count++;
 }return count;
}
using Jkey=tuple<array<int,3>,array<int,3>,array<int,3>,int,int,vector<int>>;
map<Jkey,pair<bool,int>> cache;
long long jointcalls=0,jointnodes=0;
bool joint(array<int,3>L,array<int,3>D,array<int,3>gap,int theta,int O,const vector<int>&cm,int mode){
 Jkey key{L,D,gap,theta,O,cm};auto it=cache.find(key);if(it!=cache.end())return it->second.first;
 ++jointcalls;int bud=theta+3;array<const vector<Model>*,3> opts;
 for(int c=0;c<3;c++){opts[c]=&models(L[c],D[c],gap[c],bud);if(opts[c]->empty()){cache.emplace(key,make_pair(false,1));return false;}}
 // enumerate in increasing size
 array<int,3> order{0,1,2};sort(order.begin(),order.end(),[&](int a,int b){return opts[a]->size()<opts[b]->size();});
 array<const Model*,3>a{};int reason=2;
 function<bool(int,int,Lin,int)> dfs=[&](int at,int ksum,Lin B,int bdim){
  if(at==3){
   ++jointnodes;
   int n=classes(a,cm,0);if(bdim+__builtin_ctz(n)>3)return false;
   for(int k=1;k<4;k++){
    int z=classes(a,cm,k),dim=__builtin_ctz(z);
    for(auto X:a)dim+=X->lk[k];
    if(dim>1)return false;
   }
   reason=3;
   if(mode!=1 && mode!=2){
    if(ksum<bud){hist[{ksum,-1,-1}]++;}
   }
   if(ksum==bud && mode!=1){
    int Omax=100;
    for(int c=0;c<3;c++){int u=D[c]-a[c]->k;int s=max(0,(2*u-12)/9);Omax=min(Omax,2*(u+s));}
    Omax=min(Omax,16);
    int zcap=zerocount(a,cm);
    hist[{ksum,Omax,zcap}]++;
    if(cert){cert<<theta<<" "<<O<<" ";for(int x:D)cert<<x<<" ";cert<<cm.size()<<" ";for(int x:cm)cert<<x<<" ";for(auto X:a)for(U s:X->g)cert<<s<<" ";cert<<Omax<<" "<<zcap<<"\n";}
    if(zcap==0&&Omax<O)return false;
   }
   return true;
  }
  int c=order[at];
  for(auto &X:*opts[c]){
   if(ksum+X.k>bud)break;
   if(bdim+X.ker>3)continue;
   Lin nb=B;for(int t:bits(X.g[0]))nb.add(t);
   if(nb.d!=bdim+X.ker)continue;
   a[c]=&X;
   if(dfs(at+1,ksum+X.k,nb,bdim+X.ker))return true;
  }
  return false;
 };
 bool ok=dfs(0,0,Lin(),0);cache.emplace(key,make_pair(ok,ok?0:reason));return ok;
}
struct Key{int idx,l,a;array<int,3> lab;array<int,6> cross;int ref,out;};
struct Row{int id,theta,N,u,out;array<int,3>native,D,gap,mu;vector<int>cm;vector<Key>ks;};
bool readrow(istream& f,Row& r){
 int n,m;if(!(f>>r.id>>r.theta>>r.N>>r.u>>r.out))return false;
 for(auto&a:r.native)f>>a;for(auto&a:r.D)f>>a;for(auto&a:r.gap)f>>a;for(auto&a:r.mu)f>>a;
 f>>n;r.cm.resize(n);for(auto&a:r.cm)f>>a;
 f>>m;r.ks.resize(m);for(auto&k:r.ks){f>>k.idx>>k.l>>k.a;for(auto&a:k.lab)f>>a;for(auto&a:k.cross)f>>a;f>>k.ref>>k.out;}return bool(f);
}
int nbits(Row&r,int m){return pc(m);}
int Osize(string kind){return kind=="u1"?18:17;}
struct Stats{long long rows=0,passed=0,subsets=0,local=0,joint=0,point=0,capcut=0,rankcut=0,refcut=0,masks=0;};
void testrow(Row&r,string kind,Stats& st,ostream&f,int mode){
 st.rows++;int n=r.ks.size();if(n>20)throw runtime_error("too many keys");int out=0,feas=0;
 if(n<r.N){st.capcut++;return;}
 int all=(1<<n)-1;
 // Descending subset size not required: process each exact chosen key set.
 for(int m=all;m;m=(m-1)&all){
   if(pc(m)<r.N)continue;
   ++st.subsets;
   array<Lin,6>cr;array<Lin,64>lk;array<int,3>L=r.native;
   int om=0,rf=0;bool ok=true;
   for(int i=0;i<n;i++)if(m>>i&1){
     Key&k=r.ks[i];if(!lk[k.l].add(k.a)){ok=false;break;}om|=k.out;rf|=k.ref;
     for(int c=0;c<3;c++)L[c]|=k.lab[c];
     for(int j=0;j<6;j++)cr[j].add(k.cross[j]);
   }
   if(!ok||om!=r.out|| (r.u&&!rf)){st.refcut++;continue;}
   for(int j=0;j<6;j++)if(cr[j].d<r.mu[j/2])ok=false;
   if(!ok){st.rankcut++;continue;}
   for(int c=0;c<3;c++)L[c]=closemask(L[c]);
   if(mode==2 || joint(L,r.D,r.gap,r.theta,Osize(kind),r.cm,mode)){
    out|=m;feas++;++st.masks;
    // Once the original support is recovered, further subsets cannot improve its union.
    if(out==all)break;
   }
 }
 if(out){
  st.passed++; f<<r.id<<" "<<feas;for(int i=0;i<n;i++)if(out>>i&1)f<<" "<<r.ks[i].idx;f<<"\n";
 }
}
int main(int argc,char**argv){
 if(argc<3)return 2;
 initpure();
 string kind=argv[1],base=argv[2];int mode=argc>3?atoi(argv[3]):0;unpruned=mode==3;int lim=argc>4?atoi(argv[4]):INT_MAX;
 ifstream in(base+"/"+kind+".txt");ofstream f(base+"/"+kind+".rest");
 if(mode==0||mode==3)cert.open(base+"/"+kind+(mode==3?".unpruned.cert":".cert"));
 Row r;Stats st;
 while(st.rows<lim&&readrow(in,r)){
   testrow(r,kind,st,f,mode);
   if(st.rows%10000==0)cerr<<kind<<" progress "<<st.rows<<" remaining "<<st.passed<<" jointcalls "<<jointcalls<<" jointnodes "<<jointnodes<<" opts "<<locals.size()<<"\n";
 }
 long long gen_before=localgen;
 if(mode==0){
   ofstream out(base+"/"+kind+".fixtures");
   set<tuple<int,int,int,bool,bool>> seen;
   auto emit=[&](Lkey key,const vector<Model>& ms){
       auto [L,D,gap,bud]=key;
       bool anyfull=any_of(ms.begin(),ms.end(),[](auto &m){return m.full;});
       auto cat=make_tuple(D,gap,bud,ms.empty(),anyfull);
       if(!seen.insert(cat).second)return;
       out<<L<<" "<<D<<" "<<gap<<" "<<bud<<" "<<ms.size()<<"\n";
       for(auto &m:ms){for(U g:m.g)out<<g<<" ";out<<"\n";}
   };
   for(auto &[key,ms]:locals)emit(key,ms);
   if(kind=="h4"){
      for(int gap:{0,1}){int L=slot(1,1)|slot(2,1); auto &ms=models(L,11,gap,0);emit({L,11,gap,0},ms);}
   }
 }
 for(auto [k,v]:hist){auto [a,b,c]=k;cout<<"hist "<<a<<" "<<b<<" "<<c<<" "<<v<<"\n";}
 cout<<kind<<" rows "<<st.rows<<" survivors "<<st.passed<<" subsets "<<st.subsets<<" indep/ref-cut "<<st.refcut<<" cross-cut "<<st.rankcut<<" lowcap "<<st.capcut<<" unions "<<st.masks<<" localtypes "<<gen_before<<" jointtypes "<<jointcalls<<" jointnodes "<<jointnodes<<"\n";
}

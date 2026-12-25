#include <bits/stdc++.h>
using namespace std;using U=uint64_t;using Graph=array<U,4>;
vector<U> subspaces;
int tn2(int p,int k){return ((p&1)?k:0) | ((p&2)?k<<2:0) | ((p&4)?k<<4:0);}
int dim(U m){return __builtin_ctzll(__builtin_popcountll(m));}
vector<int> elems(U v){vector<int>s;for(int i=0;i<64;i++)if(v>>i&1)s.push_back(i);return s;}
U shift(U s,int x){U t=0;for(int v:elems(s))t|=U(1)<<(v^x);return t;}
vector<int> basis(U s){U W=1;vector<int>b;for(int i:elems(s))if(!(W>>i&1)){W|=shift(W,i);b.push_back(i);}return b;}
void init(){
 set<U>S{1},old;while(old.size()!=S.size()){old=S;for(U s:old)for(int i=1;i<64;i++)if(!(s>>i&1))S.insert(s|shift(s,i));}
 subspaces.assign(S.begin(),S.end());assert(S.size()==2825);
}
struct Fixture{
 int L,D,gap,bud;
 vector<Graph> lower;
 vector<int> rels,coords;
 vector<vector<int>> H; // indices of cheap relations for each admissible h
 vector<bool> full;
 int d=0;
 void prepare(){
  vector<int> r{0};int labels=0;
  for(int p=0;p<7;p++){
     vector<int> add{0};for(int l=1;l<4;l++)if(L>>(3*p+l-1)&1){add.push_back(l);labels|=1<<l;}
     vector<int> q;for(int a:r)for(int l:add)q.push_back(a|(l<<(2*p)));r.swap(q);
  }
  d=(labels==1<<1||labels==1<<2||labels==1<<3)?1:2;
  for(int a:r){int t=0;for(int p=0;p<7;p++)t^=a>>(2*p)&3;if(!t)rels.push_back(a);}
  sort(rels.begin(),rels.end());
  vector<int> b{0}; for(int a:rels)if(find(b.begin(),b.end(),a)==b.end()){int s=b.size();for(int i=0;i<s;i++)b.push_back(b[i]^a);}
  assert(b.size()==rels.size());
  for(int h=0;h<(int)b.size();h++){
   bool ok=true;vector<int> cheap;
   for(int i=0;i<(int)b.size();i++){
    if(__builtin_popcount((unsigned)(i&h))%2){
      set<int>S{0};int pure=0;for(int p=1;p<8;p++)if(!(b[i]>>(2*(p-1))&3)){pure++;auto T=S;for(int v:S)T.insert(v^(p+8));S.swap(T);}
      if(pure-__builtin_ctz((unsigned)S.size())>gap){ok=false;break;}
    }else cheap.push_back(b[i]);
   }
   if(ok){H.push_back(move(cheap));full.push_back(h!=0);}
  }
 }
 bool passes(const Graph&g,int k){
   // f1 on the zero-label pure part
   for(int a=1;a<4;a++){int n=0;for(int p=0;p<8;p++)n+=(g[0]>>tn2(p,a))&1;if(n>2)return false;}
   U B=1; for(int a=1;a<4;a++)for(int p=1;p<8;p++)if(g[0]>>tn2(p,a)&1)B|=shift(B,tn2(p,a));
   int R[8][4]={};for(int p=1;p<8;p++)for(int l=1;l<4;l++)for(int a=1;a<4;a++)if(g[l]>>tn2(p,a)&1){R[p][l]=tn2(p,a);break;}
   for(int h=0;h<(int)H.size();h++){
    if(D-k<(full[h]?11:6))continue;
    bool ok=true;
    for(int r:H[h]){
      int sum=0;for(int p=1;p<8;p++){
       int l=r>>(2*(p-1))&3;if(l){if(!R[p][l]){ok=false;break;}sum^=R[p][l];}
      }
      if(!ok||!(B>>sum&1)){ok=false;break;}
    }
    if(ok)return true;
   }
   return false;
 }
 void run(){
  prepare();long long count=0;bool all=true;
  // Each emitted lower graph is itself a valid direct local graph (not merely a pattern).
  for(auto &g:lower){int n=0;for(U x:g)n+=__builtin_popcountll(x);assert(passes(g,__builtin_ctz(n)));}
  for(U S:subspaces){
   int k=dim(S);if(k>bud||k>D-6)continue;
   vector<int>b=basis(S);vector<int> words(1<<k);for(int i=1;i<(int)words.size();i++){int j=__builtin_ctz(i);words[i]=words[i^(1<<j)]^b[j];}
   int amax=1<<(d*k);
   // all linear maps: each choice assigns a d-bit label to every basis vector.
   for(int l=0;l<amax;l++){
     Graph g{};g[0]=1;
     vector<int> labs(1<<k);
     for(int i=1;i<(int)words.size();i++){int j=__builtin_ctz(i);labs[i]=labs[i^(1<<j)]^(l>>(d*j)&((1<<d)-1));g[labs[i]]|=U(1)<<words[i];}
     if(!passes(g,k))continue;count++;
     bool incl=false;for(auto &h:lower){bool good=true;for(int l=0;l<4;l++)if((g[l]&h[l])!=h[l])good=false;if(good){incl=true;break;}}
     if(!incl){cerr<<"MISSING "<<L<<" "<<D<<" "<<gap<<" "<<bud<<"\n";exit(7);}
   }
  }
  if((count==0)!=lower.empty()){cerr<<"bad zero\n";exit(7);}
  cout<<L<<" "<<D<<" "<<gap<<" "<<bud<<" lower "<<lower.size()<<" direct "<<count<<"\n";
 }
};
int main(int argc,char**argv){
 init();set<array<int,4>> seen;int n=0;
 // Each file contributes deterministic representative types. Dedup identical type across files.
 for(int i=1;i<argc;i++){ifstream f(argv[i]);Fixture a;int m;while(f>>a.L>>a.D>>a.gap>>a.bud>>m){
   a.lower.resize(m);for(auto&g:a.lower)for(U&v:g)f>>v;
   array<int,4> id{a.L,a.D,a.gap,a.bud};if(!seen.insert(id).second){a=Fixture();continue;}
   // Limit independent survey to representatives selected by primary category, no random filter.
   a.run();++n;a=Fixture();
 }}
 cout<<"local direct checks "<<n<<"\n";
}

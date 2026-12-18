#include <bits/stdc++.h>
using namespace std;
using u=uint64_t;
struct Row{
u p[8]{},n[8]{};
void put(int i,int v){if(v==1)p[i/64]|=1ull<<(i%64);if(v==2)n[i/64]|=1ull<<(i%64);}
};
struct Basis{
Row R[486]; bool has[486]{}; vector<int> used;
bool add(Row a){
 for(int i=0;i<8;i++)while(u m=a.p[i]|a.n[i]){
  int b=__builtin_ctzll(m),k=i*64+b;
  bool neg=(a.n[i]>>b)&1;
  if(!has[k]){if(neg)for(int j=i;j<8;j++)swap(a.p[j],a.n[j]);R[k]=a;has[k]=1;used.push_back(k);return true;}
  const Row &r=R[k];const u *cp=neg?r.p:r.n,*cn=neg?r.n:r.p;
  for(int j=i;j<8;j++){
    u A=a.p[j],B=a.n[j],C=cp[j],D=cn[j],za=~(A|B),zb=~(C|D);
    a.p[j]=(A&zb)|(za&C)|(B&D);
    a.n[j]=(B&zb)|(za&D)|(A&C);
  }
 }
 return false;
}
Row reduce(Row a)const {
for(int k=0;k<486;k++)if(has[k]){
int i=k/64,b=k%64; if(!(((a.p[i]|a.n[i])>>b)&1))continue;
bool neg=(a.n[i]>>b)&1;const Row&r=R[k];const u*cp=neg?r.p:r.n,*cn=neg?r.n:r.p;
for(int j=i;j<8;j++){u A=a.p[j],B=a.n[j],C=cp[j],D=cn[j],za=~(A|B),zb=~(C|D);a.p[j]=(A&zb)|(za&C)|(B&D);a.n[j]=(B&zb)|(za&D)|(A&C);}
}
return a;
}
void rollback(int d){while((int)used.size()>d){has[used.back()]=0;used.pop_back();}}
};
int X[486][6],Y[486][198], I[3][7],Q[3][2][7];
using D=array<int,6>;
int code(D d){
 int a=1;for(int x:d)if(x){a=x;break;}
 int s=0;for(int i=5;i>=0;i--)s=3*s+(d[i]*a)%3;return s;
}
int main(){
 for(int i=0;i<486;i++){string a,b;cin>>a>>b;assert(a.size()==6&&b.size()==198);
 for(int j=0;j<6;j++)X[i][j]=a[j]-'0';for(int j=0;j<198;j++)Y[i][j]=b[j]-'0';}

 struct Pat{int j;array<int,9>I; vector<array<int,9>>L;vector<vector<pair<int,int>>> nz;vector<bitset<364>> graph;int good=0;};
 int P;cin>>P;vector<Pat> pats(P);
 for(auto& d:pats){cin>>d.j;for(auto&i:d.I)cin>>i;d.graph.resize(364);for(int k=0;k<d.j+2;k++){string t;cin>>t;assert(t.size()==9);d.L.push_back({});d.nz.push_back({});for(int i=0;i<9;i++){d.L.back()[i]=t[i]-'0';if(t[i]!='0')d.nz.back().emplace_back(i,t[i]-'0');}}}
 vector<int> ids(729,-1);int nv=0;for(int v=1;v<729;v++){D d;int t=v;for(int&i:d){i=t%3;t/=3;}if(code(d)==v)ids[v]=nv++;}assert(nv==364);
 auto madd=[](Row& x,const Row& y,int c,int nw){for(int j=0;j<nw;j++){u A=x.p[j],B=x.n[j],C=(c==1?y.p[j]:y.n[j]),D=(c==1?y.n[j]:y.p[j]),za=~(A|B),zb=~(C|D);x.p[j]=(A&zb)|(za&C)|(B&D);x.n[j]=(B&zb)|(za&D)|(A&C);}};
 int pow3[9]={1,3,9,27,81,243,729,2187,6561};const int R=2187;int dig[R][7];for(int i=0;i<R;i++)for(int j=0;j<7;j++)dig[i][j]=(i/pow3[j])%3;
auto add3=[&](int a,int b,int c){int v=0;for(int j=0;j<7;j++)v+=((dig[a][j]+c*dig[b][j])%3)*pow3[j];return v;};
vector<vector<vector<int>>> vs(P);vector<vector<bitset<R>>> masks(P);vector<vector<int>> edgeid(P,vector<int>(364*364,-1));
int planes=0, mx=0, hist[487]{};long long tests=0;
  for(int p=0;p<6;p++)for(int q=p+1;q<6;q++){
 vector<array<array<Row,198>,9>> rows(6);
 for(int k=0;k<6;k++)if(k!=p&&k!=q)for(int a=0;a<3;a++)for(int b=0;b<3;b++)
 for(int i=0;i<486;i++){
 int x=(X[i][k]+(3-a)*X[i][p]+(3-b)*X[i][q])%3;
 if(x)for(int j=0;j<198;j++)rows[k][a+3*b][j].put(i,x*Y[i][j]%3);
 }
 D a{},b{};a[p]=b[q]=1;
 function<void(int)> f=[&](int k){
 if(k<6){
  if(k==p||k==q){f(k+1);return;}
  for(a[k]=0;a[k]<(k>p?3:1);a[k]++)for(b[k]=0;b[k]<(k>q?3:1);b[k]++)f(k+1);
  a[k]=b[k]=0;return;
 }
 planes++;Basis E;for(int r=0;r<6;r++)if(r!=p&&r!=q)for(const auto& l:rows[r][a[r]+3*b[r]])E.add(l);
 const int d0=E.used.size();
 D ab,ac;for(int i=0;i<6;i++)ab[i]=(a[i]+b[i])%3,ac[i]=(a[i]+2*b[i])%3;
 int v[4]={ids[code(a)],ids[code(b)],ids[code(ab)],ids[code(ac)]};

 int e=486-d0;hist[e]++;mx=max(mx,e);if(!e)return;int nw=(e+63)/64;Row kr[486];bool active[486]{};int fpos=0;
 for(int k=485;k>=0;k--){
 if(!E.has[k]){kr[k].put(fpos++,1);active[k]=true;continue;}
 for(int j=k/64;j<8;j++){
  u src=E.R[k].p[j]|E.R[k].n[j];if(j==k/64){u c=1ull<<(k%64);src&=~(c|(c-1));}
  while(src){int b=__builtin_ctzll(src);src&=src-1;int p=j*64+b;if(active[p])madd(kr[k],kr[p],((E.R[k].p[j]>>b)&1)?2:1,nw);}
 }
 for(int j=0;j<nw;j++)active[k]|=(kr[k].p[j]|kr[k].n[j])!=0;
 }
 for(auto& o:pats){
  int hit=0;for(int j:o.I)hit+=(int)active[j];if(hit<2)continue;
  tests++;Basis A;
  for(int j=0;j<2;j++){Row z;for(auto [i,c]:o.nz[j])if(active[o.I[i]])madd(z,kr[o.I[i]],c,nw);A.add(z);}

 assert(o.j==7);
 Row residue[7];for(int j=0;j<7;j++){Row z;for(auto [i,c]:o.nz[j+2])if(active[o.I[i]])madd(z,kr[o.I[i]],c,nw);residue[j]=A.reduce(z);}
 int d=A.used.size();for(auto& x:residue)A.add(x);int delta=A.used.size()-d;
 if(delta){
 int h=&o-&pats[0];o.good++;
 vector<int> rel, rspan{0};bitset<R> mr;mr.set(0);
 for(int z=1;z<R&&(int)rel.size()<7-delta;z++)if(!mr[z]){
 Row x;for(int j=0;j<7;j++)if(dig[z][j])madd(x,residue[j],dig[z][j],nw);
 bool zero=true;for(int j=0;j<nw;j++)zero&=(x.p[j]|x.n[j])==0;
 if(zero){rel.push_back(z);int L=rspan.size();for(int j=0;j<L;j++)for(int c:{1,2}){int w=add3(rspan[j],z,c);rspan.push_back(w);mr.set(w);}}
 }
 assert((int)rel.size()==7-delta);int e0=vs[h].size();vs[h].push_back({});masks[h].emplace_back();
 for(int z=0;z<R;z++){bool yes=true;for(int r:rel){int d=0;for(int j=0;j<7;j++)d+=dig[z][j]*dig[r][j];if(d%3){yes=false;break;}}if(yes){vs[h].back().push_back(z);masks[h].back().set(z);}}
 int d2=1;for(int j=0;j<delta;j++)d2*=3;assert(vs[h].back().size()==d2);
 for(int i:v)for(int j:v)if(i!=j){o.graph[i].set(j);edgeid[h][i*364+j]=e0;}
 }
 
 }
  };f(0);
 }

cerr<<"planes "<<planes<<" tests "<<tests<<" max_kernel "<<mx<<"\n";assert(planes==11011);
for(int h=0;h<P;h++){
 vector<int> clique;long long cliques=0, tries=0,ok=0;int max_lab=0;
 function<void(bitset<364>)> outer=[&](bitset<364> p){
 if(clique.size()+p.count()<6||ok)return;
 if(clique.size()==6){
  cliques++;
  auto c=clique;int anchor=0;for(int i=1;i<6;i++)if(vs[h][edgeid[h][c[i]*364+c[(i+1)%6]]].size()<vs[h][edgeid[h][c[anchor]*364+c[(anchor+1)%6]]].size())anchor=i;
  swap(c[0],c[anchor]);
  sort(c.begin()+1,c.end(),[&](int x,int y){return vs[h][edgeid[h][c[0]*364+x]].size()<vs[h][edgeid[h][c[0]*364+y]].size();});
  vector<int> a{0};
  function<void(const vector<int>&)> lab=[&](const vector<int>& span){tries++;max_lab=max(max_lab,(int)a.size()-1);if(a.size()==6){ok++;for(int i:c)cout<<i<<" ";cout<<"labels ";for(int x:a)cout<<x<<" ";cout<<endl;return;}int i=a.size();for(int v:vs[h][edgeid[h][c[0]*364+c[i]]])if(find(span.begin(),span.end(),v)==span.end()){
   bool yes=true;for(int j=1;j<i;j++)if(!masks[h][edgeid[h][c[i]*364+c[j]]][add3(v,a[j],2)]){yes=false;break;}
   if(yes){auto N=span;for(int x:span){N.push_back(add3(x,v,1));N.push_back(add3(x,v,2));}a.push_back(v);lab(N);a.pop_back();if(ok)return;}
  }};
  lab({0});return;
 }
 for(size_t i=p._Find_first();i<364;i=p._Find_next(i)){p.reset(i);clique.push_back(i);outer(p&pats[h].graph[i]);clique.pop_back();if(ok||clique.size()+p.count()<6)break;}
 };
 bitset<364> all;all.set();outer(all);cout<<"compatible tests: cliques="<<cliques<<" tries="<<tries<<" max_independent_partial="<<max_lab<<" passes="<<ok<<endl;
 }
}
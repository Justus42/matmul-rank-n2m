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
 for(int h=0;h<3;h++){for(int& i:I[h])cin>>i;for(auto& r:Q[h]){string s;cin>>s;for(int j=0;j<7;j++)r[j]=s[j]-'0';}}
 Row qr[3][2];for(int h=0;h<3;h++)for(int k=0;k<2;k++)for(int i=0;i<7;i++)qr[h][k].put(I[h][i],Q[h][k][i]);
 vector<int> ids(729,-1);int nv=0;for(int v=1;v<729;v++){D d;int t=v;for(int&i:d){i=t%3;t/=3;}if(code(d)==v)ids[v]=nv++;}assert(nv==364);
 vector<bitset<364>> graph[3];for(auto& g:graph)g.resize(364);
 int edgeid[3][364][364]{};vector<vector<int>> vectors[3];vector<bitset<2187>> masks[3];
int pow3[7]={1,3,9,27,81,243,729};int dig[2187][7];for(int i=0;i<2187;i++)for(int j=0;j<7;j++)dig[i][j]=(i/pow3[j])%3;
auto add3=[&](int a,int b,int c){int v=0;for(int j=0;j<7;j++)v+=((dig[a][j]+c*dig[b][j])%3)*pow3[j];return v;};
int hist[3][8]{},planes=0;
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
 for(int h=0;h<3;h++){
  for(auto& row:qr[h])E.add(row);
  int d=E.used.size();
  Row residue[7];for(int j=0;j<7;j++){Row r;r.put(I[h][j],1);residue[j]=E.reduce(r);}for(auto& r:residue)E.add(r);
  int delta=E.used.size()-d;hist[h][delta]++;
  if(delta){
        vector<int> rel, rspan{0};bitset<2187> mr;mr.set(0);
        for(int z=1;z<2187 && (int)rel.size()<7-delta;z++)if(!mr[z]){
         bool zero=true;
         for(int k=0;k<8&&zero;k++){u p=0,n=0;for(int j=0;j<7;j++)if(dig[z][j]){
          u a=dig[z][j]==1?residue[j].p[k]:residue[j].n[k],b=dig[z][j]==1?residue[j].n[k]:residue[j].p[k],za=~(a|b),zb=~(p|n);
          u P=(p&za)|(zb&a)|(n&b),N=(n&za)|(zb&b)|(p&a);p=P;n=N;
         }zero=(p|n)==0;}
         if(zero){rel.push_back(z);int L=rspan.size();for(int j=0;j<L;j++)for(int c:{1,2}){int w=add3(rspan[j],z,c);rspan.push_back(w);mr.set(w);}}
        }
        assert((int)rel.size()==7-delta);int e=vectors[h].size();vectors[h].push_back({});masks[h].emplace_back();
        for(int z=0;z<2187;z++){bool yes=true;for(int r:rel){int d=0;for(int j=0;j<7;j++)d+=dig[z][j]*dig[r][j];if(d%3){yes=false;break;}}if(yes){vectors[h].back().push_back(z);masks[h].back().set(z);}}
        int d=1;for(int j=0;j<delta;j++)d*=3;assert(vectors[h].back().size()==d);
        for(auto i:v)for(auto j:v)if(i!=j){graph[h][i].set(j);edgeid[h][i][j]=e;}
       }
  E.rollback(d0);
 }
 };f(0);
 }
 cerr<<"planes="<<planes<<"\n";assert(planes==11011);
 for(int h=0;h<3;h++){
 long long edges=0;for(auto g:graph[h])edges+=g.count();cout<<"case "<<h<<" edges "<<edges/2<<" hist ";for(int x:hist[h])cout<<x<<" ";cout<<endl;

 vector<int> clique;long long cliques=0, tries=0,ok=0;int max_lab=0;
 function<void(bitset<364>)> outer=[&](bitset<364> p){
 if(clique.size()+p.count()<6||ok)return;
 if(clique.size()==6){
  cliques++;cout<<"six directions ";for(int v:clique)cout<<(find(ids.begin(),ids.end(),v)-ids.begin())<<" ";cout<<"; edge dimensions ";for(int i=0;i<6;i++)for(int j=i+1;j<6;j++)cout<<vectors[h][edgeid[h][clique[i]][clique[j]]].size()<<" ";cout<<endl;
  auto c=clique;int anchor=0;for(int i=1;i<6;i++)if(vectors[h][edgeid[h][c[i]][c[(i+1)%6]]].size()<vectors[h][edgeid[h][c[anchor]][c[(anchor+1)%6]]].size())anchor=i;
  swap(c[0],c[anchor]);
  sort(c.begin()+1,c.end(),[&](int x,int y){return vectors[h][edgeid[h][c[0]][x]].size()<vectors[h][edgeid[h][c[0]][y]].size();});
  vector<int> a{0};
  function<void(const vector<int>&)> lab=[&](const vector<int>& span){tries++;max_lab=max(max_lab,(int)a.size()-1);if(a.size()==6){ok++;for(int i:c)cout<<i<<" ";cout<<"labels ";for(int x:a)cout<<x<<" ";cout<<endl;return;}int i=a.size();for(int v:vectors[h][edgeid[h][c[0]][c[i]]])if(find(span.begin(),span.end(),v)==span.end()){
   bool yes=true;for(int j=1;j<i;j++)if(!masks[h][edgeid[h][c[i]][c[j]]][add3(v,a[j],2)]){yes=false;break;}
   if(yes){auto N=span;for(int x:span){N.push_back(add3(x,v,1));N.push_back(add3(x,v,2));}a.push_back(v);lab(N);a.pop_back();if(ok)return;}
  }};
  lab({0});return;
 }
 for(size_t i=p._Find_first();i<364;i=p._Find_next(i)){p.reset(i);clique.push_back(i);outer(p&graph[h][i]);clique.pop_back();if(ok||clique.size()+p.count()<6)break;}
 };
 bitset<364> all;all.set();outer(all);for(auto [a,b]:vector<pair<int,int>>{{10,82},{10,171},{82,171}}){cout<<a<<"/"<<b<<":";for(int z:vectors[h][edgeid[h][ids[a]][ids[b]]])cout<<" "<<z;cout<<endl;}cout<<"compatible tests: cliques="<<cliques<<" tries="<<tries<<" max_independent_partial="<<max_lab<<" passes="<<ok<<endl;
 }
}
// Exact scalar incidence vectors E(N) = (sum_r dim(N cap Im_r^(c)))_c for subspaces N of
// Z = {(z0,z1,z2) in S^3 : z0+z1+z2 = 0} of dimension 1..4 (report section 2.5), and the
// M-valued table: EV^M[eps] = Pareto set of sums of scalar vectors over compositions
// eps = eps_1 + ... + eps_j, j <= 4 (splitting off one coordinate functional at a time).
// Only subspaces spanned by special elements (R_c nonempty for some c) matter.
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
int sqm(int p){int v=0;for(int i=0;i<3;i++)for(int j=0;j<3;j++)if((p>>i&1)&&(p>>j&1))v|=1<<(3*i+j);return v;}
int main(int argc,char**argv){
 int EMAX=argc>1?atoi(argv[1]):4;
 auto T=[&](ll a,ll b,ll c)->ll{return a|(b<<9)|(c<<18);};
 vector<set<ll>> IMs(21);
 for(int c=0;c<3;c++)for(int r=1;r<8;r++){
  int d=(c+1)%3,e=(c+2)%3;vector<ll> gens;
  auto put=[&](int vc,int vd,int ve){ll v[3]={0,0,0};v[c]=vc;v[d]=vd;v[e]=ve;return T(v[0],v[1],v[2]);};
  int X=0,Y=0;
  for(int s=1;s<8;s++){int t=s^r;if(s==r||s>t)continue;gens.push_back(put(0,sqm(s)^sqm(t),sqm(s)^sqm(t)));X^=sqm(s);Y^=sqm(t);}
  gens.push_back(put(sqm(r),X,Y));
  set<ll> sp{0};for(auto g:gens){vector<ll> add;for(auto x:sp)add.push_back(x^g);for(auto x:add)sp.insert(x);}
  if(sp.size()!=16){fprintf(stderr,"Im dim\n");return 3;}
  IMs[c*7+r-1]=sp;
 }
 // mask of every element of the union of the Im's (all others have mask 0)
 unordered_map<ll,uint32_t> mask;
 for(int k=0;k<21;k++)for(ll x:IMs[k])if(x)mask[x]|=1u<<k;
 vector<ll> sp;for(auto&[x,m]:mask)sp.push_back(x);sort(sp.begin(),sp.end());
 fprintf(stderr,"special elements %zu\n",sp.size());
 auto mk=[&](ll x)->uint32_t{auto it=mask.find(x);return it==mask.end()?0:it->second;};
 vector<set<array<int,3>>> EV(EMAX+1);
 // enumerate bases (indices increasing), require independence
 int n=sp.size();
 vector<ll> elems;
 function<void(int,int)> rec=[&](int from,int dim){
  if(dim>0){
   // E vector
   array<int,3> E{0,0,0};
   int cnt[21]={0};
   for(ll x:elems){uint32_t m=mk(x);for(int k=0;k<21;k++)if(m>>k&1)cnt[k]++;}
   for(int k=0;k<21;k++){int c=cnt[k],kk=0;while((1<<kk)<c+1)kk++;if((1<<kk)!=c+1){fprintf(stderr,"not subspace\n");exit(3);}E[k/7]+=kk;}
   EV[dim].insert(E);
  }
  if(dim==EMAX)return;
  for(int i=from;i<n;i++){
   ll v=sp[i];bool dep=false;for(ll x:elems)if(x==v){dep=true;break;}
   if(dep||v==0)continue;
   size_t old=elems.size();vector<ll> add;for(ll x:elems)add.push_back(x^v);
   bool indep=true;for(ll x:add)if(x==0)indep=false;
   if(!indep)continue;
   elems.push_back(v);for(ll x:add)elems.push_back(x);
   rec(i+1,dim+1);
   elems.resize(old);
  }
 };
 rec(0,0);
 auto pareto=[&](const set<array<int,3>>&in){set<array<int,3>> out;for(auto&x:in){bool dom=false;for(auto&y:in)if(y!=x&&y[0]>=x[0]&&y[1]>=x[1]&&y[2]>=x[2]){dom=true;break;}if(!dom)out.insert(x);}return out;};
 vector<set<array<int,3>>> PS(EMAX+1),PM(EMAX+1);
 PS[0]={{0,0,0}};for(int e=1;e<=EMAX;e++){PS[e]=pareto(EV[e]);
  // monotone in eps: include smaller dims (a subspace of dim e may have special span of lower dim)
  set<array<int,3>> u=PS[e];for(auto&x:PS[e-1])u.insert(x);PS[e]=pareto(u);}
 // M-valued: sums over compositions with at most 4 parts
 PM[0]={{0,0,0}};
 vector<vector<set<array<int,3>>>> parts(5,vector<set<array<int,3>>>(EMAX+1));
 parts[0][0]={{0,0,0}};
 for(int j=1;j<=4;j++)for(int e=0;e<=EMAX;e++){set<array<int,3>> s;for(int f=0;f<=e;f++)for(auto&a:parts[j-1][e-f])for(auto&b:PS[f])s.insert({a[0]+b[0],a[1]+b[1],a[2]+b[2]});parts[j][e]=pareto(s);}
 for(int e=1;e<=EMAX;e++)PM[e]=parts[4][e];
 for(int e=1;e<=EMAX;e++){
  printf("scalar %d:",e);for(auto&x:PS[e])printf(" %d,%d,%d",x[0],x[1],x[2]);printf("\n");
 }
 for(int e=1;e<=EMAX;e++){
  printf("M %d:",e);for(auto&x:PM[e])printf(" %d,%d,%d",x[0],x[1],x[2]);printf("\n");
 }
}

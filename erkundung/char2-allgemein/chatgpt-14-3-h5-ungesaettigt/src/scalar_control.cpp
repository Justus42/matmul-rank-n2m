#include <array>
#include <vector>
#include <iostream>
#include <cassert>
#include <algorithm>
using namespace std;
struct B{array<int,12>b{};void add(int x){while(x){int i=__builtin_ctz(x);if(!b[i]){b[i]=x;return;}x^=b[i];}}bool in(int x){while(x){int i=__builtin_ctz(x);if(!b[i])return false;x^=b[i];}return true;}};
int prod(int p,int q,int x,int y){int out=0;for(int i=0;i<6;i++)for(int j=0;j<2;j++)if(((i<3?p:q)>>(i%3)&1)&&(j?y:x))out|=1<<(2*i+j);return out;}
struct K{int p,q,a;};
bool upper(int P,int Q,const vector<K>&keys,vector<int>slots,bool drop=false){int pure[3]={1,1,1};B H;for(int s:slots){int c=s/7,p=s%7+1,old=pure[c];for(int v=0;v<8;v++)if(old>>v&1)pure[c]|=1<<(v^p);if(c==0){H.add(prod(p,0,1,1));H.add(prod(p,p,1,0));}else if(c==1){H.add(prod(0,p,1,1));H.add(prod(p,p,0,1));}else{H.add(prod(p,0,0,1));H.add(prod(0,p,1,0));}}
 for(int m=0;m<32;m++){int r[3]={m&1,m>>1&1,m>>2&1},z[3]={m>>3&1,m>>4&1,0};vector<int>ts;bool ok=true;for(auto k:keys){int p[3]={k.p,k.q,k.p^k.q},a=k.a,lab[3]={ (a&1)^(2*(a>>2)),(a>>1&1)^(2*(a>>2)),(a&1)^(a>>1&1)};bool got=false;for(int x=0;x<2;x++)for(int y=0;y<2;y++){int v[3]={x,y,x^y};bool good=true;for(int c=0;c<3;c++){int w=(p[c]*v[c])^((lab[c]&1)?P*r[c]:0)^((lab[c]&2)?Q*z[c]:0);if(!drop&&!(pure[c]>>w&1))good=false;}if(good){got=true;ts.push_back(prod(k.p,k.q,x,y));}}if(!got){ok=false;break;}}
  if(ok){for(int t:ts)H.add(t);H.add(prod(0,P,r[1]^r[2],r[1]));H.add(prod(P,0,r[0],r[0]^r[2]));H.add(prod(P,P,r[0],r[1]));H.add(prod(Q,Q,z[0],z[1]));}}
 for(int p:{1,2,4})if(!H.in(prod(p,0,0,1)^prod(0,p,1,0)))return false;return true;
}
int main(int argc,char**argv){int i,P,Q,n;long long ns=0,nd=0,nt=0,nrows=0;bool drop=argc>1;while(cin>>i>>P>>Q>>n){vector<K>K0(n);for(auto&k:K0)cin>>k.p>>k.q>>k.a;int s,d;cin>>s>>d;vector<int>S(s);for(int&v:S)cin>>v;vector<pair<int,int>>D(d);for(auto&v:D)cin>>v.first>>v.second;int t;cin>>t;vector<array<int,3>>TT(max(0,t));for(auto&v:TT)cin>>v[0]>>v[1]>>v[2];vector<int>ss;vector<pair<int,int>>dd;vector<array<int,3>>tt;for(int a=0;a<21;a++){if(upper(P,Q,K0,{a},drop))ss.push_back(a);for(int b=a;b<21;b++)if(upper(P,Q,K0,{a,b},drop))dd.push_back({a,b});}if(t>=0)for(int a=0;a<21;a++)for(int b=a;b<21;b++)for(int c=b;c<21;c++)if(upper(P,Q,K0,{a,b,c},drop))tt.push_back({a,b,c});if(ss!=S||dd!=D||tt!=TT){if(drop){cout<<"FALSE drop label conditions detected at orbit "<<i<<" singles="<<ss.size()<<"\n";return 1;}cerr<<"mismatch "<<i<<"\n";return 2;}ns+=ss.size();nd+=dd.size();nt+=tt.size();nrows++;}cout<<"independent scalar orbits "<<nrows<<" singles "<<ns<<" pairs "<<nd<<" triples "<<nt<<"\n";return drop?3:0;}

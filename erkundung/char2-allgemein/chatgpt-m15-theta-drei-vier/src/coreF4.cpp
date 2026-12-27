#include <bits/stdc++.h>
using namespace std;using U=uint32_t;using V=__uint128_t;
int mul(int a,int b){return (b&1?a:0)^((b&2)?((a<<1)^((a&2)?7:0)):0);}
int inv(int a){for(int b=1;b<4;b++)if(mul(a,b)==1)return b;abort();}
using Row=vector<int>;
int grank(vector<Row>a){if(a.empty())return 0;int m=a[0].size(),r=0;for(int j=0;j<m;j++){int k=r;while(k<(int)a.size()&&!a[k][j])k++;if(k==(int)a.size())continue;swap(a[r],a[k]);int s=inv(a[r][j]);for(int&x:a[r])x=mul(x,s);for(int i=0;i<(int)a.size();i++)if(i!=r&&a[i][j]){int t=a[i][j];for(int c=j;c<m;c++)a[i][c]^=mul(t,a[r][c]);}r++;}return r;}
struct B {array<U,16>b{};void add(U x){while(x){int k=31-__builtin_clz(x);if(b[k])x^=b[k];else{b[k]=x;return;}}}vector<U> ker(){vector<U>out;for(int i=0;i<16;i++)if(!b[i]){U x=1<<i;for(int j=i+1;j<16;j++)if(b[j]&&__builtin_parity(b[j]&x))x|=1<<j;out.push_back(x);}return out;}};
struct Big {array<V,96>b{};int rank=0;int lead(V x){uint64_t t=x>>64;return t?127-__builtin_clzll(t):63-__builtin_clzll((uint64_t)x);}void add(V x){while(x){int k=lead(x);if(b[k])x^=b[k];else{b[k]=x;rank++;return;}}}bool has(V x){while(x){int k=lead(x);if(!b[k])return false;x^=b[k];}return true;}};
V prod(int a,U b){b=(b>>8)|((b&255)<<8);V out=0;for(int i=0;i<6;i++)if(a>>i&1)out^=V(b)<<(16*i);return out;}
array<Row,3> H;array<int,3> piv;vector<U> base;
int total=0,r8=0,r3=0,pass=0,maxgoal=0;
array<int,7> L;ofstream out("coreF4-rest.txt");
void check(){
 total++;
 vector<Row> G(9,Row(8));
 for(int h=0;h<3;h++)for(int k=0;k<5;k++)if(H[h][k])for(int i=0;i<3;i++)for(int j=0;j<8;j++)if(base[k]>>(8*i+j)&1)G[3*h+i][j]^=H[h][k];
 if(grank(G)!=8)return;r8++;
 vector<Row> Arel(8,Row(9));for(int i=0;i<9;i++)for(int j=0;j<8;j++)Arel[j][i]=G[i][j];
 vector<int> ps;for(int j=0;j<9;j++){int r=ps.size(),k=r;while(k<8&&!Arel[k][j])k++;if(k==8)continue;swap(Arel[k],Arel[r]);int u=inv(Arel[r][j]);for(int &x:Arel[r])x=mul(x,u);for(int i=0;i<8;i++)if(i!=r&&Arel[i][j]){int t=Arel[i][j];for(int h=0;h<9;h++)Arel[i][h]^=mul(t,Arel[r][h]);}ps.push_back(j);}
 assert(ps.size()==8);int free=0;while(find(ps.begin(),ps.end(),free)!=ps.end())free++;Row rel(9);rel[free]=1;for(int i=0;i<8;i++)rel[ps[i]]=Arel[i][free];
 vector<Row> R3(3,Row(3));for(int i=0;i<3;i++)for(int j=0;j<3;j++)R3[i][j]=rel[3*i+j];if(grank(R3)!=3)return;r3++;
 Big S;for(int a=1;a<64;a++){int l[3];for(int i=0;i<3;i++)l[i]=(a>>i&1)^((a>>(3+i)&1)*2);B Q;
 for(int h=0;h<3;h++)for(int i=0;i<3;i++)for(int j=i+1;j<3;j++){
  U r0=0,r1=0;for(int k=0;k<16;k++){
   int c=k<8?1:2;int v=mul(c,mul(l[i],G[3*h+j][k%8])^mul(l[j],G[3*h+i][k%8]));
   if(v&1)r0|=1u<<k;if(v&2)r1|=1u<<k;
  }Q.add(r0);Q.add(r1);
 }for(U b:Q.ker())S.add(prod(a,b));}
 Big A=S; for(int p=0;p<3;p++)for(int j=0;j<8;j++){V t=(V(1)<<(16*p+j))^(V(1)<<(16*(p+3)+8+j));A.add(t);}
 int goal=24-(A.rank-S.rank);maxgoal=max(maxgoal,goal);
 if(goal==24){pass++;for(int q:L)out<<q<<' ';for(auto h:H)for(int c:h)out<<c<<' ';out<<'\n';}
}
void fill(int k,vector<pair<int,int>>&free){if(k==(int)free.size()){check();return;}auto [i,j]=free[k];for(int v=0;v<4;v++){H[i][j]=v;fill(k+1,free);}}
void pivots(int i,int p){if(i==3){vector<pair<int,int>> free;for(int j=0;j<3;j++){H[j]=Row(5);H[j][piv[j]]=1;for(int k=piv[j]+1;k<5;k++)if(find(piv.begin(),piv.end(),k)==piv.end())free.push_back({j,k});}fill(0,free);return;}for(int k=p;k<=5-(3-i);k++){piv[i]=k;pivots(i+1,k+1);}}
int main(){ifstream f("core-models.txt");while(f>>L[0]){for(int i=1;i<7;i++)f>>L[i];base.resize(5);for(auto&x:base)f>>x;total=r8=r3=pass=maxgoal=0;pivots(0,0);assert(total==5797);for(int x:L)cout<<x<<' ';cout<<"H "<<total<<" rank8 "<<r8<<" R3 "<<r3<<" Brent-max "<<maxgoal<<" pass "<<pass<<"\n";}}

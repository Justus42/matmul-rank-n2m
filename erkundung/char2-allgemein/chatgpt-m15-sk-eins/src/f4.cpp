#include <bits/stdc++.h>
using namespace std; using U=uint32_t;using V=__uint128_t;
int mul(int a,int b){int x=0;if(b&1)x^=a;if(b&2)x^=(a<<1)^((a&2)?7:0);return x;}
U scale(U a,int b){U x=0;for(int k=0;k<8;k++)x|=mul((a>>(2*k))&3,b)<<(2*k);return x;}
int dot4(U a,U b){int x=0;for(int k=0;k<8;k++)x^=mul((a>>(2*k))&3,(b>>(2*k))&3);return x;}
U lift(U a){U x=0;for(int k=0;k<8;k++)if(a>>k&1)x|=1<<(2*k);return x;}
struct B{array<U,8>b{};int r=0;void add(U x){for(int i=7;i>=0;i--)if(int c=x>>(2*i)&3){if(b[i])x^=scale(b[i],c);else{b[i]=scale(x,c==1?1:c==2?3:2);r++;return;}}}vector<U> ker(int n){vector<U>v;for(int i=0;i<n;i++)if(!b[i]){U x=1<<(2*i);for(int j=i+1;j<n;j++)if(b[j])x|=dot4(b[j],x)<<(2*j);v.push_back(x);}return v;}};
pair<U,U> canon(U x,U y){B b;b.add(x);b.add(y);assert(b.r==2);for(int i=0;i<8;i++)if(b.b[i]){for(int j=i+1;j<8;j++)if(b.b[j])b.b[j]^=scale(b.b[i],b.b[j]>>(2*i)&3);}vector<U> a;for(auto x:b.b)if(x)a.push_back(x);return {a[0],a[1]};}
U lc(const vector<U>&b,U a){U v=0;for(int i=0;i<(int)b.size();i++)v^=scale(b[i],(a>>(2*i))&3);return v;}
int hi(U x){return (31-__builtin_clz(x))/2;}
vector<U> proj(int n){vector<U>v;for(U x=1;x<(1u<<(2*n));x++)if((x>>(2*hi(x))&3)==1)v.push_back(x);return v;}
array<array<U,6>,3> T; // for each row coordinate, T basis vectors with 7 labels
array<U,3> eval(U n){array<U,3>o{};for(int i=0;i<3;i++)for(int j=0;j<6;j++)o[i]|=dot4(n,T[i][j])<<(2*j);return o;}
int main(){vector<pair<U,U>> ps;set<pair<U,U>> s;auto p4=proj(4);for(U x:p4)for(U y:p4)if(x<y)s.insert(canon(x,y));assert(s.size()==357);ps={s.begin(),s.end()};auto pl=proj(6);assert(pl.size()==1365);
 ifstream f("input/tables.txt");ofstream out("f4.txt");int rep=0;U a;while(f>>a){for(int j=0;j<6;j++){if(j)f>>a;for(int i=0;i<3;i++)T[i][j]=lift(a>>(7*i)&127);}long long rk3=0,rk5=0,pure=0;set<pair<U,U>> unique;
  for(U l:pl){B b;vector<U> rows;for(int i=0;i<3;i++){U x=0;for(int j=0;j<6;j++)x^=scale(T[i][j],l>>(2*j)&3);b.add(x);}if(b.r!=3)continue;rk3++;auto E=b.ker(7);assert(E.size()==4);array<array<U,3>,256> ev;array<U,256> en;for(U x=0;x<256;x++){en[x]=lc(E,x);ev[x]=eval(en[x]);}
   for(auto [x,y]:ps){B c;for(int i=0;i<3;i++){c.add(ev[x][i]);c.add(ev[y][i]);}if(c.r!=5)continue;rk5++;int p0=0;for(int p=1;p<8;p++){U u=0,v=0;for(int i=0;i<3;i++)if(p>>i&1){u^=ev[x][i];v^=ev[y][i];}if(!u||!v||u==v||u==scale(v,2)||u==scale(v,3)){assert(!p0);p0=p;}}if(!p0)continue;pure++;auto [n1,n2]=canon(en[x],en[y]);assert(unique.insert({n1,n2}).second);out<<rep<<' '<<n1<<' '<<n2<<' '<<p0<<' '<<l<<'\n';}
  }cout<<rep<<" rank3 "<<rk3<<" rank5 "<<rk5<<" pure "<<pure<<endl;rep++;
 }
return 0;
}

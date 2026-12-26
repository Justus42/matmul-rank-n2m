#include <bits/stdc++.h>
using namespace std;
struct Basis{int a[12]={};bool add(int x){while(x){int i=31-__builtin_clz(x);if(a[i])x^=a[i];else{a[i]=x;return true;}}return false;}bool has(int x)const{while(x){int i=31-__builtin_clz(x);if(!a[i])return false;x^=a[i];}return true;}};
int prod(int p,int q,int x,int y){return (p*x)|((p*y)<<3)|((q*x)<<6)|((q*y)<<9);}
void pairprod(Basis& B,int c,int p){if(c==0){B.add(prod(p,0,1,1));B.add(prod(p,p,1,0));}if(c==1){B.add(prod(0,p,1,1));B.add(prod(p,p,0,1));}if(c==2){B.add(prod(p,0,0,1));B.add(prod(0,p,1,0));}}
void pack(Basis&B,int p,int r){int x=r&1,y=(r>>1)&1,z=(r>>2)&1;B.add(prod(0,p,y^z,y));B.add(prod(p,0,x,x^z));B.add(prod(p,p,x,y));}
struct Key{int p,q,a,b;};
bool test(const vector<Key>&S,const vector<int>&slots,bool lax=false){
 Basis B;int masks[3]={1,1,1};
 for(int s:slots){int c=s/7,p=s%7+1,m=masks[c];for(int x=0;x<8;x++)if(m>>x&1)masks[c]|=1<<(x^p);pairprod(B,c,p);}
 for(int r=0;r<64;r++){vector<int>M;bool ok=true;
  for(auto K:S){int p[3]={K.p,K.q,K.p^K.q},t[3]={K.a,K.b,K.a^K.b};int found=0;
   for(int v=0;v<4;v++){int x=v&1,y=v>>1,w[3]={x,y,x^y};bool good=true;
    for(int c=0;c<3;c++){int z=p[c]*w[c]^((t[c]&1)?((r>>c)&1):0)^((t[c]&2)?(2*((r>>(c+3))&1)):0);if(!lax&&!(masks[c]>>z&1)){good=false;break;}}
    if(good){found=1;M.push_back(prod(K.p,K.q,x,y));}}
   if(!found){ok=false;break;}
  }
  if(ok){pack(B,1,r&7);pack(B,2,r>>3);for(int x:M)B.add(x);}
  if(B.has(1*72)&&B.has(2*72)&&B.has(4*72))return true;
 }return false;
}
int main(int argc,char**argv){bool bad=argc>1;int id,n;while(cin>>id>>n){vector<Key>S(n);for(auto&k:S)cin>>k.p>>k.q>>k.a>>k.b;
 vector<int>sing;vector<pair<int,int>>duo;vector<vector<int>>tri;for(int u=0;u<21;u++)if(test(S,{u},bad))sing.push_back(u);
 for(int u=0;u<21;u++)for(int v=u;v<21;v++)if(test(S,{u,v},bad))duo.emplace_back(u,v);
 cout<<id<<" "<<sing.size();for(int x:sing)cout<<" "<<x;cout<<" "<<duo.size();for(auto [x,y]:duo)cout<<" "<<x<<" "<<y;cout<<"\n";
 if(bad)return 0;
}return 0;}

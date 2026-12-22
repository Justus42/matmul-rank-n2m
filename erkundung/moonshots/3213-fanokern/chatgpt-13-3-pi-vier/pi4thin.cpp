#include <bits/stdc++.h>
using namespace std;
struct Bits{
 array<uint64_t,10> m{};
 bool operator<(const Bits& o)const{return m<o.m;}
 bool operator==(const Bits& o)const{return m==o.m;}
 void set(int i){m[i/64]|=1ull<<(i%64);}
 bool get(int i)const{return (m[i/64]>>(i%64))&1;}
 int num()const{int s=0;for(auto u:m)s+=__builtin_popcountll(u);return s;}
};
Bits operator&(const Bits&a,const Bits&b){Bits c;for(int i=0;i<10;i++)c.m[i]=a.m[i]&b.m[i];return c;}
struct Bas{uint64_t t[48]={};int n=0;void add(uint64_t u){while(u){int j=63-__builtin_clzll(u);if(t[j])u^=t[j];else{t[j]=u;++n;return;}}}};
int chan(int c,int P){return P<<(3*c);}
int path(int a,int b){int p=a&7,q=a>>3,x=b&1,y=b>>1;return p*x ^ (q*y<<3) ^ ((p^q)*(x^y)<<6);}
bool om(int a){return (a&7)&&(a>>3)&&(a&7)!=(a>>3);}
struct Case{int pure; array<int,16> pr{};Bits mask;};
int main(){
 vector<int> oms;for(int a=1;a<64;a++)if(om(a))oms.push_back(a);
 constexpr int cap=8;
 vector<Case> cs; 
 for(int c=0;c<3;c++)for(int P=4;P<8;P++)for(int enc=0;enc<64;enc++){
     Case t; t.pure=chan(c,P);
     int w[2][3];for(int i=0;i<2;i++)for(int j=0;j<3;j++)
       w[i][j]=(enc>>(3*i+j)&1)?chan(j,i?2:1):0;
     int T[4]={w[0][0]^w[0][1],w[0][0]^w[0][2],w[1][0]^w[1][1],w[1][0]^w[1][2]};
     for(int x=1;x<16;x++){int i=__builtin_ctz((unsigned)x);t.pr[x]=t.pr[x^(1<<i)]^T[i];}
     for(int z=0;z<(int)oms.size();z++)for(int x=1;x<16;x++)for(int b=0;b<4;b++){
       int p=path(oms[z],b);if(p==t.pr[x]||p==(t.pr[x]^t.pure))t.mask.set(15*z+x-1);
     }
     if(t.mask.num()<cap)continue;
     set<int> LL;for(int z:t.pr){LL.insert(z);LL.insert(z^t.pure);}
     Bas S;for(int a=1;a<64;a++)for(int b=1;b<4;b++)if(LL.count(path(a,b))){
         int z=0;for(int h=0;h<6;h++)if(a>>h&1)z^=b<<(2*h);S.add(z);
     }
     if(S.n!=3+__builtin_ctz((unsigned)LL.size()))continue;
     cs.push_back(t);
 }
 for(int n:{1,2,3}){
   uint64_t count=0,dependent=0;map<int,uint64_t> H;
   auto go=[&](auto &self,int j,int lo,Bits R,array<const Case*,3> TT)->void{
      if(j==n){
        ++count;
        for(int x=1;x<16;x++){
          bool zero=true;
          for(int u=0;u<n;u++)if(TT[u]->pr[x]&&TT[u]->pr[x]!=TT[u]->pure)zero=false;
          if(zero){++dependent;return;}
        }
        Bas S; 
        for(int a=1;a<64;a++)for(int x=0;x<16;x++){
          int r=0, dd[3]={};bool ok=true;
          for(int u=0;u<n;u++){
            int b=-1;
            for(int y=0;y<4;y++)if(path(a,y)==TT[u]->pr[x]||path(a,y)==(TT[u]->pr[x]^TT[u]->pure)){
                if(b<0)b=y;else dd[u]=(b^y)<<(2*u);
            }
            if(b<0){ok=false;break;}r^=b<<(2*u);
          }
          if(!ok)continue;
          auto prod=[&](int rr){uint64_t w=0;for(int h=0;h<6;h++)if(a>>h&1)w^=uint64_t(rr)<<(2*n*h);return w;};
          S.add(prod(r));for(int u=0;u<n;u++)if(dd[u])S.add(prod(dd[u]));
        }
        H[S.n]++;
        return;
      }
      for(int i=lo;i<int(cs.size());++i){
          auto C=R&cs[i].mask;
          if(C.num()<cap)continue;
          TT[j]=&cs[i];self(self,j+1,i,C,TT);
      }
   };
   Bits r;for(auto &u:r.m)u=~0ull;
   go(go,0,0,r,{});
   cout<<n<<" checked "<<count<<" dependent "<<dependent<<" target "<<4*n+4<<"\n";
   for(auto [r,c]:H)cout<<r<<" "<<c<<"\n";
 }
}

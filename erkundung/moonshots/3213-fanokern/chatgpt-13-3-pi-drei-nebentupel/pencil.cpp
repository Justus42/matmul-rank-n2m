#include <array>
#include <map>
#include <iostream>
#include <cstdint>
using namespace std;
struct Basis{
 array<uint64_t,33> b{};int r=0;
 void add(uint64_t x){while(x){int i=63-__builtin_clzll(x);if(b[i])x^=b[i];else{b[i]=x;r++;return;}}}
};
uint64_t ten(int p,int x){uint64_t a=0;for(int i=0;i<3;i++)if(p>>i&1)a^=uint64_t(x)<<(11*i);return a;}
int right(int p,int a,int s){int x=s<<9;for(int i=0;i<3;i++)if(a>>i&1)x^=p<<(3*i);return x;}
int eta(int x,int a,int b){return (__builtin_parity(unsigned(x&a)))|(__builtin_parity(unsigned(x&b))<<1);}
bool align(int R,int v){return !v||v==(R&3);}
int main(){
 map<pair<int,int>,int> hist;
 int seen=0;
 // Normalize eta by adding each of three projected h_j and ψ to kill first row's bits at 0,3,6,9.
 for(int a=0;a<2048;a++)if(!(a&((1<<0)|(1<<3)|(1<<6)|(1<<9))))
 for(int b=0;b<2048;b++)if(a||b){
  seen++;Basis B;
  for(int P=1;P<8;P++)for(int s=0;s<2;s++)for(int h=0;h<8;h++){
   int x=right(P,h,s*(P&3));
   if(align(P,eta(x,a,b)))B.add(ten(P,x));
  }
  int r=B.r;if(r<21)continue;
  for(int p=1;p<8;p++)for(int q=1;q<8;q++)if(p!=q){
   int R=p^q;int bb=p&3,cc=q&3;
   bool inside=(p==4||q==4||R==4);
   for(int h=0;h<8;h++)
   for(int s=0;s<2;s++)for(int t=0;t<2;t++){
    int u,v;
    if(!inside){if(s!=t)continue;u=bb*s;v=cc*t;}
    else{int k=bb?bb:cc;u=k*s;v=k*t;}
    int x=right(p,h,u),y=right(q,h,v);
    int ex=eta(x,a,b),ey=eta(y,a,b);
    bool ok;
    if(!inside)ok=align(p,ex)&&align(q,ey)&&align(R,ex^ey);
    else{int k=bb?bb:cc;ok=(ex==0||ex==k)&&(ey==0||ey==k);}
    if(ok)B.add(ten(q,x));
   }
  }
  hist[{r,B.r}]++;
 }
 cout<<"forms "<<seen<<"\n";
 for(auto [k,v]:hist)cout<<k.first<<" "<<k.second<<" "<<v<<"\n";
}

#include <cstdio>
#include <vector>
#include <array>
using namespace std;
int pc(unsigned n){return __builtin_popcount(n);}
int main(){
 for(int h:{7,11,15,75}){
  vector<array<int,3>> f; vector<int> line;
  for(int p=1;p<8;++p)if(h>>(p-1)&1)for(int q=1;q<8;++q)if(q!=p){
   int n=1;while(pc(n&p)%2 || pc(n&q)%2)++n;
   f.push_back({p,q,p^q}); line.push_back(n);
  }
  for(unsigned s=1;s<(1u<<f.size());++s){
   int N=pc(s);if(N<9||N>12)continue;
   array<int,3>a{},b{};int L=0;
   for(unsigned t=s;t;t&=t-1){int j=__builtin_ctz(t);L|=1<<line[j];
    for(int c=0;c<3;c++){int k=1<<(f[j][c]-1);b[c]|=a[c]&k;a[c]|=k;}
   }
   if(a[0]!=h||a!=b||pc(L)<6||pc(a[0])+pc(a[1])+pc(a[2])>N+1||pc(a[1])>4||pc(a[2])>6)continue;
   printf("%d ",h);for(unsigned t=s;t;t&=t-1){auto z=f[__builtin_ctz(t)];printf("%d ",100*z[0]+10*z[1]+z[2]);} puts("");
  }
 }
}

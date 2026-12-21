#include <cstdio>
#include <vector>
#include <array>
#include <cstdlib>
using namespace std;
int main(int argc,char**argv){
  if(argc!=4 && argc!=5) return 2;
  int H=0; for(int i=1;i<argc;i++)H|=1<<(atoi(argv[i])-1);
  vector<array<int,3>> f;
  vector<int> line;
  for(int p=1;p<8;p++)if(H>>(p-1)&1)for(int q=1;q<8;q++)if(q!=p){
    int r=p^q,n=1;
    while(__builtin_parity(n&p)||__builtin_parity(n&q))++n;
    f.push_back({p,q,r}); line.push_back(n);
  }
  for(unsigned s=0;s<(1u<<f.size());s++){
    int N=__builtin_popcount(s);
    if(N<9||N>16-(6-(argc-1)))continue;
    int a=0,b=0,c=0,A=0,B=0,C=0,lines=0;
    for(unsigned t=s;t;t&=t-1){
      int j=__builtin_ctz(t),x=1<<(f[j][0]-1),y=1<<(f[j][1]-1),z=1<<(f[j][2]-1);
      A|=a&x;a|=x; B|=b&y;b|=y; C|=c&z;c|=z; lines|=1<<line[j];
    }
    if(a!=H||A!=a||B!=b||C!=c||__builtin_popcount(lines)<6||
       __builtin_popcount(a)+__builtin_popcount(b)+__builtin_popcount(c)>N+1)continue;
    for(unsigned t=s;t;t&=t-1)printf("%d ",__builtin_ctz(t));
    puts("");
  }
}

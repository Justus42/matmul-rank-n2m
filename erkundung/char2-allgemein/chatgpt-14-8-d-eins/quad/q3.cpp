#include <bits/stdc++.h>
using namespace std;using U=uint64_t;
struct B{int b[16]={};int n=0;void add(int x){while(x){int i=31-__builtin_clz(x);if(b[i])x^=b[i];else{b[i]=x;n++;return;}}}U key(){for(int i=0;i<16;i++)if(b[i])for(int j=i+1;j<16;j++)if(b[j]>>i&1)b[j]^=b[i];U x=0;int k=0;for(int i=0;i<9;i++)if(b[i])x|=U(b[i])<<(9*k++);return x;}};
int ev(int x,int p){int v=0;for(int i=0;i<3;i++)v|=(__builtin_popcount((x>>(3*i))&7&p)&1)<<i;return v;}
int lift(int x,array<int,3> g){int a=0;for(int i=0;i<3;i++)if(x>>i&1)a^=g[i];return a;}
int main(){
 vector<array<int,3>> gl;for(int a=1;a<8;a++)for(int b=1;b<8;b++)for(int c=1;c<8;c++){B x;x.add(a);x.add(b);x.add(c);if(x.n==3)gl.push_back({a,b,c});}
 unordered_set<U> todo;int all=0;
 for(int mask=0;mask<512;mask++)if(__builtin_popcount(mask)==4){
  vector<int> piv;vector<pair<int,int>> free;for(int i=0;i<9;i++)if(mask>>i&1){piv.push_back(i);for(int j=0;j<i;j++)if(!(mask>>j&1))free.push_back({int(piv.size())-1,j});}
  for(int m=0;m<(1<<free.size());m++){array<int,4> q;for(int i=0;i<4;i++)q[i]=1<<piv[i];for(int i=0;i<(int)free.size();i++)if(m>>i&1)q[free[i].first]|=1<<free[i].second;
   int price=0;for(int p=1;p<8;p++){B b;for(int x:q)b.add(ev(x,p));price+=max(2,b.n);}all++;if(price>18)continue;U k=0;for(int i=0;i<4;i++)k|=U(q[i])<<(9*i);todo.insert(k);
  }
 }
 cerr<<"all "<<all<<" eligible "<<todo.size()<<endl;
 int n=0;long sum=0;while(!todo.empty()){
  U k=*min_element(todo.begin(),todo.end());array<int,4> q;for(int i=0;i<4;i++)q[i]=(k>>(9*i))&511;
  unordered_set<U> orbit;
  for(auto g:gl)for(auto h:gl){B b;for(int x:q){array<int,3> col;for(int i=0;i<3;i++)col[i]=lift((x>>(3*i))&7,g);int y=0;for(int i=0;i<3;i++)y|=lift(h[i],col)<<(3*i);b.add(y);}orbit.insert(b.key());}
  for(U x:orbit)assert(todo.erase(x)==1);
  n++;sum+=orbit.size();for(int x:q)cout<<x<<" ";cout<<orbit.size()<<"\n";
 }
 cerr<<"orbits "<<n<<" covered "<<sum<<endl;
}

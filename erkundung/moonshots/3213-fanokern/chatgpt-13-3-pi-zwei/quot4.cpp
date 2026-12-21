#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <map>
#include <set>
#include <vector>
#include <algorithm>
using U=uint64_t;
struct E{std::array<U,64>b{};int r=0;
 U red(U x)const{for(int j=63;j>=0;--j)if((x>>j&1)&&b[j])x^=b[j];return x;}
 void add(U x){for(;x;){int j=63-__builtin_clzll(x);if(b[j])x^=b[j];else{b[j]=x;++r;return;}}}
};
U ten(int p,int x){U z=0;for(int i=0;i<3;i++)if(p>>i&1)z|=U(x)<<(4*i);return z;}
U pf(int p,int q,int x,int y){return ten(p,x)|(ten(q,y)<<12)|(ten(p^q,x^y)<<24);}
U si(int p,int q,int x,int y){return ten(p,x)|(ten(p,y)<<12)|(ten(q,x)<<24)|(ten(q,y)<<36);}
struct D{int a=0,o=0;std::vector<U>T;};
int main(){
 uint64_t all=0,passed=0,full=0;
 std::map<int,uint64_t>hist;
 std::set<std::array<U,64>> done;
 for(int p=1;p<8;++p)for(int q=1;q<8;++q)if(p!=q){
    E B;
    for(auto g:std::array<std::array<int,3>,6>{{{0,1,1},{1,2,2},{2,3,3},{0,p,4},{1,q,8},{2,p^q,12}}})B.add(ten(g[1],g[2])<<(12*g[0]));
    assert(B.r==6);
    if(!done.insert(B.b).second)continue;
    std::map<U,D>M; E I;
    for(int a=0;a<8;++a)for(int b=0;b<8;++b)if(a||b){
       std::set<U>S;
       for(int x=0;x<16;++x)for(int y=0;y<16;++y)if(x||y){
          U u=B.red(pf(a,b,x,y)),t=si(a,b,x,y);
          if(u){M[u].T.push_back(t);S.insert(u);}else I.add(t);
       }
       for(U u:S){M[u].a++;if(a&&b&&a!=b)M[u].o++;}
    }
    std::vector<std::pair<U,D>>Z;
    for(auto &[u,d]:M)Z.emplace_back(u,d);
    for(size_t i=0;i<Z.size();i++)for(size_t j=i+1;j<Z.size();j++){
       auto &[u,d]=Z[i];auto &[v,e]=Z[j];U w=u^v;auto f=M.find(w);
       if(w<v&&f!=M.end())continue;
       ++all;
       int A=d.a+e.a+(f==M.end()?0:f->second.a),O=d.o+e.o+(f==M.end()?0:f->second.o);
       if(A<7||O<4)continue;
       ++passed;
       E R=I;
       for(U x:d.T)R.add(x);
       for(U x:e.T)R.add(x);
       if(f!=M.end())for(U x:f->second.T)R.add(x);
       assert(R.r<=20);hist[R.r]++;if(R.r==20)++full;
    }
 }
 std::cout<<"Rahmen "<<done.size()<<"\nEbenen "<<all<<" Paare bestanden "<<passed<<" Rang 20 "<<full<<"\n";
 for(auto [r,c]:hist)std::cout<<r<<" "<<c<<"\n";
}

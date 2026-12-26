#define main scalar_main
#include "scalar.cpp"
#undef main
int main(){int id,n;while(cin>>id>>n){vector<Key>S(n);for(auto&k:S)cin>>k.p>>k.q>>k.a>>k.b;cout<<id;
 for(int slot=0;slot<21;slot++){int c0=slot/7,pt=slot%7+1;vector<int>good;int nsol=0;
  for(int r=0;r<64;r++){Basis B;pairprod(B,c0,pt);pack(B,1,r&7);pack(B,2,r>>3);bool ok=true;
   for(auto K:S){int p[3]={K.p,K.q,K.p^K.q},t[3]={K.a,K.b,K.a^K.b},num=0;
    for(int v=0;v<4;v++){int x=v&1,y=v>>1,w[3]={x,y,x^y};bool yes=true;
     for(int c=0;c<3;c++){int z=p[c]*w[c]^((t[c]&1)?((r>>c)&1):0)^((t[c]&2)?(2*((r>>(c+3))&1)):0);if(z && !(c==c0&&z==pt)){yes=false;break;}}
     if(yes){assert(++num==1);B.add(prod(K.p,K.q,x,y));}}
    if(!num){ok=false;break;}
   }
   if(ok){nsol++;if(B.has(72)&&B.has(144)&&B.has(288))good.push_back(r);}
  }
  if(!good.empty()){int bound=0,space=0;for(int r:good)space|=1; // enumerate subspaces of good nonzero masks
   uint64_t G=0;for(int r:good)G|=(uint64_t(1)<<r);
   // all nonzero of a subspace must lie in good; exclude zero even if passed.
   function<void(vector<int>,int,int)>rec=[&](vector<int> L,int lo,int k){bound=max(bound,k);for(int v=lo;v<64;v++)if((G>>v&1)&&find(L.begin(),L.end(),v)==L.end()){bool ok=true;vector<int>T=L;for(int a:L){int b=a^v;if(!(G>>b&1)){ok=false;break;}T.push_back(b);}if(ok)rec(T,v+1,k+1);}};
   rec({0},1,0);cout<<" "<<slot<<":"<<nsol<<":"<<good.size()<<":"<<bound;
  }
 }
 cout<<"\n";
}}

#define BLOCKS_AS_LIBRARY
#include "blocks.cpp"
int main(){CONT=true;ifstream f("input/tables.txt"),g("continue-input.txt");vector<array<array<U,3>,6>>Ts(11);for(auto&t0:Ts)for(auto&t:t0){U z;f>>z;for(int h=0;h<3;h++)t[h]=(z>>(7*h))&127;}
 int i,r,u,old=-1;char mode;U P,Q;ofstream out("continue.txt");while(g>>i>>mode>>r>>u>>P>>Q){if(r!=old){T=Ts[r];setup();setupPure();old=r;}auto s=blocks(P,Q,mode=='Q',u);out<<i<<' '<<mode<<' '<<r<<' '<<u<<' '<<s.result<<' '<<s.marks<<' '<<s.raw;for(auto [a,b]:s.hit)out<<' '<<a<<' '<<b;out<<endl;}
}

#define main inherited_main
#include "symfilter.cpp"
#undef main
int main(){initSym();initNew();nodecap=5000000;Scalar::init();n=7;ifstream in("sym9reg.txt");int g;while(in>>g){
 for(int i=0;i<7;i++)in>>nu[i];Mask M;for(auto&x:M)in>>x;if(nu[4]!=1)continue;
 for(int S=1;S<128;S++){B b;int x=0;for(int j=0;j<7;j++)if(S>>j&1){b.add(nu[j]);x^=nu[j];}dco[S]=b.r;vals[S]=x;}
 DS D[3];auto C0=code({0});int b[3]={7,7,7};solveNew(D,9,g,M,C0,C0,C0,13,8,b);
 }
 cerr<<"NEW steps "<<steps<<" visits "<<visits<<" leaves "<<leaves<<" cap "<<cap<<" terminal "<<terminal<<" E "<<killE<<" K "<<killK<<" scalar "<<Scalar::tested<<" "<<Scalar::pos<<" "<<Scalar::large<<" Q "<<killQ<<" G "<<killG<<" S "<<killS<<"\n";
}

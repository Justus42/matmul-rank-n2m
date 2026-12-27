// Independent check of omitted alpha supported only on the original five labels.
#define main enumeration_main
#include "exceptional.cpp"
#undef main
int main(){
 long long a1=0,a2=0;
 for(int a=1;a<32;a++)for(int b=1;b<32;b++)if(a!=b&&relation({a,b,0}).ok)a1++;
 for(int a=1;a<32;a++)for(int b=0;b<32;b++)for(int c=1;c<32;c++){
  int g=0;for(int j=0;j<5;j++)g=gcdp(g,((a>>j)&1)|(((b>>j)&1)<<1)|(((c>>j)&1)<<2));
  if(g==1&&relation({a,b,c}).ok)a2++;
 }
 assert(!a1&&!a2);
 cout<<"omitted alpha rank-three models "<<a1<<" "<<a2<<'\n';
}

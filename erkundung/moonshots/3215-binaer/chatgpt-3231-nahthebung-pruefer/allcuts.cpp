#include <bits/stdc++.h>
using namespace std;using U=uint64_t;
struct V{U a[3]{};V operator^(const V&v)const{V w;for(int i=0;i<3;i++)w.a[i]=a[i]^v.a[i];return w;}V&operator^=(const V&v){for(int i=0;i<3;i++)a[i]^=v.a[i];return *this;}bool zero()const{return !(a[0]|a[1]|a[2]);}int hi()const{for(int i=2;i>=0;i--)if(a[i])return 64*i+63-__builtin_clzll(a[i]);return -1;}};
V unit(int i){V v;v.a[i/64]=1ull<<(i%64);return v;}
void ins(V*B,V v){while(!v.zero()){int i=v.hi();if(B[i].zero()){B[i]=v;return;}v^=B[i];}}
V red(V*B,V v){for(int i=v.hi();i>=0;i--)if((v.a[i/64]>>(i%64)&1)&&!B[i].zero())v^=B[i];return v;}
int main(int argc,char**argv){for(int j=1;j<argc;j++){string in=argv[j];ifstream f(in);U a,b;V P[192]{};while(f>>a>>b){V v;for(int i=0;i<6;i++)if(a>>i&1)v.a[i/2]|=b<<(32*(i%2));ins(P,v);} // 6 x 32
 V R[16][12];for(int c=0;c<16;c++)for(int x=0;x<12;x++)R[c][x]=red(P,unit((x/2)*32+(x%2)*16+c));
 int hist[13]{};V X[12]{};ofstream out(in+".bestdir");
 int prev=0;
 for(int m=1;m<65536;m++){
  int s=m^(m>>1),d=s^prev;prev=s;int c=__builtin_ctz(d);
  for(int x=0;x<12;x++)X[x]^=R[c][x];
  V B[192]{};int r=0;
  for(V v:X){while(!v.zero()){int k=v.hi();if(B[k].zero()){B[k]=v;r++;break;}v^=B[k];}}
  hist[12-r]++;if(12-r==4)out<<s<<"\n";
 }
 cout<<in;for(int i=0;i<13;i++)if(hist[i])cout<<" "<<i<<":"<<hist[i];cout<<"\n";
}}

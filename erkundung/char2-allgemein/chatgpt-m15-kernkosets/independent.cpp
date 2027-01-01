#include <array>
#include <vector>
#include <iostream>
#include <cassert>
using namespace std;
int ten(int p,int w){return ((p&1)?w:0)^((p&2)?w<<3:0)^((p&4)?w<<6:0);}
int pivot[5],row[5];int n;long long total[6]{},valid[6]{};int proj[8][512];
int rk(vector<int> vs){int b[9]{},r=0;for(int x:vs)while(x){int k=31-__builtin_clz((unsigned)x);if(!b[k]){b[k]=x;r++;break;}x^=b[k];}return r;}
int red(int v){for(int i=n-1;i>=0;i--)if(v>>pivot[i]&1)v^=row[i];return v;}
void test(){
 total[n]++;
 vector<int> simple;
 for(int w=1;w<8;w++){int count=0;for(int p=1;p<8;p++)if(red(ten(p,w))==0){simple.push_back(ten(p,w));count++;}if(count>1)return;}
 if(rk(simple)!=n)return;
 for(int f=1;f<8;f++){vector<int> v;for(int i=0;i<n;i++)v.push_back(proj[f][row[i]]);if(n-rk(v)>3)return;}
 valid[n]++;
}
vector<pair<int,int>> freebits;
void choices(int t){if(t==(int)freebits.size()){test();return;}auto [i,j]=freebits[t];choices(t+1);row[i]^=1<<j;choices(t+1);row[i]^=1<<j;}
void pivots(int i,int p){if(i==n){freebits.clear();for(int r=0;r<n;r++){row[r]=1<<pivot[r];for(int c=0;c<pivot[r];c++){bool free=true;for(int j=0;j<n;j++)if(pivot[j]==c)free=false;if(free)freebits.push_back({r,c});}}choices(0);return;}for(int k=p;k<9;k++){pivot[i]=k;pivots(i+1,k+1);}}
int main(){for(int f=1;f<8;f++)for(int x=0;x<512;x++)for(int i=0;i<3;i++)if(__builtin_parity((unsigned)(f&(x>>(3*i)&7))))proj[f][x]|=1<<i;
 for(n=0;n<=5;n++){pivots(0,0);cout<<n<<" "<<total[n]<<" "<<valid[n]<<"\n";}
}

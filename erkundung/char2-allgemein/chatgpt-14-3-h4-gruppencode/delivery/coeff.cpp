#include <bits/stdc++.h>
using namespace std;
using K=uint64_t;
K enc(array<int,16>a){K k=0;for(int i=1;i<16;i++)k|=(K)a[i]<<(4*(i-1));return k;}
int main(){set<K> seen;vector<array<int,16>> maps;
for(int a=1;a<16;a++)for(int b=1;b<16;b++)if(b!=a)for(int c=1;c<16;c++)if(c!=a&&c!=b&&c!=(a^b))for(int d=1;d<16;d++)if(d!=a&&d!=b&&d!=c&&d!=(a^b)&&d!=(a^c)&&d!=(b^c)&&d!=(a^b^c)){array<int,16> x{};for(int i=1;i<16;i++)x[i]=((i&1)?a:0)^((i&2)?b:0)^((i&4)?c:0)^((i&8)?d:0);maps.push_back(x);}
for(int n:{9,8,7}){seen.clear();int found=0;array<int,16> a{};for(int i:{1,2,4,8})a[i]=1;
function<void(int,int)> rec=[&](int i,int r){if(!r){K key=enc(a);if(seen.count(key))return;found++;cout<<n<<" ";for(int j:{1,2,4,8})cout<<j<<" ";for(int j=1;j<16;j++)for(int t=0;t<a[j]-(j==1||j==2||j==4||j==8);t++)cout<<j<<" ";cout<<"\n";for(auto &x:maps){array<int,16>b{};for(int j=1;j<16;j++)b[x[j]]=a[j];seen.insert(enc(b));}return;}for(int j=i;j<16;j++){a[j]++;rec(j,r-1);a[j]--;}};rec(1,n-4);cerr<<n<<" patterns "<<found<<" orbit union "<<seen.size()<<"\n";}
}

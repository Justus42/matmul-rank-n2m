#include <bits/stdc++.h>
using namespace std;
using A=array<int,21>;
vector<array<int,8>>perms;
A perm(A a, const array<int,8>&L){A z{};for(int c=0;c<3;c++)for(int p=1;p<8;p++)z[7*c+L[p]-1]=a[7*c+p-1];return z;}
A dim(A a){for(int&x:a)x=__builtin_popcount(x);return a;}
A canon(A a,int gam){A best;best.fill(65536);int b[4]={gam},vals[16]={0,gam};
 function<void(int)>rec=[&](int k){if(k==4){A z{};for(int g=0;g<21;g++){for(int j=0;j<16;j++)if(a[g]>>vals[j]&1)z[g]|=1<<j;}best=min(best,z);return;}
 int m=0;for(int j=0;j<(1<<k);j++)m|=1<<vals[j];int g=0;while(g<21&&!(a[g]&~m))g++;assert(g<21);
 int d=a[g]&~m;while(d){int v=__builtin_ctz(d);d&=d-1;for(int j=0;j<(1<<k);j++)vals[(1<<k)+j]=vals[j]^v;rec(k+1);}
 };rec(1);return best;
}
int main(){for(int a=1;a<8;a++)for(int b=1;b<8;b++)if(a!=b)for(int c=1;c<8;c++)if(c!=a&&c!=b&&c!=(a^b)){array<int,8>L;for(int i=0;i<8;i++)L[i]=((i&1)?a:0)^((i&2)?b:0)^((i&4)?c:0);perms.push_back(L);}
 map<A,pair<int,vector<int>>>dict;map<A,A>cache;int ss,line=0;while(cin>>ss){line++;vector<int>row{ss};A A0;A0.fill(1);
 for(int i=0;i<9;i++){int p,q,n,x,y;cin>>p>>q>>n>>x>>y;row.insert(row.end(),{p,q,n,x,y});for(int c=0;c<3;c++){int z=c==0?p:c==1?q:p^q;int &s=A0[7*c+z-1];int old=s;for(int a=0;a<16;a++)if(old>>a&1)s|=1<<(a^n);}}
 A key;auto it=cache.find(A0);if(it!=cache.end())key=it->second;else{
  int gam=0;for(int n=1;n<16;n++){int z=0;for(int p=1;p<8;p++)if(A0[14+p-1]>>n&1)z++;if(z>=4){assert(!gam);gam=n;}}assert(gam);
  A d=dim(A0),bestdim;bestdim.fill(17);vector<int>opts;
  for(int j=0;j<168;j++){A z=perm(d,perms[j]);if(z<bestdim){bestdim=z;opts.clear();}if(z==bestdim)opts.push_back(j);}
  key.fill(65536);for(int j:opts)key=min(key,canon(perm(A0,perms[j]),gam));cache[A0]=key;}
 auto [e,new0]=dict.try_emplace(key,make_pair(int(dict.size()),row));cout<<e->second.first<<" "<<line<<" "<<ss<<"\n";
 }
 cerr<<"input "<<line<<" distinct raw E arrangements "<<cache.size()<<" orbits "<<dict.size()<<"\n";
 vector<pair<int,vector<int>>>V;for(auto &[a,b]:dict)V.push_back(b);sort(V.begin(),V.end());
 ofstream f("orbitmodels.txt");for(auto &[i,row]:V){for(int x:row)f<<x<<" ";f<<"\n";}
}

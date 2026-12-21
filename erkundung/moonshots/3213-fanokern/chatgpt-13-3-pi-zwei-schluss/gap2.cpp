#include <bits/stdc++.h>
using namespace std; using U=uint64_t;
struct E{array<U,64>b{};int r=0;
 U red(U x)const{for(int j=63;j>=0;--j)if((x>>j&1)&&b[j])x^=b[j];return x;}
 void add(U x){for(;x;){int j=63-__builtin_clzll(x);if(b[j])x^=b[j];else{b[j]=x;++r;return;}}}
};
U ten(int p,int x,int n){U z=0;for(int i=0;i<3;i++)if(p>>i&1)z|=U(x)<<(n*i);return z;}
using T=array<int,7>;
set<T> seen;
vector<T> orbit(){
 vector<T>L;
 for(int k=0;k<78125;k++){
   T t{};for(int i=0,z=k;i<7;i++,z/=5)t[i]=z%5;
   if(!seen.insert(t).second)continue;
   L.push_back(t); vector<T> Q={t};
   for(size_t a=0;a<Q.size();a++){
     T V=Q[a];
     for(int dir=0;dir<2;dir++)for(int i=0;i<(dir?2:3);i++)for(int j=0;j<(dir?2:3);j++)if(i!=j){
       T r=V;
       if(dir){for(int &x:r)if(x>0&&x<4)x^=((x>>j&1)<<i);}
       else for(int p=1;p<8;p++)r[(p^((p>>j&1)<<i))-1]=V[p-1];
       if(seen.insert(r).second)Q.push_back(r);
     }
   }
 }return L;
}
int main(int argc,char**argv){
 ofstream X(argc>1?argv[1]:"/dev/null");
 auto L=orbit();cout<<"Musterbahnen "<<L.size()<<endl;
 int ok=0,best=0,sum=0,om=0,anycap=0;map<pair<int,int>,int> mc;
 for(T t:L){
    array<int,7> u{};int n=0,k0=0,k1=0;
    for(int p=0;p<7;p++)if(t[p]){
       if(t[p]==4){k0|=(1<<n);k1|=(2<<n);u[p]=3<<n;n+=2;}
       else {if(t[p]&1)k0|=(1<<n);if(t[p]&2)k1|=(1<<n);u[p]=1<<n;n++;}
    }
    if(min({__builtin_popcount(k0),__builtin_popcount(k1),__builtin_popcount(k0^k1)})==0)continue;
    int a0=0,a1=0,a2=0;
    for(int p=0;p<7;p++){a0+=!!(u[p]&k0);a1+=!!(u[p]&k1);a2+=!!(u[p]&(k0^k1));}
    if(min({a0,a1,a2})<3)continue;
    E B;
    for(int p=1;p<=7;p++)for(int i=0;i<n;i++)if(u[p-1]>>i&1)B.add(ten(p,1<<i,n));
    for(int p:{1,2,4}){B.add(ten(p,k0,n));B.add(ten(p,k1,n));}
    if(B.r!=n+6)continue;
    ok++;
    E R; R.add(k0);R.add(k1);vector<int> W;for(int i=0;i<n;i++)if(!R.b[i])W.push_back(i);
    unordered_map<U,int> P;
    for(int x=1;x<(1<<(n-2));x++){
       int v=0;for(int i=0;i<n-2;i++)if(x>>i&1)v|=1<<W[i];
       for(int p=1;p<=7;p++){
          U z=B.red(ten(p,v,n));if(z)P[z]|=1<<(p-1);
       }
    }
    vector<U> H;for(auto [z,w]:P){int c=__builtin_popcount(w);anycap=max(anycap,c);if(c>=3)H.push_back(z);}
    sort(H.begin(),H.end());
    for(U z:H)if(__builtin_popcount(P[z])==4){for(int f:t)X<<f;X<<" "<<z<<" "<<z<<" "<<P[z]<<" "<<P[z]<<" "<<0<<"\n";}
    for(U z:H)best=max(best,__builtin_popcount(P[z]));
    for(size_t i=0;i<H.size();i++)for(size_t j=i+1;j<H.size();j++){
       U a=H[i],b=H[j],c=a^b;
       auto it=P.find(c);
       int pa=P[a],pb=P[b],pc=it==P.end()?0:it->second;
       const int sn=__builtin_popcount(pa)+__builtin_popcount(pb)+__builtin_popcount(pc);
       if(__builtin_popcount(pa)==4&&__builtin_popcount(pb)==4){ for(int f:t) X<<f; X<<" "<<a<<" "<<b<<" "<<pa<<" "<<pb<<" "<<pc<<"\n"; }
       sum=max(sum,sn);
       for(int f=0;f<7;f++)om=max(om,__builtin_popcount(pa&~(1<<f))+__builtin_popcount(pb&~(1<<f))+__builtin_popcount(pc&~(1<<f)));
       vector<int> v={pa,pb,pc};sort(v.begin(),v.end());
       X<<v[0]<<","<<v[1]<<","<<v[2]<<"\n";
    }
    mc[{n,int(H.size())}]++;
 }
 cout<<"Zulaessig "<<ok<<" Einzelmaximum "<<anycap<<" Summenmaximum bei zwei grossen "<<sum<<" Omega bei festem Punkt "<<om<<endl;
 for(auto [k,v]:mc)cout<<k.first<<" "<<k.second<<" "<<v<<"\n";
}


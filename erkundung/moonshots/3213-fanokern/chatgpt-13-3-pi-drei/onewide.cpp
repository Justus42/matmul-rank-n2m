#include <bits/stdc++.h>
using namespace std;
struct Basis {int a[16]={},d=0;int red(int v)const{for(int j=15;j>=0;--j)if((v>>j)&1)v^=a[j];return v;}bool add(int v){v=red(v);if(!v)return 0;int z=31-__builtin_clz(v);a[z]=v;d++;return 1;}};
int path(int a,int b){int p=a&7,q=a>>3,x=b&1,y=b>>1;return p*x ^ (q*y<<3) ^ ((p^q)*(x^y)<<6);}
bool omega(int a){int p=a&7,q=a>>3;return p&&q&&p!=q;}
bool pure(int v){return ((v&7)!=0)+((v&56)!=0)+((v>>6)!=0)==1;}
int main(){
 vector<pair<int,int>> at[512]; 
 for(int a=1;a<64;a++)for(int b=1;b<4;b++)at[path(a,b)].push_back({a,b});
 for(int d:{3,4}){
   long long n=0,good=0;
   map<array<int,4>,uint64_t> H; map<array<int,3>,long long> profiles;
   for(int piv=1;piv<512;piv++)if(__builtin_popcount((unsigned)piv)==d){
     int freebits[36], row[36], used=0, s=0;
     int v[7]={};
     for(int i=0;i<9;i++)if(piv>>i&1){
       v[s]=1<<i;
       for(int a=0;a<i;a++)if(!(piv>>a&1)){freebits[used]=1<<a;row[used++]=s;}
       s++;
     }
     for(int gray=0;gray<(1<<used);gray++){
       if(gray){int j=__builtin_ctz((unsigned)gray);v[row[j]]^=freebits[j];}
       ++n;
       int W[32]={};int cardinal=1;
       for(int i=0;i<d;i++){for(int k=0;k<cardinal;k++)W[k+cardinal]=W[k]^v[i];cardinal*=2;}
       Basis R;vector<int> pp={0};
       for(int k=1;k<cardinal;k++){
          int z=W[k];if(pure(z))pp.push_back(z);
          for(auto [a,b]:at[z]){int t=0;for(int i=0;i<6;i++)if(a>>i&1)t^=b<<(2*i);R.add(t);}
       }
       if(R.d!=3+d)continue;
       good++;
       // all pure subspaces of dim zero or one (the only ranks used)
       for(int g:pp){
         int seen[64][3]={};
         Basis Y;
         for(int k=1;k<cardinal;k++){
           int z=W[k],u=g?min(z,z^g):z;if(!u)continue;
           for(auto [a,b]:at[z]){seen[a][b-1]=u;if(!omega(a))Y.add(u);}
         }
         int O=0,YY=0; int yy[3]={};
         for(int a=1;a<64;a++){Basis D;for(int z:seen[a])D.add(z); // all canonical reps lie in a fixed binary complement
           (omega(a)?O:YY)+=D.d;
           if(!omega(a)){int p=a&7,q=a>>3; yy[!p?0:!q?1:2]+=D.d;}}
         H[{g!=0,O,YY,Y.d}]++;
         if(!g||d!=4)continue;
         auto in=[&](int w){return find(W,W+cardinal,w)!=W+cardinal;};
         bool trio=false;
         for(int p=1;p<8;p++) for(int m=0;m<8;m++){
           int a=(m&1)?p:0,b=(m&2)?p<<3:0,c=(m&4)?p<<6:0;
           int x=a^b,y=a^c,z=b^c;
           auto cl=[&](int v){return min(v,v^g);};
           if(cl(x)&&cl(y)&&cl(z)&&in(x)&&in(y)&&in(z))trio=true;
         }
         if(!trio)continue;
         for(int u=0;u<=1;++u)for(int dd=0;dd<=1;++dd){
            int need=5-u-dd;
            if(O<6+u+dd||Y.d<3-u||*min_element(yy,yy+3)<1)continue;
            int extra=0; for(int z:yy)extra+=min(1,z-1);
            if(extra<need-3)continue;
            vector<array<int,4>> choices; Basis Rob;
            auto to_prod=[](int a,int b){int t=0;for(int i=0;i<6;i++)if(a>>i&1)t^=b<<(2*i);return t;};
            for(int j=1;j<cardinal;j++){
              int z=W[j],c=min(z,z^g);
              for(auto [a,b]:at[z]) {
                if(z==g || (c&&omega(a)))Rob.add(to_prod(a,b));
                if(c&&!omega(a)){int p=a&7,q=a>>3;choices.push_back({!p?0:!q?1:2,c,to_prod(a,b),p|q});}
              }
            }
            bool ok=false;
            vector<array<int,4>> chosen;
            auto rec=[&](auto &self,int i,int left,array<Basis,3> cells,Basis S,Basis RR)->void {
                if(ok||S.d>3-u||int(choices.size())-i<left)return;
                if(!left){
                  if(S.d!=3-u||RR.d!=7||!all_of(cells.begin(),cells.end(),[](auto K){return K.d>0&&K.d<=2;}))return;
                  for(auto a:chosen)if(a[0]==0)for(auto b:chosen)if(b[0]==1&&a[3]==b[3])for(auto c:chosen)
                    if(c[0]==2&&c[3]==a[3]&&!(a[1]^b[1]^c[1]))ok=true;
                  return;}
                for(;i<int(choices.size());++i){
                   auto [c,v,r,p]=choices[i]; (void)p;auto K=cells;auto T=S;auto R=RR;
                   if(!K[c].add(v))continue; T.add(v);R.add(r); chosen.push_back(choices[i]);self(self,i+1,left-1,K,T,R);chosen.pop_back();
                }
            };
            rec(rec,0,need,{},Basis{},Rob);
            if(ok)profiles[{u,dd,O}]++;
         }
       }
     }
   }
   cout<<d<<": "<<n<<" V; "<<good<<" generated\n";
   for(auto [x,c]:H){auto[b,o,y,r]=x;cout<<b<<" "<<o<<" "<<y<<" "<<r<<" "<<c<<"\n";}
   for(auto [x,c]:profiles){auto[u,dd,o]=x;cout<<"profile "<<u<<" "<<dd<<" "<<o<<" "<<c<<"\n";}
 }
}

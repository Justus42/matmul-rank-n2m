#include <bits/stdc++.h>
using namespace std;
struct Basis{
 uint64_t v[48]={};int n=0;
 uint64_t red(uint64_t a)const{for(int j=47;j>=0;j--)if(a>>j&1)a^=v[j];return a;}
 void add(uint64_t a){a=red(a);if(a){v[63-__builtin_clzll(a)]=a;n++;}}
};
int chan(int c,int P){return P<<(3*c);}
int path(int a,int b){int p=a&7,q=a>>3,x=b&1,y=b>>1;return p*x ^ (q*y<<3) ^ ((p^q)*(x^y)<<6);}
bool om(int a){return (a&7)&&(a>>3)&&(a&7)!=(a>>3);}
struct Case{int pure; array<int,16> pr{};array<uint16_t,64> ok{};array<uint8_t,6> yr{};int pb=0, pc=0;};
uint64_t prod(int a,int b,int n){uint64_t w=0;for(int h=0;h<6;h++)if(a>>h&1)w^=uint64_t(b)<<(2*n*h);return w;}
int main(){
 vector<Case> cs;
 for(int c=0;c<3;c++)for(int P=4;P<8;P++)for(int enc=0;enc<64;enc++){
     Case t; t.pure=chan(c,P);t.pb=P;t.pc=c;
     int w[2][3];int bcolor[2][3];for(int i=0;i<2;i++)for(int j=0;j<3;j++)
       bcolor[i][j]=(enc>>(3*i+j)&1),w[i][j]=bcolor[i][j]?chan(j,i?2:1):0;
     int T[4]={w[0][0]^w[0][1],w[0][0]^w[0][2],w[1][0]^w[1][1],w[1][0]^w[1][2]};
     for(int x=1;x<16;x++){int i=__builtin_ctz((unsigned)x);t.pr[x]=t.pr[x^(1<<i)]^T[i];}
     for(int i=0;i<2;i++)for(int y=0;y<3;y++)t.yr[3*i+y]=bcolor[i][0]+2*bcolor[i][1];
     set<int> LL;for(int z:t.pr){LL.insert(z);LL.insert(z^t.pure);}
     for(int a=1;a<64;a++)for(int x=0;x<16;x++)for(int b=0;b<4;b++)
        if(path(a,b)==t.pr[x]||path(a,b)==(t.pr[x]^t.pure)){t.ok[a]|=uint16_t(1)<<x;break;}
     Basis S;for(int a=1;a<64;a++)for(int b=1;b<4;b++)if(LL.count(path(a,b)))S.add(prod(a,b,1));
     if(S.n!=3+__builtin_ctz((unsigned)LL.size()))continue;
     cs.push_back(t);
 }
 // Pivot outer points: packet P=e1, Q=e2. For coincident points the one-slot image has outer span <=2.
 for(int n:{1,2,3}){
   uint64_t cases=0; map<tuple<int,int,int,int>,array<uint64_t,5>> tab;
   auto go=[&](auto &self,int j,int lo,array<const Case*,3> TT)->void{
      if(j==n){
        ++cases;
        uint64_t kr=0; for(int x=0;x<16;x++){
          bool zero=true;
          for(int u=0;u<n;u++)if(TT[u]->pr[x]&&TT[u]->pr[x]!=TT[u]->pure)zero=false;
          if(zero)kr|=uint64_t(1)<<x;
        }
        int loss=__builtin_ctzll(__builtin_popcountll(kr));
        if((n==2||n==3)&&loss>1) return;
        if(n==1&&loss>2)return;
        // theta=1: equality of one of the two single-packet components in one color, modulo projected B in same color.
        int col=0;
        for(int c=0;c<3;c++){
          int zmask=7<<(3*c);bool rel=true;
          for(int u=0;u<n;u++){
            int y=(TT[u]->pr[5] & zmask);
            if(c==2)y=(TT[u]->pr[10]&zmask);
            if(y && y!=TT[u]->pure){rel=false;break;}
          }
          if(rel)col|=1<<c;
        }
        Basis S; array<Basis,64> YB,OB;
        // Projected span of the given Y's, NOT of all possible Y factors.
        for(int u=0;u<n;u++){
          int P=TT[u]->pb,c=TT[u]->pc;
          // both rank-one Y partners of a pure c path in one right direction
          int X=(c==0||c==2)?1:0,Y=(c==1||c==2)?1:0;
          for(int a=1;a<64;a++)if(!om(a))for(int b=1;b<4;b++)
             if(path(a,b)==TT[u]->pure) {S.add(prod(a,b<<(2*u),n));YB[a].add(b<<(2*u));}
        }
        for(int i=0;i<2;i++){
          int P=i?2:1;int a[3]={P<<3,P,P^(P<<3)};
          int w[3]={0,0,0};
          // The raw right entries for all three colors of a Y block are independent.
          for(int u=0;u<n;u++){
            int h1=TT[u]->pr[1<<(2*i)],h2=TT[u]->pr[2<<(2*i)];
            int x=!!(h1&7), y=!!(h1&56), z=!!(h2&448);
            w[0]|=((y^z)|(y<<1))<<(2*u);
            w[1]|=(x|((x^z)<<1))<<(2*u);
            w[2]|=(x|(y<<1))<<(2*u);
          }
          for(int c=0;c<3;c++){S.add(prod(a[c],w[c],n));YB[a[c]].add(w[c]);}
        }
        int ny=S.n,target=4*n+4-loss; int sy=0,so=0;for(auto a:YB)sy+=a.n;
        for(int a=1;a<64;a++)if(om(a)){
          Basis E; uint16_t xs=65535;for(int u=0;u<n;u++)xs&=TT[u]->ok[a];
          while(xs){
            int x=__builtin_ctz((unsigned)xs);xs&=xs-1;
            int r=0;
            for(int u=0;u<n;u++)for(int y=0;y<4;y++)if(path(a,y)==TT[u]->pr[x]||path(a,y)==(TT[u]->pr[x]^TT[u]->pure)){r^=y<<(2*u);break;}
            // Omega has at most one right per slot for a fixed class (pure != difference).
            S.add(prod(a,r,n)); E.add(r);
          }
          so+=E.n; OB[a]=E;
        }
        auto &r=tab[{loss,!!col,ny,sy+min(8,so)}];r[0]++;r[1]=max(r[1],(uint64_t)S.n);if(S.n==target){r[2]++;if(sy+min(8,so)>target){
          r[3]++;
          // Lower bound at width 11 is 55. With 52 pure kernel generators
          // only a unique projected relation remains. Test its left span.
          bool leftsmall=false;
          if(n==2&&loss==1&&sy+so==target+1){
            vector<pair<int,int>> C;for(int a=1;a<64;a++){
              for(int z:(om(a)?OB[a].v:YB[a].v))if(z) C.push_back({a,z}); 
            }
            assert(C.size()==(size_t)target+1);
            uint64_t vec[48]={},rel[48]={};int ratios=0;
            for(size_t j=0;j<C.size();j++){
              auto [a,b]=C[j];uint64_t w=prod(a,b,n),m=1ULL<<j;
              while(w){int i=63-__builtin_clzll(w);if(!vec[i]){vec[i]=w;rel[i]=m;break;} w^=vec[i];m^=rel[i];}
              if(!w){++ratios;Basis L;for(size_t k=0;k<C.size();k++)if(m>>k&1)L.add(C[k].first);leftsmall=(L.n<=2);}
            }
            assert(ratios==1);
          }
          if(!leftsmall)r[4]++;
        }}
        return;
      }
      for(int i=lo;i<int(cs.size());++i){TT[j]=&cs[i];self(self,j+1,i,TT);}
   };
   go(go,0,0,{});
   cout<<n<<" checked "<<cases<<"\n";
   for(auto [k,t]:tab){auto [loss,c,y,w]=k;cout<<loss<<" "<<c<<" "<<y<<" "<<w<<" "<<t[0]<<" "<<t[1]<<" "<<t[2]<<" "<<t[3]<<" "<<t[4]<<"\n";}
 }
}


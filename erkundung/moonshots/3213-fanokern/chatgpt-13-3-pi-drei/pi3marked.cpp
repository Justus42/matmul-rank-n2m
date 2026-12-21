#include <bits/stdc++.h>
using namespace std;
struct Bits{
 array<uint64_t,10> m{};
 bool operator<(const Bits& o)const{return m<o.m;}
 bool operator==(const Bits& o)const{return m==o.m;}
 void set(int i){m[i/64]|=1ull<<(i%64);}
 bool get(int i)const{return (m[i/64]>>(i%64))&1;}
 int num()const{int s=0;for(auto u:m)s+=__builtin_popcountll(u);return s;}
};
Bits operator&(const Bits&a,const Bits&b){Bits c;for(int i=0;i<10;i++)c.m[i]=a.m[i]&b.m[i];return c;}
struct Bas{uint64_t t[48]={};int n=0;void add(uint64_t u){while(u){int j=63-__builtin_clzll(u);if(t[j])u^=t[j];else{t[j]=u;++n;return;}}}};
int chan(int c,int P){return P<<(3*c);}
int path(int a,int b){int p=a&7,q=a>>3,x=b&1,y=b>>1;return p*x ^ (q*y<<3) ^ ((p^q)*(x^y)<<6);}
bool om(int a){return (a&7)&&(a>>3)&&(a&7)!=(a>>3);}
uint64_t prd(int a,int b,int w){uint64_t z=0;for(int j=0;j<6;j++)if(a>>j&1)z^=uint64_t(b)<<(w*j);return z;}
struct Case{int pure; array<int,16> pr{};Bits mask;};
struct List{vector<Case> cs;vector<Bits> bm; vector<vector<int>> idx;};
vector<int> oms;
List make_list(int M,int extra){
 List L;
 for(int c=0;c<3;c++)for(int P=1;P<8;P++)for(int enc=0;enc<32;enc++){
     Case t; t.pure=chan(c,P);
     int w[3];for(int j=0;j<3;j++)w[j]=(enc>>j&1)?chan(j,1):0;
     int T[4]={w[0]^w[1],w[0]^w[2],path(M,enc>>3),extra};
     for(int x=1;x<16;x++){int i=__builtin_ctz((unsigned)x);t.pr[x]=t.pr[x^(1<<i)]^T[i];}
     for(int z=0;z<(int)oms.size();z++)for(int x=1;x<8;x++)for(int e=0;e<2;e++)for(int b=0;b<4;b++){
       int p=path(oms[z],b), d=t.pr[x+8*e];
       if(p==d||p==(d^t.pure))t.mask.set(14*z+2*(x-1)+e);
     }
     if(t.mask.num()<6)continue;
     set<int> LL; for(int z:t.pr){LL.insert(z);LL.insert(z^t.pure);}
     Bas S;for(int a=1;a<64;a++)for(int b=1;b<4;b++)if(LL.count(path(a,b)))S.add(prd(a,b,2));
     if(S.n!=3+__builtin_ctz((unsigned)LL.size()))continue;
     L.cs.push_back(t);
 }
 map<Bits,vector<int>> go;
 for(int i=0;i<(int)L.cs.size();++i)go[L.cs[i].mask].push_back(i);
 for(auto &[m,v]:go){L.bm.push_back(m);L.idx.push_back(v);}
 return L;
}
void solve(int M){
 uint64_t qu=0, raw=0, dep=0; map<int,uint64_t> H;
 auto off=make_list(M,0);
 for(int ep=1;ep<=7;ep++)for(int ec=0;ec<3;ec++){
   auto on=make_list(M,chan(ec,ep));
   for(int k=1;k<=4;k++){
    const List *L[4];for(int j=0;j<4;j++)L[j]=(j<k?&on:&off);
    auto go=[&](auto &self,int j,int lo,Bits bm,array<int,4> mask)->void{
      if(j==4){
        uint64_t nm=0;
        for(int x=0;x<10;x++)nm+=__builtin_popcountll((bm.m[x]|(bm.m[x]>>1))&0x5555555555555555ULL); // one per (left, class)
        if(nm<6)return;
        ++qu;
        auto fill=[&](auto &self2,int s,int lo2,array<const Case*,4> T)->void{
          if(s==4){
             ++raw;
             for(int x=1;x<16;x++){
               bool zero=1;for(int v=0;v<4;v++)if(T[v]->pr[x]&&T[v]->pr[x]!=T[v]->pure)zero=0;
               if(zero){++dep;return;}
             }
             Bas S;
             for(int a=1;a<64;a++)for(int d=0;d<16;d++){
               int rb[4],r2[4]; bool yes=true;
               for(int s=0;s<4;s++){rb[s]=-1;r2[s]=-1;
                 for(int y=0;y<4;y++)if(path(a,y)==T[s]->pr[d]||path(a,y)==(T[s]->pr[d]^T[s]->pure)){
                   if(rb[s]<0)rb[s]=y;else r2[s]=y;
                 }
                 if(rb[s]<0){yes=false;break;}
               }
               if(!yes)continue;
               int r=0;for(int s=0;s<4;s++)r|=rb[s]<<(2*s);
               S.add(prd(a,r,8));
               for(int s=0;s<4;s++)if(r2[s]>=0)S.add(prd(a,(rb[s]^r2[s])<<(2*s),8));
             }
             H[S.n]++;
             return;
          }
          for(int i:L[s]->idx[mask[s]])if(i>=lo2){
             T[s]=&L[s]->cs[i]; self2(self2,s+1,(s<3&&L[s]==L[s+1]&&mask[s]==mask[s+1])?i:0,T);
          }
        };
        fill(fill,0,0,{});return;
      }
      for(int i=lo;i<int(L[j]->bm.size());i++){
        auto t=bm&L[j]->bm[i];if(t.num()<6)continue;
        mask[j]=i;self(self,j+1,(j<3&&L[j]==L[j+1])?i:0,t,mask);
      }
    };
    Bits init;for(auto &u:init.m)u=~0ull;
    go(go,0,0,init,{});
   }
 }
 cout<<"M "<<M<<" masks "<<qu<<" lifts "<<raw<<" dependent "<<dep<<"\n";
 for(auto [r,c]:H)cout<<r<<" "<<c<<"\n";
 cout.flush();
}
int main(int argc,char**argv){
 for(int i=1;i<64;i++)if(om(i))oms.push_back(i);
 if(argc==2){int M=stoi(argv[1]);assert(M==8||M==16||M==17||M==34);solve(M);}
 else for(int M:{8,16,17,34})solve(M);
}

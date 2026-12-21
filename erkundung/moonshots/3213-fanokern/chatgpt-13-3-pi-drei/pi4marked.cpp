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
struct Case{int pure; array<int,16> pr{};Bits mask;};
int main(){
 vector<int> oms;for(int a=1;a<64;a++)if(om(a))oms.push_back(a);
 for(int Q:{2}) {
   vector<Case> cs;
   for(int c=0;c<3;c++)for(int P=1;P<8;P++)for(int enc=0;enc<64;enc++){
     if(P<=3)continue;
     Case t; t.pure=chan(c,P);
     int w[2][3];for(int i=0;i<2;i++)for(int j=0;j<3;j++)
       w[i][j]=(enc>>(3*i+j)&1)?chan(j,i?Q:1):0;
     int T[4]={w[0][0]^w[0][1],w[0][0]^w[0][2],w[1][0]^w[1][1],w[1][0]^w[1][2]};
     for(int x=1;x<16;x++){int i=__builtin_ctz((unsigned)x);t.pr[x]=t.pr[x^(1<<i)]^T[i];}
     for(int z=0;z<(int)oms.size();z++)for(int x=1;x<16;x++)for(int b=0;b<4;b++){
       int p=path(oms[z],b);if(p==t.pr[x]||p==(t.pr[x]^t.pure))t.mask.set(15*z+x-1);
     }
     if(t.mask.num()<6)continue;
     set<int> LL; for(int z:t.pr){LL.insert(z);LL.insert(z^t.pure);}
     Bas S;for(int a=1;a<64;a++)for(int b=1;b<4;b++)if(LL.count(path(a,b))){
       int z=0;for(int h=0;h<6;h++)if(a>>h&1)z^=b<<(2*h);S.add(z);
     }
     if(S.n!=3+__builtin_ctz((unsigned)LL.size()))continue;
     cs.push_back(t);
   }
   map<Bits,vector<int>> go;
   for(int i=0;i<(int)cs.size();++i)go[cs[i].mask].push_back(i);
   vector<Bits> bm; vector<vector<int>> idx;
   for(auto &[m,v]:go){bm.push_back(m);idx.push_back(v);}
   cout<<"Q "<<Q<<" raw "<<cs.size()<<" masks "<<go.size()<<endl;
   uint64_t pairs=0,trip=0,quad=0,raw=0,dep=0,full=0;
   map<int,uint64_t> rh;
   for(int i=0;i<(int)bm.size();i++)for(int j=i;j<(int)bm.size();j++){
     auto M=bm[i]&bm[j];if(M.num()<6)continue;++pairs;
     for(int k=j;k<(int)bm.size();k++){
       auto N=M&bm[k];if(N.num()<6)continue;++trip;
       for(int l=k;l<(int)bm.size();l++){
         auto R=N&bm[l];if(R.num()<6)continue;
         ++quad;
         for(int a:idx[i])for(int b:idx[j])for(int c:idx[k])for(int d:idx[l]){
           if((i==j&&a>b)||(j==k&&b>c)||(k==l&&c>d))continue;
           ++raw;const Case *T[4]={&cs[a],&cs[b],&cs[c],&cs[d]};
           bool dim=1;
           for(int x=1;x<16;x++){
             bool zero=1;for(int s=0;s<4;s++)if(T[s]->pr[x]&&T[s]->pr[x]!=T[s]->pure)zero=0;
             if(zero){dim=0;break;}
           }
           if(!dim){++dep;continue;}
           Bas S;
           for(int m=1;m<64;m++){
             for(int x=0;x<16;x++){
               int rb[4],r2[4];bool yes=1;
               for(int s=0;s<4;s++){
                 rb[s]=-1;r2[s]=-1;
                 for(int y=0;y<4;y++)if(path(m,y)==T[s]->pr[x]||path(m,y)==(T[s]->pr[x]^T[s]->pure)){
                   if(rb[s]<0)rb[s]=y;else r2[s]=y;
                 }
                 if(rb[s]<0){yes=0;break;}
               }
               if(!yes)continue;
               // right coefficient order: paired inner bits for each right coordinate.
               auto prod=[&](uint64_t r){uint64_t ans=0;for(int h=0;h<6;h++)if(m>>h&1)ans^=r<<(8*h);return ans;};
               int r=0;for(int s=0;s<4;s++)r|=rb[s]<<(2*s);
               S.add(prod(r));for(int s=0;s<4;s++)if(r2[s]>=0)S.add(prod((rb[s]^r2[s])<<(2*s)));
             }
           }
           rh[S.n]++;
           if(S.n==20)++full;
         }
       }
     }
   }
   cout<<"pairs "<<pairs<<" triples "<<trip<<" quads "<<quad<<" lifts "<<raw<<" dependent "<<dep<<" full "<<full<<"\n";
   for(auto [r,c]:rh)cout<<r<<" "<<c<<"\n";
 }
}

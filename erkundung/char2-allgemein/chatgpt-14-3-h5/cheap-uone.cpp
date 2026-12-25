#include <bits/stdc++.h>
using namespace std;
int tn(int p,int k){int t=0;for(int j=0;j<3;j++)if(p>>j&1)t^=k<<(2*j);return t;}
vector<int> span(const vector<int>& a){vector<int>s{0};for(int v:a){int m=s.size();for(int i=0;i<m;i++)s.push_back(s[i]^v);sort(s.begin(),s.end());s.erase(unique(s.begin(),s.end()),s.end());}return s;}
int rk(const vector<int>& a){int b[18]={},n=0;for(int v:a)while(v){int j=31-__builtin_clz(v);if(b[j])v^=b[j];else{b[j]=v;n++;break;}}return n;}
bool contains(const vector<int>& a,int v){return binary_search(a.begin(),a.end(),v);}
struct O{array<int,4>rep;int elig;int mask;};
int maskpoint(int P,int t){return 1<<(3*(P-1)+(t-1));}
vector<O> opts(int P,int Q,int e,const vector<int>& B,bool high,bool coll){
 if(high && !coll)return {{{0,0,0,0},1,(1<<21)-1}};
 vector<O> out;set<array<int,6>> seen;
 auto add=[&](array<int,4>r,int elig){
  for(int t=1;t<=3;t++)if((elig>>t&1)&&contains(B,r[t]))return;
  for(int t=1;t<=3;t++)if(elig>>t&1){int m=r[t];for(int b:B)m=min(m,r[t]^b);r[t]=m;}
  int M[8]={};
  M[P]|=1<<1;
  if(e==2)M[Q]|=1<<2;
  for(int R=1;R<=7;R++)for(int t=1;t<=3;t++)if(elig>>t&1){
    for(int k=1;k<=3;k++)if(contains(B,r[t]^tn(R,k))){M[R]|=1<<t;break;}
  }
  if(coll && !(M[Q]&2))return;
  int mask=0;
  for(int R=1;R<=7;R++){if(__builtin_popcount((unsigned)M[R])>=2)M[R]=14;for(int t=1;t<=3;t++)if(M[R]>>t&1)mask|=maskpoint(R,t);}
  if(high)mask=(1<<21)-1;
  array<int,6> id{r[0],r[1],r[2],r[3],elig,mask};if(seen.insert(id).second)out.push_back({r,elig,mask});
 };
 if(!coll)add({0,0,0,0},1);
 for(int k=1;k<=3;k++)if(!coll || contains(B,tn(P^Q,k)))add({0,tn(P,k),0,0},3);
 if(e==2){
  if(P==Q)for(int k=1;k<=3;k++)add({0,0,0,tn(P,k)},9);
  for(int k=1;k<=3;k++)add({0,0,tn(Q,k),0},5);
  for(int a=1;a<=3;a++)for(int b=1;b<=3;b++)add({0,tn(P,a),tn(Q,b),tn(P,a)^tn(Q,b)},15);
 }
 return out;
}
int lab(int a,int c,int e){int x=a&1,y=(a>>1)&1,b=a>>2;return (c==0?x:c==1?y:x^y)^(e==1?b:e==2?2*b:0);}
void run(int P,array<int,3> Q,array<int,3> e,int high,int colc){
 set<array<int,3>> masks;long long patterns=0,tuples=0,pass=0;
 for(int x=0;x<22;x++)for(int y=0;y<22;y++)for(int z=0;z<22;z++){
   int s[4]={0,x,y,z}; bool ok=true;
   for(int a=1;a<=3;a++)for(int b=a+1;b<=3;b++)if(s[a]&&s[a]==s[b]&&s[a^b]!=s[a])ok=false;
   if(!ok)continue;
   vector<int> g[3];vector<int> pure;
   for(int k=1;k<=3;k++)if(s[k]){
      int c=(s[k]-1)/7,p=(s[k]-1)%7+1;int v=tn(p,k);
      g[c].push_back(v);pure.push_back(v<<(6*c));
   }
   if(colc>=0 && none_of(g[colc].begin(),g[colc].end(),[&](int v){return v==tn(P^Q[colc],1)||v==tn(P^Q[colc],2)||v==tn(P^Q[colc],3);}))continue;
   if(rk(pure)>3)continue;
   vector<O> os[3];for(int c=0;c<3;c++)os[c]=opts(P,Q[c],e[c],span(g[c]),(high>>c)&1,e[c]==1 && P!=Q[c] && (colc==c || !((high>>c)&1)));
   patterns++;
   for(auto &a:os[0])for(auto &b:os[1])for(auto &d:os[2]){
     tuples++;
     vector<int> v=pure;
     for(int m=0;m<8;m++){
       int i=lab(m,0,e[0]),j=lab(m,1,e[1]),k=lab(m,2,e[2]);
       if((a.elig>>i&1)&&(b.elig>>j&1)&&(d.elig>>k&1))v.push_back(a.rep[i]^(b.rep[j]<<6)^(d.rep[k]<<12));
     }
     if(rk(v)>3)continue;
     int sumk=0;vector<int> ek[3];array<O,3> osx={a,b,d};
     for(int c=0;c<3;c++){ek[c]=g[c];for(int j=1;j<=3;j++)if(osx[c].elig>>j&1)ek[c].push_back(osx[c].rep[j]);sumk+=rk(ek[c]);}
     int theta=count(e.begin(),e.end(),2);
     if(sumk>3+theta)continue;
     if(sumk==3+theta){
       auto vk=span(v);
       bool oz=false;
       for(int p=1;p<8;p++)for(int q=1;q<8;q++)if(p!=q)for(int x=0;x<4;x++)for(int y=0;y<4;y++)if(x||y)
         if(contains(vk,tn(p,x)^(tn(q,y)<<6)^(tn(p^q,x^y)<<12)))oz=true;
       if(!oz)continue;
     }
     auto vv=span(v);bool good=true;
     for(int k=1;k<=3;k++){int n=0;for(int w:vv){bool yes=true;for(int c=0;c<3;c++){
          int t=(w>>(6*c))&63;bool found=false;for(int p=0;p<8;p++)if(t==tn(p,k)){found=true;break;}
          if(!found){yes=false;break;}
       } if(yes)n++;}if(n>2){good=false;break;}}
     if(!good)continue;
     pass++; masks.insert({a.mask,b.mask,d.mask});
   }
 }
 cerr<<P<<" "<<e[0]<<e[1]<<e[2]<<" high="<<high<<" col="<<colc<<" patterns "<<patterns<<" tuples "<<tuples<<" pass "<<pass<<" masks "<<masks.size()<<"\n";
 for(auto m:masks)cout<<P<<" "<<e[0]<<" "<<e[1]<<" "<<e[2]<<" "<<high<<" "<<colc<<" "<<m[0]<<" "<<m[1]<<" "<<m[2]<<"\n";
}
int main(){for(int P:{1,4}){array<int,3> e={0,1,2};do{
 int c=find(e.begin(),e.end(),1)-e.begin();
 for(int h=0;h<8;h++)if(__builtin_popcount((unsigned)h)<=2){
   if(P==c+1)run(P,{1,2,3},e,h,-2);
   else if(!(h>>c&1))run(P,{1,2,3},e,h,c);
   else run(P,{1,2,3},e,h,-1);
 }
 }while(next_permutation(e.begin(),e.end()));}}

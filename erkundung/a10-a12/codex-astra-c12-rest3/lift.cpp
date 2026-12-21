#include <bits/stdc++.h>
using namespace std;
using U=uint32_t;
using L=uint64_t;
struct Space {
 U color[3][8]={}, total[8]={};
 int size=0;
 static U extend(U w,int v){
   U r=w|(1u<<v);
   while(w){r|=1u<<(__builtin_ctz(w)^v);w&=w-1;}
   return r;
 }
 bool put(int c,int p,int v){
   if(!v||(color[c][p]>>v&1))return true;
   if(total[p]>>v&1||size==21)return false;
   total[p]=extend(total[p],v);
   color[c][p]=extend(color[c][p],v);
   ++size;return true;
 }
 bool good()const{
   U common=~0u;
   for(int i=1;i<=7;i++)common&=total[i];
   return !common;
 }
};
int A=8,D=16;
int bound(int r){return min(7,1<<r);}
int nextR(int r,int x){return r+(x==(1<<r));}
struct Path {
 L v[3]={};
 Path operator^(const Path &b)const{return {v[0]^b.v[0],v[1]^b.v[1],v[2]^b.v[2]};}
};
L at(int p,int u){return L(u)<<(8*p);}
int X;
int leftA(int type,int p){return type==0?1:type==1?p:p^1;}
int leftB(int type,int p){return type==1?p^1:p;}
Path path(int type,int p,int t){
 int a=leftA(type,p),b=leftB(type,p);
 Path w;
 if(type==0)w={at(1,D),at(p,A),at(p,A)};
 if(type==1)w={at(p,A),at(1,D),at(1,D)};
 if(type==2)w={0,at(p,A),at(1,D)};
 w.v[0]^=at(a,t);w.v[1]^=at(b,t);w.v[2]^=at(a^b,t);
 // represent a b^T by its diagonal and strict upper triangle
 for(int i:{1,2,4})if(a&i)for(int j:{1,2,4})if(b&j){
   L z=i==j?at(i,X):i<j?at(i,X)^at(j,X)^at(i^j,X):0;
   w.v[0]^=z;w.v[2]^=z;
 }
 w.v[2]^=at(b,X);
 return w;
}
Path refPath[8];
int typeAt[7],pointAt[7],chosen[7],pa,pb;
long long counts[8],leaves[22];
void visit(const Space &s);
void anchors(int i,int r,const Space &s);
void addChannel(int i,int c,int r,const Space &s,const Path &w){
 if(c==3){anchors(i+1,r,s);return;}
 for(int k=0;k<=bound(r);k++){
   Space u=s;bool ok=true;
   for(int p=1;p<8;p++)if(!u.put(c,p,((w.v[c]>>(8*p))&31)^k)){ok=false;break;}
   if(ok&&u.good())addChannel(i,c+1,nextR(r,k),u,w);
 }
}
void anchors(int i,int r,const Space &s){
 counts[i]++;
 if(i==7){leaves[s.size]++;visit(s);return;}
 for(int t=0;t<=bound(r);t++){
   chosen[i]=t;
   if(i==0){
     addChannel(0,0,nextR(r,t),s,Path{at(pa,t^A),at(pb,t^A),at(pa^pb,t^A)});
     continue;
   }
   int p=pointAt[i];Path w=path(typeAt[i],p,t);
   if(i<=2){
     refPath[p]=w;
     if(i==2)refPath[6]=w^refPath[2];
     anchors(i+1,nextR(r,t),s);
   }else addChannel(i,0,nextR(r,t),s,w^refPath[p]);
 }
}
bool contains(const Space &s,const Path &w){
 for(int c=0;c<3;c++){
   int k=0;
   for(;k<8;k++){
     int p=1;
     for(;p<=7;p++){
       int v=((w.v[c]>>(8*p))&31)^k;
       if(v&&!(s.color[c][p]>>v&1))break;
     }
     if(p==8)break;
   }
   if(k==8)return false;
 }
 return true;
}
long long histogram[512];
// Independent leaf check in the ambient 3 x 3 x 5 tensor space.
// Keep the two signature bits outside the tensors.
struct RawBasis {
 L b[45]={};
 L reduce(L x) const {
   while(x){
     int i=63-__builtin_clzll(x);
     if(!b[i])break;
     x^=b[i];
   }
   return x;
 }
 void add(L x){
   if((x=reduce(x)))b[63-__builtin_clzll(x)]=x;
 }
};
L tensor(int a,int b,int t){
 L w=0;
 for(int i=0;i<3;i++)for(int j=0;j<3;j++)
   if((a>>i&1)&&(b>>j&1))w^=L(t)<<(5*(3*i+j));
 return w;
}
struct Raw {L z[3];int sig;};
vector<Raw> raw[2];
Raw reference[2];
void prepareRaw(){
 for(int x:{0,1})for(int a=1;a<8;a++)for(int b=1;b<8;b++)if(a!=b)
 for(int active:{0,1})for(int t=0;t<32;t++){
   int qA=(t&A)?a:0, qD=(t&D)?a:0;
   int pA=((t&A)?b:0)^(active?b:0);
   int pD=((t&D)?b:0)^(active?(a^b):0);
   if(((qA|pA)&1)||((qD|pD)&6)||(!active&&!t))continue;
   int sig=0;
   if(active){
     if(a!=1&&b!=1&&(a^b)!=1)continue;
     sig=(a|b)>>1;
   }
   auto q=[&](int l){return tensor(l,a,t)^tensor(l,b,active?x:0);};
   auto p=[&](int l){return tensor(l,b,t^(active?(A^D):0))^tensor(l,a,active?D:0);};
   raw[x].push_back({{q(a),p(b),p(a^b)^q(a^b)},sig});
 }
 for(auto &list:raw)assert(list.size()==72+42*7+6*8);
}
int recount(const Space &s){
 RawBasis basis[3];
 for(int c=0;c<3;c++)for(int p=1;p<8;p++)for(int v=1;v<32;v++)
   if(s.color[c][p]>>v&1)basis[c].add(tensor(p,p,v));
 for(int i=0;i<2;i++){
   int b=2<<i,a=b^1,t=chosen[i+1];
   auto q=[&](int l){return tensor(l,a,t)^tensor(l,b,X);};
   auto p=[&](int l){return tensor(l,b,t^A^D)^tensor(l,a,D);};
   reference[i]={{q(a),p(b),q(1)^p(1)},i+1};
 }
 int count=0;
 for(auto &w:raw[X]){
   bool ok=true;
   for(int c=0;c<3;c++){
     L z=w.z[c];
     for(int i=0;i<2;i++)if(w.sig>>i&1)z^=reference[i].z[c];
     if(basis[c].reduce(z)){ok=false;break;}
   }
   count+=ok;
 }
 return count;
}
void complete(const Space &s,int start){
 if(s.size<21){
   for(int i=start;i<3*8*32;i++){
     int c=i/256,p=i/32%8,v=i%32;
     if(!p||!v||(s.total[p]>>v&1))continue;
     if(v>=8&&!(p==1?v>=16&&v<24:p%2==0&&v<16))continue;
     Space u=s;
     if(u.put(c,p,v)&&u.good())complete(u,i+1);
   }
   return;
 }
 int count=0;
 for(int p:{2,4,6})for(int j=0;j<3;j++)for(int t=0;t<8;t++)
   count+=contains(s,path(j,p,t)^refPath[p]);
 for(int a=1;a<8;a++)for(int b=1;b<8;b++)if(a!=b)
 for(int t=1;t<((a|b)&1?8:16);t++)
   count+=contains(s,Path{at(a,t),at(b,t),at(a^b,t)});
 assert(count==recount(s) && count>=7 && count<17);
 histogram[count]++;
}
void visit(const Space &s){complete(s,0);}
void show(){
 for(auto n:counts)cout<<n<<" ";
 cout<<" sizes";
 for(int i=0;i<22;i++)if(leaves[i])cout<<" "<<i<<":"<<leaves[i];
 cout<<endl;
}
int main(){
 prepareRaw();
 typeAt[1]=typeAt[2]=2;pointAt[1]=2;pointAt[2]=4;
 for(X=0;X<=1;X++)for(int m:{6,4})for(int n:{6,4,2}){
   if(m==6&&n==2)continue;
   int i=3;
   for(int p:{2,4,6})for(int j:{0,1})if(p!=(j?n:m)){pointAt[i]=p;typeAt[i++]=j;}
   for(pa=2;pa<=6;pa+=2)for(pb=2;pb<=6;pb+=2)if(pa!=pb){
     anchors(0,X,Space{});
     assert(i==7);
   }
 }
 cout<<"anchor prefixes ";show();
 for(int i=0;i<512;i++)if(histogram[i])cout<<"slots "<<i<<" count "<<histogram[i]<<endl;
}

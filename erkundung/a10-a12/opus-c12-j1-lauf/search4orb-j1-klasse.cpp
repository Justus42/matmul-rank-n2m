#include <bits/stdc++.h>
using namespace std;
using U=uint64_t;
struct Basis {
 U row[48]={}; int n=0;
 U reduce(U x)const{
   for(int i=47;i>=0;i--) if(x>>i&1)x^=row[i];
   return x;
 }
 bool add(U x){
   while(x){
     int i=63-__builtin_clzll(x);
     if(!row[i]){row[i]=x;n++;return true;}
     x^=row[i];
   }
   return false;
 }
};
int applyM(int m,int p){
 int x=0;
 for(int i=0;i<3;i++)if(p>>i&1)x^=m>>(4*i);
 return x&15;
}
int cross(int a,int b){
 return ((a&1)*((b>>1&1)*4+(b>>2)*2)) ^
 ((a>>1&1)*((b&1)*4+(b>>2))) ^ ((a>>2)*((b&1)*2+(b>>1&1)));
}
int det(int a,int b,int c){return __builtin_parity(cross(a,b)&c);}
bool regular3(int a,int b,int c){
 int f=0,m[]={a,b,c};
 for(int i=0;i<3;i++)for(int j=0;j<3;j++)for(int k=0;k<3;k++)
 f^=det(m[i]&7,m[j]>>3&7,m[k]>>6)<<(i+j+k);
 return f;
}
int drop(int m,int d){
 int q=0;
 for(int i=0;i<3;i++){int v=(m>>(4*i))&15;
   q|=((v&((1<<d)-1))|((v>>(d+1))<<d))<<(3*i);
 }
 return q;
}
bool regular(int a,int b,int c){
 for(int i=0;i<4;i++)if(regular3(drop(a,i),drop(b,i),drop(c,i)))return true;
 return false;
}
U outer(int p,U x){
 return (p&1?x:0)^(p&2?x<<15:0)^(p&4?x<<30:0);
}
int point(int p,int x){return (p&1?x:0)^(p&2?x<<5:0)^(p&4?x<<10:0);}
int M[32],N,h;
struct Frame {int a,b,d;};
vector<Frame> frames[2][64];
struct Test {int e,f,g;};
vector<Test> tests[2];
void prepare(){
 for(int a=1;a<8;a++)for(int b=1;b<8;b++)if(a!=b){
   frames[0][cross(a,b)].push_back({a,b,0});
   for(int d=1;d<8;d++)frames[1][cross(a,d)+8*cross(b,d)].push_back({a,b,d});
 }
 for(int e:{0,1})for(int f=1;f<(e?64:8);f++)for(int g=f+1;g<(e?64:8);g++)if(g<(f^g)){
   if(e && !(cross(f&7,g&7)|cross(f>>3,g>>3)|(cross(f&7,g>>3)^cross(f>>3,g&7))))continue;
   // A common linear factor would contradict primitivity.
   if(e && ((!(f&7)&&!(g&7))||(!(f>>3)&&!(g>>3))||((f&7)==(f>>3)&&(g&7)==(g>>3))))continue;
   tests[e].push_back({e,f,g});
 }
}
long long spaces,reg[2],trials[2],pass[2],compatible[2];
Basis B,freeRows;
struct Item {array<U,3> path; U value;};
void test(int e,int x,int y,int z){
 reg[e]++;
 vector<Item> options[64];
 for(int f=1;f<(e?64:8);f++)for(auto [a,b,d]:frames[e][f]){
   int q0=e?point(d,x):point(b,x);
   int p0=e?point(d,y):point(b,y)^point(a,z);
   for(int t=0;t<N;t++){
     int q=q0^point(a,t),p=p0^point(b,t);
     auto ok=[](int w){return !(applyM(M[w&31],1)^applyM(M[w>>5&31],2)^applyM(M[w>>10],4));};
     if(!ok(q)||!ok(p))continue;
     options[f].push_back({{B.reduce(outer(a,q)),B.reduce(outer(b,p)),B.reduce(outer(a^b,q^p))},freeRows.reduce(outer(a,p))});
     break;
   }
 }
 for(auto [unused,f,g]:tests[e]){
   int ids[]={f,g,f^g};
   Basis all;
   int target=9*h-12-freeRows.n+2;
   for(int i=0;i<3;i++)for(auto &u:options[ids[i]])all.add(u.value^(U(i+1)<<45));
   trials[e]++;
   if(all.n<target)continue;
   pass[e]++;
   bool possible=false;
   for(int i=0;i<3;i++)for(auto &u:options[ids[i]])for(auto &v:options[ids[(i+1)%3]]){
     Basis sub;
     for(int j=0;j<3;j++)for(auto &w:options[ids[(i+j)%3]]){
       bool match=true;
       for(int k=0;k<3;k++)match&=w.path[k]==((j!=1?u.path[k]:0)^(j!=0?v.path[k]:0));
       if(match)sub.add(w.value^(U(j+1)<<45));
     }
     if(sub.n>=target)possible=true;
   }
   if(possible){
     compatible[e]++;
     cout<<"survivor "<<h<<" "<<e<<" "<<M[x]<<" "<<M[y]<<" "<<M[z]<<" "<<f<<" "<<g<<" need "<<target<<" space "<<spaces<<endl;
   }
 }
}
using Arr=array<int,16>;
vector<Arr> group4;
unordered_set<U> seen4;
U canon4(const int* xx,int dim) {
 int b[12]={};
 for(int j=0;j<dim;j++){int x=xx[j];while(x){int i=31-__builtin_clz(x);if(!b[i]){b[i]=x;break;}x^=b[i];}}
 U out=0;
 for(int i=0;i<12;i++)if(b[i]){for(int j=i+1;j<12;j++)if(b[j]>>i&1)b[j]^=b[i];out=out<<12|b[i];}
 return out;
}
void makegroup(int pat){
 group4.clear();
 const int p0=3,p1=(pat==0?12:(pat==1?5:3));
 for(int a=1;a<16;a++)for(int b=1;b<16;b++)if(a!=b&&!(a&~p0)&&!(b&~p0))
 for(int c=1;c<16;c++)if(c!=a&&c!=b&&c!=(a^b))
 for(int d=1;d<16;d++){
   Arr map={};int col[]={a,b,c,d};
   for(int x=1;x<16;x++)map[x]=map[x&(x-1)]^col[__builtin_ctz(x)];
   bool ok=true; for(int x=1;x<16;x++){if(!map[x]||(!(x&~p1)&&(map[x]&~p1))){ok=false;break;}}
   if(ok)group4.push_back(map);
 }
}
bool countonly=true;
void search(){
 B={}; Basis X;
 int sum=0;
 for(int p=1;p<8;p++){
   Basis D;
   for(int t=1;t<N;t++)if(!applyM(M[t],p)){
     D.add(t);X.add(point(p,t));B.add(outer(p,point(p,t)));
   }
   sum+=D.n+5-h;
 }
 if(sum!=SUMME||h!=HH||X.n!=3*h-4)return;
 int mat[5]={};for(int i=0;i<h;i++)mat[i]=M[1<<i];
 if(!seen4.insert(canon4(mat,h)).second)return;
 for(const auto& mp:group4)for(int c=0;c<4;c++){
   int ls[5]={};
   for(int i=0;i<h;i++){
     int a=mat[i]&15,b=(mat[i]>>4)&15,d=mat[i]>>8;
     ls[i]=mp[a]+16*mp[b]+256*mp[d^(c&1?a:0)^(c&2?b:0)];
   }
   seen4.insert(canon4(ls,h));
 }

 spaces++;
 freeRows=B;
 for(int a=1;a<8;a++)for(int b=1;b<8;b++)if(a!=b)
 for(int t=1;t<N;t++)if(!(applyM(M[t],a)|applyM(M[t],b)))freeRows.add(outer(a,point(b,t)));
 cout<<"space "<<spaces<<" h "<<h<<" sum "<<sum<<" need "<<9*h-12-freeRows.n+2<<" matrices";
 for(int i=1;i<N;i*=2)cout<<" "<<M[i];
 cout<<endl;
 if(countonly)return;
 for(int x=0;x<N;x++)for(int y=0;y<N;y++){
   if(regular(M[x],M[y],0))test(1,x,y,0);
   for(int z=0;z<N;z++)if(regular(M[x],M[y],M[z]))test(0,x,y,z);
 }
}

int pat, eb[8], piv[8];
void gen(int i,int cur,int free){
 if(i<h){
   for(int j=cur;j<=8-h+i;j++){piv[i]=j;gen(i+1,j+1,free|(1<<j));}
   return;
 }
 int slots[40],ns=0;
 for(int l=0;l<h;l++)for(int j=0;j<piv[l];j++)if(!(free>>j&1))slots[ns++]=8*l+j;
 for(uint64_t u=0;u<(1ull<<ns);u++){
   int rows[5]={};
   for(int l=0;l<h;l++)rows[l]=eb[piv[l]];
   uint64_t z=u;
   while(z){
     int k=slots[__builtin_ctzll(z)];z&=z-1;
     rows[k/8]^=eb[k%8];
   }
   for(int j=1;j<N;j++)M[j]=M[j&(j-1)]^rows[__builtin_ctz(j)];
   search();
 }
}
int main(int argc,char**argv){
 countonly=argc<2;
 prepare();
 for(pat=0;pat<3;pat++){
  eb[0]=1; eb[1]=2;
  eb[2]=pat==0?64:16; eb[3]=pat==2?32:128;
  if(pat==0)eb[2]=64;
  if(pat==1){eb[2]=16;eb[3]=64;}
  for(int j=4;j<8;j++)eb[j]=1<<(j+4);
  makegroup(pat); cerr<<"group "<<pat<<" "<<group4.size()<<endl;
  for(h=2;h<=5;h++){
   seen4.clear();
   N=1<<h;
   auto prev=spaces;gen(0,0,0);
   cerr<<"pass pat "<<pat<<" h "<<h<<" spaces "<<spaces-prev<<endl;
  }
 }
 for(int e:{0,1})cout<<"e "<<e<<" regular "<<reg[e]<<" trials "<<trials[e]<<" rank "<<pass[e]<<" compatible "<<compatible[e]<<endl;
}


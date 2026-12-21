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
 for(int i=0;i<3;i++)if(p>>i&1)x^=m>>(3*i);
 return x&7;
}
int cross(int a,int b){
 return ((a&1)*((b>>1&1)*4+(b>>2)*2)) ^
 ((a>>1&1)*((b&1)*4+(b>>2))) ^ ((a>>2)*((b&1)*2+(b>>1&1)));
}
int det(int a,int b,int c){return __builtin_parity(cross(a,b)&c);}
bool regular(int a,int b,int c){
 int f=0,m[]={a,b,c};
 for(int i=0;i<3;i++)for(int j=0;j<3;j++)for(int k=0;k<3;k++)
 f^=det(m[i]&7,m[j]>>3&7,m[k]>>6)<<(i+j+k);
 return f;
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

long long spaces,reg,trials,rankpass,compatible;
Basis B,freeRows;
struct Item {array<U,3> path; U value; int a,b,d,sig;};
bool ok(int w){return !(applyM(M[w&31],1)^applyM(M[w>>5&31],2)^applyM(M[w>>10],4));}
Item item(int a,int b,int d,int q,int p) {
 return {{B.reduce(outer(a,q)),B.reduce(outer(b,p)),B.reduce(outer(a^b,q^p))},
         freeRows.reduce(outer(a,p)),a,b,d,cross(a,d)+8*cross(b,d)};
}

set<array<int,6>> summary;
int rank_full(vector<pair<int,int>>& sigs, int s){
 for(auto [f,id]:sigs) if(f==s)return id;
 return 0;
}
void test(int x,int y){
 reg++;
 vector<Item> options[64];
 for(int a=1;a<8;a++)for(int b=1;b<8;b++)if(a!=b)
 for(int d=1;d<8;d++)for(int t=0;t<N;t++){
   int q=point(d,x)^point(a,t),p=point(d,y)^point(b,t);
   if(ok(q)&&ok(p)){auto w=item(a,b,d,q,p); options[w.sig].push_back(w);break;}
 }
 for(int a=1;a<8;a++)for(int d=1;d<8;d++)if(d!=a){
   int q=-1,p=-1;
   for(int t=0;t<N;t++){
     int u=point(d,x)^point(a,t),v=point(d,y)^point(a,t);
     if(q<0&&ok(u))q=u;if(p<0&&ok(v))p=v;
   }
   if(q<0||p<0)continue;
   auto r1=item(a,0,d,q,p),r2=item(0,a,d,q,p);
   int f=r1.sig,g=r2.sig;
   for(int t=1;t<64;t++)if(t!=(f^g)&&t!=f&&t!=g && t<min(t^f,min(t^g,t^f^g))){
     trials++;
     int ids[8]={0,f,g,f^g,t,t^f,t^g,t^f^g};
     int target=9*h-9-freeRows.n+3;
     Basis full;full.add(r1.value^(1ULL<<45));full.add(r2.value^(2ULL<<45));
     for(int j=1;j<8;j++)for(auto &u:options[ids[j]]) full.add(u.value^(U(j)<<45));
     if(full.n<target)continue;
     rankpass++;
     bool good=false;
     for(int j=4;j<8;j++)for(auto &r:options[ids[j]]){
       Basis join;join.add(r1.value^(1ULL<<45));join.add(r2.value^(2ULL<<45));
       for(int i=1;i<8;i++)for(auto &w:options[ids[i]]){
         bool match=true; int m=i^((i&4)?(j&3):0);
         for(int k=0;k<3;k++)match&=w.path[k]==(((m&1)?r1.path[k]:0)^((m&2)?r2.path[k]:0)^((m&4)?r.path[k]:0));
         if(match)join.add(w.value^(U(i)<<45));
       }
       if(join.n>=target)good=true;
     }
     if(good){
       compatible++;
       summary.insert({h,M[1],M[x],M[y],a,d});
     }
   }
 }
}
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
 if(sum<20||X.n<3*h-4)return;
 spaces++;
 freeRows=B;
 for(int a=1;a<8;a++)for(int b=1;b<8;b++)if(a!=b)
 for(int t=1;t<N;t++)if(!(applyM(M[t],a)|applyM(M[t],b)))freeRows.add(outer(a,point(b,t)));
 for(int x=0;x<N;x++)for(int y=0;y<N;y++)if(regular(M[x],M[y],0))test(x,y);
}
int movesM[4][512];
U key(int *a,int length){
 int rows[9]={};
 for(int i=0;i<length;i++){
   int v=a[i];
   while(v){
     int j=31-__builtin_clz(v);
     if(!rows[j]){rows[j]=v;break;}
     v^=rows[j];
   }
 }
 U k=0;
 for(int i=0;i<9;i++)if(rows[i]){
   for(int j=i+1;j<9;j++)if(rows[j]>>i&1)rows[j]^=rows[i];
   k=(k<<9)|rows[i];
 }
 return k;
}
int main(){

 for(int m=0;m<512;m++){
   movesM[0][m]=((m<<3)|(m>>6))&511;
   movesM[1][m]=m^((m&7)<<3);
   movesM[2][m]=((m&219)<<1)|((m&292)>>2);
   movesM[3][m]=m^((m&73)<<1);
 }
 vector<U> prev={0};
 for(h=1;h<=5;h++){
   N=1<<h;
   unordered_set<U> seen;
   vector<U> reps;
   for(U r:prev)for(int m=1;m<512;m++){
     int a[5]={m};
     for(int i=1;i<h;i++)a[i]=(r>>(9*(i-1)))&511;
     U k=key(a,h);
     if(!(k>>(9*(h-1)))||!seen.insert(k).second)continue;
     reps.push_back(k);
     vector<U> orbit={k};
     for(size_t j=0;j<orbit.size();j++)for(auto &move:movesM){
       for(int i=0;i<h;i++)a[i]=move[(orbit[j]>>(9*i))&511];
       U next=key(a,h);
       if(seen.insert(next).second)orbit.push_back(next);
     }
     if(h==1)continue;
     for(int i=1;i<N;i++)M[i]=M[i&(i-1)]^((k>>(9*__builtin_ctz(i)))&511);
     search();
   }
   cout<<"h "<<h<<" spaces "<<seen.size()<<" orbits "<<reps.size()<<endl;
   prev=reps;
 }
 cout<<"spaces "<<spaces<<" regular "<<reg<<" trials "<<trials<<" rank "<<rankpass<<" compatible "<<compatible<<endl;
 for(auto s:summary)cout<<"survivor "<<s[0]<<" "<<s[1]<<" "<<s[2]<<" "<<s[3]<<" left "<<s[4]<<" delta "<<s[5]<<"\n";
}



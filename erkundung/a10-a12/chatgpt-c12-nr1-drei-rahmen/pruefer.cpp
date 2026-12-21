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
struct Item {array<U,3> path; U value; int a,b,d,sig,q,p;};
bool ok(int w){return !(applyM(M[w&31],1)^applyM(M[w>>5&31],2)^applyM(M[w>>10],4));}
Item item(int a,int b,int d,int q,int p) {
 return {{B.reduce(outer(a,q)),B.reduce(outer(b,p)),B.reduce(outer(a^b,q^p))},
         freeRows.reduce(outer(a,p)),a,b,d,cross(a,d)+8*cross(b,d),q,p};
}

long long three=0, excluded=0, left3=0, pairs=0;
array<long long,4> countn{};
int mul(int a,int b){int f=0;for(;b;b>>=1,a<<=1)if(b&1)f^=a;return f;}
int d2(int a,int b,int c,int d){return mul(a,d)^mul(b,c);}
int d3(const array<int,3>&a,const array<int,3>&b,const array<int,3>&c){
 return mul(a[0],d2(b[1],b[2],c[1],c[2]))^mul(a[1],d2(b[0],b[2],c[0],c[2]))^mul(a[2],d2(b[0],b[1],c[0],c[1]));
}
int form(int t,int x,int y){
 assert(x&&y&&x!=y);
 if(!t)return 0;
 if(t==x)return 2;
 if(t==y)return 1;
 assert(t==(x^y)); return 3;
}
int ell(int a,int b,int q,int p,int x,int y){
 int eta=-1;
 for(int d=1;d<8;d++)for(int t=0;t<4;t++)
 if(q==(point(d,x)^point(a,t))&&p==(point(d,y)^point(b,t))){
   assert(eta<0||eta==t); eta=t;
 }
 assert(eta>=0); return form(eta,x,y);
}

set<array<int,5>> summary;
void test(int x,int y){
 reg++;
 vector<Item> options[64],sing[64];
 for(int a=0;a<8;a++)for(int b=0;b<8;b++)if(a||b)
 for(int d=1;d<8;d++){
   int sig=cross(a,d)+8*cross(b,d);
   if(!sig)continue;
   if(a&&b&&a!=b){
     for(int t=0;t<N;t++){
       int q=point(d,x)^point(a,t),p=point(d,y)^point(b,t);
       if(ok(q)&&ok(p)){options[sig].push_back(item(a,b,d,q,p));break;}
     }
   }else{
     int P=a|b,q=-1,p=-1;
     for(int t=0;t<N;t++){
       int u=point(d,x)^point(P,t),v=point(d,y)^point(P,t);
       if(q<0&&ok(u))q=u;if(p<0&&ok(v))p=v;
     }
     if(q>=0&&p>=0)sing[sig].push_back(item(a,b,d,q,p));
   }
 }
 auto nullcol=[](const Item &v){return !v.a?0:!v.b?1:2;};
 for(int f=1;f<64;f++)for(int g=f+1;g<64;g++){
   if(!(cross(f&7,g&7)|cross(f>>3,g>>3)|(cross(f&7,g>>3)^cross(f>>3,g&7))))continue;
   int ids[3]={f,g,f^g};
   int target=9*h-9-freeRows.n+2;
   for(auto &u:sing[f])for(auto &v:sing[g]){
     trials++;
     Basis join;join.add(u.value^(1ULL<<45));join.add(v.value^(2ULL<<45));
     for(int i=0;i<3;i++)for(auto &w:options[ids[i]]){
       bool match=true;
       for(int k=0;k<3;k++)match&=w.path[k]==((i!=1?u.path[k]:0)^(i!=0?v.path[k]:0));
       if(match)join.add(w.value^(U(i+1)<<45));
     }
     if(join.n>=target){
       compatible++;
       assert(h==2&&M[1]==160&&M[2]==1);

       // Full list of the compatible active projected pairs on each raw line.
       // Same left frame must have ONE projected pair.
       map<int,map<int,U>> byline;
       for(int i=0;i<3;i++)for(auto &w:options[ids[i]]){
         bool match=true;
         for(int k=0;k<3;k++)match&=w.path[k]==((i!=1?u.path[k]:0)^(i!=0?v.path[k]:0));
         if(!match)continue;
         int n=cross(w.a,w.b), id=w.a+8*w.b;
         U qp=U(w.q)|(U(w.p)<<15);
         assert(n!=1 && qp);
         auto &dict=byline[n];
         auto [it,newkey]=dict.emplace(id,qp);
         assert(newkey||it->second==qp);
       }
       for(auto &line:byline){
         Basis h;
         for(auto &kv:line.second)assert(h.add(kv.second));
         int k=line.second.size();
         assert(k>=1&&k<=3); ++countn[k];
         if(k!=3)continue;
         ++three;
         assert(nullcol(u)==nullcol(v));
         array<array<int,3>,16> rows{};
         int j=0;
         for(auto &kv:line.second){
           int a=kv.first&7,b=kv.first>>3;
           int q=kv.second&32767,p=kv.second>>15;
           for(int i=0;i<15;i++)rows[i][j]=(q>>i&1)|((p>>i&1)<<1);
           rows[15][j]=ell(a,b,q,p,x,y);
           ++j;
         }
         for(int s=0;s<3;s++)for(int t=s+1;t<3;t++){
           bool ok=false;
           for(int i=0;i<15;i++)for(int j=i+1;j<15;j++)
             ok|=d2(rows[i][s],rows[i][t],rows[j][s],rows[j][t])!=0;
           assert(ok);++pairs;
         }
         for(int i=0;i<15;i++)for(int j=i+1;j<15;j++)for(int k=j+1;k<15;k++)
           assert(d3(rows[i],rows[j],rows[k])==0);
         int witness=0;
         for(int i=0;i<15;i++)for(int j=i+1;j<15;j++)
           if(auto f=d3(rows[i],rows[j],rows[15])) witness=f;
         if(witness){++excluded; if(excluded==1)cout<<"first nonzero augmented minor bits "<<witness<<"\n";}
         else {++left3; cout<<"survivor triple x,y,normal "<<x<<" "<<y<<" "<<line.first<<"\n";}
       }
       summary.insert({M[x],M[y],nullcol(u),nullcol(v),h});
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
 if(sum<21||X.n<3*h-4)return;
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
 cout<<"line sizes "<<countn[1]<<" "<<countn[2]<<" "<<countn[3]<<"; raw pairs checked in triples "<<pairs<<"\n";
 cout<<"three "<<three<<" excluded by augmented moment "<<excluded<<" left "<<left3<<"\n";
 for(auto s:summary)cout<<"survivor "<<s[0]<<" "<<s[1]<<" null "<<s[2]<<" "<<s[3]<<"\n";
}




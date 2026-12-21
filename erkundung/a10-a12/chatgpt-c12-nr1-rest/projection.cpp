#include <bits/stdc++.h>
using namespace std;
using U=uint64_t;
struct Basis {
 U row[49]={}; int n=0;
 U reduce(U x)const{
   for(int i=48;i>=0;i--) if(x>>i&1)x^=row[i];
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
struct Item {array<U,3> path; U value; int a,b,d,sig,q,p,eta, lab=0;};
bool ok(int w){return !(applyM(M[w&31],1)^applyM(M[w>>5&31],2)^applyM(M[w>>10],4));}
Item item(int a,int b,int d,int q,int p,int eta=0) {
 return {{B.reduce(outer(a,q)),B.reduce(outer(b,p)),B.reduce(outer(a^b,q^p))},
         freeRows.reduce(outer(a,p)),a,b,d,cross(a,d)+8*cross(b,d),q,p,eta};
}


int mul(int,int);
int ds(const vector<array<int,16>>&cs,const vector<int>&rs){
 int k=cs.size(),z=0;vector<int> p(k);iota(p.begin(),p.end(),0);
 do {int a=1;for(int i=0;i<k;i++)a=mul(a,cs[i][rs[p[i]]]);z^=a;}while(next_permutation(p.begin(),p.end()));
 return z;
}
bool full_aug(const vector<array<int,16>>&cs,vector<int>&rs,int low=0){
 if(rs.size()==cs.size())return ds(cs,rs)!=0;
 for(int i=low;i<16;i++){rs.push_back(i);bool r=full_aug(cs,rs,i+1);rs.pop_back();if(r)return true;}
 return false;
}
int rr(int a,int b,int c){return det(a,b,c);}
int polydet(pair<int,int>a,pair<int,int>b,pair<int,int>c) {
 int A[]={a.first,a.second},B[]={b.first,b.second},C[]={c.first,c.second};int r=0;
 for(int i=0;i<2;i++)for(int j=0;j<2;j++)for(int k=0;k<2;k++)r^=rr(A[i],B[j],C[k])<<(i+j+k);
 return r;
}
bool rank3(const set<pair<int,int>>&S){for(auto a:S)for(auto b:S)if(a<b)for(auto c:S)if(b<c&&polydet(a,b,c))return true;return false;}
long long reslines[2]{}, resseeds[2]{}, viable[2]{}, supHist[2][8]{}, frameHist[2][7]{}, hitHist[2][17]{};
set<array<int,4>> reskeys[2];
long long rawpass[2]{},unresolved[2][4]{};
long long trials_type[2]{},passes_type[2]{}, line_counts[2][8]{}, bad_line[2]{}, single_line[2]{};
set<array<int,7>> summary;
struct Atom{int P,n,c; Item u,v;};
int mul(int a,int b){int f=0;assert(a>=0&&b>=0&&a<32768&&b<32768);for(;b;b>>=1,a<<=1)if(b&1)f^=a;return f;}
int d2(int a,int b,int c,int d){return mul(a,d)^mul(b,c);}
int d3(int a,int b,int c,int d,int e,int f,int g,int h,int i){return mul(a,d2(e,f,h,i))^mul(b,d2(d,f,g,i))^mul(c,d2(d,e,g,h));}
int etaform(int eta,int x,int y){if(!x||!y||x==y)return eta==0||eta==(x|y)?0:1; if(eta==0)return 0;if(eta==x)return 2;if(eta==y)return 1;if(eta==(x^y))return 3;return -1;}
void test(int x,int y,int type){
 reg++;
 vector<Item> options[64];
 for(int a=1;a<8;a++)for(int b=1;b<8;b++)if(a!=b)
 for(int d=1;d<8;d++)for(int t=0;t<N;t++){
   int q=point(d,x)^point(a,t),p=point(d,y)^point(b,t);
   if(ok(q)&&ok(p)){auto w=item(a,b,d,q,p,t); options[w.sig].push_back(w);break;}
 }
 vector<Atom> atoms;
 for(int a=1;a<8;a++)for(int d=1;d<8;d++)if(d!=a){
   int q=-1,p=-1;
   for(int t=0;t<N;t++){
     int u=point(d,x)^point(a,t),v=point(d,y)^point(a,t);
     if(q<0&&ok(u))q=u;if(p<0&&ok(v))p=v;
   }
   if(q<0||p<0)continue;
   atoms.push_back({a,cross(a,d),0,item(a,0,d,q,p),item(0,a,d,q,p)});
   for(int c=1;c<=3;c++)
    atoms.push_back({a,cross(a,d),c,item(c&1?a:0,c&2?a:0,d,q,p),{}});
 }
 for(size_t ia=0;ia<atoms.size();ia++)for(size_t ib=0;ib<atoms.size();ib++){
   const auto&A=atoms[ia];const auto&D=atoms[ib];
   if(A.c || (!!D.c)==bool(type) || A.n==D.n || (type==1&&ia>=ib))continue;
   vector<Item> piv{A.u,A.v,D.u};if(type==1)piv.push_back(D.v);
   int r=piv.size();
   trials_type[type]++;
   int ids[16]={};
   array<U,3> paths[16]{};
   Basis join;
   vector<Item> hits[8];
   for(int k=0;k<r;k++)join.add(piv[k].value^(1ULL<<(45+k)));
   for(int l=1;l<1<<r;l++){
     int bit=__builtin_ctz(l), prev=l&(l-1);
     ids[l]=ids[prev]^piv[bit].sig;
     for(int c=0;c<3;c++)paths[l][c]=paths[prev][c]^piv[bit].path[c];
     for(auto&w:options[ids[l]])if(w.path==paths[l]){
       join.add(w.value^(U(l)<<45));auto v=w;v.lab=l;hits[cross(w.a,w.b)].push_back(v);
     }
   }
   int target=9*h-9-freeRows.n+r;
   if(join.n<target)continue;
   assert(h==2&&M[1]==160&&M[2]==1);
   rawpass[type]++;
   bool no_ann=true;
   for(int C=1;C<1<<r;C++){
    set<pair<int,int>> S;
    if(C&3)S.insert({A.P,0});
    if(C>>2)S.insert({D.P,0});
    for(int n=1;n<8;n++)for(auto&w:hits[n]){
      int i=find(ids+1,ids+(1<<r),w.sig)-ids;
      assert(i<(1<<r));
      if(__builtin_parity(i&C))S.insert({w.a,w.b});
    }
    if(!rank3(S)){no_ann=false;break;}
   }
   if(!no_ann)continue;
   passes_type[type]++;
   summary.insert({type,h,M[1],M[x],M[y],A.P,D.P});

   bool seedlive=false;
   for(int n=1;n<8;n++){
     // Exceptional all-inactive line is covered by the separate four-label argument.
     vector<Item> L=hits[n];
     if(L.empty())continue;
     assert(n!=1);
     int k=L.size();
     assert(k<=12);
     ++hitHist[type][k];
     vector<array<int,16>> cs;
     for(auto&w:L){
       array<int,16>C{};
       for(int i=0;i<15;i++)C[i]=(w.q>>i&1)|((w.p>>i&1)<<1);
       C[15]=etaform(w.eta,x,y);assert(C[15]>=0);
       cs.push_back(C);
     }
     Basis outside;
     for(int i=0;i<r;i++)outside.add(piv[i].value^(1ULL<<(45+i)));
     for(int n1=1;n1<8;n1++)if(n1!=n)for(auto&w:hits[n1])outside.add(w.value^(U(w.lab)<<45));
     bool liv=false;
     for(int mask=1;mask<(1<<k);mask++){
       int used=__builtin_popcount(mask);
       if(used<2||used>7)continue;
       set<pair<int,int>> frames;
       vector<array<int,16>> sub;
       Basis cand=outside;
       for(int i=0;i<k;i++)if(mask>>i&1){
         auto&w=L[i]; frames.insert({w.a,w.b});sub.push_back(cs[i]);
         cand.add(w.value^(U(w.lab)<<45));
       }
       int pure=max(0,4-int(frames.size())), slots=7-used-pure;
       if(slots<0||cand.n+slots<target)continue;
       // For each selected column at least one relation must be nonzero there.
       // This is equivalent to unchanged rank on deleting that column.
       auto polys_rank=[](const vector<array<int,16>>&U){
         // Partial Gaussian over F_2(z); fraction-free row elimination.
         vector<vector<int>> A(16,vector<int>(U.size()));
         for(int i=0;i<16;i++)for(size_t j=0;j<U.size();j++)A[i][j]=U[j][i];
         int j=0,h=0;
         for(;j<int(U.size())&&h<16;j++){
           int t=h;while(t<16&&!A[t][j])t++;if(t==16)continue;
           swap(A[t],A[h]);
           for(int i=h+1;i<16;i++)if(A[i][j]){
             int p=A[i][j],q=A[h][j];
             for(int z=j;z<int(U.size());z++)A[i][z]=mul(q,A[i][z])^mul(p,A[h][z]);
             // normalized by gcd to keep exact coefficient storage small
             auto rem=[](int x,int y){while(x && __builtin_clz(x)<=__builtin_clz(y))x^=y<<(__builtin_clz(y)-__builtin_clz(x));return x;};
             int g=0;for(int z=j+1;z<int(U.size());z++)if(A[i][z]) {
                int x=g,y=A[i][z];while(y){int b=rem(x,y);x=y;y=b;}g=x;
             }
             if(g>1)for(int z=j+1;z<int(U.size());z++){
               int x=A[i][z],v=0;while(x){int k=__builtin_clz(g)-__builtin_clz(x);assert(k>=0);v^=1<<k;x^=g<<k;}A[i][z]=v;
             }
           }
           h++;
         }return h;
       };
       int r0=polys_rank(sub); if(r0==used)continue;
       bool weight=true;
       for(int i=0;i<used;i++){vector<array<int,16>> cut;for(int j=0;j<used;j++)if(j!=i)cut.push_back(sub[j]);if(polys_rank(cut)!=r0){weight=false;break;}}
       if(!weight)continue;
       if(frames.size()==1){++unresolved[type][2];continue;}
       assert(frames.size()==4&&used==4&&r0==3&&k==4);
       assert((M[x]==0||M[x]==161)&&(M[y]==0||M[y]==161));
       cout<<"FOUR "<<type<<" "<<M[x]<<" "<<M[y]<<" "<<A.P<<" "<<A.n<<" "<<D.P<<" "<<D.n<<" "<<D.c<<" "<<n;
       for(int i=0;i<k;i++)if(mask>>i&1){
          auto&w=L[i];cout<<" "<<w.a<<","<<w.b<<","<<w.d<<","<<w.eta<<","<<w.lab;
       }
       cout<<"\n";
       ++viable[type];++supHist[type][used];++frameHist[type][frames.size()];liv=true;
     }
     if(liv){seedlive=true;++reslines[type];reskeys[type].insert({M[x],M[y],A.P,D.P});}
   }
   if(seedlive)++resseeds[type];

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
 if(sum<19||X.n<3*h-4)return;
 spaces++;
 freeRows=B;
 for(int a=1;a<8;a++)for(int b=1;b<8;b++)if(a!=b)
 for(int t=1;t<N;t++)if(!(applyM(M[t],a)|applyM(M[t],b)))freeRows.add(outer(a,point(b,t)));
 for(int x=0;x<N;x++)for(int y=0;y<N;y++)if(regular(M[x],M[y],0)) {if(sum>=20)test(x,y,0);test(x,y,1);}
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
 for(auto s:summary){for(int x:s)cout<<x<<' ';cout<<'\n';}
 for(int i=0;i<2;i++){cout<<"type "<<i<<" trials "<<trials_type[i]<<" raw passes "<<rawpass[i]<<" passes "<<passes_type[i]<<" bad lines "<<bad_line[i]<<" inert lines "<<single_line[i]<<" counts "; for(int j=1;j<=6;j++)cout<<line_counts[i][j]<<' ';cout<<" surviving seeds "<<resseeds[i]<<" lines "<<reslines[i]<<" supports "<<viable[i]<<" keys "<<reskeys[i].size()<<" same-frame removed "<<unresolved[i][2]; cout<<" support histogram ";for(int j=2;j<8;j++)cout<<supHist[i][j]<<",";cout<<" frame histogram ";for(int j=1;j<=6;j++)cout<<frameHist[i][j]<<",";cout<<'\n';}
}




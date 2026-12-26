vector<int> rawD(const BB&K){ // formal 2-dimensional kernel
 int eb[12]={},pre[12]={};BB H;
 for(int i=0;i<n;i++)for(int c=0;c<2;c++){
  int x=ten(pn[o[i]][c],nu[i],4),r=vraw[i][c];
  while(x){int j=31-__builtin_clz(x);if(!eb[j]){eb[j]=x;pre[j]=r;break;}x^=eb[j];r^=pre[j];}if(!x)H.add(r);
 }
 vector<int> h;for(U x:H.b)if(x)h.push_back(x);assert((int)h.size()==df+1);
 if(!df)return {0};vector<int>out;
 for(int d:{h[0],h[1],h[0]^h[1]}){
  bool ok=1;
  for(int p=1;p<8;p++)if(!K.red(ten(p,d,2*n)))ok=0;
  for(int id=0;id<21&&ok;id++)for(int x:gs[id])if(x&&own[x^d]>=0&&own[x^d]!=id)ok=0;
  if(ok)out.push_back(d);
 }return out;
}
int coeff(int x){int a=0,b=0;for(int i=0;i<n;i++){if(x>>i&1)a^=nu[i];if(x>>(i+n)&1)b^=nu[i];}return a|(b<<4);}
int rawproject(int p,int eta){return (ten(1,gm,4)*(0))|((eta?1:0)<<13)|ten(p,gm,4);}
bool rawEq(const array<Lift::B,3>&C,const Scalar::Graph&g){
 using namespace Lift;
 EqW eq;
 auto add=[&](int c,U z,vector<pair<int,U>> a,bool lower){
  // Lower rows only specify the E-image: drop the kernel coordinate.
  B Q;
  U mask=~U(0);if(lower){mask^=tn(7,4096,14);for(auto x:C[c].rows())Q.add(x&mask);}else Q=C[c];
  z=Q.red(z&mask);U m=z;for(auto&[i,x]:a){x=Q.red(x&mask);m|=x;}
  while(m){int j=__builtin_ctzll(m);m&=m-1;W w=0;for(auto [i,x]:a)if(x>>j&1)w^=W(1)<<i;if(!eq.add(w,z>>j&1))return false;}return true;
 };
 int nat[6];for(int c=0;c<6;c++)nat[c]=rawproject(g.nat[c],g.e>>c&1);
 auto native=[&](int c,int t,U& z,vector<pair<int,U>>&a){for(int j=0;j<2;j++)if(t>>j&1){int k=c+3*j,p=1<<j;z^=tn(p,nat[k],14);for(int l=0;l<5;l++)a.push_back({5*k+l,tn(p,l==4?4096:tn(p,1<<l,4),14)});}};
 for(auto v:g.rows){int c=v[0],p=v[1];U z=tn(p,rawproject(v[2],v[3]),14);vector<pair<int,U>>a;native(c,v[4],z,a);if(!add(c,z,a,true))return false;}
 for(int i=0;i<(int)g.keys.size();i++){auto k=g.keys[i];int P[]={k[0],k[1],k[0]^k[1]},T[]={k[2],k[3],k[2]^k[3]};int X=rawproject(k[4],g.e>>(6+2*i)&1),Y=rawproject(k[5],g.e>>(7+2*i)&1),Z[]={X,Y,X^Y};
  for(int c=0;c<3;c++){int p=P[c];U z=tn(p,Z[c],14);vector<pair<int,U>>a;native(c,T[c],z,a);for(int l=0;l<4;l++)a.push_back({30+6*i+l,tn(p,tn(p,1<<l,4),14)});if(c!=1)a.push_back({34+6*i,tn(p,4096,14)});if(c!=0)a.push_back({35+6*i,tn(p,4096,14)});if(!add(c,z,a,false))return false;}
 }return true;
}
bool rawShape(int s,const BB&L,const vector<int>&D){
 // Only j=13 is lifted here.  The 7-bit quotient is already exact
 // enough for j=12.  A positive raw system is retained, not rejected.
 if(jtarget!=13)return true;
 rawleaves++;
 for(int d:D){
  Lift::B J;for(U x:L.b)if(x)J.add(x);if(d)J.add(d);
  int EV[16],pre[12]={};Lift::B E;vector<int>K;
  for(int i=0;i<n;i++){EV[i]=ten(pn[o[i]][0],nu[i],4);EV[i+n]=ten(pn[o[i]][1],nu[i],4);}
  for(int i=0;i<2*n;i++){int x=EV[i],v=1<<i;while(x){int j=31-__builtin_clz(x);if(!E.b[j]){E.b[j]=x;pre[j]=v;E.r++;break;}x^=E.b[j];v^=pre[j];}if(!x)K.push_back(v);}
  if(E.r!=12)continue;int comp=0;for(int x:K)if(J.red(x)){comp=x;break;}assert(comp);
  Lift::B J0=J;J0.add(comp);int piv=63-__builtin_clzll(J.red(comp)),f=0;
  for(int j=0;j<2*n;j++)if(J0.b[j]&&(__builtin_parityll(J0.b[j]&f)!=(j==piv)))f^=1<<j;
  for(auto w:J.rows())assert(!__builtin_parityll(w&f));assert(__builtin_parity(f&comp));
  array<Lift::B,21> G;Lift::B Kbase;
  for(int i=0;i<n;i++){int x=EV[i]|((f>>i&1)<<12),y=EV[i+n]|((f>>(i+n)&1)<<12),Z[]={x,y,x^y};for(int c=0;c<3;c++){int p=pn[o[i]][c];G[7*c+p-1].add(Z[c]);Kbase.add(ten(p,Z[c],14));}Kbase.add(ten(pn[o[i]][1],x,14));}
  for(int mi:modlist[s]){
   auto&m=models[mi];assert(m.slots.size()<=3);int first=-1;for(int i=0;i<(int)m.slots.size();i++)if(m.slots[i][1]){first=i;break;}assert(first>=0);
   vector<int> order{first};for(int i=0;i<(int)m.slots.size();i++)if(i!=first)order.push_back(i);
   function<bool(int,array<Lift::B,21>,Lift::B)> rec=[&](int i,array<Lift::B,21> GG,Lift::B K){
    if(i==(int)order.size()){
     rawtrials++;array<Lift::B,3>C;int sum[3]={};Lift::B color[3];
     for(int z=0;z<21;z++)for(U x:GG[z].b)if(x){sum[z/7]++;color[z/7].add(x);C[z/7].add(ten(z%7+1,x,14));}
     int bt[]={7,7,9};for(int c=0;c<3;c++)if(sum[c]!=bt[c]||color[c].r!=bt[c])return false;
     for(int z=0;z<21;z++)if(GG[z].r)for(int w=0;w<z;w++)if(GG[w].r){auto R=GG[z];for(U x:GG[w].b)if(x)R.add(x);if(R.r!=GG[z].r+GG[w].r)return false;}
     if(K.r!=23+n)return false;rawlocal++;if(rawEq(C,graphs[m.g])){rawsys++;return true;}return false;
    }
    int z=m.slots[order[i]][0],p=z%7+1,eta=m.slots[order[i]][1];
    for(int a=0;a<16;a++)for(int e=0;e<(i==0?1:2);e++){int x=ten(p,a,4)|(e<<12)|(eta<<13);auto KK=K;if(!KK.add(ten(p,x,14)))continue;auto H=GG;if(!H[z].add(x))continue;if(rec(i+1,H,KK))return true;}
    return false;
   };
   if(rec(0,G,Kbase))return true;
  }
 }
 return false;
}

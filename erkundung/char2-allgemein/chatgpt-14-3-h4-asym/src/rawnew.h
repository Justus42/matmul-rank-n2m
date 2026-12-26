// actual pair space modulo L; fixed for orientation, compute at the leaf
struct RawData {int x[8],y[8];array<Lift::B,21> G;array<Lift::B,3> C;Lift::Rk base;};
bool groupcheck(const array<Lift::B,21>&G,int s0,int s1,bool final){
 int b[3]={},w[3]={};Lift::B pure,colors[3];
 for(int i=0;i<21;i++){int c=i/7,p=i%7+1;b[c]+=G[i].r;
  for(auto x:G[i].rows()){colors[c].add(x);pure.add(Lift::tn(p,x,14));}
 }
 int bt[3]={6,7,10},wt[3]={6,7,9};
 for(int c=0;c<3;c++){if(b[c]>bt[c]||colors[c].r>wt[c])return false;if(final&&(b[c]!=bt[c]||colors[c].r!=wt[c]))return false;}
 if(pure.r!=b[0]+b[1]+b[2])return false;
 for(int i=0;i<21;i++)if(G[i].r)for(int j=0;j<i;j++)if(G[j].r){auto R=G[i];for(auto x:G[j].rows())R.add(x);if(R.r!=G[i].r+G[j].r)return false;}
 return true;
}
bool makeRaw(RawData &R){
 Lift::B L;for(int a:CC[0]->w)L.add(a);for(int a:CC[1]->w)L.add(a<<8);for(int a:CC[2]->w)L.add(a|(a<<8));assert(L.r==3);
 int EV[16],pre[12]={};Lift::B E;vector<int>K;
 for(int i=0;i<8;i++){EV[i]=Lift::tn(Pnt[ori[i]][0],nu[i],4);EV[i+8]=Lift::tn(Pnt[ori[i]][1],nu[i],4);}
 for(int i=0;i<16;i++){int x=EV[i],v=1<<i;while(x){int j=31-__builtin_clz(x);if(!E.b[j]){E.b[j]=x;pre[j]=v;E.r++;break;}x^=E.b[j];v^=pre[j];}if(!x)K.push_back(v);}
 if(E.r!=12)return false;
 int comp=0;for(int x:K)if(L.red(x)){comp=x;break;}assert(comp);
 int f=0;auto L0=L;L0.add(comp);int piv=63-__builtin_clzll(L.red(comp));
 for(int j=0;j<16;j++)if(L0.b[j]&&(__builtin_parityll(L0.b[j]&f)!=(j==piv)))f^=1<<j;
 for(auto w:L.rows())assert(!__builtin_parityll(w&f));assert(__builtin_parity(f&comp));
 for(int i=0;i<8;i++){
  int x=EV[i]|((f>>i&1)<<12),y=EV[i+8]|((f>>(i+8)&1)<<12);R.x[i]=x;R.y[i]=y;int z[3]={x,y,x^y};
  for(int c=0;c<3;c++)R.G[7*c+Pnt[ori[i]][c]-1].add(z[c]);
 }
 return groupcheck(R.G,0,0,false);
}
long long rawlocal=0,rawimage=0,rawsys=0,rawupper=0,rawcap=0;long long ekernel[8]={},etarget[8]={};
bool rawtest(const RawData&R,int a,int b){
 auto [s0,s1,eta]=slots[sk];int ss[2]={s0,s1},v[2]={a,b},first=__builtin_ctz(eta);
 auto &g=GG[gj];int gam=gm;
 for(int f=0;f<2;f++){
  auto G=R.G;int slot[2];for(int i=0;i<2;i++){int p=ss[i]%7+1;slot[i]=Lift::tn(p,v[i],4)|((eta>>i&1)<<13)|((i!=first?f:0)<<12);G[ss[i]].add(slot[i]);}
  if(!groupcheck(G,s0,s1,true))continue;
  // Actual pure image and cross terms.
  array<Lift::B,3>Bc;Lift::B pure;Lift::Rk Base;
  for(int i=0;i<21;i++){int c=i/7,p=i%7+1;for(auto x:G[i].rows()){Bc[c].add(Lift::tn(p,x,14));pure.add(Lift::tn(p,x,14));Lift::pure(Base,c,p,x);}}
  bool good=1;for(int i=0;i<8;i++){if(!pure.add(Lift::tn(Pnt[ori[i]][1],R.x[i],14))){good=0;break;}Base.add(Lift::prod(Pnt[ori[i]][0],Pnt[ori[i]][1],R.x[i],R.y[i]));}
  if(!good)continue;assert(Base.r==54);rawlocal++;
  // Raw active label equations: 6 native 5-bit corrections, 9 active 6-bit corrections.
  Lift::EqW eq;int nat[6];for(int j=0;j<6;j++)nat[j]=Lift::raw(tr(g.nat[j],gam),4);
  auto add=[&](int i,int c,int p,int t,int y){
   U z=Lift::tn(p,y,14);if(t&1)z^=Lift::tn(1,nat[c],14);if(t&2)z^=Lift::tn(2,nat[3+c],14);z=Bc[c].red(z);
   vector<pair<int,U>> C;
   auto ins=[&](int j,U x){x=Bc[c].red(x);if(x)C.push_back({j,x});};
   for(int l=0;l<5;l++){int w=l==4?4096:Lift::tn(1,1<<l,4);if(t&1)ins(5*c+l,Lift::tn(1,w,14));w=l==4?4096:Lift::tn(2,1<<l,4);if(t&2)ins(5*(3+c)+l,Lift::tn(2,w,14));}
   int off=30+6*i;
   for(int j=0;j<4;j++)ins(off+j,Lift::tn(p,Lift::tn(p,1<<j,4),14));
   if(c!=1)ins(off+4,Lift::tn(p,4096,14));if(c!=0)ins(off+5,Lift::tn(p,4096,14));
   U mask=z;for(auto [j,x]:C)mask|=x;while(mask){int k=__builtin_ctzll(mask);mask&=mask-1;Lift::W row=0;for(auto[j,x]:C)if(x>>k&1)row^=Lift::W(1)<<j;if(!eq.add(row,z>>k&1))return false;}return true;
  };
  struct Act{int p,q,x,y;};vector<Act>acts;
  for(int i=0;i<9&&good;i++){auto k=g.keys[i];int p[3]={k[1],k[2],k[1]^k[2]},t[3]={k[3],k[4],k[3]^k[4]};U y[3]={tr(k[5],gam),tr(k[6],gam),tr(k[7],gam)};
   int alpha=-1;for(int e=0;e<2;e++){bool ok=1;for(int c=0;c<3;c++){U z=y[c]^Lift::tn(p[c],16*e,5);if((z&(16|(16<<5)|(16<<10)))&&((z&(16|(16<<5)|(16<<10)))!=Lift::tn(4,16,5)))ok=0;}if(ok){assert(alpha<0);alpha=e;}}assert(alpha>=0);
   int xx[3];for(int c=0;c<3;c++){xx[c]=Lift::raw(y[c]^Lift::tn(p[c],16*alpha,5),4);if(!add(i,c,p[c],t[c],xx[c])){good=0;break;}}
   if(good)acts.push_back({p[0],p[1],xx[0],xx[1]});
  }
  if(!good)continue;rawsys++;
  auto make=[&](Lift::W w){vector<Lift::V>v;int rr[6];for(int c=0;c<6;c++)rr[c]=nat[c]^Lift::tn(c<3?1:2,int(w>>(5*c)&15),4)^int(w>>(5*c+4)&1)*4096;
   for(int j=0;j<2;j++){int p=1<<j,x=rr[j*3],y=rr[j*3+1],z=rr[j*3+2];v.push_back(Lift::prod(0,p,y^z,y));v.push_back(Lift::prod(p,0,x,x^z));v.push_back(Lift::prod(p,p,x,y));}
   for(int i=0;i<9;i++){auto a=acts[i];int d=w>>(30+6*i)&63;v.push_back(Lift::prod(a.p,a.q,a.x^Lift::tn(a.p,d&15,4)^((d>>4&1)*4096),a.y^Lift::tn(a.q,d&15,4)^((d>>5&1)*4096)));}
   return v;};
  auto root=eq.lift(0,true);auto A=make(root);Lift::Rk upper=Base;for(auto z:A)upper.add(z);vector<Lift::W>K;
  for(int j=0;j<84;j++)if(!eq.b[j]){auto k=eq.lift(Lift::W(1)<<j,false);K.push_back(k);auto B=make(root^k);for(int i=0;i<15;i++){B[i].xorv(A[i]);upper.add(B[i]);}}
  auto covers=[&](const Lift::Rk& r){for(int i=0;i<42;i++){Lift::V t;t.put(1ull<<i,42);t.put(1ull<<i,84);if(r.red(t).nonzero())return false;}return true;};
  int em=0,el=0;for(int a=0;a<3;a++){Lift::V t;t.put(1ull<<(14*a+12),42);t.put(1ull<<(14*a+12),84);if(upper.red(t).nonzero())em|=1<<a;Lift::V u;u.put(1ull<<(14*a+13),42);u.put(1ull<<(14*a+13),84);if(upper.red(u).nonzero())el|=1<<a;}ekernel[em]++;etarget[el]++;
  if(!covers(upper))continue;rawupper++;
  return true; // Upper span positive: keep conservatively.
  if(K.size()>14){rawcap++;return true;}
  for(int s=0;s<(1<<K.size());s++){auto w=root;for(int j=0;j<(int)K.size();j++)if(s>>j&1)w^=K[j];auto T=Base;for(auto z:make(w))T.add(z);if(covers(T))return true;}
 }
 return false;
}

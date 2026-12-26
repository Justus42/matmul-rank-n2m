 struct IC{int p,q,nu,x,y;U cross;int normal;};
 struct IG{array<B,21>G;B R;vector<U>C;vector<int>chosen;int b=0;
 void add(const IC&v,int id){int p[3]={v.p,v.q,v.p^v.q},x[3]={v.x,v.y,v.x^v.y};for(int c=0;c<3;c++){if(G[7*c+p[c]-1].add(x[c]))b++;R.add(x[c]);}C.push_back(v.cross);chosen.push_back(id);}
 };
 State iadd(const State&S,const IC&v){State T=S;int p[3]={v.p,v.q,v.p^v.q},x[3]={v.x,v.y,v.x^v.y};for(int c=0;c<3;c++){T.P[c][p[c]-1].add(x[c]);T.R.add(x[c]);}T.N.add(v.normal);return T;}
 B pureT(const State&S){B T;for(int c=0;c<3;c++)for(int p=1;p<8;p++)for(U x:S.P[c][p-1].rows())T.add(tn(p,x,16));return T;}
 bool ipart(const State&S,const IG&I,const Pat&P,int rem){
  if(I.b-I.R.n>P.t||I.b>P.b()+P.hi-P.lo||I.R.n>14+9-P.t-P.lo||I.b+3*rem<P.b()||I.R.n+2*rem<P.j())return false;
  if(P.s>=0)for(int c=0;c<3;c++){int n=0,sc=0;for(int p=0;p<7;p++){n+=I.G[7*c+p].n;sc+=P.sg[7*c+p];}if(n>beta[c]-sc||n+rem<beta[c]-sc)return false;}
  B T=pureT(S);for(U x:I.C)if(!T.add(x))return false;
  B NN=S.N;for(U x:S.R.rows())for(int p:{1,2,4}){int y=0;for(int a=0;a<3;a++)if((1<<a)!=p)y^=tn(norm(p,1<<a),(x>>(5*a))&31,5);NN.add(y);}if(NN.n-S.N.n>rem)return false;
  if(P.s>=0)for(int c=0;c<3;c++){int n=0;for(int p=0;p<7;p++){auto X=I.G[7*c+p];int r=X.n;for(U x:S.P[c][p].rows())X.add(x);n+=max(0,X.n-r-P.sg[7*c+p]);}if(n>rem)return false;}
  if(!rem){
   int ss=23-I.b;if(ss<P.lo||ss>P.hi||I.b-I.R.n!=P.t)return false;
   if(P.s>=0)for(int c=0;c<3;c++){int n=0,sc=0;for(int p=0;p<7;p++){auto X=I.G[7*c+p];n+=X.n;sc+=P.sg[7*c+p];int r=X.n;for(U x:S.P[c][p].rows())X.add(x);if(X.n-r>P.sg[7*c+p])return false;}if(n!=beta[c]-sc)return false;}
   for(U x:S.R.rows())for(int p:{1,2,4}){int y=0;for(int a=0;a<3;a++)if((1<<a)!=p)y^=tn(norm(p,1<<a),(x>>(5*a))&31,5);if(S.N.red(y))return false;}
  }
  return true;
 }
 bool iupper(const State&S,const IG&I,const vector<IC>&C,const vector<int>&avail,const Pat&P,int rem){
  if((int)avail.size()<rem)return false;
  array<B,21> G=I.G;B R=I.R,N=S.N,CT=pureT(S);int old=CT.n;for(U x:I.C)if(!CT.add(x))return false;
  for(int j:avail){auto v=C[j];int p[3]={v.p,v.q,v.p^v.q},x[3]={v.x,v.y,v.x^v.y};for(int c=0;c<3;c++){G[7*c+p[c]-1].add(x[c]);R.add(x[c]);}N.add(v.normal);CT.add(v.cross);}
  if(CT.n-old<(int)I.C.size()+rem||R.n<P.j())return false;
  int b=0;for(int c=0;c<3;c++){int bc=0,sc=0;for(int p=0;p<7;p++){auto X=G[7*c+p];bc+=X.n;sc+=P.sg[7*c+p];if(P.s>=0){int n=X.n;for(U x:S.P[c][p].rows())X.add(x);if(X.n-n>P.sg[7*c+p])return false;}}b+=bc;if(P.s>=0&&bc<beta[c]-sc)return false;}
  if(b<P.b())return false;
  for(U x:S.R.rows())for(int p:{1,2,4}){int y=0;for(int a=0;a<3;a++)if((1<<a)!=p)y^=tn(norm(p,1<<a),(x>>(5*a))&31,5);if(N.red(y))return false;}
  return true;
 }
 int igo(State&S,IG&I,const vector<IC>&C,vector<int> a,int pi,int rem){
  if(++nodes>cap)return 2;
  Pat&P=pats[pi];if(!ipart(S,I,P,rem)){fail["ipart"]++;return 0;}
  if(!rem)return 1;
  if(!iupper(S,I,C,a,P,rem)){fail["iupper"]++;return 0;}
  vector<int> best=a;
  // A scalar linear functional on a missing right direction specifies a mandatory set
  // of candidates. Branch on the smallest such set, keeping the other candidates.
  if(P.s>=0)for(int c=0;c<3;c++)for(int p=0;p<7;p++)if(!P.sg[7*c+p]){
   auto &b=I.G[7*c+p];U need=0;for(U x:S.P[c][p].rows())need|=b.red(x);
   for(int z=0;z<16;z++)if(need>>z&1){vector<int>L;for(int j:a){auto v=C[j];int l[3]={v.p,v.q,v.p^v.q},x[3]={v.x,v.y,v.x^v.y};if(l[c]==p+1&&(b.red(x[c])>>z&1))L.push_back(j);}
    if(L.empty())return 0;if(L.size()<best.size())best=move(L);}
  }
  U need=0;for(U x:S.R.rows())for(int p:{1,2,4}){int y=0;for(int b=0;b<3;b++)if((1<<b)!=p)y^=tn(norm(p,1<<b),(x>>(5*b))&31,5);need|=S.N.red(y);}
  for(int z=0;z<15;z++)if(need>>z&1){vector<int>L;for(int j:a)if(S.N.red(C[j].normal)>>z&1)L.push_back(j);if(L.empty())return 0;if(L.size()<best.size())best=move(L);}
  set<int> drop;
  for(int v:best){
   drop.insert(v);State T=iadd(S,C[v]);auto pp=vector<int>{pi};if(!valid(T,pp,false))continue;
   IG J=I;J.add(C[v],v);if(!ipart(T,J,P,rem-1))continue;
   vector<int> aa;
   if(rem>1)for(int l:a)if(!drop.count(l)){auto U=iadd(T,C[l]);auto qq=vector<int>{pi};if(!valid(U,qq,false))continue;auto H=J;H.add(C[l],l);if(ipart(U,H,P,rem-2))aa.push_back(l);}
   int r=igo(T,J,C,aa,pi,rem-1);if(r)return r;
  }return 0;
 }
 int inactiveExact(State&S,const vector<int>&pp){
  int kap=17-nact;bool lim=false;
  for(int pi:pp){
   vector<IC>C;
   for(int p=1;p<8;p++)for(int q=1;q<8;q++)if(p!=q)for(int nu=1;nu<32;nu++)for(int xx=0;xx<2;xx++)for(int yy=0;yy<2;yy++){
    IC v{p,q,nu,int(tn(p,nu,5))|(xx<<15),int(tn(q,nu,5))|(yy<<15),0,int(tn(norm(p,q),nu,5))};v.cross=tn(q,v.x,16);State T=iadd(S,v);auto p0=vector<int>{pi};if(!valid(T,p0,false))continue;
    IG I;I.add(v,0);if(ipart(T,I,pats[pi],kap-1))C.push_back(v);
   }
   vector<int>aa(C.size());iota(aa.begin(),aa.end(),0);IG I;int r=igo(S,I,C,aa,pi,kap);if(r==1)return 1;if(r==2)return 2;
  }return 0;
 }

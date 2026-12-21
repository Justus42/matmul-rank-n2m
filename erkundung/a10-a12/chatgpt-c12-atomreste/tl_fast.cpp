#include <bits/stdc++.h>
using namespace std;
using U=uint32_t;using L=uint64_t;
struct Basis{
 L b[64]={}, key=0;int n=0;
 L red(L v)const{for(L z; (z=v&key);) v^=b[63-__builtin_clzll(z)];return v;}
 bool add(L v){if(!(v=red(v)))return false;int j=63-__builtin_clzll(v);b[j]=v;key|=1ULL<<j;n++;return true;}
};
int in(int a,int v){return ((a&1)?v:0)^((a&2)?v<<5:0)^((a&4)?v<<10:0);}
L out(int a,int v){return ((a&1)?L(v):0)^((a&2)?L(v)<<15:0)^((a&4)?L(v)<<30:0);}
int cross(int a,int b){return ((a&1)?((b&2)<<1)^((b&4)>>1):0)^((a&2)?((b&1)<<2)^((b&4)>>2):0)^((a&4)?((b&1)<<1)^((b&2)>>1):0);}
const int A=16,D=8;
int nn(int p){return 7|(p==1?D:p%2==0?A:0);}
bool ok(int w){return !(w & ~(nn(1)|(nn(2)<<5)|(nn(4)<<10)));}
struct V{
 array<L,3> path{}; L value=0; int sig=0;
};
V val(int a,int b,int q,int p,int sig){
 assert(ok(q)&&ok(p));
 return {{out(a,q),out(b,p),out(a^b,q^p)},out(a,p),sig};
}
struct Diff{
 array<L,3> path;
};
int bound(int r){return min(7,1<<r);}
int next_r(int r,int x){return r+(x==(1<<r));}
struct Space{
 U c[3][8]={},p[8]={};
 int n=0;
 static U extend(U s,int x){U t=s|(1u<<x);while(s){t|=1u<<(__builtin_ctz(s)^x);s&=s-1;}return t;}
 bool add(int j,int i,int x){
   if(x&~nn(i))return false;
   if(!x||(c[j][i]>>x&1))return true;
   if(n==20||(p[i]>>x&1))return false;
   p[i]=extend(p[i],x);c[j][i]=extend(c[j][i],x);n++;
   U common=~0u;for(int z=1;z<8;z++)common&=p[z];return !common;
 }
};
vector<array<int,3>> choices;
vector<array<int,3>> seeds;
struct Key{int a,b,d,m;};
vector<Key> keys={{1,2,2,2},{1,3,1,1},{1,3,2,2},{1,3,3,3},{1,4,4,2},{1,5,5,3},{1,6,6,2},{1,7,7,3},{3,1,1,1},{5,1,1,1},{5,3,1,1},{7,1,1,1},{7,3,1,1}};
int idx(int z){switch(z){case 4:return 1;case 32:return 2;case 36:return 3;case 38:return 4;case 34:return 5;case 6:return 6;case 2:return 7;}abort();}
V gen(Key w,int k){
 int t=((w.m&1)?A:0)^((w.m&2)?D:0)^k;
 int q=in(w.d,A)^in(w.a,t),p=in(w.d,A^D)^in(w.b,t);
 return val(w.a,w.b,q,p,idx(cross(w.a,w.d)+8*cross(w.b,w.d)));
}
L triopure; int triolabel;
array<V,3> anchors;
void triple(int t,int u,int r){
 int q=in(2,A)^in(3,t),p=in(1,D)^in(2,A)^in(3,u),rr=in(3,r);
 anchors[0]=val(3,0,q,p^rr,1);
 anchors[1]=val(0,3,q^rr,p,2);
 triopure=out(3,rr); triolabel=r;
}
L correct(const V& w,int c){
 L x=c==3?w.value:w.path[c];
 for(int j=0;j<3;j++)if(w.sig>>j&1)x^=c==3?anchors[j].value:anchors[j].path[c];
 return x;
}
vector<V> bank;

uint64_t hist[73]={},filled=0,partial[22]={},nr[6]={},capM=0;
int maxslots=0,maxrank=0;
bool failed=false;int mode=0;
vector<int> sids;
L targetTensor(int P,int v){return out(P,in(P,v));}
void leaf(const Space &s){
 Basis cb[3], bb;
 for(int c=0;c<3;c++)for(int p=1;p<8;p++){
   for(U q=s.c[c][p];q;q&=q-1){int v=__builtin_ctz(q);cb[c].add(targetTensor(p,v));bb.add(targetTensor(p,v));}
 }
 assert(bb.n==20);
 for(int i=0;i<3;i++)assert(cb[i].n<=21);
 Basis lift;
 int slots=0;
 for(const V &v:bank){
   bool good=true;
   for(int c=0;c<3;c++){
     L w=correct(v,c);
     if(cb[c].red(w)){good=false;break;}
   }
   if(!good)continue;
   slots++;
   lift.add(bb.red(correct(v,3)));
 }
 assert(lift.n<=15);

 if(lift.n>maxrank && lift.n<15){
   Basis joined=bb;for(L v:lift.b)if(v)joined.add(v);
   for(int i=0;i<45;i++){
     L target=L(1)<<i, rem=joined.red(target);
     if(!ok(int(target>>(15*(i/15)))&32767)||!rem)continue;
     int k=__builtin_ctzll(rem);L functional=0;
     for(int j=0;j<45;j++) if(joined.red(L(1)<<j)>>k&1)functional|=L(1)<<j;
     assert(__builtin_parityll(functional&target));
     for(L v:joined.b)assert(!__builtin_parityll(functional&v));
     cout<<"certificate rank "<<lift.n<<" target "<<target<<" functional "<<functional<<endl;
     break;
   }
 }
 filled++;maxslots=max(maxslots,slots);maxrank=max(maxrank,lift.n);
 if(slots<73)hist[slots]++;
 if(lift.n==15){failed=true;cout<<"FULL RANK layout at leaf "<<filled<<", slots "<<slots<<endl;for(int p=1;p<8;p++)for(int c=0;c<3;c++)cout<<p<<" "<<c<<" "<<s.c[c][p]<<'\n';}
}
// Symmetric bilinear tensor -> one pure Fano representation. The other
// representations add the same 5-bit vector at all seven points.
bool split(L w,array<int,8>& ret){
 for(int i=0;i<3;i++)for(int j=0;j<3;j++)
 if((w>>(5*(3*i+j))&31)!=(w>>(5*(3*j+i))&31))return false;
 for(int i=0;i<3;i++){
   ret[1<<i]^=w>>(20*i)&31;
   for(int j=i+1;j<3;j++){
     int x=w>>(5*(3*i+j))&31;
     ret[(1<<i)|(1<<j)]^=x;ret[1<<i]^=x;ret[1<<j]^=x;
   }
 }
 return true;
}

struct Candidate {array<vector<array<int,8>>,3> opts;L extra;};
Basis fullB;
vector<Candidate> optim;
bool optimistic(const Space &s,const Candidate &v,int ch=0){
 if(ch==3)return true;
 for(auto& vv:v.opts[ch]){
   Space t=s;bool allowed=true;
   for(int p=1;p<8 && allowed;p++)allowed=t.add(ch,p,vv[p]);
   if(allowed&&optimistic(t,v,ch+1))return true;
 }
 return false;
}
void makeopt(){
 optim.clear();
 for(auto &v:bank){
   Candidate t;bool good=true;
   t.extra=correct(v,3);
   for(int c=0;c<3;c++){
     L w=correct(v,c);
     array<int,8> pp={}; if(!split(w,pp)){good=false;break;}
     for(int q=0;q<32;q++){
       auto vv=pp;bool pass=true;
       for(int p=1;p<8;p++){vv[p]^=q;if(vv[p]&~nn(p)){pass=false;break;}}
       if(pass)t.opts[c].push_back(vv);
     }
     if(t.opts[c].empty()){good=false;break;}
   }
   if(good)optim.push_back(t);
 }
}

bool joint(const Space &s,const Candidate &x,const Candidate &y,int ch=0){
 if(ch==3)return true;
 for(auto& u:x.opts[ch]){
   Space t=s;bool ok=true;
   for(int p=1;p<8&&ok;p++)ok=t.add(ch,p,u[p]);
   if(!ok)continue;
   for(auto& v:y.opts[ch]){
     Space h=t;ok=true;
     for(int p=1;p<8&&ok;p++)ok=h.add(ch,p,v[p]);
     if(ok&&joint(h,x,y,ch+1))return true;
   }
 }
 return false;
}
bool colored(const Space &s,const vector<int>& ids){
 const int n=ids.size();
 if(n>70)return false;
 using W=__uint128_t;
 vector<W> adj(n);
 for(int i=0;i<n;i++)for(int j=0;j<i;j++)
   if(joint(s,optim[ids[i]],optim[ids[j]])){
     adj[i]|=W(1)<<j;adj[j]|=W(1)<<i;
   }
 auto lo=[](W x){return L(x)?__builtin_ctzll(L(x)):64+__builtin_ctzll(L(x>>64));};
 int budget=12000;
 function<bool(W,int)> clique=[&](W left,int k){
   if(k==16||--budget<=0)return true; // unknown never prunes
   int order[70],cb[70],q=0,cc=0;
   W z=left;
   while(z){
     ++cc;W available=z;
     while(available){
       int u=lo(available); W bit=W(1)<<u;
       z^=bit;available&=~(adj[u]|bit);order[q]=u;cb[q++]=cc;
     }
   }
   for(int i=q-1;i>=0;i--){
      if(k+cb[i]<16)return false;
      int u=order[i];
      if(clique(left&adj[u],k+1))return true;
      left^=W(1)<<u;
   }
   return false;
 };
 return !clique((W(1)<<n)-1,0);
}

bool fits(const Space&s,const Candidate &v){
 for(int c=0;c<3;c++){
   bool any=false;
   for(auto &t:v.opts[c]){
     bool ok=true;
     for(int p=1;p<8;p++)ok &= !t[p] || (s.c[c][p]>>t[p]&1);
     if(ok){any=true;break;}
   }
   if(!any)return false;
 }
 return true;
}
void complete(Space s,int m,const vector<int>& parent);
uint64_t outputBranches=0;
void admit(const Space&s,const Candidate&v,int c,const vector<int>& parent){
 if(c==3){complete(s,0,parent);return;}
 for(auto &t:v.opts[c]){
   Space w=s;bool ok=true;
   for(int p=1;p<8&&ok;p++)ok=w.add(c,p,t[p]);
   if(ok)admit(w,v,c+1,parent);
 }
}
uint64_t nodes=0,pruned=0,survivedMinimum=0,graphcuts=0;
void complete(Space s,int m,const vector<int>& parent){
 if(failed)return;
 if(s.p[3]>>triolabel&1){pruned++;return;}
 nodes++;
 if((nodes&0xffffff)==0)cerr<<"nodes "<<nodes<<" leaves "<<filled<<" best "<<maxrank<<endl;
 if(s.n==20){leaf(s);return;}
 vector<int> next;
 if(s.n==18||s.n==20||m==0){
   for(int k:parent)if(optimistic(s,optim[k]))next.push_back(k);
   if(next.size()<16){pruned++;return;}
   Basis upper=fullB;
   for(int k:next)upper.add(optim[k].extra);
   if(upper.n<36){pruned++;return;}
   if((m==0||s.n==18)&&colored(s,next)){graphcuts++;return;}
 }
 const vector<int>& cp=(s.n==18||s.n==20||m==0)?next:parent;
 if(m==0){
   survivedMinimum++; if(mode)return;
   Basis known=fullB;
   for(int i:cp)if(fits(s,optim[i]))known.add(optim[i].extra);
   if(known.n<36){
     int best=INT_MAX,bit=-1;vector<L> diff;
     for(int i:cp)diff.push_back(known.red(optim[i].extra));
     for(int j=0;j<45;j++){
       int cost=0;for(L v:diff)cost+=v>>j&1;
       if(cost && cost<best)best=cost,bit=j;
     }
     assert(bit>=0);
     outputBranches++;
     for(int n=0;n<(int)cp.size();n++)if(diff[n]>>bit&1)admit(s,optim[cp[n]],0,cp);
     return;
   }
 }
 for(int j=m;j<768;j++){
   int p=j/96,c=j/32%3,v=j%32;
   if(p>0){int budget=0; for(int z=1;z<p;z++)budget+=__builtin_ctz(__builtin_popcount(s.p[z])+1); for(int z=p;z<8;z++)budget+=__builtin_popcount(nn(z)); if(budget<20)break;}
   if(!p||!v||(v&~nn(p))||(s.p[p]>>v&1))continue;
   Space w=s;if(w.add(c,p,v))complete(w,j+1,cp);
 }
}
void seed(int i,int r,const Space&s);
void checkChannels(int i,int c,int r,int sig,const V& v,const Space&s){
 if(c==3){seed(i+1,r,s);return;}
 V w=v;w.sig=sig;L x=correct(w,c);
 array<int,8> pure={}; if(!split(x,pure))return;
 int qbase=pure[3]&(A|D);
 for(int k=0;k<=bound(r);k++){
   int q=qbase|k;
   Space t=s; bool good=true;
   for(int p=1;p<8 && good;p++)good=t.add(c,p,pure[p]^q);
   if(good)checkChannels(i,c+1,next_r(r,k),sig,v,t);
 }
}
void seed(int i,int r,const Space&s){
 nr[i]++;
 if(i==(int)sids.size()) {partial[s.n]++;makeopt();vector<int> ks(optim.size());iota(ks.begin(),ks.end(),0);complete(s,0,ks);return;}
 auto key=keys[sids[i]];
 for(int k=0;k<=bound(r);k++){
   V v=gen(key,k);
   if(i==0){assert(v.sig>=4);anchors[2]=v;seed(i+1,next_r(r,k),s);}
   else checkChannels(i,0,next_r(r,k),v.sig^((v.sig&4)?(anchors[2].sig&3):0),v,s);
 }
}
L redp(const V& v){
 // Quotient of the projected span by maximal pure paths and free inactive output.
 // Embed projected products into 36 bits on dD, two L*A directions.
 auto shrink=[](L z){
   L w=0;
   for(int a=0;a<3;a++){
      L t=(z>>(15*a))&32767;
      const int i=((t>>3)&1)|(((t>>9)&1)<<1)|(((t>>14)&1)<<2);
      w|=L(i)<<(3*a);
   }
   return w;
 };
 return shrink(v.path[0])|(shrink(v.path[1])<<9)|(shrink(v.path[2])<<18)|(shrink(v.value)<<27);
}
int main(int argc,char**argv){
 for(int p=1;p<8;p++) for(int v:{1,2,4,8,16})if(v&nn(p))fullB.add(targetTensor(p,v));
 assert(fullB.n==22);
 for(int a=1;a<8;a++)for(int b=1;b<8;b++)if(a!=b){
  for(int t=1;t<32;t++)if(ok(in(a,t))&&ok(in(b,t)))bank.push_back(val(a,b,in(a,t),in(b,t),0));
 }
 for(auto k:keys)for(int w=0;w<8;w++)bank.push_back(gen(k,w));
 if(argc>1&&string(argv[1])=="roots")mode=1;
 Basis z;
 for(int P:{1,2,4,6})for(int j=0;j<4;j++)z.add(redp(val(P,0,in(P,P==1?D:A),0,0))&511ULL ? ((redp(val(P,0,in(P,P==1?D:A),0,0))&511ULL)<<(9*j)):0);
 for(int a:{2,4,6})for(int b:{2,4,6})if(a!=b)z.add(redp(val(a,b,in(a,A),in(b,A),0)));
 assert(z.n==17);


 // Independently regenerate the normalized projected active bank.
 triple(0,0,1);
 Basis pb;
 for(int p:{1,2,4,6})for(int j=0;j<3;j++)
   pb.add((redp(val(p,0,in(p,p==1?D:A),0,0))&511ULL)<<(9*j));
 assert(pb.n==12);
 struct Raw{Key k;int sig;L path,product;};
 vector<Raw> raw;
 const L pmask=(1ULL<<27)-1;
 for(int a=1;a<8;a++)for(int b=1;b<8;b++)if(a!=b)
 for(int d=1;d<8;d++)for(int m=0;m<4;m++){
   int t=((m&1)?A:0)^((m&2)?D:0);
   int q=in(d,A)^in(a,t),p=in(d,A^D)^in(b,t);
   if(ok(q)&&ok(p)){
     L v=redp(val(a,b,q,p,0));
     raw.push_back({{a,b,d,m},cross(a,d)+8*cross(b,d),pb.red(v&pmask),v});
   }
 }
 auto pack=[](Key k){return k.a+8*k.b+64*k.d+512*k.m;};
 set<int> want;for(Key k:keys)want.insert(pack(k));
 int normok=0;
 int f=4,g=32; L p1=pb.red(redp(anchors[0])&pmask),p2=pb.red(redp(anchors[1])&pmask);
 for(auto r:raw)if(r.sig!=f&&r.sig!=g&&r.sig!=(f^g)){
   Basis test=z;test.add(redp(anchors[0]));test.add(redp(anchors[1]));
   set<int> got;
   for(auto w:raw)for(int m=1;m<8;m++){
     int sig=((m&1)?f:0)^((m&2)?g:0)^((m&4)?r.sig:0);
     L path=((m&1)?p1:0)^((m&2)?p2:0)^((m&4)?r.path:0);
     if(w.sig==sig&&w.path==path){test.add(w.product);got.insert(pack(w.k));}
   }
   if(test.n>=24){
     assert(got==want);
     ++normok;
   }
 }
 assert(normok>0);
 cout<<"normalized projected references "<<normok<<", common bank "<<want.size()<<endl;
 vector<int> masks;
 triple(0,0,1);
 auto sw=[](int v){return v^((v&4)?2:0);};
 for(int m=0;m<(1<<keys.size());m++)if(__builtin_popcount(m)==5){
   Basis z1=z;z1.add(redp(anchors[0]));z1.add(redp(anchors[1]));
   for(int i=0;i<(int)keys.size();i++)if(m>>i&1)z1.add(redp(gen(keys[i],0)));
   if(z1.n!=24)continue;
   int t=0;
   for(int i=0;i<(int)keys.size();i++)if(m>>i&1){
     Key k=keys[i];auto j=find_if(keys.begin(),keys.end(),[&](Key l){return sw(k.a)==l.a&&sw(k.b)==l.b&&sw(k.d)==l.d&&k.m==l.m;});
     assert(j!=keys.end());t|=1<<(j-keys.begin());
   }
   if(m>t)continue;
   masks.push_back(m);
 }
 cout<<"fixed projected class: bank "<<bank.size()<<", five-row seeds "<<masks.size()<<endl;
 for(int it=0;it<(int)masks.size();it++){
   if(argc>2){if(it%stoi(argv[2])!=stoi(argv[1]))continue;}
   else if(argc>1&&!mode&&stoi(argv[1])!=it)continue;
   int m=masks[it];

   int fst=-1;
   for(int j=0;j<(int)keys.size();j++)if((m>>j&1)&&gen(keys[j],0).sig>=4){fst=j;break;}
   assert(fst>=0);
   sids.clear();sids.push_back(fst);
   for(int i=0;i<(int)keys.size();i++)if((m>>i&1)&&i!=fst)sids.push_back(i);
   int sig=gen(keys[fst],0).sig;
   for(auto&v:bank)if(v.sig&4)v.sig^=sig&3;
   for(int t=0;t<=1;t++)for(int u=0;u<=bound(t);u++)for(int r=1;r<=bound(next_r(t,u));r++){
     triple(t,u,r);
     seed(0,next_r(next_r(t,u),r),Space{});
   }
   for(auto&v:bank)if(v.sig&4)v.sig^=sig&3;
   cout<<"seed "<<it<<" mask "<<m<<" completed "<<filled<<" best slots "<<maxslots<<" best exact lift rank "<<maxrank<<" root survivors cumulative "<<survivedMinimum<<endl;
   if(failed)break;
 }
 cout<<"nodes "<<nodes<<" pruned "<<pruned<<" output branches "<<outputBranches<<" graph cuts "<<graphcuts<<" survived minimum "<<survivedMinimum<<endl;
 cout<<"partial good dimensions";for(int i=0;i<=21;i++)if(partial[i])cout<<" "<<i<<":"<<partial[i];cout<<"\n";
 return failed?1:0;
}


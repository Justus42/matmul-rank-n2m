#include<bits/stdc++.h>
using namespace std;using U=uint64_t;
struct B{U b[64]{};int r=0;void add(U x){while(x){int i=63-__builtin_clzll(x);if(b[i])x^=b[i];else{b[i]=x;r++;return;}}}U red(U x)const{for(int j=63;j>=0;j--)if(x>>j&1)x^=b[j];return x;}};
int par(unsigned x){return __builtin_parity(x);}
U ten(int p,int x,int k){U r=0;for(int j=0;j<3;j++)if(p>>j&1)r^=U(x)<<(k*j);return r;}
U prod(int p,int q,int x,int y,int k){return ten(p,x,k)|(ten(q,x,k)<<(3*k))|(ten(p,y,k)<<(6*k))|(ten(q,y,k)<<(9*k));}
U path(int p,int q,int x,int y,int k){return ten(p,x,k)|(ten(q,y,k)<<(3*k))|(ten(p^q,x^y,k)<<(6*k));}
struct Key{int p,q,k,x,y;};
struct Conf{int id,k,fl[3],d[3][8],nz[2][8]{};vector<Key> keys;};
int main(int argc,char**argv){
 ifstream in(argv[1]);int id;
 map<tuple<int,int,int>,vector<vector<int>>> cache;
 while(in>>id){Conf C;C.id=id;in>>C.k;for(int&v:C.fl)in>>v;for(auto&r:C.d)for(int&v:r)in>>v;
  for(int c=0;c<2;c++)for(int j=0;j<c+1;j++){int p,z;in>>p>>z;C.nz[c][p]=z;}
  int nk;in>>nk;for(int j=0;j<nk;j++){Key K;in>>K.p>>K.q>>K.k>>K.x>>K.y;C.keys.push_back(K);}
  int k=C.k,off[3][8]{},s=0,chi=0;
  for(int c=0;c<3;c++)for(int p=1;p<8;p++){off[c][p]=s;if(C.fl[c]&&p==4){assert(C.d[c][p]>0);chi|=1<<s;}s+=C.d[c][p];}
  int r2idx=s++;chi|=1<<r2idx; // every surviving scalar pattern has chi(r2)=1
  assert(s<=10&&s>=k);
  // formal kernel inside ker chi; all right slots before r2 must span after projection
  auto tag=make_tuple(s,k,chi);if(!cache.count(tag)){
   vector<int> kb;for(int j=0;j<s-1;j++)kb.push_back((1<<j)^((chi>>j&1)?(1<<r2idx):0));
   vector<vector<int>>Kernels;int r=s-k,nd=s-1;assert(r<=nd);
   for(int piv=0;piv<(1<<nd);piv++)if(__builtin_popcount(unsigned(piv))==r){
    vector<int>pp;for(int j=0;j<nd;j++)if(piv>>j&1)pp.push_back(j);vector<pair<int,int>>fr;for(int i=0;i<r;i++)for(int j=0;j<pp[i];j++)if(!(piv>>j&1))fr.emplace_back(i,j);
    vector<int>vs(r);for(int i=0;i<r;i++)vs[i]=1<<pp[i];
    for(unsigned t=0;t<(1u<<fr.size());t++){if(t){int j=__builtin_ctz(t);vs[fr[j].first]^=1<<fr[j].second;}
     B K;for(int u:vs){int x=0;for(int j=0;j<nd;j++)if(u>>j&1)x^=kb[j];K.add(x);}
     vector<int> img(s);int q=0,free[10]{};for(int j=0;j<s;j++)if(!K.b[j])free[j]=1<<q++;
     assert(q==k);
     for(int j=0;j<s;j++){int u=K.red(1<<j);for(int z=0;z<s;z++)if(u>>z&1)img[j]^=free[z];}
     B pr;for(int j=0;j<r2idx;j++)pr.add(img[j]);if(pr.r==k)Kernels.push_back(img);
    }
   }cache[tag]=move(Kernels);
  }
  long long total=0,key=0,dim=0,un=0,rad=0,joint=0;vector<int>first;
  for(auto&img:cache[tag]){
   total++;int cq=-1;for(int f=0;f<(1<<k);f++){bool ok=true;for(int j=0;j<s;j++)if(par(f&img[j])!=((chi>>j)&1))ok=false;if(ok){cq=f;break;}}assert(cq>=0);
   vector<int> Sp[3][8];B Y,V;
   auto add=[&](int p,int q,int x,int y){Y.add(prod(p,q,x,y,k));V.add(path(p,q,x,y,k));};
   for(int c=0;c<3;c++)for(int p=1;p<8;p++){
    Sp[c][p]={0};
    for(int j=0;j<C.d[c][p];j++){int x=img[off[c][p]+j];int n=Sp[c][p].size();for(int u=0;u<n;u++)Sp[c][p].push_back(Sp[c][p][u]^x);
     if(c==0){add(p,0,x,x);add(p,p,x,0);}
     if(c==1){add(0,p,x,x);add(p,p,0,x);}
     if(c==2){add(p,0,0,x);add(0,p,x,0);}
    }
    sort(Sp[c][p].begin(),Sp[c][p].end());Sp[c][p].erase(unique(Sp[c][p].begin(),Sp[c][p].end()),Sp[c][p].end());
   }
   int u=C.nz[0][4]?img[off[0][4]]:0;
   int v=C.nz[1][5]?img[off[1][5]]:0,w=C.nz[1][6]?img[off[1][6]]:0;
   int rr[3]={u,v,img[r2idx]},zz[2]={u,w};
   add(1,1,rr[0],rr[1]);add(1,0,rr[0],rr[0]^rr[2]);add(0,1,rr[1]^rr[2],rr[1]);add(2,2,zz[0],zz[1]);
   int target=3*k+V.r;int gap=target-Y.r;
   if(gap>nk)continue;dim++;
   vector<vector<U>>cand;bool ok=true;
   for(auto K:C.keys){
    int p=K.p,q=K.q,r=p^q,a=K.k&1,b=K.k>>1&1,t=K.k>>2;
    int base0=0,base1=0,base2=(a^b)?rr[2]:0;
    int g=(a?1:0)^(t?2:0);
    if(p!=4){if(g==p||g==(p^4))base0=u;else assert(g==0||g==4);}
    else assert(g==0||g==4);
    if(q!=5){if(b&&(1==q||1==(q^5)))base1^=v;else if(b)assert(1==5);}
    if(q!=6){if(t&&(2==q||2==(q^6)))base1^=w;else if(t)assert(2==6);}
    // if q==V or W and the corresponding label bit is set then that point's
    // slot is arbitrary; canonical representative is zero on coincident point.
    vector<U>cc;B onek;
    for(int x:Sp[0][p])for(int y:Sp[1][q]){
     x^=base0;y^=base1;
     if(par(cq&x)==K.x&&par(cq&y)==K.y&&binary_search(Sp[2][r].begin(),Sp[2][r].end(),x^y^base2)){
      U z=Y.red(prod(p,q,x,y,k));onek.add(z);
     }
     x^=base0;y^=base1;
    }
    // Rank-zero candidates may be present; existence is a separate condition.
    bool exists=false;for(int x:Sp[0][p])for(int y:Sp[1][q])if(par(cq&(x^base0))==K.x&&par(cq&(y^base1))==K.y&&binary_search(Sp[2][r].begin(),Sp[2][r].end(),x^base0^y^base1^base2))exists=true;
    if(!exists){ok=false;break;}for(U x:onek.b)if(x)cc.push_back(x);cand.push_back(move(cc));
   }
   if(!ok)continue;key++;
   B bb;for(auto&c:cand)for(U x:c)bb.add(x);
   if(bb.r<gap)continue;un++;
   bool yes=true;
   // Maximum rank possible with at most one actual element per active key.
   for(int mask=0;mask<(1<<nk)&&yes;mask++){
    if(nk-__builtin_popcount(unsigned(mask))>=gap)continue;
    B test;for(int j=0;j<nk;j++)if(mask>>j&1)for(U x:cand[j])test.add(x);
    if(test.r+nk-__builtin_popcount(unsigned(mask))<gap)yes=false;
   }
   if(!yes)continue;rad++;
   // Joint test. Each key gets a single choice of its three formal pure
   // correction words; the very same choice must give all three exact
   // colour class quotients and the projected product rank.
   auto mapright=[&](int a){int r=0;for(int z=0;z<s;z++)if(a>>z&1)r^=img[z];return r;};
   auto leftmod=[&](int x,int L){if(x>>(31-__builtin_clz(unsigned(L)))&1)x^=L;int y=0,jj=0;for(int j=0;j<3;j++)if(j!=31-__builtin_clz(unsigned(L))){if(x>>j&1)y|=1<<jj;jj++;}return y;};
   int slotc[10]{},slotp[10]{},slotoff[10]{};int need[4]={0,0,4,gap};
   for(int c=0;c<3;c++)for(int p=1;p<8;p++)for(int j=0;j<C.d[c][p];j++){int a=off[c][p]+j;slotc[a]=c;slotp[a]=p;slotoff[a]=need[c];need[c]+=2;}
   auto classvec=[&](int c,int p,int x){U out=0;for(int a=0;a<s;a++)if(x>>a&1){if(a==r2idx){assert(c==2);out^=U(p)<<1;}else{assert(slotc[a]==c);out^=U(leftmod(p,slotp[a]))<<slotoff[a];}}return out;};
   int uf=C.nz[0][4]?(1<<off[0][4]):0,vf=C.nz[1][5]?(1<<off[1][5]):0,wf=C.nz[1][6]?(1<<off[1][6]):0,r2f=1<<r2idx;
   vector<vector<array<U,4>>> choices;vector<map<array<U,4>,array<int,3>>> words;
   for(auto K:C.keys){
    int p=K.p,q=K.q,r=p^q,a=K.k&1,b=K.k>>1&1,t=K.k>>2;
    int x0=0,y0=0,z0=(a^b)?r2f:0;
    int g=(a?1:0)^(t?2:0);
    if(p!=4&&(g==p||g==(p^4)))x0=uf;
    if(q!=5&&b&&(1==q||1==(q^5)))y0^=vf;
    if(q!=6&&t&&(2==q||2==(q^6)))y0^=wf;
    set<array<U,4>>opts;map<array<U,4>,array<int,3>> word;
    for(int ax=0;ax<(1<<C.d[0][p]);ax++)for(int by=0;by<(1<<C.d[1][q]);by++)for(int cz=0;cz<(1<<C.d[2][r]);cz++){
     int xx=x0^(ax<<off[0][p]),yy=y0^(by<<off[1][q]),zz=z0^(cz<<off[2][r]);
     if(par(chi&xx)!=K.x||par(chi&yy)!=K.y)continue;
     int x=mapright(xx),y=mapright(yy);if((x^y)!=mapright(zz))continue;
     U v0=classvec(0,q,xx)^(b?classvec(0,1,uf):0)^(t?classvec(0,2,uf):0);
     U v1=classvec(1,p,yy)^(a?classvec(1,1,vf):0)^(t?classvec(1,2,wf):0);
     U v2=t^classvec(2,q,zz)^(b?classvec(2,1,r2f):0);
     array<U,4> item={v0,v1,v2,Y.red(prod(p,q,x,y,k))};opts.insert(item);word[item]={xx,yy,zz};
    }
    choices.emplace_back(opts.begin(),opts.end());words.push_back(move(word));
   }
   if(any_of(choices.begin(),choices.end(),[](auto&v){return v.empty();}))continue;
   vector<int>ord(nk);iota(ord.begin(),ord.end(),0);sort(ord.begin(),ord.end(),[&](int a,int b){return choices[a].size()<choices[b].size();});
   vector<vector<array<U,4>>> cs;for(int j:ord)cs.push_back(choices[j]);
   vector<array<B,4>>suffix(nk+1);for(int j=nk-1;j>=0;j--){suffix[j]=suffix[j+1];for(auto v:cs[j])for(int c=0;c<4;c++)suffix[j][c].add(v[c]);}
   vector<array<U,4>>take(nk);
   auto dfs=[&](auto&&self,int j,array<B,4>S)->bool{
    for(int c=0;c<4;c++){if(S[c].r+nk-j<need[c])return false;B T=S[c];for(U x:suffix[j][c].b)T.add(x);if(T.r<need[c])return false;}
    if(j==nk)return true;
    for(auto v:cs[j]){auto T=S;for(int c=0;c<4;c++)T[c].add(v[c]);take[ord[j]]=v;if(self(self,j+1,T))return true;}
    return false;
   };
   if(!dfs(dfs,0,array<B,4>{}))continue;
   joint++;
   if(first.empty())first=img;
   cout<<"exact-witness "<<id<<" map";for(int x:img)cout<<" "<<x;cout<<" class";
   for(auto v:take)for(U x:v)cout<<" "<<x;cout<<" formal";for(int j=0;j<nk;j++)for(int x:words[j].at(take[j]))cout<<" "<<x;cout<<"\n";
   // Enumerate all map witnesses, with one simultaneous choice supplied per map.
  }
  cout<<"config "<<id<<" k "<<k<<" s "<<s<<" total "<<total<<" dim "<<dim<<" key "<<key<<" union "<<un<<" rado "<<rad<<" joint "<<joint;
  if(rad){cout<<" witness";for(int x:first)cout<<" "<<x;}
  cout<<"\n"<<flush;
 }
}

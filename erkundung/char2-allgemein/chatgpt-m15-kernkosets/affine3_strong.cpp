#include <array>
#include <vector>
#include <set>
#include <map>
#include <tuple>
#include <algorithm>
#include <iostream>
#include <cassert>
using namespace std;
struct B {array<int,18>b{};int r=0;int red(int v)const{for(int j=17;j>=0;j--)if(v>>j&1 && b[j])v^=b[j];return v;}bool add(int v){v=red(v);if(!v)return false;int j=31-__builtin_clz(v);b[j]=v;r++;for(int i=j+1;i<18;i++)if(b[i]>>j&1)b[i]^=v;return true;}};
int ten(int p,int w){return ((p&1)?w:0)^((p&2)?w<<6:0)^((p&4)?w<<12:0);}
int project(int v){return ((v>>3)&7)^(((v>>9)&7)<<3)^(((v>>15)&7)<<6);}
array<int,8> af(int a){array<int,8> w{};for(int p=0;p<8;p++){w[p]=(a&7)^((p&1)?((a>>3)&7):0)^((p&2)?((a>>6)&7):0)^((p&4)?((a>>9)&7):0);}return w;}
vector<int> affine_reps(){// output row-space in F2^4, RREF bases; enumerate all 4096 quotient maps
 set<array<int,18>> seen;vector<int> out;
 for(int a=0;a<4096;a++){B x;for(int i=0;i<3;i++){int b=0;for(int k=0;k<4;k++)if(a>>(3*k+i)&1)b|=1<<k;x.add(b);}if(seen.insert(x.b).second)out.push_back(a);}
 return out;
}
struct Info{int k,ell,b,wr;};
int rightmask(int w,int a,int b){int k=0;for(int i=0;i<6;i++)if(i!=a&&i!=b&&w>>i&1)k|=1<<i;return k;}
int pproj(int v, array<int,64> pr){int r=0;for(int i=0;i<3;i++)r|=pr[(v>>(6*i))&63]<<(6*i);return r;}
vector<array<int,64>> planes,three;
void initplanes(){set<array<int,18>>seen;for(int a=1;a<64;a++)for(int b=a+1;b<64;b++){B K;K.add(a);K.add(b);if(seen.insert(K.b).second){array<int,64> m{};for(int w=0;w<64;w++)m[w]=K.red(w);planes.push_back(m);}}assert(planes.size()==651);seen.clear();for(int a=1;a<64;a++)for(int b=a+1;b<64;b++)for(int c=b+1;c<64;c++){B K;K.add(a);K.add(b);K.add(c);if(K.r==3&&seen.insert(K.b).second){array<int,64> m{};for(int w=0;w<64;w++)m[w]=K.red(w);three.push_back(m);}}assert(three.size()==1395);}
bool f1(const B& P){for(int w=1;w<64;w++){int k=0;for(int p=1;p<8;p++)k+=P.red(ten(p,w))==0;if(k>1)return false;}return true;}
bool f2(const B& P){for(auto &pr:planes){B Q;for(auto v:P.b)if(v)Q.add(pproj(v,pr));if(P.r-Q.r>3)return false;}for(auto &pr:three){B Q;for(auto v:P.b)if(v)Q.add(pproj(v,pr));if(P.r-Q.r>5)return false;}return true;}
int labelled(const B& P,int odd){int mask=0;for(int p=1;p<8;p++)for(int w=1;w<64;w++)if(P.red(ten(p,w)^odd)==0)mask|=1<<(p-1);return mask;}
struct Result{long long total=0,par=0,cap=0,lines=0,planes=0,exactp=0;map<pair<int,int>,pair<int,int>> mins;map<pair<int,int>,long long> hist;};
void test(int a,int b,int P,int Q,int R,int typ,Result &out){
 out.total++;
 auto w1=af(a),w2=af(b);
 // type 0 all cheap, type 1 compare P,Q cheap and P,R full
 if(typ)for(int p=1;p<8;p++)w2[p]^=p<<3;
 if(!w1[P]||!w1[Q]||!w2[P]||!w2[R])return;
 B pure,W;vector<int> odd;
 for(int p=1;p<8;p++){
  bool e1=p==P||p==Q,e2=p==P||p==R;
  if(e1)odd.push_back(ten(p,w1[p]));else {pure.add(ten(p,w1[p]));W.add(w1[p]);}
  if(e2)odd.push_back(ten(p,w2[p]));else {pure.add(ten(p,w2[p]));W.add(w2[p]);}
  if(e1&&e2){pure.add(ten(p,w1[p]^w2[p]));W.add(w1[p]^w2[p]);}
 }
 for(auto x:odd)assert(pure.red(x^odd[0])==0); // both chosen affine relations
 if(!pure.red(odd[0]))return;
 out.par++;
 B D=pure;D.add(odd[0]);B U;for(int v:D.b)U.add(project(v));int k=D.r-U.r,l=pure.r-W.r;assert(l>=0);
 if(k>6||l>2)return;
 out.cap++;
 if(!f1(pure))return;out.lines++;
 if(!f2(pure))return;out.planes++;
 int mask=(1<<(P-1))|(1<<(Q-1))|(1<<(R-1));
 if(labelled(pure,odd[0])!=mask)return;
 out.exactp++;out.hist[{k,l}]++;out.mins[{k,l}]={a,b};
}
int main(){initplanes();auto reps=affine_reps();cout<<"GL3 affine lift representatives "<<reps.size()<<"\n";assert(reps.size()==66);
 for(int R:{3,4})for(int typ:{0,1}){Result rr;
 if(!typ){for(int a:reps)for(int b=0;b<4096;b++)test(a,b,1,2,R,typ,rr);}
 else{for(int a=0;a<4096;a++)for(int b:{0,1})test(a,b,1,2,R,typ,rr);}
 cout<<"R="<<R<<" typ="<<typ<<" counts "<<rr.total<<" "<<rr.par<<" "<<rr.cap<<" "<<rr.lines<<" "<<rr.planes<<" "<<rr.exactp<<"\n";
 for(auto [kl,n]:rr.hist){auto [a,b]=rr.mins[kl];cout<<" k,l "<<kl.first<<","<<kl.second<<" n="<<n<<" witness "<<a<<","<<b<<"\n";}
 }
}

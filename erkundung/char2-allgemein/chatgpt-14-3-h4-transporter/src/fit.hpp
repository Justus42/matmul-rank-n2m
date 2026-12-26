// Linear common signature constraints for U in A x (H + N0).
struct B64{U a[64]={};bool add(U x){while(x){int i=bit(x);if(a[i])x^=a[i];else{a[i]=x;return true;}}return false;}};
int con(int f,int x,int d){int z=0;for(int a=0;a<3;a++)if(f>>a&1)z^=(x>>(d*a))&((1<<d)-1);return z;}
int embed6(int x){return ((x&3))|((x>>2&3)<<5)|((x>>4&3)<<10);}
struct Fit{
 vector<U> base;vector<int>ann;
};
vector<B> sub6(int d){
 vector<B>out;vector<int>pp;
 function<void(int)>rec=[&](int st){
  if((int)pp.size()==d){vector<pair<int,int>>pos;for(int i=0;i<d;i++)for(int j=pp[i]+1;j<6;j++)if(find(pp.begin(),pp.end(),j)==pp.end())pos.push_back({i,j});for(int z=0;z<(1<<pos.size());z++){int a[6]={};for(int i=0;i<d;i++)a[i]=1<<pp[i];for(int i=0;i<(int)pos.size();i++)if(z>>i&1)a[pos[i].first]|=1<<pos[i].second;B u;for(int i=0;i<d;i++)u.add(a[i]);out.push_back(u);}return;}
  for(int j=st;j<6;j++){pp.push_back(j);rec(j+1);pp.pop_back();}
 };rec(0);return out;
}
vector<int> annih(const B&B0,int n){vector<int>A;B ba;for(int f=1;f<(1<<n);f++){bool ok=true;for(U x:B0.rows())if(par(x&f)){ok=false;break;}if(ok&&ba.add(f))A.push_back(f);}return A;}
vector<Fit> makefits(int k,const vector<Key>&K){
 array<B,8>W;for(int f=1;f<8;f++)for(auto v:K){int p[3]={v.p,v.q,v.p^v.q},x[3]={v.x,v.y,v.z};int ic=-1,n=0;for(int c=0;c<3;c++)if(!par(f&p[c])){ic=c;n++;}if(n==1)W[f].add(part(x[ic],true));}
 vector<Fit>out;
 for(auto U0:sub6(5-k)){
  array<B,8>S;bool ok=true;for(int f=1;f<8;f++){S[f]=U0;for(U x:W[f].rows())S[f].add(x);if(f==4&&S[f].n!=6)ok=false;for(U x:U0.rows())for(int p:{1,2,4})if(S[f].red(tn(p,con(f,x,2),2)))ok=false;}if(!ok)continue;
  B64 M;
  // Each coefficient block has three 6-bit signatures. Equations are f,p,a.
  for(int f=1;f<8;f++)for(int v:annih(S[f],6))for(int pi=0;pi<3;pi++)for(int ai=0;ai<3;ai++){
   U eq=0;
   for(int z=0;z<18;z++){int c[3]={};c[z/6]=1<<(z%6);int y=tn(1<<ai,con(f,c[pi],2),2)^((f>>pi&1)?c[ai]:0);if(par(y&v))eq|=U(1)<<z;}
   for(int j=0;j<3;j++)M.add(eq<<(18*j));
  }
  Fit F;for(U z:M.a)if(z)F.base.push_back(z);F.ann=annih(U0,6);out.push_back(move(F));
 }
 return out;
}
bool fitR(const B&R,const Fit&F){
 B64 M;for(U z:F.base)M.add(z);
 for(U x:R.rows()){
  int X=part(x,false),Y=part(x,true);
  for(int v:F.ann){
   U eq=par(Y&v)?U(1)<<54:0;
   // X has three A-components, 3 outer coefficient bits per component
   for(int j=0;j<3;j++)for(int i=0;i<3;i++)if(X>>(3*i+j)&1)eq^=U(v)<<(18*j+6*i);
   // RHS on bit54 has to be eliminated *last*: encode RHS in bit0 by shifting vars
   // use custom elimination ordered by variable bit, with RHS bit54 ignored for pivot
   U a=eq&((U(1)<<54)-1);U b=eq>>54;
   while(a){int i=bit(a);if(M.a[i]){a^=M.a[i]&((U(1)<<54)-1);b^=M.a[i]>>54;}else{M.a[i]=a|(b<<54);break;}}
   if(!a&&b)return false;
  }
 }
 return true;
}

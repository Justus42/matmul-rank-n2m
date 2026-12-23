#include <array>
#include <bitset>
#include <fstream>
#include <iostream>
#include <vector>
#include <cassert>
using namespace std;
// Different multiplication layout: coordinates ((output-row, input-left-col),
// (label, outer-right-row, input-right-row)), rho order, i.e. crossed target.
template<int N> struct Basis{
 array<bitset<N>,N> b{};int n=0;
 bool add(bitset<N> x){for(int i=0;i<N;i++)if(x[i]){if(b[i].any())x^=b[i];else{b[i]=x;n++;return true;}}return false;}
 bool has(bitset<N> x) const{for(int i=0;i<N;i++)if(x[i]){if(b[i].any())x^=b[i];else return false;}return true;}
 vector<bitset<N>> null()const{vector<bitset<N>> o;for(int j=0;j<N;j++)if(!b[j].any()){bitset<N>x;x[j]=1;for(int i=N-1;i>=0;i--)if(b[i].any()&&(b[i]&x).count()%2)x[i]=1;o.push_back(x);}return o;}
};
using B18=bitset<18>;using B216=bitset<216>;
B216 prod(int a,B18 b0,B18 b1){
 B216 v;
 for(int k=0;k<6;k++)if(a>>k&1)
  for(int i=0;i<18;i++) {if(b0[i])v[(k*18+i)*2]=1;if(b1[i])v[(k*18+i)*2+1]=1;}
 return v;
}
int main(int argc,char**argv){
 int c=atoi(argv[1]);ifstream f(c==3?"quad3.cases":"quad4.cases");int all=0,act=0,full=0;
 while(true){array<unsigned,4>T;if(!(f>>T[0]>>T[1]>>T[2]>>T[3]))break;vector<int> ps(6-c);for(auto &p:ps)f>>p;
  // Convert relation coordinates from outer-major to label-major.
  Basis<18> R;vector<B18> r;
  for(unsigned t:T){B18 x;for(int i=0;i<3;i++)for(int j=0;j<6;j++)if(t>>(6*i+j)&1)x[3*j+i]=1;R.add(x);r.push_back(x);}
  assert(R.n==4);auto X=R.null();assert(X.size()==14);
  Basis<216>S;bool active=false;
  for(int a=1;a<64;a++){int a0=a&7,a1=a>>3;bool Y=(!a0||!a1||a0==a1);
   if(Y){int p=a0?a0:a1;Basis<6> L;for(auto t:r){bitset<6> v;for(int j=0;j<6;j++)for(int i=0;i<3;i++)if((p>>i&1)&&t[3*j+i])v.flip(j);L.add(v);}
    for(auto l:L.null()){B18 y;for(int i=0;i<3;i++)for(int j=0;j<6;j++)if((p>>i&1)&&l[j])y[3*j+i]=1;S.add(prod(a,y,B18{}));S.add(prod(a,B18{},y));}
   }else{
    array<B18,7> u{},v{};
    for(int j=0;j<6;j++)for(int i=0;i<3;i++){u[j][3*j+i]=(a0>>i)&1;v[j][3*j+i]=(a1>>i)&1;}
    // from det(z,Mz)=p: independent solution of 3 coefficient equations.
    for(int j=c;j<6;j++){
      int p=ps[j-c]; int m10=p&1,m01=(p>>2)&1,m11=(p>>1)&1; // choose m00=0 instead of previous section!
      for(int i=0;i<3;i++){u[6][3*j+i]=m10*((a1>>i)&1);v[6][3*j+i]=(m01*((a0>>i)&1))^(m11*((a1>>i)&1));}
    }
    Basis<7> L;for(B18 t:r){bitset<7> x,y;for(int j=0;j<7;j++){x[j]=(u[j]&t).count()%2;y[j]=(v[j]&t).count()%2;}L.add(x);L.add(y);}
    for(auto b:L.null()){B18 x,y;for(int j=0;j<7;j++)if(b[j]){x^=u[j];y^=v[j];}if(b[6])active=true;S.add(prod(a,x,y));}
   }
  }
  bool ok=true;for(int i=0;i<3;i++)for(auto y:X)if(!S.has(prod(1<<i,B18{},y)^prod(1<<(i+3),y,B18{})))ok=false;
  all++;act+=active;full+=active&&ok;
 }
 cout<<"independent c "<<c<<" cases "<<all<<" active "<<act<<" complete target "<<full<<"\n";assert(full==0);
}

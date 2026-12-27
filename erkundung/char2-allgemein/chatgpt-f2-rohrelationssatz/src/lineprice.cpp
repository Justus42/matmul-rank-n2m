#include "base.h"
#include "defect.h"
#include "affine.h"
int main(int argc,char**argv){ifstream f(argv[1]);string l;int marks=0,nonzero=0;map<vector<int>,int> hist;while(getline(f,l)){istringstream is(l);string tag;is>>tag;if(tag!="TABLE")continue;int B,o;vector<U>T(3);string det;is>>B>>o>>T[0]>>T[1]>>T[2]>>det;if(B!=25||det!="det=1")continue;auto C=makeMark(T);auto P=defect(C);if(!P.extra)continue;marks++;auto full=C.wp;int cnt=0;for(int n=1;n<8;n++){for(int p=1;p<8;p++)C.wp[p]=full[p]&(1|(1<<n));auto A=affine(C);auto Q=defect(C);assert(A.extra==Q.extra);cnt+=A.extra>0;hist[{A.extra,Q.s}]++;if(A.extra)cout<<"EXTRA "<<B<<' '<<o<<' '<<T[0]<<' '<<T[1]<<' '<<T[2]<<" line "<<n<<" wp";if(A.extra){for(int p=1;p<8;p++)cout<<' '<<C.wp[p];cout<<'\n';}}nonzero+=cnt>0;}
 cerr<<"maximal exception tables "<<marks<<" surviving line tables "<<nonzero<<"\n";for(auto [k,v]:hist){for(int a:k)cerr<<a<<' ';cerr<<": "<<v<<'\n';}return 0;}

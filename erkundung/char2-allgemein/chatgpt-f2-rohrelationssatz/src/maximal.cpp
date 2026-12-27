#include "base.h"
#include "defect.h"
#include "affine.h"
int main(int argc,char**argv){ifstream f(argv[1]);string l;int marks=0;map<vector<int>,int> hist;while(getline(f,l)){istringstream is(l);string tag;is>>tag;if(tag!="TABLE")continue;int B,o;vector<U>T(3);string det;is>>B>>o>>T[0]>>T[1]>>T[2]>>det;auto C=makeMark(T);assert(C.B==B);auto P=defect(C);auto A=affine(C);assert(A.extra==P.extra);hist[{B,det=="det=1",A.dimA-A.dimF,A.extra}]++;marks++;if(A.extra)cout<<"EXTRA "<<B<<' '<<o<<' '<<T[0]<<' '<<T[1]<<' '<<T[2]<<' '<<det<<' '<<A.extra<<"\n";}cerr<<"tables "<<marks<<"\n";for(auto [k,v]:hist){for(int a:k)cerr<<a<<' ';cerr<<": "<<v<<'\n';}return 0;}

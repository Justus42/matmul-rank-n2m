#include "jointlib.hpp"
int main(){ifstream f("forms.txt");for(auto &p:forms)for(auto &v:p)for(auto &l:v)l=readu(f);ifstream s("sat-high.txt");Pat pat;int B,d;vector<Pat> P;set<Pat> seen;map<pair<int,int>,long long>hist;
 while(s>>pat[0]){for(int j=1;j<7;j++)s>>pat[j];s>>B>>d;if(B==24)P.push_back(pat);else if(B==23&&d>=2)seen.insert(pat);}
 cout<<"B24 "<<P.size()<<" high base "<<seen.size()<<endl;
 long long compatible=0;
 for(int i=0;i<(int)P.size();i++)for(int j=0;j<i;j++){
  Pat r{};for(int p=0;p<7;p++){auto v=getrows(P[i][p]);auto w=getrows(P[j][p]);v.insert(v.end(),w.begin(),w.end());r[p]=code(v);}
  int B=dimB(r);if(B<23)continue;
  if(B!=23)abort(); // B24 saturated exactly one extra map
  compatible++;seen.insert(r);
 }
 cout<<"pair compatible "<<compatible<<" unique total "<<seen.size()<<endl;
 ofstream out("joint-high.txt");
 for(auto pat:seen){int d=dim(getB2(pat));hist[{23,d}]++;for(auto x:pat)out<<x<<" ";out<<23<<" "<<d<<"\n";}
 for(auto [b,n]:hist)cout<<b.first<<" "<<b.second<<" "<<n<<"\n";
}

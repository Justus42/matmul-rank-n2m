#define main enum_main
#include "enum.cpp"
#undef main
int pivot(U x){uint64_t t=x>>64;return t?(127-__builtin_clzll(t))/2:(63-__builtin_clzll((uint64_t)x))/2;}
int addU(array<U,37>&b,U x){while(x){int i=pivot(x),v=int(x>>(2*i))&3;if(b[i])x^=mul(v,b[i]);else{b[i]=mul(inv[v],x);return 1;}}return 0;}
int rank5(const vector<int>&xs){vector<int>b(5);int r=0;for(int x:xs)r+=add(b,x);return r;}
int dot5(int a,int b){int o=0;while(a&&b){o^=mul(a&3,b&3);a>>=2;b>>=2;}return o;}
vector<int> null5(vector<int> es){vector<int>b(5);for(int x:es)add(b,x);vector<int>out;for(int i=0;i<5;i++)if(!b[i]){int x=1<<(2*i);for(int j=0;j<5;j++)if(b[j])x^=dot5(b[j],x)<<(2*j);out.push_back(x);}return out;}
array<U,37> getB(const array<uint32_t,7>&pat){array<U,37>b{};for(int p=0;p<7;p++){
 vector<int>es;for(int j=0;j<3;j++){int x=(pat[p]>>(10*j))&1023;if(x)es.push_back(x);}
 for(int l:null5(es))for(int j=0;j<2;j++){U w=0;for(int i=0;i<5;i++)w^=mul(l>>(2*i)&3,forms[p][j][i]);addU(b,w);}
 }return b;}
int dim(const array<U,37>& b){return 37-count_if(b.begin(),b.end(),[](U x){return x;});}

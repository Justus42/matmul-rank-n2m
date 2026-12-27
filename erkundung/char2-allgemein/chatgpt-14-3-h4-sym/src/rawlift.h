namespace Lift {
using namespace std;using U=uint64_t;
struct B {array<U,48>b{};int r=0;U red(U x)const{for(int j=47;j>=0;j--)if(x>>j&1)x^=b[j];return x;}bool add(U x){x=red(x);if(!x)return 0;b[63-__builtin_clzll(x)]=x;r++;return 1;}vector<U> rows()const{vector<U>v;for(U x:b)if(x)v.push_back(x);return v;}};
U tn(int p,U x,int d){U z=0;for(int a=0;a<3;a++)if(p>>a&1)z|=x<<(a*d);return z;}
using W=__uint128_t;
struct EqW {array<W,90>b{};array<int,90>rhs{}; bool add(W x,int y){while(x){int j=(x>>64)?64+63-__builtin_clzll((U)(x>>64)):63-__builtin_clzll((U)x);if(!b[j]){b[j]=x;rhs[j]=y;return 1;}x^=b[j];y^=rhs[j];}return !y;}
 W lift(W x,bool inhom){for(int j=0;j<90;j++)if(b[j]&&((__builtin_parityll((U)(b[j]&x))^__builtin_parityll((U)((b[j]&x)>>64)))^(inhom?rhs[j]:0)))x^=W(1)<<j;return x;}
};

}

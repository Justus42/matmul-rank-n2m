// Scalar masks. All bits in a mask refer to the order in masks.py.
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
using namespace std;
struct Key { int p[3], l; };
int u,K[3],n,maskid;
Key v[22];
using Triple=array<int,3>;
int add(int *basis,int x) {
    while(x) {
        int i=__builtin_ctz(x);
        if (!basis[i]) {basis[i]=x;return 1;}
        x^=basis[i];
    }
    return 0;
}
int price(int c,int mask,int &gap) {
    int basis[24]={},rank=0,seen=0;
    for(int j=0;j<2;j++) if(!v[j].p[c]){
        int row=0;
        for(int i=0;i<n;i++) if(v[i+2].l>>j&1)row|=1<<i;
        rank+=add(basis,row&mask);
    }
    for(int ab=0;ab<4;ab++){
        int a=(ab&1)*v[0].p[c],b=(ab>>1)*v[1].p[c],h[]={0,a,b,a^b};
        int ok=255;
        for(int l=1;l<4;l++) if(K[c]==4||K[c]==l) if(h[l])ok&=1<<h[l];
        int rows[3]={};
        for(int bits=mask;bits&&ok;bits&=bits-1){
            int i=__builtin_ctz(bits);
            Key t=v[i+2];
            int x=h[t.l],p=t.p[c];
            if(x&&x!=p)ok&=(1<<x)|(1<<(x^p));
            int q=(c+1)%3;
            int y=(x?t.p[q]:0)^((a&&(t.l&1))?v[0].p[q]:0)^((b&&(t.l&2))?v[1].p[q]:0);
            for(int j=0;j<3;j++)if(y>>j&1)rows[j]|=1<<i;
        }
        if(ok&1)for(int y:rows)rank+=add(basis,y);
        for(int l=1;l<4;l++) if(h[l]&&(ok&~(1<<h[l])))seen|=1<<l;
    }
    gap=0;
    for(int l=1;l<4;l++)if(K[c]!=4&&K[c]!=l&&!(seen>>l&1))gap=1;
    return rank;
}
void scan(int mask){
    int size=__builtin_popcount(mask);
    Triple gain,gap;
    for(int c=0;c<3;c++)gain[c]=price(c,mask,gap[c]);
    for(int m=(size==6&&u!=2?12:15);m<=15;m++){
        int k=m+3-size;
        if(k<0)continue;
        int need=max(0,6-size-(k>=9)-(k>=14)-(k>=17));
        if(need>2)continue;
        bool found=false;for(int a=0;a<=need&&!found;a++)for(int b=0;b<=need-a;b++){
            Triple r={a,b,need-a-b},lo;
            int slack=2*m-3;
            for(int c=0;c<3;c++){
                lo[c]=(m+4-gain[c]+3*max(gap[c],2*r[c]))/2;
                slack-=lo[c];
            }
            if(slack<0)continue;
            cout<<m<<' '<<u<<' '<<size<<' '<<maskid<<' '<<mask;
            for(auto t:{gain,gap})for(int x:t)cout<<' '<<x;
            cout<<'\n';
            found=true;break;
        }
    }
}
int main(){
    while(cin>>u>>K[0]>>K[1]>>K[2]>>n){
        assert(n<=18);
        for(int i=0;i<n+2;i++)cin>>v[i].p[0]>>v[i].p[1]>>v[i].p[2]>>v[i].l;
        for(int mask=0;mask<(1<<n);mask++){
            int count[8][8]={};
            bool ok=true;
            for(int bits=(mask<<2)|3;bits;bits&=bits-1){
                auto t=v[__builtin_ctz(bits)];
                if(++count[t.p[0]][t.p[1]]>2){ok=false;break;}
            }
            if(ok)scan(mask);
        }
        maskid++;
    }
    assert(maskid==119);
}

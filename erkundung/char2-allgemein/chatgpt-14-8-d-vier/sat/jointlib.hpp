#include "satlib.hpp"
int mkB(const array<uint32_t,7>&pat){vector<int>es;for(uint32_t r:pat)for(int j=0;j<4;j++){if(j==3)break;int x=r>>(10*j)&1023;if(x)es.push_back(x);}return 35-es.size()-(5-rank5(es));}
// 3 rows maximum in input, 5 in shrunk
using Pat=array<uint64_t,7>;
int dimB(const Pat &pat){vector<int>es;for(auto r:pat)for(int j=0;j<5;j++){int x=r>>(10*j)&1023;if(x)es.push_back(x);}return 35-es.size()-(5-rank5(es));}
vector<int> getrows(uint64_t a){vector<int>r;for(int j=0;j<5;j++)if(int x=a>>(10*j)&1023)r.push_back(x);return r;}
uint64_t code(vector<int> r){vector<int>b(5);for(int x:r)add(b,x);b=canon(b);uint64_t s=0;int ct=0;for(int a:b)if(a)s|=uint64_t(a)<<(ct++*10);return s;}
vector<uint64_t> grow(uint64_t a){auto r=getrows(a);vector<int>b(5);for(int x:r)add(b,x);vector<int>f;for(int i=0;i<5;i++)if(!b[i])f.push_back(i);vector<uint64_t>out;vector<int>vs{0};for(int i:f){int n=vs.size();for(int x:vs){auto R=r;R.push_back(x^(1<<(2*i)));out.push_back(code(R));}for(int a=1;a<4;a++)for(int j=0;j<n;j++)vs.push_back(vs[j]^(a<<(2*i)));}return out;}
array<U,37> getB2(const Pat&pat){array<U,37>b{};for(int p=0;p<7;p++)for(int l:null5(getrows(pat[p])))for(int j=0;j<2;j++){U w=0;for(int i=0;i<5;i++)w^=mul(l>>(2*i)&3,forms[p][j][i]);addU(b,w);}return b;}

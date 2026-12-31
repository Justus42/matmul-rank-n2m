#!/usr/bin/env python3
"""Finite-field probe of the cubic/linear path rank. No claim beyond sampled points."""
import sys,os,random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from cubic import *
P=0x11b
def mul(a,b):
 x=0
 while b:
  if b&1:x^=a
  a=(a<<1)^ (P if a&128 else 0);b>>=1
 return x
tab=[[mul(a,b)for b in range(256)]for a in range(256)]
inv=[0]+[next(j for j in range(1,256)if tab[i][j]==1)for i in range(1,256)]
def rr(rows):
 d={};n=len(rows[0]) if rows else 0
 for v in rows:
  v=list(v)
  for i in range(n):
   z=v[i]
   if not z:continue
   if i in d:
    v[i:]=[a^tab[z][b] for a,b in zip(v[i:],d[i][i:])]
   else:
    d[i]=[tab[inv[z]][a]for a in v];break
 return len(d)
def cols_eval(M,t,n):
 powers=[1,t,tab[t][t],tab[tab[t][t]][t]]
 return [[sum(0 for _ in ())^lin(powers, sum(((M[i][j]>>k)&1)<<i for i in range(4)))for k in range(n)]for j in range(len(M[0]))]
def sample(T,m,t):
 M,h,kstar,k0=pencil(T,m)
 # coefficient arrays for cubic P(1,t)
 rc=rr(cols_eval(M,t,9*m))
 E=[(av(a,1),av(a,2),bp(b,m,1),bp(b,m,2))for a,b,w in T]
 # pure D, L row codes on all slots
 rho=[[((x>>k)&1)^(((y>>k)&1)*t)for a,b,x,y in E]for k in range(m)]
 ell=[[((a>>j)&1)^(((b>>j)&1)*t)for a,b,x,y in E]for j in range(3)]
 L=[[tab[v][u]for v,u in zip(x,y)]for x in ell for y in rho]
 rd,rl,rdl=rr(rho),rr(L),rr(rho+L)
 assert rc<=rl
 return t,rd,rl,rc,rd+rl-rdl
def main():
 T=load('s0');m=16
 print('s0',sample(T,m,2))
 a,b,w=T[61];a1=27;a2=a^a1;S=T[:61]+[(a1,b,w),(a2,b,w)]+T[62:];brent(S,m)
 print('A-split',sample(S,m,2))
 T=[tuple(x)for x in json.load(open('coupled246.json'))[3]];brent(T,32)
 print('246',sample(T,32,2))
if __name__=='__main__':main()

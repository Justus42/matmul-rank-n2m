#!/usr/bin/env python3
import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from pilot import *

def subspaces():
 S={0:{frozenset({0})}}
 for d in range(1,5):S[d]={frozenset(set(W)|{x^v for x in W}) for W in S[d-1] for v in range(1,64) if v not in W}
 assert [len(S[d]) for d in range(1,5)]==[63,651,1395,651]
 return S

def windows(T,S):
 G=tri_data(T);n0=sum(len(V) for V,W in G.values());assert n0==len(T)
 out={};open3=[]
 for d in (2,3,4):
  H=Counter()
  for F in sorted(S[d],key=lambda x:tuple(sorted(x))):
   L=[G[a] for a in F if a in G];n=sum(len(b) for b,c in L);r=rk([x for b,c in L for x in b]);s=rk([x for b,c in L for x in c]);H[n-r,n-s]+=1
   if d==3 and n-r and n-s:open3.append((tuple(sorted(F)),n,n-r,n-s))
  out[d]=(H[0,0],sum(v for (i,j),v in H.items() if not i or not j),sum(v for (i,j),v in H.items() if i and j),max(i for i,j in H),max(j for i,j in H))
 return out,open3
if __name__=='__main__':
 S=subspaces()
 print('each row d:(both flatten full, at least one full, neither full, max input defect, max output defect)')
 for f in NAMES:
  T=load(f);o,open3=windows(T,S);assert o[2]==(651,651,0,0,0);print(f,sorted(o.items()),'3D both defects',open3)
 P,Q=(5,3,4),(3,2);T=load('s0');T2=isotopy(load('s2'),16,P,Q);U=direct(T,T2,16,16);verify(U,32);o,op=windows(U,S);assert o[2]==(651,651,0,0,0);print('mixed isotopy direct sum, rank158:',sorted(o.items()))
 for f,l1,l2,d in [('s0',4,4096,6272),('s2',4,12,29006)]:
  T=load(f);U=check_cut(direct(T,T,16,16),32,l1|(l2<<16),d|(d<<16),154);o,op=windows(U,S);print('genuinely mixed 154er',f,sorted(o.items()))

"""Countermodel to deriving the pure-tau projection loss directly from Lemma S.
This is a graphpair subconfiguration, not a full matrix multiplication procedure."""
from linear import *
# X=F2^3, kernel k=1; two outer points p=1,2.
# pure directions x and x+k at a point have different pair colours.
B=[pt(1,2,3),pt(1,3,3),pt(2,4,3),pt(2,5,3)]
colors=[2,3,2,3]
def project(y):return sum(((y>>(3*i+1))&3)<<(2*i) for i in range(3))
def raw(v,c):return sum(v<<(9*i) for i in range(3) if c>>i&1)
def projectraw(x):return sum(project((x>>(9*i))&511)<<(6*i) for i in range(3))
V=[raw(v,c) for v,c in zip(B,colors)]
pureloss=rk(B)-rk(project(v) for v in B)
rawloss=rk(V)-rk(projectraw(v) for v in V)
assert pureloss==2 and rawloss==0
print('raw loss',rawloss,'pure tau loss',pureloss)
# Deliberate same-colour replacement exactly recovers the raw loss:
W=[raw(v,2) for v in B]
assert rk(W)-rk(projectraw(v) for v in W)==2
print('control same pair colour: raw loss 2')

"""Reproduce the tuple census and the coordinate identities over a small field.
The finite-field check is a transcription test, not the proof for all frames.
Python 3, standard library. Run: python3 pruefer.py
"""
from collections import Counter
from itertools import product
from profile_m17 import aux_tuples

def census():
    all_tuples = list(aux_tuples(17, 83, (5,0,1,0,0,7,2), 2, 0, 15, 26))
    assert len(all_tuples) == 56
    assert all(t[0] == t[12] == 1 for t in all_tuples)
    target = [x for x in all_tuples if x[8] == 2]
    assert len(target) == 26 and all(x[9] == 2 for x in target)
    def grp(x):
        return x[5], x[6], x[11]
    old = Counter(map(grp, target))
    prior = [x for x in target if grp(x) != (3,0,1)]
    new = Counter(map(grp, prior))
    rest = Counter(grp(x) for x in prior if x[5]+x[6]<=2)
    assert new == {(2,0,0):4,(2,0,1):4,(2,1,1):6,(3,0,0):6}
    assert rest == {(2,0,0):4,(2,0,1):4}
    print('Hilfstupel (alle u, aus Opus):', len(all_tuples))
    print('u<2 (nicht neu behandelt):',len(all_tuples)-len(target))
    print('Gruppe (B,R,a_b) | vor Normalentraeger | nach Normalentraeger | nach neuem Lemma')
    for k in sorted(old):
        print(k,old[k],new[k],rest[k])
    print('u=2 insgesamt:',len(target),len(prior),sum(rest.values()))

def mul(x,y):
    # F4 = F2[t]/(t^2+t+1).
    a=0
    while y:
        if y&1: a^=x
        x<<=1
        if x&4: x^=7
        y>>=1
    return a

def identities():
    count=0
    for a,z,b,c,d,h,p in product(range(4),repeat=7):
        # a,z: a_lambda,a_mu; b: b0; c,d: b_lambda,b_mu; p: pi(h).
        C=c^mul(a,b); D=d^mul(z,b)
        N=mul(a,D)^mul(z,C)
        x=mul(a,p)^mul(C,h)
        y=mul(z,p)^mul(D,h)
        assert mul(c,y)^mul(d,x)==mul(N,p^mul(b,h))
        count+=1
    print('Dritte Normalkomponente: F4-Koordinatenidentitaet, Tests:',count)

if __name__=='__main__':
    census()
    identities()

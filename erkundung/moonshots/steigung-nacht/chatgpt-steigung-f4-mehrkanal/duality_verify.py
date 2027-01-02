from flats import *
Pi=[proj(f,jpts)for f in a1]
Qi=[proj(f,jpts)for f in Q]
Mi=[proj(f,jpts)for f in M]
Ann=lambda X:gfker([en([val(f,j)for f in X])for j in range(14)])
assert gf_rank(Pi)==8 and gf_rank(Qi)==6 and gf_rank(Mi)==9
assert gf_rank(Ann(Pi)+Qi)==6
assert max(mm-r for r,mm,qq,*_ in Fl.values())==2
print('exact duality P=Q^perp on 14 labels; ranks 8,6,9; scalar max mixed−linear=2')

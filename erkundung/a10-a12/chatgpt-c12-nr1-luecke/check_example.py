def mul(a,b):
    r=0
    while b:
        if b&1:r^=a
        a<<=1;b>>=1
    return r
# z-bit encoding k represents sum [bit_i(k)] z^i.
c=[7,6,3]
q=[(1,0,1),(1,0,0),(1,0,1)]
p=[(1,0,1),(1,0,1),(0,0,1)]
def weighted(rows):
    return [mul(c[0],x)^mul(c[1],y)^mul(c[2],z) for x,y,z in zip(*rows)]
qsum, psum = weighted(q), weighted(p)
assert qsum==[2,0,4] and psum==[1,0,2]
assert all(a^mul(2,b)==0 for a,b in zip(qsum,psum))
print("A1d-Beispiel: q-Summe",qsum,"p-Summe",psum,"kombiniert null (Polynombits)")


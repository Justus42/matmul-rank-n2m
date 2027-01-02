from fano import *
# A mask is two binary 3-bit columns; x is evaluation covector in F2^2.
E=[(33,2),(50,1),(50,2),(50,3),(19,2),(28,3),(29,1),(46,3),(47,1)]
t=2
ra=rank(sum(x<<(t*j)for j in range(6)if a>>j&1)for a,x in E)
rn=rank(tensor(cross(a&7,a>>3),x,t)for a,x in E)
mins=[rank(a for a,x in E if (x&w).bit_count()%2)for w in range(1,4)]
assert ra==5 and rn==6 and min(mins)>=3
print('normal rank full 6, A rank 5, scalar supports all rank>=3:',mins)

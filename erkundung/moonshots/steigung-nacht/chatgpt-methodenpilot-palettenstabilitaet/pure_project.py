from normal_price import *
def main():
  C=Counter()
  for R in allspaces(6):
    if pure_rank1(R)!=0:continue
    K=pure(R);s=sum((len(x)+1).bit_length()-1 for x in K)
    if not s:continue
    B0=[basis(x)for x in K]
    R2=[(z&mask[c][0])|((z&mask[c][1])<<6)for c in range(3)for z in B0[c]]
    assert rank(R2)==s
    rr=[rank((x&63 if a&1 else 0)^(x>>6 if a&2 else 0)for x in R2)for a in range(1,4)]
    C[s,tuple(rr)]+=1
  print('pure projection',sorted(C.items()))
if __name__=='__main__':main()

from normal_exchange import *
def allspaces(n):
    S={frozenset([0])}
    for v in range(1,1<<n):
        S|={frozenset(set(W)|{x^v for x in W})for W in S if v not in W}
    return sorted(S,key=lambda W:(len(W),sorted(W)))
def main():
    H=Counter();bad=[]
    for R in allspaces(6):
        dim=len(R).bit_length()-1
        if not dim:continue
        sigma=sum((len(x)+1).bit_length()-1 for x in pure(R))
        if not sigma:continue
        if pure_rank1(R)!=0:continue
        H[dim,sigma]+=1
        if 2*sigma>dim:bad.append((tuple(sorted(R)),dim,sigma))
    print('all 6-slot relation spaces',sum(H.values()),'hist',sorted(H.items()),'2sigma>dim',len(bad))
    if bad:print('bad',bad[:4])
if __name__=='__main__':main()

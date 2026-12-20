from all4 import *
def subchain(k):
    V=1<<k;D={0:{(0,)}}
    for d in range(1,k+1):
        D[d]={tuple(sorted(W+tuple(x^w for w in W))) for W in D[d-1] for x in range(1,V) if x not in W}
    return {d:sorted(w[1:] for w in S) for d,S in D.items()}
if __name__=="__main__":
 SP=subchain(6)[5]
 for p in (f"s{i}.json" for i in [0,2]):
  S=read(p);l,d=read_cuts(p)["best"][0]
  P=induced(S,l,d)
  n,R=windows(P,SP,5)
  print(p,l,d,n, len(R),collections.Counter(s-lb for F,s,lb,su in R),flush=True)
  json.dump(R,open(p+".5","w"))

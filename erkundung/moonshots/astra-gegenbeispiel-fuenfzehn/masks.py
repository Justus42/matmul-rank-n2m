"""Generate normalized scalar masks using the two earlier enumerators."""
from active import representatives
from two import cases

for u in range(3):
    for K, R, S, pool in (cases() if u == 2 else representatives(u)):
        print(u, *K, len(pool), *R, 1, *S, 2, *(x for P,l in pool for x in (*P,l)))

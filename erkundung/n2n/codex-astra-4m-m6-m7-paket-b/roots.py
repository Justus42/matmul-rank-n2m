"""Necessary root inequalities, including the sharpened one-kernel bound."""
def candidates(n, limit, s=None):
    for length in range(limit + 1):
        g = 3*n - length
        for d in range(1, n+1):
            for k in range(length-d+1):
                if g > 3*d-k or (k == 0 and g > d):
                    continue
                if k == 1 and g > d + max(1, (length-1)//2-1):
                    continue
                if s is not None and d+k == length and n-d > s:
                    continue
                yield length, d, k


for case in [(6, 6, 1), (6, 7, 0), (6, 7, 1), (5, 6, 0),
             (4, 5, 0), (5, 5, None), (4, 4, None), (3, 4, None)]:
    print("n,Lmax,s", case, "-> L,d,k", list(candidates(*case)))

"""Check of the fan example in Fable's answer (fable-faecher.md, section 2), over F_101.
Terms t = 1..3 with A_t = [g_t h_t] (columns) and B_t = [rho_t; sigma_t] (rows), n = 3, m = 5.
Prints dim R_Omega, dim W_0, pairwise row-space intersections, the fan relation, epsilon and sigma."""
P = 101
def rank(rows):
    a = [[x % P for x in r] for r in rows]; k = 0
    for j in range(len(a[0]) if a else 0):
        p = next((i for i in range(k, len(a)) if a[i][j]), None)
        if p is None: continue
        a[k], a[p] = a[p], a[k]; iv = pow(a[k][j], P - 2, P); a[k] = [x * iv % P for x in a[k]]
        for i in range(len(a)):
            if i != k and a[i][j]:
                t = a[i][j]; a[i] = [(x - t * y) % P for x, y in zip(a[i], a[k])]
        k += 1
    return k
E = lambda i, d: [1 if j == i else 0 for j in range(d)]
add = lambda u, v: [x + y for x, y in zip(u, v)]
neg = lambda u: [-x for x in u]
g = [E(0, 3)] * 3
h = [E(1, 3), E(2, 3), add(E(1, 3), E(2, 3))]
rho = [E(0, 5), E(1, 5), E(2, 5)]
sig = [E(3, 5), E(4, 5), neg(add(E(3, 5), E(4, 5)))]
outer = lambda x, y: [a * b for a in x for b in y]
W = []
for t in range(3):
    W += [outer(g[t], sig[t]), outer(h[t], rho[t]), outer(add(g[t], h[t]), add(rho[t], neg(sig[t])))]
R = [rho[t] for t in range(3)] + [sig[t] for t in range(3)]
dR, dW, l = rank(R), rank(W), 3
print("dim R_Omega =", dR, " dim W_0 =", dW)
for s in range(3):
    for t in range(s + 1, 3):
        print(f"dim(R_{s+1} cap R_{t+1}) =", 4 - rank([rho[s], sig[s], rho[t], sig[t]]))
print("fan relation g x (sigma1+sigma2+sigma3) = 0:", all(v % P == 0 for v in outer(E(0, 3), add(add(sig[0], sig[1]), sig[2]))))
print("epsilon =", l + dR - dW, " sigma =", 3 * dR - dW - l)

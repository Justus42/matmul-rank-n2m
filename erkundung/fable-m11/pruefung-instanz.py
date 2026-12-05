# Außerhalb der Stufen, ungeprüft, kein Status.
# Prüft Fables Instanz (§2) mit den Funktionen aus claudecode-m11-dinv.py.
# Aufruf aus dem Repo-Wurzelverzeichnis nach Anpassen des Pfads in Zeile 6.
import sys, random, types
src = open('erkundung/steigung-150-31/quadratisch/claudecode-m11-dinv.py').read()
mod = types.ModuleType('d'); mod.__dict__['__name__'] = 'd'
exec(compile(src, 'dinv', 'exec'), mod.__dict__)
P = mod.P
xs = list(range(1, 10)); p, q, r = 1, 1, 2
A = [[0]*12 for _ in range(3)]; B = [[0]*12 for _ in range(3)]
for w, x in enumerate(xs):
    c = pow(x, 3, P)
    for i, val in enumerate((c, 1, 0)): A[i][w] = val % P
    for i, val in enumerate((0, c, 1)): B[i][w] = val % P
blk = [((0,1,0), (0,1,-p)), ((1,0,0), (0,0,q)), ((r,1,0), (0,1,0))]
for k, (a, b) in enumerate(blk):
    w = 9 + k
    for i in range(3): A[i][w] = a[i] % P; B[i][w] = b[i] % P
# V1 = orthogonal complement of polynomials deg<=2 on the nine points
M1 = [[pow(x, k, P) for x in xs] + [0,0,0] for k in range(3)]
V1 = [v[:9] for v in mod.kernel([row[:9] for row in M1], 9)]
V1 = [v + [0,0,0] for v in V1]
V2 = [[0]*9 + [1, P-1, 0], [0]*9 + [1, 0, P-1]]
Vb = V1 + V2
U = mod.u_max(A, B, Vb)
print('dim V', mod.rank(Vb), 'dim Umax', len(U))
ok, why, Li = mod.check(A, B, U, Vb)
print(ok, why)
if ok:
    res = mod.analyse(A, B, U, Vb, Li, random.Random(1))
    print({k: res[k] for k in res if k in ('d','rho','u','kappa','single_t','Ui','zeros','nozero') or 'rho' in k})

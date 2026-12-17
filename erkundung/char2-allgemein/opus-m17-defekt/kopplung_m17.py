"""Arithmetic of the restriction lemma (Qall) and the coupling budget (K)
from chatgpt-m10-12-quotientenangriff.md, evaluated at m=17, r=83.
Pure arithmetic, no search.  Python 3, standard library.

Small-width lower bounds b(k) and their status (as named in the task):
  8 -> 40 (B-038, checked)          9 -> 45 (Lean in erkundung, unchecked)
 10 -> 49, 11 -> 54 (5k-1, only this is available, see quotientenangriff par.1)
 12..16 -> ceil((24k+7)/5) (B-040, checked); 16 -> 79 also B-043
"""
from math import ceil

M, R = 17, 83
b = {8: 40, 9: 45, 10: 49, 11: 54}
for k in range(12, 17):
    b[k] = ceil((24 * k + 7) / 5)

print('(Qall): every j-dim right quotient G has d_G <= r-3j-b(m-j)')
for j in range(1, 10):
    print(f'  j={j}  m-j={M-j}  b={b[M-j]}  d_G <= {R-3*j-b[M-j]}')

# open (k,L) classes from profile_m17.py and g, h*
cases = {
    '(5,0,1,0,0,7,2)': (0, 0, [(12, 17), (13, 20), (14, 23), (15, 26)]),
    '(4,0,1,0,1,7,3)': (0, 1, [(12, 17), (12, 18), (13, 20), (13, 21)]),
    '(4,1,1,0,0,8,4)': (1, 0, [(11, 13), (12, 16), (13, 19)]),
}
print('\n(K): beta_H = delta+g-eta >= b(k)-3k-L ; dim G\' = m-k')
for name, (g, h, kl) in cases.items():
    for k, L in kl:
        beta = b[k] - 3 * k - L
        print(f'  {name} k={k} L={L}: beta_H >= {beta}, delta >= {beta - g}+eta,'
              f' dim G\'={M-k}, dim G\'\'={g}, max 3dimG\'+dimG\'\'={3*(M-k)+g}')

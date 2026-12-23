"""Teil 2 of the review: how far cheaper prices in (Q2) would carry under the same rows (exact LP, arithmetik.py)."""
import contextlib
import io
buf=io.StringIO()
with contextlib.redirect_stdout(buf):
    exec(open('arithmetik.py').read())
# variants of Q2: price of the zz slot and of the eta-terms
def q2(ground=6, eta_coef=3, tcoef=2):
    # K <= 6 chi + ground*u + tcoef*t + eta_coef*eta0 + D - u, chi <= 2(D-u), eta0 <= 3(u-rho) - t
    return f(D=13, u=-12+ground+3*eta_coef-1, rho=-3*eta_coef, t=tcoef-eta_coef, K=-1)
for lab,row_ in [('Dot Q2',q2()),('zz eta-cost 0 (3->2 eta0)',q2(eta_coef=2)),('zz cost 0 (2t+eta0 -> 0)',q2(eta_coef=2,tcoef=0)),
                 ('ground 5u',q2(ground=5)),('ground 4u',q2(ground=4)),('ground 3u',q2(ground=3))]:
    print(lab, show(row_))
    lp(BASE+[ALT,Q1,row_,TMAX,UR,K3],label='  with Satz 1, Q1, '+lab)
    lp(BASE+[Q1,row_,TMAX,UR,K3],label='  without Satz 1, Q1, '+lab)

# conditional q = 0 (Dot section 5: 17m >= 157k from I1, I2, Satz 1, Q)
QZ = f(q=-1)   # q <= 0
lp(BASE + [ALT, Q, QZ], label='q = 0: I1, I2, Satz 1, Q (Dot)')
lp(BASE + [ALT, Q1, Q2, TMAX, UR, K3, QZ], label='q = 0: all rows, Q1 and Q2 separately')
lp(BASE + [Q1, Q2, TMAX, UR, K3, QZ], label='q = 0: without Satz 1')

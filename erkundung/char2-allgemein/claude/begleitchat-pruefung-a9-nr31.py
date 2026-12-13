"""Begleitchat check of chatgpt-a9-nr31-ohne-bezout.md: identities (3), elimination to H, coefficients (5), (6), (8), (11) modulo 2. Needs sympy."""
import sympy as sp
a,b,c,d,e,f,u,t,T,t0=sp.symbols('a b c d e f u t T t0')
P=lambda x: sp.Poly(sp.expand(x),*[a,b,c,d,e,f,u,t,T,t0],modulus=2)
A=a+b*t; B=d+f*t; D=c+e*t**2; E=c*f+d*e*t
H=A*B**2+D*E
# (3) from second equality: (c u + d t) - t^2 (e u + f) == D u - t B  (char 2)
print('(3)', P((c*u+d*t)-t**2*(e*u+f)-(D*u-t*B)).is_zero)
# elimination: D^2*(u^2 A - (c u + d t)) - t^2 H lies in ideal (D u - t B)
expr=sp.expand(D**2*(u**2*A-(c*u+d*t))-t**2*H)
q,r=sp.div(sp.Poly(expr,u),sp.Poly(D*u-t*B,u))
print('elim remainder zero mod 2', P(r.as_expr()).is_zero)
h=[sp.expand(x) for x in sp.Poly(sp.expand(H),t).all_coeffs()[::-1]]
print('h coeffs ok', [P(h[0]-(a*d**2+c**2*f)).is_zero,P(h[1]-(b*d**2+c*d*e)).is_zero,P(h[2]-(a*f**2+c*e*f)).is_zero,P(h[3]-(b*f**2+d*e**2)).is_zero])
print('(6)', P(e*d*h[0]+c*f*h[1]-d**2*(a*d*e+b*c*f)).is_zero)
sub={c:e*t0**2,d:f*t0}
J=f**2*(a+b*T)+e*(c*f+d*e*T)
print('(11)', P((H.subs(t,T)-(T+t0)**2*J).subs(sub)).is_zero, ' (8)', P((a*d*e+b*c*f).subs(sub)-e*f*t0*(a+b*t0)).is_zero)

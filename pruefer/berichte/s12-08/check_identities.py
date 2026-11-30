# S12-08: symbolic checks of the algebraic identities used in section 4
# (exact arithmetic with sympy; no floating point).
import sympy as sp

# (5R.2) value of alpha(S*e_{0j}*T) equals s^T M tau_j^T
S = sp.Matrix(3, 3, sp.symbols('S0:9'))
T = sp.Matrix(2, 2, sp.symbols('T0:4'))
M = sp.Matrix(3, 2, sp.symbols('M0:6'))
Mp = sp.Matrix(3, 2, sp.symbols('N0:6'))
def form(Mc, A):  # alpha(A) = sum_ij M_ij A_ij
    return sum(Mc[i, j] * A[i, j] for i in range(3) for j in range(2))
s = S[:, 0]
tau = [T[0, :], T[1, :]]
for j in range(2):
    E = sp.zeros(3, 2); E[0, j] = 1
    lhs = form(M, S * E * T)
    rhs = (s.T * M * tau[j].T)[0]
    assert sp.expand(lhs - rhs) == 0
print("5R.2 ok")

# (5R.3) g = -det(mu; mu') * det T
v = lambda Mc, j: (s.T * Mc * tau[j].T)[0]
g = v(M, 1) * v(Mp, 0) - v(Mp, 1) * v(M, 0)
mu, mup = s.T * M, s.T * Mp
detmu = (mu.col_join(mup)).det()
assert sp.expand(g + detmu * T.det()) == 0
print("5R.3 ok")

# (5R.4) b0(t)-b0(t') = g / (N0_t N0_t')
b = v(M, 1) / v(M, 0) - v(Mp, 1) / v(Mp, 0)
assert sp.simplify(b - g / (v(M, 0) * v(Mp, 0))) == 0
print("5R.4 ok")

# (5.5) Theta(j) - b0*(syzygy) = c1 j1 + c2 j2 (pointwise)
a1, a2, b0, b1, b2, j0, j1, j2 = sp.symbols('a1 a2 b0 b1 b2 j0 j1 j2')
c1, c2 = b1 - a1 * b0, b2 - a2 * b0
assert sp.expand(b0*j0 + b1*j1 + b2*j2 - b0*(j0 + a1*j1 + a2*j2) - (c1*j1 + c2*j2)) == 0
print("5.5 ok")

# (5.8) delta identities (pointwise)
h0, h1, h2 = sp.symbols('h0 h1 h2')
d = (a1*h0 + a2*h1, -h0 + a2*h2, -h1 - a1*h2)
assert sp.expand(d[0] + a1*d[1] + a2*d[2]) == 0
w12 = a1*b2 - a2*b1
assert sp.expand(b0*d[0] + b1*d[1] + b2*d[2] + (c1*h0 + c2*h1 + w12*h2)) == 0
print("5.8 ok")

# (5.16) expansion of p(X)
X = sp.symbols('X')
R = sp.Matrix(sp.symbols('r0 r1')); Rp = sp.Matrix(sp.symbols('rp0 rp1'))
Sv = sp.Matrix(sp.symbols('s0 s1')); Sp = sp.Matrix(sp.symbols('sp0 sp1'))
det2 = lambda x, y: x[0]*y[1] - x[1]*y[0]
p = det2(X*R - Sv, X*Rp - Sp)
rhs = X**2*det2(R, Rp) - X*(det2(R, Sp) + det2(Sv, Rp)) + det2(Sv, Sp)
assert sp.expand(p - rhs) == 0
print("5.16 ok")

# (5.0)/(5.2 d) arithmetic
r, Y, dK1 = 39, 28, 15
for case, dJ in ((1, 10), (2, 9)):
    dK2 = dK1 + dJ
    print("case", case, "2r =", 2*r, "<= 2dimK''+|Y| =", 2*dK2 + Y, 2*r <= 2*dK2 + Y)
print("|Y| - 2(r - dimK'') =", Y - 2*(r - 25), "; dim D =", 2*dK1 - Y,
      "; 3dimD_N - dimV_0 =", 3*4 - 2, "; 2+3-1 =", 2+3-1)

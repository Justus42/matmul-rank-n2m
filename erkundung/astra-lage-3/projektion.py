"""Projektionen von D und der Brent-Fehler im selben Scherrahmen."""
from pathlib import Path
from random import Random
from runpy import run_path
import signal

HERE = Path(__file__).resolve().parent
OLD = run_path(str(HERE.parent / "astra-lage-2/test/rangsatz.py"))
LA = OLD["basis"]
mul, sub, add, scale, span, image, kernel = (
    LA[k] for k in ("mul", "sub", "add", "scale", "span", "image", "kernel")
)
Quotient = LA["Quotient"]


def measure(name, m, terms, seed):
    rng = Random(seed)
    _, moved = LA["moving_frame"](terms, m, rng)
    LA["verify_tensor"](name, m, moved)
    r = len(moved)
    a = list(zip(*(alpha[::2] for alpha, _, _ in moved)))
    b = list(zip(*(alpha[1::2] for alpha, _, _ in moved)))
    p, q = OLD["columns"](moved, m, 1)
    c = [sub(bi, mul(ai, b[0])) for ai, bi in zip(a, b)]
    y = [i for i in range(r) if c[1][i] == c[2][i] == 0]
    om = sorted(set(range(r)) - set(y))
    while True:
        t = rng.randrange(LA["P"])
        if all((c[1][i] + t * c[2][i]) % LA["P"] for i in om):
            break
    ell = add(a[1], scale(t, a[2]))
    bl = add(b[1], scale(t, b[2]))
    kp = kernel(list(zip(*(gamma for _, _, gamma in moved))), r)
    kpp = Quotient([mul(ai, row) for ai in a for row in kp], r)
    ss = [mul(ai, row) for ai in a for row in q]
    s = span(ss)
    rel = kernel(list(zip(*ss)), 3 * m)
    g = len(kp) - len(s)
    d = len(kpp.basis) - len(kp) - len(rel)

    def projected(rows):
        return len(span([kpp(mul(b[0], row)) for row in rows]))

    tau = len(span([kpp(LA["unit"](r, i)) for i in om]))
    # b0*u|Y=w|Y für w in K'. Der Quotient eliminiert den zweiten Partner.
    at_y = Quotient([[row[i] for i in y] for row in kp], len(y))
    ds = []
    for domain in (kp, s):
        maps = [at_y([row[i] * b[0][i] for i in y]) for row in domain]
        ds.append(image(LA["preimage"](domain, maps), domain, r))
    all_u = image(rel, [sub(mul(ai, pi), mul(bi, qi))
                        for ai, bi in zip(a, b) for pi, qi in zip(p, q)], r)
    jgens = [mul(ell, row) for row in q] + [scale(-1, row) for row in q]
    directed = kernel(list(zip(*jgens)), 2 * m)
    # Eingabeblöcke sind (xi,eta) mit ell*q(xi)=q(eta).
    cl = sub(bl, mul(ell, b[0]))
    u = image(directed, [sub(mul(cl, qi), mul(ell, pi))
                         for pi, qi in zip(p, q)] + p, r)
    w = image(directed, [scale(-1, mul(bl, pi)) for pi in p]
              + [mul(b[0], pi) for pi in p], r)
    wker = image(LA["preimage"](directed, u), w, r)
    # Xi(K^Omega) aus Koordinaten der Ausgabematrizen in der Brent-Basis.
    xi_omega = span([LA["combine"](moved[i][2], ss, r) for i in om])
    if len(span(ds[1] + xi_omega)) != len(ds[1]) or len(xi_omega) != len(ds[1]):
        raise AssertionError("Xi(K^Omega) und S∩D1 sind verschieden")
    a0 = len(ds[1]) - projected(ds[1])
    y_growth = len(span([[row[i] for i in y] for row in kpp.basis])) - len(at_y.basis)
    nu = len(span([[row[i] for i in y] for row in u]))
    q_y = len(span([[row[i] for i in y] for row in all_u]))
    t_l = projected(u)
    # Unabhängige Berechnung aus P(b0*c_lambda*h) mit h=q(xi).
    residue = image([row[:m] for row in directed], q, r)
    t_residue = len(span([kpp(mul(mul(b[0], cl), row)) for row in residue]))
    eps, omega = len(span(u)), len(span(wker))
    theta = [mul(bi, qi) for bi in b for qi in q]
    z_space = image(rel, theta, r)
    kz = Quotient(kp + z_space, r)
    minor_rank = len(span([kz(mul(ci, qi)) for ci in c[1:] for qi in q]))
    s_quotient = Quotient(s, r)
    pi_h = image([row[:m] for row in directed], p, r)
    g_l = len(span([s_quotient(sub(pi, mul(b[0], h)))
                    for pi, h in zip(pi_h, residue)]))
    assert t_l <= g_l + minor_rank and g_l <= g and minor_rank <= a0
    assert projected(all_u) == len(span([kpp(mul(b[0], row)) for row in z_space]))
    if a0 == 0:
        assert not span(all_u) and not span(image(rel, [mul(bi, pi)
                                      for bi in b for pi in p], r))
        assert tau <= g
    assert tau == projected(ds[0]) == projected(ds[1])
    assert d == a0 + y_growth and t_l == t_residue
    assert eps <= a0 + t_l and omega <= eps - nu
    assert 6 * (eps + omega) + q_y <= 12 * (a0 + projected(all_u)) - 5 * q_y
    def closed_in(domain):
        quotient = Quotient(domain, r)
        maps = [[quotient(mul(ai, row)) for row in domain] for ai in a[1:]]
        return image(LA["preimage"](domain, *maps), domain, r)

    h = closed_in(q)
    n, steady = len(h), len(closed_in(h))
    h_star = len(rel) - 3*n + steady
    e = 3*len(kp) - 3*m + n - len(kpp.basis)
    budget = 12*(a0 + t_l) + h_star - 2*nu
    saved = g - g_l + 2*d - a0 - minor_rank
    assert 6*n <= len(s) + budget and 5*steady <= budget
    assert (6*m + 9*(n-steady) + 5*g + 48*e + 17*h_star + 4*nu + 24*saved
            <= 25*(5*r - 24*m))
    return (g, d, a0, tau, projected(ds[0]), projected(ds[1]), projected(all_u),
            t_l, projected(wker), eps, omega, q_y, nu, minor_rank, g_l, n, steady)


def examples():
    yield from OLD["algorithms"]()
    root = HERE.parents[1]
    m, base = LA["read_hk"](next((root / "verfahren").glob("3x2x5-*-hk71.json")))
    # Spalte 11 aus der JSON-Datei. Der ursprüngliche Rang-zwei-Term bleibt
    # als Summe zweier Terme mit denselben ersten beiden Faktoren erhalten.
    i = 10
    alpha, beta, gamma = base[i]
    assert any(alpha[2*j] * alpha[2*k+1] != alpha[2*k] * alpha[2*j+1]
               for j, k in ((0, 1), (0, 2), (1, 2)))
    part = LA["unit"](3*m, 0)
    split = [(alpha, beta, part), (alpha, beta, sub(gamma, part))]
    yield "HK5-Omega-Split", m, base[:i] + split + base[i+1:]


def split_generic(m, terms):
    """Generische Ränge in z durch deterministische Gradgrenze für alle Minoren."""
    frozen = LA["matrices"](terms, m, Random(7))
    a, b = [list(zip(*(row[j] for row in frozen))) for j in (0, 1)]
    y = [t for t in range(len(terms)) if all(
        (a[0][t]*b[i][t] - b[0][t]*a[i][t]) % LA["P"] == 0 for i in (1, 2))]
    kp = kernel(list(zip(*(gamma for _, _, _, gamma in frozen))), len(terms))
    p, q = OLD["columns"](frozen, m, 2)
    ranks = []
    for z in range(31):
        az = [add(ai, scale(z, bi)) for ai, bi in zip(a, b)]
        qz = [sub(qi, scale(z, pi)) for pi, qi in zip(p, q)]
        ss = [mul(ai, qi) for ai in az for qi in qz]
        qq = [mul(ai, row) for ai in az for row in kp]
        ranks.append((len(span(ss)), len(span(qq)), len(span([[row[i] for i in y]
                                                              for row in qq]))))
    s_dim, q_dim, q_y = map(max, zip(*ranks))
    k_y = len(span([[row[i] for i in y] for row in kp]))
    syz = 3*m - s_dim
    d = q_dim - len(kp) - syz
    d_omega = d - (q_y - k_y)
    tau = len(terms) - len(y) - (q_dim - q_y)
    assert (d, d_omega, tau) == (2, 0, 1)
    print("HK5-Omega-Split generisch in z: dim S, Kpp, Kpp|Y, Kp|Y, d, d_Omega, tau =",
          s_dim, q_dim, q_y, k_y, d, d_omega, tau)


if __name__ == "__main__":
    signal.alarm(30 * 60)
    print("F_p, p=1000000007 | g d d_Omega tau B(D1) B(S∩D1) B(E) B(E_l) B(W_l) eps omega q_Y nu d_C g_l n s")
    for name, m, terms in examples():
        for seed in (7, 31):
            print(name, seed, *measure(name, m, terms, seed), flush=True)
        if name == "HK5-Omega-Split":
            split_generic(m, terms)

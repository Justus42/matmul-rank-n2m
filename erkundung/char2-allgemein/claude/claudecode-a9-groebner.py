# Groebner feasibility probe for A9 in characteristic 2.
#
# Writes Singular / msolve input files for polynomial systems over GF(2) and GF(4)
# that encode (parts of) the A9 block presentation
#   chatgpt-a-familie-9-11.md sections 2.1, 2.4, 3.1-3.4 (m = 9, j = 0, L = 17),
# restricted to the block system B* of claudecode-c4-blocksysteme.md section 3.1,
# runs them with a time limit and prints sizes, timings and raw results.
#
# Only the Python standard library is used; the Groebner engines are external
# programs (Singular 4.3.2, msolve 0.6.5 from Ubuntu noble).  Fixed seed.
# Call (in this folder):  python3 -I -B claudecode-a9-groebner.py [experiment ...]
# Without arguments all experiments run.

import itertools, os, random, subprocess, sys, time, hashlib, resource

SEED = 20261208
random.seed(SEED)
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "claudecode-a9-groebner-eingaben")
T0 = time.time()


def log(*a):
    print(*a, flush=True)


# ------------------------------------------------------------------ GF(4)
# elements 0, 1, 2 = w, 3 = w^2 = w + 1   (w^2 + w + 1 = 0)
def mul4(a, b):
    if a == 0 or b == 0:
        return 0
    la = {1: 0, 2: 1, 3: 2}
    e = (la[a] + la[b]) % 3
    return [1, 2, 3][e]


def inv4(a):
    return {1: 1, 2: 3, 3: 2}[a]


def sname(x):
    """GF(4) constant as Singular expression in the parameter w"""
    return ["0", "1", "w", "(w+1)"][x]


def frob4(v):
    return [mul4(x, x) for x in v]


def dot4(a, b):
    r = 0
    for x, y in zip(a, b):
        r ^= mul4(x, y)
    return r


SYM = [(0, 0), (1, 1), (2, 2), (1, 2), (0, 2), (0, 1)]


def tens4(P, h):
    """P^2 (x) h in the 18 coordinates (SYM index * 3 + k)"""
    return [mul4(mul4(P[i], P[j]), h[k]) for (i, j) in SYM for k in range(3)]


# B*: claudecode-c4-blocksysteme.md section 3.1 (w = 2, w2 = 3)
W, W2 = 2, 3
BSTAR = [
    ((1, 0, 1), [(0, 1, 0), (1, 0, 1)]),
    ((1, 0, W), [(0, 1, 0), (W2, 0, 1)]),
    ((1, 0, W2), [(0, 1, 0), (W, 0, 1)]),
    ((1, 1, 1), [(1, 1, 0), (1, 0, 1)]),
    ((1, 1, W), [(1, 1, 0), (W2, 0, 1)]),
    ((1, W, 1), [(W2, 1, 0), (1, 0, 1)]),
    ((1, W2, W), [(W, 1, 0), (W2, 0, 1)]),
    ((1, 1, 0), [(1, 1, 0)]),
    ((1, W, W), [(W, W, 1)]),
    ((1, W2, 1), [(W, W, 1)]),
]


def block_columns(blocks):
    cols, owner = [], []
    for bi, (P, G) in enumerate(blocks):
        assert P[0] == 1
        for g in G:
            assert dot4(frob4(P), g) == 0          # G_P inside (P^[2])^perp
            cols.append(tens4(P, g))
            owner.append(bi)
    return cols, owner


def left_inverse(cols):
    """17 x 18 matrix Li over GF(4) with Li * [cols] = I (cols must be independent)."""
    n, m = len(cols), len(cols[0])
    # augmented [A | I_m] with A = m x n, row reduce
    A = [[cols[j][i] for j in range(n)] + [1 if t == i else 0 for t in range(m)] for i in range(m)]
    piv_rows = []
    r = 0
    for c in range(n):
        p = next((i for i in range(r, m) if A[i][c]), None)
        assert p is not None, "block columns dependent"
        A[r], A[p] = A[p], A[r]
        iv = inv4(A[r][c])
        A[r] = [mul4(iv, x) for x in A[r]]
        for i in range(m):
            if i != r and A[i][c]:
                f = A[i][c]
                A[i] = [x ^ mul4(f, y) for x, y in zip(A[i], A[r])]
        piv_rows.append(r)
        r += 1
    # rows 0..n-1 now read  e_c^T = (row ops) applied: Li[c] = A[c][n:]
    Li = [A[c][n:] for c in range(n)]
    # check
    for c in range(n):
        for j in range(n):
            s = 0
            for i in range(m):
                s ^= mul4(Li[c][i], cols[j][i])
            assert s == (1 if c == j else 0)
    return Li


COLS, OWNER = block_columns(BSTAR)
assert len(COLS) == 17
LI = left_inverse(COLS)
DIMS = [len(G) for _, G in BSTAR]
OFFS = [sum(DIMS[:i]) for i in range(len(DIMS))]


# ------------------------------------------------------------------ Singular code
def lin_comb(row, exprs):
    terms = []
    for c, e in zip(row, exprs):
        if c and e != "0":
            terms.append(e if c == 1 else "%s*(%s)" % (sname(c), e))
    return "+".join(terms) if terms else "0"


def line_block(L, nuvars):
    """Singular code defining the 18-vectors z, l, nr of Omega line L and their
    block coordinates.  a = (1, aL1, aL2), b = (bL0, bL1, bL2), n = a x b,
    nu = n^[2] (lambda_L = 1, absorbed into the output, A-Familie section 8).
    Char 2:  z = a^2 (x) nu,  l = (ab + ba) (x) nu,  nr = b^2 (x) nu."""
    a = ["1", "a%d_1" % L, "a%d_2" % L]
    b = ["b%d_0" % L, "b%d_1" % L, "b%d_2" % L]
    code = []
    n = ["(%s*%s+%s*%s)" % (a[1], b[2], a[2], b[1]),
         "(%s*%s+%s*%s)" % (a[2], b[0], a[0], b[2]),
         "(%s*%s+%s*%s)" % (a[0], b[1], a[1], b[0])]
    if nuvars:
        nu = ["u%d_%d" % (L, i) for i in range(3)]
    else:
        nu = ["(%s)^2" % x for x in n]
    Sz = {(i, j): "(%s*%s)" % (a[i], a[j]) for (i, j) in SYM}
    Sl = {(i, j): ("0" if i == j else "(%s*%s+%s*%s)" % (a[i], b[j], a[j], b[i])) for (i, j) in SYM}
    Sn = {(i, j): "(%s*%s)" % (b[i], b[j]) for (i, j) in SYM}
    vec = {}
    for nm, S in (("z", Sz), ("l", Sl), ("r", Sn)):
        vec[nm] = ["0" if S[ij] == "0" else "%s*%s" % (S[ij], nu[k]) for ij in SYM for k in range(3)]
        for c in range(17):
            code.append("poly %s%d_%d = %s;" % (nm, L, c, lin_comb(LI[c], vec[nm])))
    eqs_nu = []
    if nuvars:
        eqs_nu = ["u%d_%d - (%s)^2" % (L, i, n[i]) for i in range(3)]
    return code, n, eqs_nu


def op_vars(P):
    d = DIMS[P]
    return (["t%d_%d%d" % (P, i, j) for i in range(d) for j in range(d)],
            ["m%d_%d%d" % (P, i, j) for i in range(d) for j in range(d)])


def op_equations(L, P):
    """T_P pr_P z_L = pr_P l_L,  N_P pr_P z_L = pr_P nr_L   (A-Familie (24))"""
    d = DIMS[P]
    o = OFFS[P]
    eqs = []
    for i in range(d):
        tz = "+".join("t%d_%d%d*z%d_%d" % (P, i, j, L, o + j) for j in range(d))
        nz = "+".join("m%d_%d%d*z%d_%d" % (P, i, j, L, o + j) for j in range(d))
        eqs.append("%s - l%d_%d" % (tz, L, o + i))
        eqs.append("%s - r%d_%d" % (nz, L, o + i))
    return eqs


def build_lines_system(k, nuvars=False, nondeg=True, distinct=True, fix_ops=None,
                       fixed_lines=None, extra=None):
    """Fassung V on B*: k free Omega lines, block operators free (or fixed)."""
    var_lines = []
    for L in range(k):
        var_lines += ["a%d_1" % L, "a%d_2" % L, "b%d_0" % L, "b%d_1" % L, "b%d_2" % L]
        if nuvars:
            var_lines += ["u%d_%d" % (L, i) for i in range(3)]
    var_ops = []
    for P in range(len(BSTAR)):
        tv, mv = op_vars(P)
        var_ops += tv + mv
    var_aux = []
    code, eqs = [], []
    for L in range(k):
        c, n, en = line_block(L, nuvars)
        code += c
        eqs += en
        code.append("poly n%d_0 = %s; poly n%d_1 = %s; poly n%d_2 = %s;" % (L, n[0], L, n[1], L, n[2]))
        for P in range(len(BSTAR)):
            eqs += op_equations(L, P)
        if nondeg:   # n_L != 0  <=>  exists v with v.n_L = 1
            var_aux += ["v%d_%d" % (L, i) for i in range(3)]
            eqs.append("v%d_0*n%d_0+v%d_1*n%d_1+v%d_2*n%d_2 - 1" % (L, L, L, L, L, L))
    if distinct:     # projectively distinct normals: n_L x n_M != 0
        for L, M in itertools.combinations(range(k), 2):
            var_aux += ["e%d_%d_%d" % (L, M, i) for i in range(3)]
            cr = ["(n%d_1*n%d_2+n%d_2*n%d_1)" % (L, M, L, M),
                  "(n%d_2*n%d_0+n%d_0*n%d_2)" % (L, M, L, M),
                  "(n%d_0*n%d_1+n%d_1*n%d_0)" % (L, M, L, M)]
            eqs.append("+".join("e%d_%d_%d*%s" % (L, M, i, cr[i]) for i in range(3)) + " - 1")
    if fix_ops:
        for vname, val in fix_ops.items():
            eqs.append("%s - %s" % (vname, val))
    if extra:
        eqs += extra
    allvars = var_lines + var_ops + var_aux
    return allvars, code, eqs


def singular_file(name, allvars, code, eqs, task="std", charstring="(2,w)", minpoly="w2+w+1"):
    lines = ["option(redSB);",
             "proc mdeg(ideal J) { int d = 0; int i; for (i = 1; i <= ncols(J); i++) { if (deg(J[i]) > d) { d = deg(J[i]); } } return(d); }",
             "ring R = %s,(%s),dp;" % (charstring, ",".join(allvars))]
    if minpoly:
        lines.append("minpoly = %s;" % minpoly)
    lines += code
    lines.append("ideal I = " + ",\n  ".join(eqs) + ";")
    lines.append('print("nvars " + string(nvars(R)) + "  ngens " + string(ncols(I)) + "  maxdeg " + string(mdeg(I)));')
    lines.append("int t0 = timer;")
    if task == "std":
        lines.append("ideal G = std(I);")
    elif task == "slimgb":
        lines.append("ideal G = slimgb(I);")
    lines.append('print("time_s " + string(timer - t0));')
    lines.append('print("is_one " + string((size(G) == 1) and (G[1] == 1)));')
    lines.append('print("dim " + string(dim(G)));')
    lines.append('print("gb_size " + string(size(G)) + "  gb_maxdeg " + string(mdeg(G)));')
    lines.append('print("memory_kB " + string(memory(2) div 1024));')
    lines.append("quit;")
    path = os.path.join(OUT, name + ".sing")
    with open(path, "w") as f:
        f.write("\n".join(lines) + "\n")
    return path


def run(cmd, timeout):
    t = time.time()
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
        out = p.stdout + p.stderr
        status = "finished"
    except subprocess.TimeoutExpired as e:
        out = (e.stdout.decode() if isinstance(e.stdout, bytes) else (e.stdout or ""))
        status = "TIMEOUT after %d s" % timeout
    ru = resource.getrusage(resource.RUSAGE_CHILDREN)
    return status, time.time() - t, out, ru.ru_maxrss


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


# ------------------------------------------------------------------ experiments
EXPS = {}


def exp(f):
    EXPS[f.__name__] = f
    return f


@exp
def E0_control():
    """characteristic check: (x+1, x^2+1) is (x+1) in char 2, (1) in char 0 and 3"""
    path = os.path.join(OUT, "E0_control.sing")
    with open(path, "w") as f:
        f.write("ring r2 = 2,(x),dp; ideal j = x+1, x2+1; print(std(j));\n"
                "ring r0 = 0,(x),dp; ideal j = x+1, x2+1; print(std(j));\n"
                "ring r3 = 3,(x),dp; ideal j = x+1, x2+1; print(std(j));\n"
                "ring r4 = (2,w),(x),dp; minpoly = w2+w+1; poly g = (x+w)*(x+w+1); print(g);\n"
                "quit;\n")
    st, dt, out, _ = run(["Singular", "-q", path], 60)
    log("Singular:", st, "%.1f s" % dt)
    log(out.strip())
    mpath = os.path.join(OUT, "E0_control.ms")
    with open(mpath, "w") as f:
        f.write("x\n2\nx+1,\nx^2+1\n")
    st, dt, out, _ = run(["msolve", "-f", mpath, "-g", "2"], 60)
    log("msolve:", st, "%.1f s" % dt)
    log(out.strip())


def run_lines(name, k, timeout, **kw):
    allvars, code, eqs = build_lines_system(k, **kw)
    path = singular_file(name, allvars, code, eqs)
    log("%s: k=%d lines, variables %d, generators %d  (file %s)" % (name, k, len(allvars), len(eqs), os.path.basename(path)))
    st, dt, out, rss = run(["Singular", "-q", path], timeout)
    log("  status: %s, wall %.1f s, max RSS of children so far %d MB" % (st, dt, rss // 1024))
    log("  " + out.strip().replace("\n", "\n  "))


@exp
def E1_one_line():
    run_lines("E1_one_line", 1, 300)


@exp
def E2_two_lines():
    run_lines("E2_two_lines", 2, 600)


@exp
def E3_three_lines():
    run_lines("E3_three_lines", 3, 900)



# ------------------------------------------------------------------ Fassung R on B*: line charts
# A line L with an affine point has a normal n in one of two charts:
#   chart 1: n = (n0, n1, 1),  points a = (1, 0, n0), b = (0, 1, n1)
#   chart 2: n = (n0, 1, 0),   points a = (1, n0, 0), b = (0, 0, 1)
# (line at infinity n = (1,0,0) has no affine point, excluded by L1).
# U_L = <a^2, ab+ba, b^2> (x) n^[2] depends only on L (D (C2), c4 U_L).
# M(L) = A_n U_L in block coordinates: row j scaled by n(P_owner(j)).

def chart_points(chart, suffix=""):
    if chart == 1:
        n = ["n0" + suffix, "n1" + suffix, "1"]
        a = ["1", "0", "n0" + suffix]
        b = ["0", "1", "n1" + suffix]
        vs = ["n0" + suffix, "n1" + suffix]
    else:
        n = ["n0" + suffix, "1", "0"]
        a = ["1", "n0" + suffix, "0"]
        b = ["0", "0", "1"]
        vs = ["n0" + suffix]
    return n, a, b, vs


def UL_code(chart, tag, suffix=""):
    """Singular code: polys M<tag>_<j>_<i> = row j, column i of A_n U_L (17 x 3)"""
    n, a, b, vs = chart_points(chart, suffix)
    nu = ["(%s)^2" % x for x in n]
    S = [{(i, j): "(%s)*(%s)" % (a[i], a[j]) for (i, j) in SYM},
         {(i, j): ("0" if i == j else "((%s)*(%s)+(%s)*(%s))" % (a[i], b[j], a[j], b[i])) for (i, j) in SYM},
         {(i, j): "(%s)*(%s)" % (b[i], b[j]) for (i, j) in SYM}]
    code = []
    for i in range(3):
        vec = ["0" if S[i][ij] == "0" else "%s*%s" % (S[i][ij], nu[k]) for ij in SYM for k in range(3)]
        for j in range(17):
            P = BSTAR[OWNER[j]][0]
            nP = "+".join("%s*(%s)" % (sname(P[t]), n[t]) for t in range(3) if P[t])
            code.append("poly M%s_%d_%d = (%s)*(%s);" % (tag, j, i, nP, lin_comb(LI[j], vec)))
    return code, vs


def run_sing_raw(name, text, timeout):
    path = os.path.join(OUT, name + ".sing")
    with open(path, "w") as f:
        f.write(text)
    st, dt, out, rss = run(["Singular", "-q", path], timeout)
    log("  %s: status %s, wall %.1f s" % (os.path.basename(path), st, dt))
    log("  " + out.strip().replace("\n", "\n  "))
    return out


HEAD = ("option(redSB);\n"
        "LIB \"primdec.lib\";\n")


@exp
def R1_nondefect_lines():
    """lines with A_n U_L = 0 (non-defective Omega lines, U_L in X_L; D (C6), c4 L7)"""
    for chart in (1, 2):
        code, vs = UL_code(chart, "a")
        eqs = ["Ma_%d_%d" % (j, i) for j in range(17) for i in range(3)]
        txt = HEAD + "ring R = (2,w),(%s),dp; minpoly = w2+w+1;\n" % ",".join(vs)
        txt += "\n".join(code) + "\n"
        txt += "ideal I = " + ",".join(eqs) + ";\n"
        txt += ("int t0 = timer; ideal G = std(I);\n"
                "print(\"time_s \" + string(timer - t0));\n"
                "print(\"dim \" + string(dim(G)) + \"  vdim \" + string(vdim(G)));\n"
                "print(G);\n"
                "list pd = minAssGTZ(I); int i;\n"
                "for (i = 1; i <= size(pd); i++) { print(\"component \" + string(i) + \": \" + string(pd[i])); }\n"
                "quit;\n")
        log(" chart %d: variables %d, generators %d" % (chart, len(vs), len(eqs)))
        run_sing_raw("R1_nondefect_chart%d" % chart, txt, 300)



def cross4(u, v):
    return [mul4(u[1], v[2]) ^ mul4(u[2], v[1]), mul4(u[2], v[0]) ^ mul4(u[0], v[2]),
            mul4(u[0], v[1]) ^ mul4(u[1], v[0])]


def M_numeric(n):
    """A_n U_L over GF(4) for a GF(4)-rational normal n (17 x 3, rows = block coords)"""
    if n[2]:
        iv = inv4(n[2]); n = [mul4(iv, x) for x in n]
        a, b = [1, 0, n[0]], [0, 1, n[1]]
    elif n[1]:
        iv = inv4(n[1]); n = [mul4(iv, x) for x in n]
        a, b = [1, n[0], 0], [0, 0, 1]
    else:
        raise ValueError("line at infinity")
    assert cross4(a, b) == list(n)
    nu = frob4(n)
    Ss = [{ij: mul4(a[ij[0]], a[ij[1]]) for ij in SYM},
          {ij: (0 if ij[0] == ij[1] else mul4(a[ij[0]], b[ij[1]]) ^ mul4(a[ij[1]], b[ij[0]])) for ij in SYM},
          {ij: mul4(b[ij[0]], b[ij[1]]) for ij in SYM}]
    cols = []
    for S in Ss:
        vec = [mul4(S[ij], nu[k]) for ij in SYM for k in range(3)]
        c = []
        for j in range(17):
            x = 0
            for t in range(18):
                x ^= mul4(LI[j][t], vec[t])
            c.append(mul4(dot4(n, BSTAR[OWNER[j]][0]), x))
        cols.append(c)
    return [[cols[i][j] for i in range(3)] for j in range(17)]


def left_null(M):
    """basis of {q : q^T M = 0} over GF(4), M given as list of rows"""
    rows, ncol = len(M), len(M[0])
    # solve M^T q = 0 : matrix A = M^T (ncol x rows)
    A = [[M[r][c] for r in range(rows)] for c in range(ncol)]
    piv, r = [], 0
    for c in range(rows):
        p = next((i for i in range(r, ncol) if A[i][c]), None)
        if p is None:
            continue
        A[r], A[p] = A[p], A[r]
        iv = inv4(A[r][c]); A[r] = [mul4(iv, x) for x in A[r]]
        for i in range(ncol):
            if i != r and A[i][c]:
                f = A[i][c]; A[i] = [x ^ mul4(f, y) for x, y in zip(A[i], A[r])]
        piv.append(c); r += 1
    free = [c for c in range(rows) if c not in piv]
    basis = []
    for fc in free:
        q = [0] * rows
        q[fc] = 1
        for i, pc in enumerate(piv):
            q[pc] = A[i][fc]          # char 2: minus = plus
        basis.append(q)
    return basis


@exp
def R2a_lines_in_Dplus0():
    """lines with A_n U_L inside D+_0 = A_{n0} U_{L0}, L0 = {y = 0} (c4 defect line);
    in Fassung R every Omega line satisfies this for the common D+ (D (C13), (C21); c4 L3, L4)"""
    M0 = M_numeric([0, 0, 1])
    Q = left_null(M0)
    log(" D+_0 = A_n0 U_L0 over GF(4): annihilator dimension %d (so dim D+_0 = %d)" % (len(Q), 17 - len(Q)))
    for chart in (1, 2):
        code, vs = UL_code(chart, "a")
        eqs = []
        for q in Q:
            for i in range(3):
                eqs.append(lin_comb(q, ["Ma_%d_%d" % (j, i) for j in range(17)]))
        txt = HEAD + "ring R = (2,w),(%s),dp; minpoly = w2+w+1;\n" % ",".join(vs)
        txt += "\n".join(code) + "\n"
        txt += "ideal I = " + ",".join(eqs) + ";\n"
        txt += ("int t0 = timer; ideal G = std(I);\n"
                "print(\"time_s \" + string(timer - t0));\n"
                "print(\"dim \" + string(dim(G)) + \"  vdim \" + string(vdim(G)));\n"
                "print(G);\n"
                "list pd = minAssGTZ(I); int i;\n"
                "for (i = 1; i <= size(pd); i++) { print(\"component \" + string(i) + \": \" + string(pd[i])); }\n"
                "quit;\n")
        log(" chart %d: variables %d, generators %d" % (chart, len(vs), len(eqs)))
        run_sing_raw("R2a_Dplus0_chart%d" % chart, txt, 300)


def cubic_rank4(normals):
    mons = [e for e in itertools.product(range(4), repeat=3) if sum(e) == 3]
    rows = []
    for n in normals:
        r = []
        for e in mons:
            v = 1
            for x, k in zip(n, e):
                for _ in range(k):
                    v = mul4(v, x)
            r.append(v)
        rows.append(r)
    # rank over GF(4)
    rk = 0
    rows = [list(r) for r in rows]
    for c in range(10):
        p = next((i for i in range(rk, len(rows)) if rows[i][c]), None)
        if p is None:
            continue
        rows[rk], rows[p] = rows[p], rows[rk]
        iv = inv4(rows[rk][c]); rows[rk] = [mul4(iv, x) for x in rows[rk]]
        for i in range(len(rows)):
            if i != rk and rows[i][c]:
                f = rows[i][c]; rows[i] = [x ^ mul4(f, y) for x, y in zip(rows[i], rows[rk])]
        rk += 1
    return rk



def matrix_code(tag):
    return "matrix MM%s[17][3] = %s;" % (tag, ",".join("M%s_%d_%d" % (tag, j, i) for j in range(17) for i in range(3)))


@exp
def R2b_rank_locus():
    """Z = lines with rank A_n U_L <= 2 (all 3x3 minors), per chart"""
    for chart in (1, 2):
        code, vs = UL_code(chart, "a")
        txt = HEAD + "ring R = (2,w),(%s),dp; minpoly = w2+w+1;\n" % ",".join(vs)
        txt += "\n".join(code) + "\n" + matrix_code("a") + "\n"
        txt += ("int t0 = timer; ideal J = minor(MMa, 3); ideal G = std(J);\n"
                "print(\"minors \" + string(ncols(J)) + \"  time_s \" + string(timer - t0));\n"
                "print(\"dim \" + string(dim(G)) + \"  vdim \" + string(vdim(G)));\n"
                "list pd = minAssGTZ(J); int i;\n"
                "for (i = 1; i <= size(pd); i++) { print(\"component \" + string(i) + \": \" + string(pd[i])); }\n"
                "ideal Jr = std(radical(J)); print(\"radical: \" + string(Jr));\n"
                "ideal J1 = std(minor(MMa, 1)); print(\"rank 0 locus: \" + string(J1));\n"
                "ideal J2 = std(minor(MMa, 2)); print(\"rank <= 1 locus dim \" + string(dim(J2)) + \" : \" + string(radical(J2)));\n"
                "quit;\n")
        log(" chart %d" % chart)
        run_sing_raw("R2b_rank_locus_chart%d" % chart, txt, 300)


def pair_text(c1, c2, both_rank3=False):
    """Gamma = {(L1, L2): L1 != L2, rank A_n1 U_L1 = 3, A_n2 U_L2 = (A_n1 U_L1) X}.
    In Fassung R two defective lines have the same D+ (c4 L3, L4), and a defective
    line has dim A_n U_L = 3 (rho = 3, T3 (T10)).  Non-defective lines are R1."""
    code1, v1 = UL_code(c1, "a", "a")
    code2, v2 = UL_code(c2, "b", "b")
    xs = ["x%d" % i for i in range(9)]
    txt = HEAD
    txt += "ring S = (2,w),(%s),dp; minpoly = w2+w+1;\n" % ",".join(v1)
    txt += "\n".join(code1) + "\n" + matrix_code("a") + "\n"
    txt += "ideal Z = std(radical(minor(MMa, 3))); int s = ncols(Z);\n"
    txt += 'print("rank<=2 locus of L1 (radical): " + string(Z));\n'
    if both_rank3:
        txt += "ring S2 = (2,w),(%s),dp; minpoly = w2+w+1;\n" % ",".join(v2)
        txt += "\n".join(code2) + "\n" + matrix_code("b") + "\n"
        txt += "ideal Z2 = std(radical(minor(MMb, 3))); int s2 = ncols(Z2);\n"
    dvars = []
    if c1 == c2:
        dvars = ["e1", "e2"] if c1 == 1 else ["e1"]
    if both_rank3:
        dvars = dvars + ["d(1..s2)"]
    txt += ("ring R = (2,w),(%s,%s,%s,c(1..s)%s),dp; minpoly = w2+w+1;\n"
            % (",".join(v1), ",".join(v2), ",".join(xs), "".join("," + d for d in dvars)))
    txt += "ideal Z = imap(S, Z);\n"
    if both_rank3:
        txt += "ideal Z2 = imap(S2, Z2);\n"
    txt += "\n".join(code1) + "\n" + "\n".join(code2) + "\n"
    eqs = []
    for j in range(17):
        for i in range(3):
            eqs.append("Mb_%d_%d - (%s)" % (j, i, "+".join("Ma_%d_%d*x%d" % (j, t, 3 * t + i) for t in range(3))))
    if c1 == c2:
        if c1 == 1:
            eqs.append("(n0a-n0b)*e1+(n1a-n1b)*e2-1")
        else:
            eqs.append("(n0a-n0b)*e1-1")
    txt += "ideal I = " + ",".join(eqs) + ";\n"
    txt += "poly ns = 0; int i; for (i = 1; i <= s; i++) { ns = ns + c(i)*Z[i]; } I = I + ideal(ns - 1);\n"
    if both_rank3:
        txt += "poly ns2 = 0; for (i = 1; i <= s2; i++) { ns2 = ns2 + d(i)*Z2[i]; } I = I + ideal(ns2 - 1);\n"
    txt += ("int t0 = timer; ideal G = std(I);\n"
            "print(\"nvars \" + string(nvars(R)) + \"  ngens \" + string(ncols(I)) + \"  time_s \" + string(timer - t0));\n"
            "int one = (size(G) == 1) and (G[1] == 1);\n"
            "print(\"is_one \" + string(one) + \"  dim \" + string(dim(G)));\n"
            "if (!one) {\n"
            "  ideal E = std(eliminate(G, %s*c(1..s)%s));\n"
            "  print(\"(L1,L2) correspondence: dim \" + string(dim(E)) + \"  vdim \" + string(vdim(E)));\n"
            "  list pd = minAssGTZ(E); int k;\n"
            "  for (k = 1; k <= size(pd); k++) { print(\"component \" + string(k) + \": \" + string(pd[k])); }\n"
            "}\n"
            "quit;\n") % ("*".join(xs), "".join("*" + d for d in dvars).replace("d(1..s2)", "d(1..s2)"))
    return txt


@exp
def R2c_pairs_same_Dplus():
    for c1 in (1, 2):
        for c2 in (1, 2):
            log(" charts L1:%d L2:%d" % (c1, c2))
            run_sing_raw("R2c_pairs_c%d%d" % (c1, c2), pair_text(c1, c2), 400)



@exp
def R2d_defect_pairs():
    """as R2c, but L2 also defective (rank A_n U_L2 = 3)"""
    for c1, c2, to in ((1, 1, 300), (1, 2, 120), (2, 1, 120), (2, 2, 120)):
        log(" charts L1:%d L2:%d" % (c1, c2))
        run_sing_raw("R2d_defect_pairs_c%d%d" % (c1, c2), pair_text(c1, c2, both_rank3=True), to)



def msolve_via_singular(name, allvars, code, eqs, timeout):
    """GF(4) encoded over GF(2) by an extra variable w with w^2 + w + 1 = 0
    (same zero set over the algebraic closure, 1 in the ideal iff 1 in the GF(4) ideal).
    Singular expands the polynomials and writes the msolve input file."""
    msf = os.path.join(OUT, name + ".ms")
    txt = ("ring R = 2,(%s,w),dp;\n" % ",".join(allvars)) + "\n".join(code) + "\n"
    txt += "ideal I = " + ",\n  ".join(eqs) + ", w2+w+1;\n"
    txt += 'link l = ":w %s"; ' % msf
    txt += 'write(l, "%s"); write(l, "2");\n' % ",".join(allvars + ["w"])
    txt += 'int i; string st; for (i = 1; i <= ncols(I); i++) { st = string(I[i]); if (i < ncols(I)) { st = st + ","; } write(l, st); } close(l); quit;\n'
    sp = os.path.join(OUT, name + "_write.sing")
    with open(sp, "w") as f:
        f.write(txt)
    run(["Singular", "-q", sp], 120)
    log("  msolve file %s: variables %d, generators %d" % (os.path.basename(msf), len(allvars) + 1, len(eqs) + 1))
    st, dt, out, rss = run(["msolve", "-f", msf, "-g", "2", "-t", "4"], timeout)
    log("  msolve: status %s, wall %.1f s" % (st, dt))
    out = out.strip()
    log("  " + (out[:1500] + (" ...[%d chars]" % len(out) if len(out) > 1500 else "")).replace("\n", "\n  "))


@exp
def V1_msolve_one_line():
    """E1 (Fassung V on B*, one line, operators free) with msolve F4"""
    allvars, code, eqs = build_lines_system(1)
    msolve_via_singular("V1_msolve_one_line", allvars, code, eqs, 240)


def oneblock_system(k):
    """Fassung V on B*, weakened: only the (24) equations of the three one-blocks 7, 8, 9"""
    allvars, code, eqs = build_lines_system(k)
    keep = [v for v in allvars if not (v[0] in "tm" and int(v[1:].split("_")[0]) < 7)]
    eqs2 = [e for e in eqs if not any(("t%d_" % P) in e or ("m%d_" % P) in e for P in range(7))]
    return keep, code, eqs2


@exp
def V2_oneblocks():
    for k, to in ((2, 120), (3, 150)):
        allvars, code, eqs = oneblock_system(k)
        path = singular_file("V2_oneblocks_k%d" % k, allvars, code, eqs)
        log(" k=%d: variables %d, generators %d" % (k, len(allvars), len(eqs)))
        st, dt, out, rss = run(["Singular", "-q", path], to)
        log("  status: %s, wall %.1f s" % (st, dt))
        log("  " + out.strip().replace("\n", "\n  "))



def pair_eliminated_system(k):
    """Fassung V on B*, operators eliminated by hand for the one-blocks: a scalar T_P
    with T_P x_L = y_L for all lines exists only if x_L y_M - x_M y_L = 0 (same for N).
    Necessary conditions only (the two-block equations are dropped)."""
    allvars, code, eqs = build_lines_system(k)
    keep = [v for v in allvars if v[0] not in "tm"]
    eqs2 = [e for e in eqs if e.startswith("v") or e.startswith("(") or e.startswith("e")]
    eqs2 = [e for e in eqs if not ("t" in e.split("-")[0] and ("*z" in e))]
    eqs2 = [e for e in eqs if not any(("t%d_" % P) in e or ("m%d_" % P) in e for P in range(10))]
    for L, M in itertools.combinations(range(k), 2):
        for P in (7, 8, 9):
            j = OFFS[P]
            eqs2.append("z%d_%d*l%d_%d - z%d_%d*l%d_%d" % (L, j, M, j, M, j, L, j))
            eqs2.append("z%d_%d*r%d_%d - z%d_%d*r%d_%d" % (L, j, M, j, M, j, L, j))
    return keep, code, eqs2


@exp
def V3_fixed_operators():
    """Fassung V on B*: random fixed block operators over GF(4) whose companion matrices
    are diagonalizable with eigenvalues in GF(4) (T = sum, N = product of two
    eigenvalues on one-blocks; on two-blocks T, N from two diagonalizable pairs);
    then the admissible lines form a system in five variables."""
    for trial in range(3):
        fix = {}
        for P in range(10):
            d = DIMS[P]
            if d == 1:
                b1, b2 = random.sample([0, 1, 2, 3], 2)
                fix["t%d_00" % P] = sname(b1 ^ b2)
                fix["m%d_00" % P] = sname(mul4(b1, b2))
            else:
                # commuting diagonal model in the G_P basis: T = diag(s1, s2), N = diag(p1, p2)
                for i in range(2):
                    b1, b2 = random.sample([0, 1, 2, 3], 2)
                    for j in range(2):
                        fix["t%d_%d%d" % (P, i, j)] = sname(b1 ^ b2) if i == j else "0"
                        fix["m%d_%d%d" % (P, i, j)] = sname(mul4(b1, b2)) if i == j else "0"
        allvars, code, eqs = build_lines_system(1, fix_ops=fix)
        path = singular_file("V3_fixed_operators_%d" % trial, allvars, code, eqs)
        st, dt, out, rss = run(["Singular", "-q", path], 60)
        log(" trial %d: status %s, wall %.1f s" % (trial, st, dt))
        log("  " + out.strip().replace("\n", "\n  "))


@exp
def V5_pairs_eliminated():
    allvars, code, eqs = pair_eliminated_system(2)
    path = singular_file("V5_pairs_k2", allvars, code, eqs)
    log(" k=2: variables %d, generators %d" % (len(allvars), len(eqs)))
    st, dt, out, rss = run(["Singular", "-q", path], 300)
    log("  Singular status: %s, wall %.1f s" % (st, dt))
    log("  " + out.strip().replace("\n", "\n  "))
    msolve_via_singular("V5_pairs_k2_msolve", allvars, code, eqs, 300)



@exp
def V6_pairs_one_block():
    """as V5 (k = 2), but only the pair conditions of one-block 7"""
    allvars, code, eqs = pair_eliminated_system(2)
    j = OFFS[7]
    eqs = [e for e in eqs if not (("_%d*" % OFFS[8]) in e or ("_%d*" % OFFS[9]) in e
                                  or e.endswith("_%d" % OFFS[8]) or e.endswith("_%d" % OFFS[9]))]
    path = singular_file("V6_pairs_one_block", allvars, code, eqs)
    log(" k=2, block 7 only: variables %d, generators %d" % (len(allvars), len(eqs)))
    st, dt, out, rss = run(["Singular", "-q", path], 180)
    log("  Singular status: %s, wall %.1f s" % (st, dt))
    log("  " + out.strip().replace("\n", "\n  "))


def pair_msolve(name, c1, c2, both, timeout):
    """pair system of R2c/R2d written for msolve: GF(4) as GF(2)[w]/(w^2+w+1),
    variable names c(i), d(i) renamed to cc_i, dd_i"""
    txt = pair_text(c1, c2, both_rank3=both)
    head, tail = txt.split("int t0 = timer;", 1)
    head = head.replace("ring R = (2,w),(", "ring R = 2,(").replace("),dp; minpoly = w2+w+1;\nideal Z = imap(S, Z);",
                                                             ",w),dp;\nideal Z = imap(S, Z);")
    msf = os.path.join(OUT, name + ".ms")
    head += "I = I + ideal(w2+w+1);\n"
    head += 'string vs = varstr(R); link l = ":w %s"; write(l, vs); write(l, "2");\n' % msf
    head += 'string st; for (i = 1; i <= ncols(I); i++) { st = string(I[i]); if (i < ncols(I)) { st = st + ","; } write(l, st); } close(l); quit;\n'
    sp = os.path.join(OUT, name + "_write.sing")
    with open(sp, "w") as f:
        f.write(head)
    st, dt, out, rss = run(["Singular", "-q", sp], 120)
    body = open(msf).read()
    for k in range(1, 10):
        body = body.replace("c(%d)" % k, "cc_%d" % k).replace("d(%d)" % k, "dd_%d" % k)
    assert "(" not in body.split("\n", 1)[0]
    with open(msf, "w") as f:
        f.write(body)
    st, dt, out, rss = run(["msolve", "-f", msf, "-g", "2", "-t", "4"], timeout)
    out = out.strip()
    log("  %s (charts %d%d, L2 rank 3: %s): msolve %s, wall %.1f s" % (name, c1, c2, both, st, dt))
    log("  " + (out[:1200] + (" ...[%d chars]" % len(out) if len(out) > 1200 else "")).replace("\n", "\n  "))


@exp
def R2e_c11_msolve():
    """open chart combination of R2d with msolve, plus two controls with known answers:
    R2d c12 (Singular: 1 in the ideal) and R2c c21 (Singular: not 1)"""
    pair_msolve("R2e_c11", 1, 1, True, 240)
    pair_msolve("R2e_control_c12", 1, 2, True, 120)
    pair_msolve("R2e_control_R2c_c21", 2, 1, False, 120)



# ------------------------------------------------------------------ certificates
def read_ms(path):
    lines = open(path).read().split("\n")
    vs = lines[0].split(",")
    polys = "\n".join(lines[2:]).replace("\n", "").split(",")
    return vs, [p for p in polys if p.strip()]


def parse_gf2(poly, vs):
    """polynomial over GF(2) as a set of exponent tuples (coefficients are 0/1)"""
    idx = {v: i for i, v in enumerate(vs)}
    res = set()
    poly = poly.replace(" ", "")
    if poly in ("0", ""):
        return res
    for term in poly.split("+"):
        e = [0] * len(vs)
        for f in term.split("*"):
            if f == "1":
                continue
            if "^" in f:
                v, k = f.split("^")
                e[idx[v]] += int(k)
            else:
                e[idx[f]] += 1
        res ^= {tuple(e)}
    return res


def mul_gf2(A, B):
    out = set()
    for a in A:
        for b in B:
            out ^= {tuple(x + y for x, y in zip(a, b))}
    return out


def certificate(name, c1, c2, timeout):
    """cofactors h_i with sum h_i f_i = 1 over GF(2)[vars, w] (Singular lift),
    then an independent check of the identity in Python"""
    pair_msolve(name, c1, c2, True, 60)
    msf = os.path.join(OUT, name + ".ms")
    vs, polys = read_ms(msf)
    cof = os.path.join(OUT, name + "_kofaktoren.txt")
    txt = "ring R = 2,(%s),dp;\n" % ",".join(vs)
    txt += "ideal I = " + ",\n".join(polys) + ";\n"
    txt += ("int t0 = timer; matrix C = lift(I, ideal(1)); print(\"lift_time_s \" + string(timer - t0));\n"
            "link l = \":w %s\"; int i; for (i = 1; i <= nrows(C); i++) { write(l, string(C[i,1])); } close(l);\n"
            "poly chk = 0; for (i = 1; i <= ncols(I); i++) { chk = chk + C[i,1]*I[i]; } print(\"singular_check \" + string(chk));\n"
            "quit;\n") % cof
    sp = os.path.join(OUT, name + "_lift.sing")
    with open(sp, "w") as f:
        f.write(txt)
    st, dt, out, rss = run(["Singular", "-q", sp], timeout)
    log("  %s lift: %s, wall %.1f s; %s" % (name, st, dt, out.strip().replace("\n", "; ")))
    if st != "finished" or not os.path.exists(cof):
        return
    hs = [l for l in open(cof).read().split("\n") if l.strip()]
    assert len(hs) == len(polys)
    total = set()
    nterms = 0
    for h, f in zip(hs, polys):
        H = parse_gf2(h, vs)
        nterms += len(H)
        total ^= mul_gf2(H, parse_gf2(f, vs))
    one = {tuple([0] * len(vs))}
    log("  %s independent Python check: sum h_i f_i == 1 : %s  (generators %d, cofactor terms %d, cofactor file sha256 %s)"
        % (name, total == one, len(polys), nterms, sha(cof)[:16]))


@exp
def R3_certificates():
    for (c1, c2) in ((1, 2), (2, 1), (2, 2), (1, 1)):
        certificate("R3_cert_c%d%d" % (c1, c2), c1, c2, 240)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    log("seed", SEED)
    log("B* block dims", DIMS, " sum", sum(DIMS))
    names = sys.argv[1:] or list(EXPS)
    for nm in names:
        log("\n== %s ==" % nm)
        t = time.time()
        EXPS[nm]()
        log("  (%s: %.1f s)" % (nm, time.time() - t))
    log("\ntotal time %.1f s" % (time.time() - T0))

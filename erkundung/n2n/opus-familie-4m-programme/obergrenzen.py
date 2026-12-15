# Check Lille catalogue decompositions of <2,4,m> (files m x ..._tensor.mpl, decompressed).
# Usage: python3 -I obergrenzen.py DIR m1 m2 ...
# The files are not part of the repository; fetch them from fmm.univ-lille.fr/2x4x<m>_tensor.mpl.bz2
# and decompress them into DIR. Expressions are parsed by a small arithmetic evaluator (no eval).
# Symbolic parameters a_ij (present in 2x4x6) are specialised so that every denominator is 1;
# the program then reports the set of coefficients and whether the trilinear identity holds exactly.
import ast, re, sys
from fractions import Fraction
from operator import add, sub, mul, truediv, neg, pos

OPS = {ast.Add: add, ast.Sub: sub, ast.Mult: mul, ast.Div: truediv}
def ev(node, env):
    if isinstance(node, ast.Expression): return ev(node.body, env)
    if isinstance(node, ast.Constant) and isinstance(node.value, int): return Fraction(node.value)
    if isinstance(node, ast.Name): return env[node.id]
    if isinstance(node, ast.BinOp) and type(node.op) in OPS: return OPS[type(node.op)](ev(node.left, env), ev(node.right, env))
    if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow):
        e = ev(node.right, env); assert e.denominator == 1; return ev(node.left, env) ** int(e)
    if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.USub): return -ev(node.operand, env)
    if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.UAdd): return ev(node.operand, env)
    raise ValueError('unsupported expression')

def value(txt, env):
    if not re.fullmatch(r'[0-9a-z_*/+\-() ^]+', txt): raise ValueError('bad token ' + txt)
    return ev(ast.parse(txt.replace('^', '**'), mode='eval'), env)

def split_top(s):
    out, depth, cur = [], 0, ''
    for ch in s:
        if ch in '([': depth += 1
        if ch in ')]': depth -= 1
        if ch == ',' and depth == 0: out.append(cur); cur = ''
        else: cur += ch
    out.append(cur); return out

def matrices(body):
    res = []
    for mo in re.finditer(r'Matrix\((\d+), (\d+), \[', body):
        r, c = int(mo.group(1)), int(mo.group(2))
        i = mo.end(); depth = 1; j = i
        while depth:
            if body[j] == '[': depth += 1
            if body[j] == ']': depth -= 1
            j += 1
        rows = split_top(body[i:j-1])
        M = [split_top(row.strip()[1:-1]) for row in rows]
        assert len(M) == r and all(len(x) == c for x in M)
        res.append([[x.strip() for x in row] for row in M])
    return res

# specialisation for symbolic families (2x4x6): a11 = a21 = a32 = a42 = 1, a12 = a22 = a31 = a41 = 0.
# Then the denominators a11, a42 and a21*a32 - a22*a31 equal 1.
SPEC = {'a11': 1, 'a21': 1, 'a32': 1, 'a42': 1}
def env_for(body):
    names = set(re.findall(r'\ba\d\d\b', body))
    return {n: Fraction(SPEC.get(n, 0)) for n in names}

def check(path, m):
    t = open(path).read()
    body = t[t.index('Tensor:='):t.index('map(expand')]
    env = env_for(body)
    Ms = matrices(body)
    assert len(Ms) % 3 == 0
    triads = [tuple(Ms[3*i:3*i+3]) for i in range(len(Ms)//3)]
    coef = set(); T = []
    for (Ta, Sb, Uc) in triads:
        Ta = [[value(x, env) for x in row] for row in Ta]   # 2 x 4
        Sb = [[value(x, env) for x in row] for row in Sb]   # 4 x m
        Uc = [[value(x, env) for x in row] for row in Uc]   # m x 2
        for M in (Ta, Sb, Uc):
            for row in M: coef.update(row)
        T.append((Ta, Sb, Uc))
    ok = True
    for a in range(2):
        for b in range(4):
            for c in range(4):
                for d in range(m):
                    for i in range(2):
                        for j in range(m):
                            want = 1 if (b == c and a == i and d == j) else 0
                            got = sum(Ta[a][b] * Sb[c][d] * Uc[j][i] for Ta, Sb, Uc in T)
                            if got != want: ok = False
    return len(T), ok, sorted(coef), sorted(env.items()) if env else []

if __name__ == '__main__':
    d = sys.argv[1]
    for m in map(int, sys.argv[2:]):
        n, ok, coef, env = check(f'{d}/2x4x{m}_tensor.mpl', m)
        print(f'<2,4,{m}>: {n} products, identity exact: {ok}, coefficients {[str(c) for c in coef]}',
              ('specialised ' + ', '.join(f'{k}={v}' for k, v in env if v)) if env else '')

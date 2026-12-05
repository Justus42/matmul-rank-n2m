"""Data of system (A*) and the vectors w_t, wbar_t of (S) (Fable, fallA-antwort par. 3 and 6).

Data format (JSON, field elements as integers = bit patterns of GF(2^k) w.r.t. gf.PRIM[k]):
  {"k": k,
   "omega": [{"a": [a1, a2], "b": [b0, b1, b2]}, ...],          # a = (1, a1, a2), h = (a x b)^[2]
   "Y":     [{"a": [a1, a2], "b0": b0, "g": [..3..], "h": [..3..]}, ...]}  # g, h orthogonal to a^[2]

Vector layout: a tensor x (x) y (x) z in F^3 (x) F^3 (x) F^3 sits at index 9*i + 3*j + l.
w_t in V^4 = F^108, blocks (00), (01), (10), (11); wbar_t = (w00 + w11, w01, w10) in F^81.
"""
import numpy as np


def tensor3(F, x, y, z):
    x = F.arr(x); y = F.arr(y); z = F.arr(z)
    xy = F.MT[x[:, None], y[None, :]].reshape(9)
    return F.MT[xy[:, None], z[None, :]].reshape(27)


def cross(F, a, b):
    """a x b in characteristic 2 (signs irrelevant)."""
    M = F.MT
    return [M[a[1], b[2]] ^ M[a[2], b[1]],
            M[a[2], b[0]] ^ M[a[0], b[2]],
            M[a[0], b[1]] ^ M[a[1], b[0]]]


def frob(F, x):
    return [int(F.SQ[v]) for v in x]


def omega_vectors(F, a12, b):
    a = [1, a12[0], a12[1]]
    h = frob(F, cross(F, a, b))
    ab = tensor3(F, a, b, h); aa = tensor3(F, a, a, h)
    bb = tensor3(F, b, b, h); ba = tensor3(F, b, a, h)
    w = np.concatenate([ab, aa, bb, ba])
    wbar = np.concatenate([ab ^ ba, aa, bb])
    return w, wbar


def y_vectors(F, a12, b0, g, h):
    a = [1, a12[0], a12[1]]
    y = tensor3(F, a, a, g); x = tensor3(F, a, a, h)
    by = F.MT[b0, y]; bx = F.MT[b0, x]
    w = np.concatenate([y, x, by, bx])
    wbar = np.concatenate([y ^ bx, x, by])
    return w, wbar


def all_vectors(F, data):
    W, Wb = [], []
    for o in data["omega"]:
        w, wb = omega_vectors(F, o["a"], o["b"]); W.append(w); Wb.append(wb)
    for t in data["Y"]:
        w, wb = y_vectors(F, t["a"], t["b0"], t["g"], t["h"]); W.append(w); Wb.append(wb)
    return np.array(W, dtype=F.dt).reshape(-1, 108), np.array(Wb, dtype=F.dt).reshape(-1, 81)


def ua_basis(F, a12):
    """Basis of (a^[2])^perp for a = (1, a1, a2): u0 = a1^2 u1 + a2^2 u2 (char 2)."""
    s1, s2 = int(F.SQ[a12[0]]), int(F.SQ[a12[1]])
    return [[s1, 1, 0], [s2, 0, 1]]


def orth_ok(F, a12, v):
    a = [1, a12[0], a12[1]]
    s = 0
    for ai, vi in zip(a, v):
        s ^= int(F.MT[F.SQ[ai], vi])
    return s == 0


def cubic_rank(F, data):
    """Rank of the evaluation of the ten cubic monomials at n_omega = a x b."""
    rows = []
    for o in data["omega"]:
        n = cross(F, [1] + list(o["a"]), o["b"])
        mons = []
        for i in range(3):
            for j in range(i, 3):
                for l in range(j, 3):
                    mons.append(int(F.MT[F.MT[n[i], n[j]], n[l]]))
        rows.append(mons)
    return F.rank(np.array(rows, dtype=F.dt)) if rows else 0

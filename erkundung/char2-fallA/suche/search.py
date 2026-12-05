"""Local search for data of (A*) over GF(2^k).

Score s = rank(w_t) - rank(wbar_t) = dim(W meet D), D the 27-dim target space (C42, (12)).
s = 27 with 44 summands is exactly (S) (rank 44 forced by Yang's bound, see C42 5.2; checked anyway).

Move: remove one summand t, compute exactly (by enumeration over the field) the replacements
that raise s by one relative to the remaining 43, i.e. wbar in span(other wbar) and
w not in span(other w); choose one at random. For a Y slot this is exact: for every (a, b0)
the condition is linear in (h, g). For an Omega slot all (a, b) are enumerated if q^5 <= omega_limit,
otherwise a random sample of that size. If no such replacement exists and t does not contribute,
t is replaced by a random summand with probability p_rand (plateau move).
"""
import argparse
import json
import time
import numpy as np
from gf import GF


class Search:
    def __init__(self, k, nO, nY, seed, omega_limit=1 << 15, p_rand=0.3, cubic=False):
        self.cubic = cubic
        self.F = F = GF(k)
        self.q = F.q
        self.nO, self.nY = nO, nY
        self.rng = np.random.default_rng(seed)
        self.omega_limit = omega_limit
        self.p_rand = p_rand
        q = self.q
        # all affine points a = (1, a1, a2) and the 27x2 matrices u -> a(x)a(x)u on (a^[2])^perp
        A1, A2 = np.meshgrid(np.arange(q), np.arange(q), indexing="ij")
        self.pts = np.stack([A1.ravel(), A2.ravel()], 1).astype(F.dt)
        P = self.pts.shape[0]
        a = np.concatenate([np.ones((P, 1), F.dt), self.pts], 1)
        aa = F.MT[a[:, :, None], a[:, None, :]].reshape(P, 9)
        U = np.zeros((P, 2, 3), F.dt)
        U[:, 0, 0] = F.SQ[self.pts[:, 0]]; U[:, 0, 1] = 1
        U[:, 1, 0] = F.SQ[self.pts[:, 1]]; U[:, 1, 2] = 1
        self.U = U
        self.AA = F.MT[aa[:, :, None, None], U.transpose(0, 2, 1)[:, None, :, :]].reshape(P, 27, 2)

    # ---------------------------------------------------------------- vectors
    def y_vec(self, p, b0, hc, gc):
        """p: point index, hc, gc: coordinates in the basis U[p]."""
        F = self.F
        A = self.AA[p]
        x = F.matmul(A, np.array(hc, F.dt)[:, None])[:, 0]
        y = F.matmul(A, np.array(gc, F.dt)[:, None])[:, 0]
        bx, by = F.MT[b0, x], F.MT[b0, y]
        return np.concatenate([y, x, by, bx]), np.concatenate([y ^ bx, x, by])

    def omega_batch(self, a12, b):
        """a12: (B,2), b: (B,3) -> w (B,108), wbar (B,81), n (B,3)."""
        F = self.F; M = F.MT
        B = a12.shape[0]
        a = np.concatenate([np.ones((B, 1), F.dt), a12], 1)
        n = np.stack([M[a[:, 1], b[:, 2]] ^ M[a[:, 2], b[:, 1]],
                      M[a[:, 2], b[:, 0]] ^ M[a[:, 0], b[:, 2]],
                      M[a[:, 0], b[:, 1]] ^ M[a[:, 1], b[:, 0]]], 1)
        h = F.SQ[n]

        def t3(x, y):
            xy = M[x[:, :, None], y[:, None, :]].reshape(B, 9)
            return M[xy[:, :, None], h[:, None, :]].reshape(B, 27)
        ab, aa, bb, ba = t3(a, b), t3(a, a), t3(b, b), t3(b, a)
        return np.concatenate([ab, aa, bb, ba], 1), np.concatenate([ab ^ ba, aa, bb], 1), n

    def random_omega(self):
        q = self.q
        while True:
            a12 = self.rng.integers(0, q, (1, 2)).astype(self.F.dt)
            b = self.rng.integers(0, q, (1, 3)).astype(self.F.dt)
            w, wb, n = self.omega_batch(a12, b)
            if n.any():
                return ("O", a12[0].tolist(), b[0].tolist()), w[0], wb[0]

    def random_y(self):
        q = self.q
        p = int(self.rng.integers(0, len(self.pts)))
        b0 = int(self.rng.integers(0, q))
        hc = self.rng.integers(0, q, 2).tolist(); gc = self.rng.integers(0, q, 2).tolist()
        w, wb = self.y_vec(p, b0, hc, gc)
        return ("Y", p, b0, hc, gc), w, wb

    def cubics(self, n):
        """(B,3) -> (B,10) values of the ten cubic monomials."""
        M = self.F.MT
        cols = []
        for i in range(3):
            for j in range(i, 3):
                for l in range(j, 3):
                    cols.append(M[M[n[:, i], n[:, j]], n[:, l]])
        return np.stack(cols, 1)

    def n_of(self, d):
        F = self.F; M = F.MT
        a = [1] + [int(x) for x in d[1]]; b = [int(x) for x in d[2]]
        return np.array([[M[a[1], b[2]] ^ M[a[2], b[1]], M[a[2], b[0]] ^ M[a[0], b[2]],
                          M[a[0], b[1]] ^ M[a[1], b[0]]]], F.dt)

    def cubic_check_row(self, t):
        """Parity row c with c.mon(n) != 0 iff n keeps the cubic rank 10 together with the other omegas."""
        others = [self.cubics(self.n_of(d))[0] for i, d in enumerate(self.par) if d[0] == "O" and i != t]
        H = self.F.parity_check(np.array(others, self.F.dt), 10)
        return H

    def init_state(self):
        self.par, W, Wb = [], [], []
        for i in range(self.nO + self.nY):
            while True:
                d, w, wb = self.random_omega() if i < self.nO else self.random_y()
                if i >= self.nO or not self.cubic:
                    break
                mons = np.array([self.cubics(self.n_of(dd))[0] for dd in self.par] + [self.cubics(self.n_of(d))[0]], self.F.dt)
                if self.F.rank(mons) == len(mons):
                    break
            self.par.append(d); W.append(w); Wb.append(wb)
        self.W = np.array(W, self.F.dt); self.Wb = np.array(Wb, self.F.dt)

    def score(self):
        r1, r2 = self.F.rank(self.W), self.F.rank(self.Wb)
        return r1 - r2, r1, r2

    # ---------------------------------------------------------------- candidates
    def y_gains(self, HS, HW):
        F = self.F; M = F.MT; q = self.q
        r = HS.shape[0]
        P = self.AA.shape[0]
        Pm = []
        for blk in range(3):
            H = HS[:, 27 * blk:27 * blk + 27]
            out = np.zeros((P, r, 2), F.dt)
            for c in range(27):
                out ^= M[H[:, c][None, :, None], self.AA[:, c, :][:, None, :]]
            Pm.append(out)
        P1, P2, P3 = Pm
        b0 = np.arange(q, dtype=F.dt)[None, :, None, None]
        Mx = np.concatenate([M[b0, P1[:, None]] ^ P2[:, None], P1[:, None] ^ M[b0, P3[:, None]]], 3)  # (P,q,r,4)
        sing = np.ones((P, q), bool)
        for _ in range(2):
            R = self.rng.integers(0, q, (4, r)).astype(F.dt)
            RM = np.zeros((P, q, 4, 4), F.dt)
            for j in range(r):
                RM ^= M[R[:, j][None, None, :, None], Mx[:, :, j, :][:, :, None, :]]
            sing &= (F.det4(RM) == 0)
        gains = []
        for p, bb in zip(*np.nonzero(sing)):
            K = F.nullspace(Mx[p, bb])
            if K.shape[0] == 0:
                continue
            # vectors w for kernel basis
            ws = []
            for v in K:
                w, wb = self.y_vec(p, int(bb), v[:2].tolist(), v[2:].tolist())
                ws.append(w)
            ws = np.array(ws, F.dt)
            img = F.matmul(HW, ws.T)  # (rW, dimK)
            if img.any():
                gains.append((int(p), int(bb), K, img))
        return gains

    def pick_y_gain(self, g):
        F = self.F; q = self.q
        p, bb, K, img = g
        while True:
            c = self.rng.integers(0, q, K.shape[0]).astype(F.dt)
            if F.matmul(img, c[:, None]).any():
                v = F.matmul(c[None, :], K)[0]
                w, wb = self.y_vec(p, bb, v[:2].tolist(), v[2:].tolist())
                return ("Y", p, bb, v[:2].tolist(), v[2:].tolist()), w, wb

    def omega_gains(self, HS, HW):
        F = self.F; M = F.MT; q = self.q
        if q ** 5 <= self.omega_limit:
            g = np.stack(np.meshgrid(*[np.arange(q)] * 5, indexing="ij"), -1).reshape(-1, 5).astype(F.dt)
        else:
            g = self.rng.integers(0, q, (self.omega_limit, 5)).astype(F.dt)
        gains = []
        for s0 in range(0, len(g), 1 << 15):
            gg = g[s0:s0 + (1 << 15)]
            w, wb, n = self.omega_batch(gg[:, :2], gg[:, 2:])
            keep = n.any(1)
            if self.cubic:
                Hc = self._Hc
                acc = np.zeros((len(gg), Hc.shape[0]), F.dt)
                mons = self.cubics(n)
                for c in range(10):
                    acc ^= M[mons[:, c][:, None], Hc[:, c][None, :]]
                keep &= acc.any(1)
            # progressive filter on rows of HS
            idx = np.nonzero(keep)[0]
            for r0 in range(0, HS.shape[0], 4):
                if idx.size == 0:
                    break
                H = HS[r0:r0 + 4]
                acc = np.zeros((idx.size, H.shape[0]), F.dt)
                sub = wb[idx]
                for c in range(81):
                    acc ^= M[sub[:, c][:, None], H[:, c][None, :]]
                idx = idx[~acc.any(1)]
            for i in idx:
                if F.matmul(HW, w[i][:, None]).any():
                    gains.append((gg[i, :2].tolist(), gg[i, 2:].tolist(), w[i], wb[i]))
        return gains

    # ---------------------------------------------------------------- move
    def move(self, t, s):
        F = self.F
        mask = np.ones(len(self.par), bool); mask[t] = False
        Wp, Sp = self.W[mask], self.Wb[mask]
        HW = F.parity_check(Wp, 108); HS = F.parity_check(Sp, 81)
        sp = (108 - HW.shape[0]) - (81 - HS.shape[0])
        if self.par[t][0] == "Y":
            gains = self.y_gains(HS, HW)
            if gains:
                d, w, wb = self.pick_y_gain(gains[self.rng.integers(len(gains))])
                self.set(t, d, w, wb)
                return sp + 1, len(gains)
        else:
            if self.cubic:
                self._Hc = self.cubic_check_row(t)
            gains = self.omega_gains(HS, HW)
            if gains:
                a12, b, w, wb = gains[self.rng.integers(len(gains))]
                self.set(t, ("O", a12, b), w, wb)
                return sp + 1, len(gains)
        if sp == s and self.rng.random() < self.p_rand:
            if self.par[t][0] == "O":
                while True:
                    d, w, wb = self.random_omega()
                    if not self.cubic:
                        break
                    if F.matmul(self._Hc, self.cubics(self.n_of(d)).T).any():
                        break
            else:
                d, w, wb = self.random_y()
            self.set(t, d, w, wb)
            return None, 0
        return s, 0

    def set(self, t, d, w, wb):
        self.par[t] = d; self.W[t] = w; self.Wb[t] = wb

    def export(self):
        """Data of (A*) in the JSON format of system.py."""
        F = self.F
        out = {"k": F.k, "omega": [], "Y": []}
        for d in self.par:
            if d[0] == "O":
                out["omega"].append({"a": [int(x) for x in d[1]], "b": [int(x) for x in d[2]]})
            else:
                _, p, b0, hc, gc = d
                U = self.U[p]
                h = F.matmul(np.array([hc], F.dt), U)[0]; g = F.matmul(np.array([gc], F.dt), U)[0]
                out["Y"].append({"a": [int(x) for x in self.pts[p]], "b0": int(b0),
                                 "h": [int(x) for x in h], "g": [int(x) for x in g]})
        return out


def run(args):
    S = Search(args.k, args.nO, args.nY, args.seed, args.omega_limit, args.p_rand, args.cubic)
    t0 = time.time()
    target = 27 if args.nO else 17
    best = (-1,)
    restarts = 0
    log = open(args.log, "a") if args.log else None

    def emit(msg):
        msg = f"[{time.time()-t0:7.1f}s k={args.k} seed={args.seed}] {msg}"
        print(msg, flush=True)
        if log:
            log.write(msg + "\n"); log.flush()

    while time.time() - t0 < args.seconds:
        S.init_state()
        s, r1, r2 = S.score()
        last_imp = 0
        it = 0
        while time.time() - t0 < args.seconds and it - last_imp < args.patience:
            it += 1
            t = int(S.rng.integers(S.nO if args.freeze_omega else 0, len(S.par)))
            res, ng = S.move(t, s)
            if res is None or it % 50 == 0:
                s, r1, r2 = S.score()
            else:
                if res != s:
                    s2, r1, r2 = S.score()
                    assert s2 == res, (s2, res)
                s = res if res is not None else s
            if s > best[0]:
                best = (s, r1, r2, restarts, it)
                last_imp = it
                emit(f"restart {restarts} iter {it}: s={s} rank_w={r1} rank_wbar={r2}")
                if args.out:
                    json.dump(S.export(), open(args.out, "w"))
            if s >= target:
                emit("TARGET REACHED")
                if args.out:
                    json.dump(S.export(), open(args.out, "w"))
                return best
        restarts += 1
    emit(f"end: best s={best[0]} rank_w={best[1]} rank_wbar={best[2]} restarts={restarts}")
    return best


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--k", type=int, default=3)
    ap.add_argument("--nO", type=int, default=10)
    ap.add_argument("--nY", type=int, default=34)
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--seconds", type=float, default=60)
    ap.add_argument("--patience", type=int, default=3000)
    ap.add_argument("--omega_limit", type=int, default=1 << 15)
    ap.add_argument("--p_rand", type=float, default=0.3)
    ap.add_argument("--cubic", action="store_true", help="keep the cubic rank of the n_omega at 10 (necessary for (S))")
    ap.add_argument("--freeze_omega", action="store_true", help="choose Omega data once per restart (with --cubic: cubic rank 10), then move only Y summands")
    ap.add_argument("--out", default=None)
    ap.add_argument("--log", default=None)
    run(ap.parse_args())

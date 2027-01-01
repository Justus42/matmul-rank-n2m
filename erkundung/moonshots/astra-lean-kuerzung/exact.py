"""Last one-frame extensions. Solve the path equations in the actual quotient."""
from itertools import product
from active import insert, label, red, sums, tensor, xor


def exact(T, c, t, K, pos, labs):
    groups = {}
    for i, frame in enumerate(T):
        for d, p in enumerate(frame):
            groups[d,p] = groups.get((d,p), 0) ^ ((d+1) << (2*i))
    choices = [(c+1) << (2*i) for i, frame in enumerate(T) if frame[c] == t[c]]
    for coeff in product(range(2), repeat=len(choices)):
        B = {}
        for v in groups.values():
            insert(B, v)
        insert(B, ((c+1) << 24) ^ xor(v*b for v,b in zip(choices, coeff)))
        assert len(B) == 11
        basis = [1 << i for i in range(26) if i not in B]
        pure = [{}, {}, {}]
        Q = {}
        for i, frame in enumerate(T + (t,)):
            for d, p in enumerate(frame):
                v = tensor(p, red(B, (d+1) << (2*i)))
                insert(pure[d], v)
                insert(Q, v)
        for i, frame in enumerate(T + (t,)):
            insert(Q, tensor(frame[1], red(B, 1 << (2*i))))
        if len(Q) != 40:
            yield -1
            continue
        # Columns: all 7x2x15 scalar inputs. Output is the concatenation of
        # pure path tests (including K) and the five corrected cross classes.
        constraints = {}
        images = {}
        for j, b, v in product(range(7), (0,1), basis):
            test = 0
            bits = (1-b, b, 1)
            for d in range(3):
                w = red(pure[d], tensor(pos[j][d], v*bits[d]))
                for i, l in enumerate(labs):
                    if (i == j) ^ (j < 2 and bool(l >> j & 1)):
                        test ^= w << (192*(10*d+i))
                if j < 2:
                    for l in (1,2,3):
                        if not label(K[d], l) and l >> j & 1:
                            test ^= w << (192*(10*d+6+l))
            e = red(Q, tensor(pos[j][1], v))
            out = [e if i == j or (j < 2 and labs[i] >> j & 1) else 0
                   for i in range(2,7)]
            while test:
                h = test.bit_length()
                if h not in constraints:
                    constraints[h] = test, out
                    break
                x, y = constraints[h]
                test ^= x
                out = [a ^ b0 for a,b0 in zip(out,y)]
            else:
                for a in out:
                    insert(images, a)
        yield len(images)

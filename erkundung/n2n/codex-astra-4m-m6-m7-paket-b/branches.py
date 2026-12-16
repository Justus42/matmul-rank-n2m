"""Enumerate package B with and without the conditional hull bound."""
from pathlib import Path
import runpy

op = runpy.run_path(str(Path(__file__).resolve().parents[1] /
                        'opus-vorsortierung-4m-m6-m7/vorsortierung.py'))
original = op['e_bound']


def bound(m, profile, q, gamma, dim):
    return original(m, profile, q, gamma, 1)


def states(m):
    for row, _, _, result in op['run'](m, True):
        profile = row['P']
        if not (profile[3] or profile[4] == 2):
            continue
        for state, status, _, branches in result['states']:
            if state[0] == 1 and status == 'open':
                yield (profile, state[1]), set(branches)


def reason(m, profile, gamma, branch):
    rho, length, _, _, s = profile
    q, t, dim = branch
    if s == 2:
        return "FR" if dim == 1 else "Return"
    if q == length or (gamma and length - q < 2):
        return "CS"
    if q == rho and length - rho == 2*t:
        return "SPEC"
    if not gamma and dim == 1 and q == rho == m-2:
        return "GL"
    if m == 6 and length <= 6:
        if dim == 1 and gamma:
            return "V"
        if gamma and length - q == 2:
            return "Diagonal"
        if dim == 1 and length == 5:
            return "Roots"
        if length == 4 or (length == 5 and not s):
            return "Roots"
        if q == 3:
            return "Container"
        return "open"
    if length == 7:
        return "Block"
    if m == 7 and length == 8:
        if gamma and dim == 1:
            return "V"
        if not s or gamma or q == 4 or dim == 1:
            return "Fibre"
    return "open"


for m in (6, 7):
    env = op['delta1_branch'].__globals__
    env['e_bound'] = original
    base = dict(states(m))
    assert len(base) == 29
    env['e_bound'] = bound
    wide = dict(states(m))
    assert base.keys() <= wide.keys()
    count = extra = 0
    print(f"m={m}  profile gamma  (q,t,dimS)=argument  (+ restored)")
    for (profile, gamma), old in base.items():
        branches = wide[profile, gamma]
        assert old <= branches
        extra += len(branches - old)
        tags = {b: reason(m, profile, gamma, b) for b in sorted(branches)}
        count += 'open' in tags.values()
        print(profile, gamma, *[f"{'+' if b not in old else ''}{b}={tag}"
                               for b, tag in tags.items()])
    print(f"states={len(base)} restored branches={extra} open={count}")

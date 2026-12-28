"""Aggregate SUMMARY lines from one or more brent_u1 shard outputs."""
import sys
from collections import defaultdict

def main():
    agg = defaultdict(int)
    ktype = None
    target = None
    other_lines = []
    for path in sys.argv[1:]:
        for line in open(path):
            line = line.strip()
            if not line:
                continue
            if line.startswith('SUMMARY '):
                for tok in line.split()[1:]:
                    k, v = tok.split('=')
                    if k == 'ktype':
                        assert ktype is None or ktype == int(v)
                        ktype = int(v)
                    elif k == 'target':
                        assert target is None or target == int(v)
                        target = int(v)
                    else:
                        agg[k] += int(v)
            else:
                other_lines.append(line)
    parts = [f'ktype={ktype}', f'target={target}']
    for k in ('models', 'flats', 'pruned', 'excl', 'noref', 'sup'):
        if k in agg:
            parts.append(f'{k}={agg[k]}')
    for k in sorted(agg):
        if k not in ('models', 'flats', 'pruned', 'excl', 'noref', 'sup'):
            parts.append(f'{k}={agg[k]}')
    parts.append(f'extra_lines={len(other_lines)}')
    print('AGG ' + ' '.join(parts))
    for l in other_lines[:20]:
        print('EXTRA ' + l)

if __name__ == '__main__':
    main()

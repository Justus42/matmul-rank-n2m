"""Check the weaker, separate-column condition on a concrete closure."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from scan import basis, remainder


def main():
    lines = Path(sys.argv[1]).read_text().splitlines()
    assert lines[0].startswith('INST 80 8226 2048 131072 2 3.1.36;6.2.6.48 ')
    caps = list(map(int,lines[1].split()[1:]))
    rows = [list(map(int,line.split())) for line in lines[4:4+int(lines[3])]]
    picks = [153,157,130,141,162,121,39,80,33,129,4,6]
    spans = [basis(rows[i][p] for i in picks) for p in range(1,8)]
    closure = [r for r in rows if all(not remainder(x,s) for x,s in zip(r[1:],spans))]
    assert len(basis(r[0] for r in closure)) == 19
    dims = list(map(len,spans))
    ranks = [len(basis(r[0] | (r[p] << 19) for r in closure)) for p in range(1,8)]
    cost = [d + int(n == 19) for d,n in zip(dims,ranks)]
    print('closure',len(closure),'dimensions',dims,'joined ranks',ranks,'cost',cost)
    assert all(c <= cap for c,cap in zip(cost,caps))
    assert sum(max(c-2,0) for c in cost) <= 25


if __name__ == '__main__':
    main()

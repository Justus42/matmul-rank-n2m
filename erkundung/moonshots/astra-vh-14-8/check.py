"""Reconcile search output with the generated instances and check controls."""
from collections import Counter
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import scan
import bridge


def controls():
    # A polynomial without its middle term does not generally vanish at omega.
    paths = [1, 1 << 54, 1 << 108]
    assert scan.rank4(paths) == 1
    assert scan.rank4([sum(paths)]) == 0
    assert scan.rank4([1, 2, 4, 8]) == 4
    print('F4 interpolation and scalar dependence OK')
    # Deliberately put the last zero row of the star on a constant instead.
    rows = scan.relations((2, 40))
    bad = rows[:3] + (1 << 12,)
    ranks = []
    for r in (rows, bad):
        ranks.append(len(scan.basis(bridge.image(x,32) for x in scan.lin.kernel(r,18))))
    assert ranks == [1, 2]
    print('star ranks original / corrupted', *ranks)


def collect(path, expected):
    result = {}
    for line in Path(path).read_text().splitlines():
        if not line.startswith('INST '):
            continue
        fields = line.split()
        i = int(fields[1])
        assert i not in result
        assert fields[3:7] == expected[i][0:4] and fields[2] == 'u'+expected[i][4]
        assert fields[7] == expected[i][5] and fields[9] == expected[i][6]
        result[i] = fields[-1]
    assert result.keys() == expected.keys()
    return result


def main(directory):
    controls()
    data = (directory/'instances').read_text().split('INST ')[1:]
    descriptors = {i:x.splitlines()[0].split() for i,x in enumerate(data,1)}
    result = collect(directory/'base',descriptors)
    assert set(result.values()) <= {'local','pair','full','PASS'}
    print(sorted(Counter((descriptors[i][4],v) for i,v in result.items()).items()))
    rest = sorted(i for i,v in result.items() if v == 'PASS')
    print('without shared key',rest)
    assert len(rest) == 6 and all(descriptors[i][4]=='2' and descriptors[i][6]=='19'
                                  for i in rest)
    (directory/'six').write_text(''.join('INST '+data[i-1] for i in rest))


if __name__ == '__main__':
    main(Path(sys.argv[1]))

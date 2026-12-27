# Re-analysis of the kappa0 = 13 candidates that stage_bc13.py (report
# opus-14-3-h6-u-null-gesaettigt-b) counts as "exactly one relation, K4 violated".
# Input: lines "K4FAIL <Tp> <L>" written by a copy of stage_bc13.py with one extra output line.
# For each candidate: per-colour point relations, total relations of B_in, K4 defect,
# groups violating the local K4 criterion (Lemma V of that report).
# usage: k13_reanalyse.py dump.txt [FALSIFY]
import ast, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from collections import Counter
from inactive import Inactive
def parse(line):
    body = line.split(' ', 1)[1]
    depth = 0
    for k, ch in enumerate(body):
        if ch in '[(':
            depth += 1
        elif ch in '])':
            depth -= 1
            if depth == 0:
                break
    return ast.literal_eval(body[:k + 1]), ast.literal_eval(body[k + 1:].strip())
def main():
    st = Counter(); n = 0
    for line in open(sys.argv[1]):
        if not line.startswith('K4FAIL'):
            continue
        Tp, L = parse(line); n += 1
        m = Inactive(Tp, L)
        per, rho, delta = m.relations()
        bad = m.local_k4_bad()
        st['candidates'] += 1
        st['rho_total=%d' % rho] += 1
        st['point_relations_in_one_colour=%d' % sum(per)] += 1
        st['cross_colour_relations=%d' % (rho - sum(per))] += 1
        st['delta=%d' % delta] += 1
        st['local_K4_violated=%s' % ('yes' if bad else 'no')] += 1
    if len(sys.argv) > 2 and sys.argv[2] == 'FALSIFY':
        # falsified claim: "every such candidate has a point relation in one colour"
        ok = st['point_relations_in_one_colour=0'] == 0
        print('claim "each candidate has a point relation in one colour":', 'not refuted' if ok else 'refuted (%d counterexamples)' % st['point_relations_in_one_colour=0'])
        return
    for k in sorted(st):
        print('%s %d' % (k, st[k]))
main()

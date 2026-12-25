import sys
from collections import Counter
m12=open(sys.argv[1]).read().splitlines();old=open(sys.argv[2]).read().splitlines();tab=open(sys.argv[3]).read().splitlines();raw=open(sys.argv[4]).read().splitlines();sym=open(sys.argv[5]).read().splitlines();rank1=open(sys.argv[6]).read().splitlines()
def key(l):return l.split(' | planes')[0]
oldkeys={l.split(' | u 3')[0] for l in old if 'best 45 pass 1' in l or 'survivors 1958' in l}
assert len(oldkeys)==12 and {key(l) for l in m12}==oldkeys
assert len(tab)==12 and {l[2:].split(' | classes')[0] for l in tab}==oldkeys
for l in tab:
    fields=l.split('|')[2].split();v={fields[i]:fields[i+1] for i in range(0,len(fields),2)}
    assert v['out']==v['rest'] and v['open']=='0' and v['leaf']=='0'
    if l.startswith('M 26 '):assert v['classes']=='1' and v['fable']=='1/1' and v['rest']=='1'
    else:assert v['classes']=='2358' and v['fable']=='1958/66259' and v['rest']=='11280'
assert len(raw)==24 and all(' good 0 ' in l for l in raw)
sr=[l for l in sym if l.startswith('sym ')]
assert len(sr)==30 and len({tuple(l.split()[1:3]) for l in sr})==30
assert len(rank1)==4 and all(' OUT ' in l and l.split(' OUT ')[1].split()[1]=='0' for l in rank1)
print('12 sigma=0 models; 67686 exact rest-pair exclusions')
print('24 sigma=1 B*=27 models; 30 sigma=1 B*=28 models via 5 representatives')
print('66/66 models; no remaining model under inputs')

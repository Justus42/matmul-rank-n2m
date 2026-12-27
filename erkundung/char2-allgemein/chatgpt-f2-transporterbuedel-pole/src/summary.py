import json,sys,collections,pathlib
D=pathlib.Path(sys.argv[1])
def rows(p):return list(map(json.loads,open(D/p)))
B=rows('bundle14-rest.jsonl');assert not B
Q=rows('qm-rest.jsonl')
print('Qm u1',len(Q),'rank R',dict(collections.Counter(x['l'] for x in Q)))
for u in (1,2,3):
    R=rows(f'diag-y{u}.jsonl');K=[x for x in R if x['Yresult'].get('keep')]
    cap=sum(x['Yresult']['cap'] for x in R)
    k=sum(len(x['Yresult']['keep']) for x in K)
    print('diagonal Y',u,'input',len(R),'models',len(K),'marks',k,'cap',cap,'Q',sorted(set(x['i'] for x in K)))
for nr in (14,20,23):
    R=rows(f'plane{nr}-rest.jsonl');K=[x for x in R if x.get('keep')]
    print('width2',nr,'patterns',len(R),'keep',len(K),'planes',sorted(set(tuple(x['B']) for x in K)))

import sys,json
mode=sys.argv[1]
if mode=='cost':
    with open(sys.argv[3],'w') as F,open(sys.argv[4],'w') as G:
        for l in open(sys.argv[2]):
            k=sum(map(len,json.loads(l)['P']))
            (F if k==2 else G).write(l)
else:
    a=open(sys.argv[2]).readlines();j=len(a)//2
    open(sys.argv[3],'w').writelines(a[:j]);open(sys.argv[4],'w').writelines(a[j:])

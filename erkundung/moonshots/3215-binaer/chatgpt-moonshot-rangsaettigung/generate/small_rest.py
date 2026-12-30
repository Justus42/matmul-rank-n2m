from integer import *
import json,re,ast
for l in open('smallgen.log'):
 if not l.startswith('REST'):continue
 f=l.split()[1];F=set(ast.literal_eval(l[l.index('('):l.index(')')+1]));T=[t for t in load(f)if t[0]in F];R=allrows(T,F,True);c,h=force_rows(T,F,R);print(f,tuple(sorted(F)),len(T),h,pins(T,F,R,c),flush=True)

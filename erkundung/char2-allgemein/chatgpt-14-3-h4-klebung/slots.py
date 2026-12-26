import json
with open('asym-slots.txt','w')as f,open('seven-slots.txt','w')as g:
 for a in map(json.loads,open('input/rest-qregister.jsonl')):
  if a[0]==9:
   for w,e in a[6]:print(*a[4],w,file=f)
  if a[:3]==[38,7,8] and len(a[4])==2:
   for m in a[6]:print(*a[4],m[0],file=g)

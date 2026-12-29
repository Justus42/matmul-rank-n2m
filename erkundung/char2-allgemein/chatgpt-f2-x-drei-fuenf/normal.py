def rank(a):
 b={}
 for x in a:
  while x:
   k=x.bit_length()-1
   if k in b:x^=b[k]
   else:b[k]=x;break
 return len(b)
def dot(a,b):return (a&b).bit_count()%2

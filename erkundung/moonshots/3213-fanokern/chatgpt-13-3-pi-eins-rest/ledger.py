from budget import *
for k in (10,9):
 rows=sorted({(j,b,tuple(r[i] for i in sorted(range(3),key=lambda q:bt[q])),tuple(sorted(bt)))
              for j,b,r,bt in numeric(k) if tuple(opts(bt,bt,16-k,1,True))})
 C=Counter()
 for j,b,r,bt in rows:
  d=sum(r)
  trans=bt==(6,7,11)
  if 10<=j<=12 and f(j)==d:
   how='gesaettigter Schnitt'
  elif k==9 and j==9:
   how='Viererquotient'
  elif k==9 and j==10:
   how='lebender Defekt: Dreierquotient; verlorener Defekt: Querkanal'
  elif k==9 and j in (12,13):
   how='komplementaerer oder ueberlappender Blocktest'
  elif k==10 and trans and j==13:
   how='komplementaerer Blocktest'
  elif k==10 and j==12 and b==1:
   how='zu wenige Punkte fuer Relation'
  elif k==10 and r in ((6,8,9),(7,7,9)):
   how='markierter Vortest'
  elif k==10 and r in ((7,8,8),(7,8,9)):
   how='OFFEN nur ohne gemeinsame Siebener/Achterrelation'
   print('OFFEN',k,(j,b,r,bt))
  else:
   raise AssertionError((k,j,b,r,bt))
  C[how]+=1
 print(k, len(rows),'kanonische Zeilen',sorted(C.items()))

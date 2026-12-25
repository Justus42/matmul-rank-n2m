# Prüfer H5 bei 14.3

Lesestand 11f6caaf8ce42d1a478f0ee0f4d7ddca76a0f6e0; Git-Blob-SHA der Lektüre in ref/repo-blobs.txt.
Keine Repo-Änderungen. Nur eigene Programme und Referenzen. Python 3, C++17, POSIX sh, sha256sum.

Voller Test: `PYTHONSAFEPATH=1 sh run.sh` (auch aus anderem Arbeitsverzeichnis).
Nachgelaufen mit taskset -c 0,1, aus /tmp, Laufzeit 69,334 s, Code 0.
Alle Textreferenzen, SHA-256 und Endregister werden am Ende verglichen.
Eine absichtlich falsche Negativbehauptung muss erkannt werden.

## Register

Punkte sind binäre Bitwerte 1..7; 0 bezeichnet Null. Farbe 0,1,2.
a=a0+2*a1+4*b, a2=a0 XOR a1.

- bin.jsonl: [Q,e,beta,w,quotienttypen,t,hexmaske,Kapazität,col].
  P=1, Q0=Q1=Q, Q2=0, u=0. e=(1,2,0) theta1; col=1 billig kollinear,
  col=0 voll; e=(2,2,0) theta2. Acht theta1-Zeilen.
- allcheap.jsonl: dieselbe Codierung, zusätzliche Hypothese keine volle
  Labelvergleichsrelation UND keine volle reine Punktrelation. Leer.
- nonbin-1.jsonl / nonbin-2.jsonl:
  [Q,beta,w,quotienttypen,t,gammaName,delta1,delta2,hMin,hMax,hexmaske,Kapazität].
  u=0, theta2, P=1.
- uone-bin.jsonl: [P,Qtripel,e,beta,w,quotienttypen,t,[],hexmaske,Kapazität].
  Vorfilter theta1 sowie Endregister theta2 und theta3.
- uone-nonbin.jsonl: gleiche Codierung, jedoch N statt []; N listet sämtliche
  Elemente des skalaren Keilraums, kodiert als s + 8*t0 + 64*t1, t2=t0 XOR t1.
- uone-theta1.jsonl: [P,Qtripel,e,beta,w,quotienttypen,t,hexmaske,Kapazität,col].
  Finaler theta1-Rest. col=-2: gleiche Kollisionspunkte; -1 voll; 0..2
  billige Kollision in der jeweiligen Farbe. Nur -2 bleibt.

Maskenbits sind nach `makekeys(e)` in intersect.py nummeriert: lexikografisch
p,q aus 1..7, p≠q, dann a=1..7. Nur Schlüssel mit nicht genau einer
Nichtnullfarbe werden indiziert. Die Maske bezeichnet eine notwendige
Obermenge möglicher aktiver Produkte, kein tatsächlich realisiertes Verfahren.

Rohquotienttypen sind 0/0, 1/0, 0/1, 1/1, 1/2 bei zwei Labels, 0 oder 1
bei einem Label. Kein Quotiententest ersetzt den gemeinsamen Brent-Lift.
Die Zwischenregister masks-0/1.jsonl und cheap*-masks.txt werden beim Test
neu erstellt; ihre SHA-256 sind beigefügt. Die Endregister werden sowohl
per Hash als auch byteweise geprüft.

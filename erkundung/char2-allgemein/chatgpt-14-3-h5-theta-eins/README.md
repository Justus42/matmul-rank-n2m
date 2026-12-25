# Prüfer H5 bei θ=1

Lesestand ea33f35bc04ac2fea6b8da987d65c5cacd6d337c.
Nur eigene Programme und vorherige eigene Register; keine Kopie eines
Repo-Berichts. Git-Blob-SHA siehe ref/repo-blobs.txt.

Lauf: PYTHONSAFEPATH=1 sh run.sh (auch aus anderem Arbeitsverzeichnis).
Benötigt Python 3 (Standardbibliothek), C++17, POSIX sh, sha256sum.
Voller Lauf auf zwei CPU-Kernen: 12,455 s, Rückgabecode 0.
Die Eingaberegister werden via SHA-256, alle Ausgaben per cmp verglichen.
closure false muss mit Code 7 scheitern, danach endet run.sh mit Code 0.

Maskendaten wie H5: geordnete Punkte (p,q,p XOR q) mit p,q in 1..7
und p≠q, Defekt a=a0+2*a1+4*b, a2=a0 XOR a1. Bitindices lexikographisch
(p,q,a) für alle a=1..7, ausgenommen a mit genau einer Nichtnullfarbe.
Restlisten der Programme eq.py, local.py, foreign.py stehen in ref/
rest-eq.jsonl, rest-local.jsonl bzw. rest-foreign.jsonl. Letztere ist das
Endregister. Schema [P,Qtripel,e,beta,w,quotienttypen,t,hexmaske,Kapazität,col].
col=-2 bedeutet gleicher Kollisionspunkt.
surviving-original-indices.txt gibt die nullbasierten Zeilennummern der
ursprünglichen uone-theta1.jsonl mit mindestens einer überlebenden Maske an.
Masken sind notwendige Einschränkungen, keine Faktorlisten.

closure.cpp: 730541 geordnete Familien (L1,...,L7) von Unterräumen F2^3
mit SUM dim Lp=5. Auch Familien mit Rang J<5 werden bearbeitet.
Der Normalenrang wird nach der gegenseitigen Sättigung über allen tatsächlich
gemeinsamen (p,r,alpha)-Richtungen gerechnet. Zwei Gegenproben: einseitiger,
zu großzügiger Test, und eine Familie von sechs statt fünf Richtungen.

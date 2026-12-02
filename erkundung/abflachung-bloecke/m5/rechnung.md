Außerhalb der Stufen, ungeprüft, kein Status.

# Bahnsuchen und Struktur über dem Zweierkörper

## 1. Endliche Suchen

**bewiesen in Prosa · Suchkriterium.** Eine Bahn bezeichnet ein geordnetes Tupel der Paare $(P_u,Q_u)$ modulo der beiden allgemeinen linearen Gruppen. Die Reihenfolge der Blockindizes bleibt erhalten. Pro $t$ werden zuerst die homogenen Gleichungen der fremden Blöcke gelöst. Auf diesem Lösungsraum muss der eigene $2\times 2$-Block eine invertierbare Matrix annehmen. Die Determinante ist quadratisch. Es genügt, ihre Werte auf den Erzeugern des Bildes sowie auf den Summen je zweier Erzeuger zu testen. Eine invertierbare Eigenmatrix $M_t$ lässt sich durch $A_t\gets A_t M_t^{-1}$ auf die Identität normieren. Jede Teilsequenz einer verträglichen Folge bleibt verträglich. Daher verwirft die Suche einen unverträglichen Anfang mitsamt allen Fortsetzungen. Die Stabilisatoren, die Erzeugung der Fortsetzungsbahnen und der Determinantentest stammen aus [blocksuche.py](../blocksuche.py) und sind im [vorigen Bericht](../antwort.md#suche-nach-einem-zusätzlichen-rang-zwei-block) beschrieben.

**bewiesen in Prosa · Ergebnisse.** In jeder Zelle steht die Anzahl verträglicher Bahnen geteilt durch die Anzahl der getesteten Bahnen. Beide Zielstufen sind vollständig. Der Zeuge auf der vorherigen Stufe wurde jeweils mit allen Blockprodukten kontrolliert. Über $\mathbb F_3$ mit $m=5$ gibt es damit höchstens fünf Blöcke, über $\mathbb F_2$ mit $m=6$ höchstens sechs.

| $(m,q)$ | $\ell=1$ | $\ell=2$ | $\ell=3$ | $\ell=4$ | $\ell=5$ | $\ell=6$ | $\ell=7$ |
|---|---:|---:|---:|---:|---:|---:|---:|
| $(5,3)$ | 1/1 | 3/6 | 25/90 | 437/4166 | 390/834150 | 0/2626260 | – |
| $(6,2)$ | 1/1 | 3/6 | 31/96 | 1047/5321 | 55455/994156 | 74490/191239650 | 0/339450930 |

**bewiesen in Prosa · Ausführung.** [suchlauf.py](suchlauf.py) ruft die unveränderte Funktion `search` aus `blocksuche.py` mit den neuen Parametern auf. Der [Lauf für $m=5$ über $\mathbb F_3$](suche_m5_f3.txt) endete nach 153,20 Sekunden. Der [direkte Lauf für $m=6$ über $\mathbb F_2$](suche_m6_f2.txt) wurde nach erfolgreichem Abschluss der [beschleunigten Suche](suche_m6_f2_binaer.txt) bei 508,16 Sekunden per Signal beendet. Die Ausgabe des ursprünglichen Signalbehandlers meldet dies als „Zeitgrenze auf Stufe 6“. Dieser direkte Lauf lieferte die Stufen 1 bis 5 vollständig und die ersten 9.005.422 Kandidaten der Stufe 6. Davon waren 6.396 verträglich. Die zeitliche Obergrenze von 30 Minuten wurde eingehalten.

**bewiesen in Prosa · binärer Stapeltest.** [binaersuche.py](binaersuche.py) verwendet dieselben Bahnen, Stabilisatoren, Gleichungszeilen und Zeugenprüfungen wie `blocksuche.py`. [binaertest.c](binaertest.c) kodiert die höchstens 18 Koeffizienten einer Gleichungszeile als Bits und führt binäre Zeilenaddition mit XOR aus. Für jeden verträglichen Anfang und jeden möglichen Eigenblock reduziert der Test nach den jeweils fremden Gleichungen im Anfang. Der so definierte lineare Rest einer Zeile ist die XOR-Summe der Reste ihrer gesetzten Einheitsbits. Die beiden Tabellen speichern diese Summen für je neun Bits. Beim neuen Eigenblock genügen die Reste seiner vier Zeilen modulo aller alten Blöcke. Bei einem alten Eigenblock wird zusätzlich modulo der vier reduzierten Zeilen des neuen Blocks eliminiert. Die vier Restzeilen werden spaltenweise als $2\times2$-Matrizen gelesen. Der Test prüft deren Determinanten und die Determinanten ihrer paarweisen Summen. Das ist derselbe Bildtest wie im Original, mit wiederverwendeter Elimination. Für $m=5$ über $\mathbb F_2$ wurden alle Flags des Stapeltests einzeln mit `Solver.compatible` verglichen. Für $m=6$ stimmen die vollständigen Stufen 1 bis 5 des direkten Laufs mit dem Stapeltest überein. Der [Vergleichslauf](suche_m6_f2_vergleich.txt) vergleicht außerdem den ersten und jeden 1.024. Kandidaten je Stufe einzeln mit dem Originaltest.

## 2. Die 240 Bahnen bei fünf Spalten über dem Zweierkörper

**bewiesen in Prosa · Rang und Graph.** Die erneute Suche liefert dieselben 240 geordneten Bahnen. Für einen festen Vertreter und feste Ebenenbasen hat jeder Block $t$ genau eine Matrix $C_t$, die alle fremden Nullen und einen invertierbaren Eigenblock erfüllt. Sie hat stets Rang zwei. Die fünf $P_u$ sind paarweise verschieden. Der Graph mit $t\to u$ für $t\ne u$ und $n_u(k_t)\ne0$ hat bis auf Umnummerierung stets die Pfeile
$$
1\leftrightarrow2,\qquad3\leftrightarrow4,\qquad 5\to1,\qquad5\to3 .
$$
Die ersten vier Spalten von $(n_u(k_t))$ bilden die beiden $2\times2$-Blöcke aus Einsen und haben zusammen Rang zwei. Die fünfte Spalte erhöht wegen der Eins in Zeile 5 den Rang auf drei. Die Aussagen über die Matrizen $C_t$ folgen aus der Aufzählung aller Elemente des Lösungskerns der fremden Gleichungen. Für jedes Element prüft das Skript den Eigenblock, den Rang und bei Rang zwei die Kerngerade. [Skript](struktur_f2.py) · [Daten](struktur_f2.tsv)

**bewiesen in Prosa · Lage der $W_u$.** Ohne Reihenfolge der Blockindizes gibt es genau drei Typen der Paare $(P_u,W_u)$. Die Tabelle verwendet die obige Nummerierung des Graphen. Ein Paar oder Tripel in der Tabelle bezeichnet den Schnitt der zugehörigen $W_u$. Alle anderen Paarschnitte haben Dimension eins, alle anderen Dreierschnitte Dimension null. Alle Vierer- und Fünferschnitte sind null. Damit läge im Quotienten längs einer gemeinsamen Geraden höchstens eine Teilfamilie aus drei dieser Blöcke.

| Geordnete Bahnen | Paare mit Schnittdimension 2 | Tripel mit Schnittdimension 1 |
|---:|---|---|
| 60 | 13, 14, 23, 25, 45 | 123, 134, 145, 235, 245 |
| 120 | 13, 14, 23, 25 | 123, 134, 235 |
| 60 | 13, 14, 23 | 123, 134 |

**bewiesen in Prosa · Koordinaten und Typentest.** Das folgende sind Koordinatenvertreter in derselben Nummerierung. Eine Hexzahl bezeichnet einen Binärvektor, dessen niederwertigstes Bit der ersten Koordinate entspricht. $a/b$ gibt die beiden Basisvektoren eines $Q_u$ an, und $W_u$ ist deren gemeinsamer Annullator. Ebenso ist $P_u=\ker n_u$.

| Geordnete Bahnen | $(n_1,\ldots,n_5)$ | Basen von $(Q_1,\ldots,Q_5)$ |
|---:|---|---|
| 60 | `6,2,5,1,4` | `8/10,1/4,4/10,2/8,1/2` |
| 120 | `6,4,1,3,2` | `8/10,1/2,2/8,10/e,1/4` |
| 60 | `4,7,1,2,3` | `1/2,a/19,2/8,1/4,10/c` |

Für jede geordnete Bahn ermittelt das Skript beide Beschriftungen, die ihren Graphen in diese Form bringen. Es vergleicht die resultierenden Ebenenfolgen mit dem ersten Vertreter derselben Schnittstatistik. Auf beiden Seiten wählt der Test eine Basis des Spanns der Ausgangsvektoren aus den gegebenen Erzeugern. Er probiert alle unabhängigen Folgen von Bildern dieser Basis aus, die in den jeweils vorgesehenen Zielräumen liegen, und prüft dann sämtliche Erzeuger auf Zugehörigkeit zu ihren Zielräumen. Ein so gefundener Isomorphismus der Spanne lässt sich zu einem Basiswechsel des Umgebungsraums fortsetzen. Die Prüfung gelingt für alle 240 Bahnen. Die verschiedenen Schnittstatistiken schließen eine Äquivalenz zwischen den drei Zeilen aus. Die [TSV-Datei](struktur_f2.tsv) enthält die Daten jeder einzelnen Bahn in Suchreihenfolge mit Indizes ab null.

## 3. Wiederholung

**bewiesen in Prosa · Aufrufe.** Vom Verzeichnis `erkundung/abflachung-bloecke` aus lassen sich die Rechnungen wie folgt wiederholen. Die Zeitwerte in den Ausgaben sind Messwerte des jeweiligen Laufs.

```sh
python3 -I -B m5/suchlauf.py 5 3
python3 -I -B m5/struktur_f2.py
cc -std=c99 -O3 -Wall -Wextra -Werror -fPIC -shared m5/binaertest.c -o /tmp/matmul-m5-binaertest.so
python3 -I -B m5/binaersuche.py 5 /tmp/matmul-m5-binaertest.so --vergleich
python3 -I -B m5/binaersuche.py 6 /tmp/matmul-m5-binaertest.so --sekunden 1200
python3 -I -B m5/binaersuche.py 6 /tmp/matmul-m5-binaertest.so --sekunden 450 --vergleich 1024
```

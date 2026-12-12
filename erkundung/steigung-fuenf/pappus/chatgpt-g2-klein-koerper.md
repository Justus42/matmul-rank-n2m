Außerhalb der Stufen, ungeprüft, kein Status.

# G2-klein: 64 Produkte bei m=13 über ℚ und kleinen Körpern

**Gerechnet.** Drei exakte rationale Anhebungen, davon eine mit Koeffizientennennern ausschließlich 1, 2, 4, 8. Separate Verfahren über GF(3), GF(4), GF(5), GF(8), GF(9). Sämtliche neuen Tensorzertifikate bestehen alle 156 Matrixeinheitenpaare bzw. 6084 Brent-Gleichungen. Kein Treffer über GF(2); bester vollständig H-geprüfter Block hat U-Rang 38 statt 39. Keine Lean-Arbeit und keine Änderung im Repository.

## Lesestand und Datenbasis

Repo Justus42/matmul-rank-n2m, main @ [9f3a78a2943546132e1ef31bb6e9ba5adfd325de](https://github.com/Justus42/matmul-rank-n2m/commit/9f3a78a2943546132e1ef31bb6e9ba5adfd325de). Verfahren nach `erkundung/steigung-fuenf/pappus/chatgpt-pappus-g2-koerper.md`. Die neuen G2-klein-Dateien waren auf dem gelesenen main nicht vorhanden; daher wurden die drei Original-Tensor-JSONs und `chatgpt-g2-klein.md` aus der vorherigen Chat-Abgabe wiederhergestellt. Alle drei Original-JSONs wurden erneut exakt geprüft. Die ursprünglichen Kern-JSONs bzw. der ursprüngliche Suchcode der kleinen Blöcke lagen nicht lokal vor. `extract.py` rekonstruiert aus den ersten 14 Rang-zwei-Produkten der Original-JSONs die linke Geometrie, die Eckzeilenräume und durch lineare Gleichungen eine Basis des tatsächlichen Gewichtsraums. Die rekonstruierten Gewichte müssen nicht die ursprüngliche Basis sein. Direkte Blockprüfung ergibt in jedem der drei Fälle wieder (ell,D,e,Dtilde,etilde,x,sigma_formal)=(14,17,2,34,6,0,0), m=13, Dactual=17, W=25, U=39, minimale rechte Termdimension 2.

## 1. Rationale Lifts

`lift.py`: gleiche beschriftete Tripel wie beim rekonstruierten GF(11)- bzw. GF(13)-Kern. Normierte Pappus-Punkte mit (t,v)=(-1,5) bzw. (2,6); neuer Punkt ist der Schnitt der beiden entsprechenden Geraden. Rang-eins-Lokalräume werden über gemeinsame Gewichtslinien angehoben, ihre Skalare zentriert modulo p; übrige Spalten frei mit ganzzahligen Vertretern. Reduktion der Punkt- und Gewichtsdaten modulo p ergibt exakt die extrahierten Daten. Quotient, RREF und Inversion über SymPy QQ (DomainMatrix); Tensorprüfung getrennt durch ganzzahlige Expansion mit gemeinsamem Nenner.

`lift3.py`: noch einfacherer rationaler Lift aus dem neu belegten GF(3)-Kern, derselbe geometrische Tripeltyp wie beim GF(13)-Kern, (t,v)=(2,2), Gewichtseinträge 0,1,-1. Die vier projektiven Gewichtslinien sind (1,1),(1,-1),(1,0),(0,1). Eine invertierbare rationale Gewichtsbasisänderung mit Zeilen (1,2),(2,3) macht beide Komponenten in jeder Spalte ungleich null, ohne die lokalen Räume zu verändern. Die ausgegebene einfachere Basis wird für Reproduktion beibehalten.

| Zertifikat | gemeinsamer Koeffizientennenner (kgV) | Primteiler | Brent-Fehler |
|---|---:|---|---:|
| `3x2x13-r64-q-from11.json` | 5472000 | 2,3,5,19 | 0 |
| `3x2x13-r64-q-from13.json` | 1801800 | 2,3,5,7,11,13 | 0 |
| **`3x2x13-r64-q-from3.json`** | **8** | **2** | **0** |

Alle drei Lifts haben 14 Terme, m=13, e=2, D=17, Dtilde=34, etilde=6, x=sigma_formal=sigma_actual=0, W=25, U=39, tatsächliches D=17, rechte Termränge 2. Farbränge (8,8,9). Vollständige H-Prüfung aller 16384 Teilmengen erfolgreich. Das beste Tensorzertifikat gilt als exakte Identität über Z[1/2], somit über allen Körpern der Charakteristik ungleich 2. Keine exakte Rangbestimmung behauptet; R_K <=64 ist die geprüfte Aussage.

## 2. Eigene kleine endliche Verfahren

`search.py`: drei rekonstruierte geometrische Vorlagen, alle zulässigen Parameterpaare (t,v) mit t,v außerhalb {0,1}; zufällige Neuverteilung der Gewichtslinien, unter Erhaltung der lokalen Rang-eins-Bedingungen. Abwechselnd ohne private Spalten und ohne diese Einschränkung. Seed 20261212+q, bis zu 100000 Versuche je Feld, Abbruch beim ersten vollen H-geprüften Block. Die neue Suche über GF(3), GF(4), GF(5) nutzt private Terme in der ausgegebenen Gewichtsbasis; diese sind für das Ziel einer gültigen Tensorzerlegung zugelassen. Tatsächlich verwendet jeder dieser drei Treffer alle projektiven Richtungen des jeweiligen zweidimensionalen Gewichtsraums, weshalb die Forderung nach einer Basis ohne private Spalten bei diesen Treffern nicht erfüllt ist. GF(8) und GF(9) haben keine privaten Terme in der ausgegebenen Basis.

| q | Geometrien in Auswahlpopulation | Ziehungen bis Treffer | (x,sigma_actual) | Zertifikat |
|---:|---:|---:|---|---|
| 3 | 3 | 4 | (0,0) | `3x2x13-r64-gf3-new.json` |
| 4 | 12 | 8 | (0,0) | `3x2x13-r64-gf4-new.json` |
| 5 | 27 | 2 | (0,0) | `3x2x13-r64-gf5-new.json` |
| 8 | 108 | 1 | (0,0) | `3x2x13-r64-gf8-new.json` |
| 9 | 147 | 1 | (0,0) | `3x2x13-r64-gf9-new.json` |

Alle fünf: gleiche Zielparameter wie die rationalen Lifts; H alle 16384 Teilmengen, keine Verletzung; alle 156 Matrixeinheitenpaare und 6084 Brent-Gleichungen bestanden, sowohl mit der Ergänzungsroutine als auch dem getrennten Prüfer. GF(4)=F2[X]/(X²+X+1), GF(8)=F2[X]/(X³+X+1) mit binärer Polynomkodierung; GF(9)=F3[X]/(X²+1), a+3b kodiert a+bX. Diese Moduli sind irreduzibel. Damit in Charakteristik 2 insbesondere über jeder Körpererweiterung von GF(4) oder GF(8); über alle anderen Körper der Charakteristik 2 wird hier keine Aussage beansprucht.

## 3. GF(2)

Die drei ursprünglichen Pappus-Vorlagen haben über GF(2) nur einen zweidimensionalen Raum formaler Punktkoordinaten (lineares System a+b+c=0). Die direkten Vorlagen mit je verschiedenen Punkten innerhalb jeder Farbe sind somit nicht realisierbar. Der binäre Suchlauf wechselt auf sämtliche 42 gefärbten geordneten Tripel (a,b,a+b) der Fano-Ebene und alle drei von null verschiedenen Gewichtsspalten in F2². Private Spalten sind bewusst zugelassen: Ein privater-Term-freier Gewichtsraum der Dimension zwei könnte über F2 nicht durch eine Matrix mit beiden Zeileneinträgen jeder Spalte ungleich null erzeugt werden. Der Suchraum ist dennoch nicht der Raum aller bilinearen Verfahren.

`fano_search.cpp`: Annealing mit Starts auf Fano-Netz oder beliebigen Tripeln, Veränderungen von Gewichten, Geometrie, zwei Gewichten. Lokale Rang- und globale Schnittrechnung mit Bit-Elimination. `fano_balanced.cpp`: gleicher Ansatz bei festen Spaltenrichtungsanzahlen 5,5,4. `fano_near.cpp`: vollständige Ein- und Zweitermumgebungen zweier gefundener H-geprüfter Rang-38-Blöcke; 126 mögliche Typen je Term. Reihenfolge der 14 Terme bleibt beschriftet. Zählungen enthalten Mehrfachbesuche, keine Isomorphieklassen.

| Lauf | Schritte/Fälle | bester x bei D=17,e=2 |
|---|---:|---:|
| freies Annealing, Seed 20261212 | 3000000 | 1 |
| freies Annealing, Seed 105329 | 20000000 | 1 |
| balancierte Gewichtslinien, Seed 424242 | 25000000 | 2 |
| vollständige Umgebung 1 | 1423626 | 1 |
| vollständige Umgebung 2 | 1423626 | 1 |

Die besten zwei Binärkerne (`fano-best-20261212-target-1.json`, `fano-best-105329-target-1.json`) wurden zusätzlich im expliziten Zeilenquotienten nachgerechnet: ell=14, m=13, e=2, D=Dactual=17, Dtilde=34, etilde=7, W=25, U=38, Farbränge (9,8,8), alle rechten Termränge 2, x=1, sigma_formal=0, sigma_actual=1. H vollständig bestanden. Kein 64er-Zertifikat über GF(2). Keine globale Nicht-Existenz-Aussage. Das 45-Minuten-Limit wurde nach den abgeschlossenen Suchläufen nicht ausgeschöpft.

## 4. Reproduktion

Python 3, NumPy, SymPy, Numba, C++17. Sämtliche Dateien in einem Verzeichnis. Originalzertifikate liegen bei. `g2.py`, `fields.py` und `rational_base.py` enthalten die aus dem größeren G2-Auftrag übernommenen Rang-, Körper- und Ergänzungsroutinen; die Suchsteuerung und Kernrekonstruktion sind neu. `verify.py` importiert keine dieser Routinen und expandiert die Tensoridentitäten unabhängig (für ℚ ganzzahlig nach Nennerbeseitigung). `check_h_all.py` prüft die Teilmengen mittels der projektiven Gewichtslinien und bestimmt das kgV der tatsächlichen Koeffizientennenner. Die Suchstrategie, Parameter und Laufumfänge wurden selbst gewählt.

```sh
python extract.py
python lift.py
for q in 3 4 5 8 9; do python search.py "$q" 100000; done
python lift3.py
g++ -O3 -std=c++17 fano_search.cpp -o fano_search
./fano_search 3000000 20261212
./fano_search 20000000 105329
g++ -O3 -std=c++17 fano_balanced.cpp -o fano_balanced
./fano_balanced 25000000 424242
g++ -O3 -std=c++17 fano_near.cpp -o fano_near
./fano_near
python verify.py
python check_h_all.py
```

Unveränderte Rohausgaben stehen in `extract.txt`, `lift.txt`, `lift3.txt`, `search*.txt`, `fano-*.txt`, `verification.txt`, `h-and-denominators.txt`. Binäre H/Rangbefunde stehen zusätzlich in `fano-blockcheck.txt`. SHA-256 der Tensor-JSONs in `verification.txt` und `SHA256SUMS.txt`.

**Schlussbefund:** R_K(⟨3,2,13⟩) <=64 für alle Körper mit 2 ungleich 0, außerdem für alle Körper, die GF(4) oder GF(8) enthalten. Unter den explizit angefragten sechs endlichen Körpern ist nur GF(2) offen. Kein Anspruch auf vollständige binäre Suche. Kein Lean, kein Repo-Eingriff.

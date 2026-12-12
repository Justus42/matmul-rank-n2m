Außerhalb der Stufen, ungeprüft, kein Status.

# G2 – Ausnahmecharakteristiken, symbolischer Lift und GF(2)-Rest

**Gerechnet.** Die obere Schranke `R_K(<3,2,27>) <= 133` ist jetzt für **jeden Körper K != GF(2)** mit vollständig geprüften Tensorzertifikaten abgedeckt. Insbesondere gibt es ein Verfahren über `Z[1/6]` (gemeinsamer Koeffizientennenner 192) und eines über `F2(t)`. Über GF(2) bleibt ein G2-Block mit `(x, tatsächliche U-Kodimension)=(1,1)` als bester H-geprüfter Kandidat; kein 133-Produkt-Verfahren über GF(2) gefunden. Keine exakte Rangbestimmung oder Nichtexistenz behauptet.

## Lesestand

Repo Justus42/matmul-rank-n2m, main @ [9f3a78a2943546132e1ef31bb6e9ba5adfd325de](https://github.com/Justus42/matmul-rank-n2m/commit/9f3a78a2943546132e1ef31bb6e9ba5adfd325de). Unter `erkundung/steigung-fuenf/pappus/` gelesen: `chatgpt-pappus-g2.md`, `chatgpt-pappus-g2-koerper.md`, `chatgpt-g2-kern-gf7.json` sowie die vorhandenen sieben Tensorzertifikate (GF(7), GF(8), GF(9), GF(11), GF(13), GF(17), Q). Die lokal aus dem früheren Reproduktionspaket vorliegenden Dateien wurden anhand der acht Git-Blob-SHAs mit dem aktuellen main abgeglichen (`repo-blob-check.txt`, alle MATCH); ihre Programme dienen als Rechenbasis. Für die neu eingeführte Fano-Geometrie zusätzlich `claude/fable-pappus-mechanismus.md`, §4. Keine Repo-Änderung.

## 1. Endliche Ausnahmeprimkörper und GF(4)

| Körper | Versuche bis Volltreffer | Methode | Farbränge | (x, tatsächl. σ) | (H) | Brent-Fehler |
|---|---:|---|---|---|---|---:|
| GF(3) | 5938 | mutate | 17,17,18 | (0,0) | bestanden | 0 |
| GF(4) | 2119 | mutate | 17,17,18 | (0,0) | bestanden | 0 |
| GF(5) | 9217 | mutate | 18,17,17 | (0,0) | bestanden | 0 |
| GF(31) | 1 | rationaler Kern, Reduktion und neue Basis | 17,18,17 | (0,0) | bestanden | 0 |
| GF(47) | 1 | ebenso | 17,18,17 | (0,0) | bestanden | 0 |
| GF(61) | 1 | ebenso | 17,18,17 | (0,0) | bestanden | 0 |
| GF(67) | 1 | ebenso | 17,18,17 | (0,0) | bestanden | 0 |
| GF(109) | 2 | fester Termgraph, neue Parameter/Gewichte | 17,18,17 | (0,0) | bestanden | 0 |
| GF(31189) | 1 | rationaler Kern, Reduktion und neue Basis | 17,18,17 | (0,0) | bestanden | 0 |

Alle neun Treffer: `(ell,m,e,D,Dtilde,etilde,x,sigma_formal)=(29,27,4,35,70,12,0,0)`, Dactual=35, W-Rang 52, U-Rang 81, rechter Termrang durchgehend 2, mindestens zwei von null verschiedene Gewichtskomponenten je Term, 133 Produkte. Jeweils vollständige H-Prüfung aller 536870912 Teilmengen und unabhängige Prüfung sämtlicher 324 Matrixeinheitenpaare/26244 Brent-Gleichungen. Für GF(4) gilt `X^2+X+1=0`, Kodierung a+2b für a+bX. Für die großen Primkörper verwendet `primes.py` 64-bit-Restklassenarithmetik statt q×q-Tabellen, einschließlich des unabhängigen skalaren Primkörperprüfers. Die große Ausnahmeprimzahlliste ließ sich durch die billigere feste Kombinatorik erledigen; eine breite zusätzliche mutate-Stichprobe war dort nicht erforderlich.

## 2. Rationale Lifts

- `3x2x27-r133-q-alt.json`: gleicher GF(7)-Termgraph und gleiche Gewichte wie bisheriger rationaler Lift, aber Pappusparameter (2,3) statt (3,4). Alle G2-Ränge und Brent-Gleichungen erfüllt. Die Nennerprimteilermenge bleibt unverändert, daher kein Reichweitengewinn.
- `3x2x27-r133-q-from-gf3.json`: neuer rationaler Lift des GF(3)-Treffers, Pappusparameter (2,2), zentrierte ganzzahlige Gewichtsrepräsentanten, lokale Hyperflächen exakt über Q. G2-Vollrang, vollständige H-Kontrolle; gemeinsamer Koeffizientennenner 960=2^6*3*5.
- `3x2x27-r133-q-from-gf5.json`: analoger Lift des GF(5)-Treffers bei (2,2). G2-Vollrang, vollständige H-Kontrolle, Nennerprimteiler 2,3,5,7,11,17,19,431.
- **`3x2x27-r133-q-23.json`**: derselbe GF(3)-Lift, neue Auswahl von 52 Farbgeneratoren modulo 5 bei fixierten 29 Q-Generatoren; die exakte rationale Quotientenbasis hat Nenner-LCM 16, die Tensorrahmen Nenner-LCM 32, die inverse Ausgabebasis Nenner-LCM 96. Der gemeinsame Nenner ALLER ausgegebenen Koeffizienten ist **192 = 2^6*3**. Vollständige unabhängige exakte Tensorprüfung bestanden. Die H-Kontrolle ist dieselbe wie für den Kern `core-q-from-gf3.json` (keine Änderung am Kern). Basiswahl dokumentiert in `rational-pivots-choice.json`.

Das Ziel einer rationalen Identität über Z[1/6] ist damit erreicht; sie kann über jeden Körper der Charakteristik !=2,3 spezialisiert werden. GF(3) ist direkt abgedeckt. Keine zusätzliche Behauptung, dass jeder spezialisierte rationale *Kern* die gleichen Ränge behält: die Tensoridentität genügt für die Obergrenze.

## 3. Symbolisches Verfahren über F2(t)

Exakter Lift des GF(4)-Kerns `candidate-4-mutate-0-0.json` bei Pappusparametern (t,t), gleiche 29 beschriftete Terme und gleiche Inzidenzstruktur. Die beiden lokalen Hyperflächennormalen werden `(t,t,1,1)` und `(0,1,1,0)`. Gewichte aus a+bX durch a+bt angehoben, die jeweiligen abhängigen Koordinaten exakt nach der Hyperflächenbedingung aufgelöst. Die zwei am neuen Kreuzungspunkt identifizierten Gewichtsspalten stimmen überein. Spezialisierung t=X in GF(4) reproduziert den alten Kern exakt.

Gemessen mittels exakter rationaler Funktionen über GF(2), `symbolic_fast.py` / `bitfield.py`:

```
SYMBOLIC CALC (29, 35, 4, 70, 12, 0, 0)
SYMBOLIC BLOCK {'m': 27, 'Dactual': 35, 'P': [17, 17, 18], 'W': 52, 'U': 81, 'sig_actual': 0, 'x_actual': 0, 'min_term_rank': 2}
```

Die unabhängige symbolische Tensorprüfung (`verify_symbolic.py`, ohne Import von `bitfield.py` oder der Suche) klärt alle Produktnenner polynomial, expandiert alle 26244 Tensoridentitäten und akkumuliert ausschließlich Polynome über GF(2). Keine Auswertung an endlich vielen Punkten als Ersatz für die Identitätsprüfung. Ergebnis: 324 Paare, null fehlerhafte Paare, null Brent-Fehler, gemeinsamer Produktnenner Grad 32. Der Koeffizienten-Hauptnenner ist

`t^6*(t+1)^8*(t^4+t^3+t^2+t+1)*(t^10+t^7+t^6+t^3+1)`.

Die beiden Faktoren der Grade 4 und 10 sind über GF(2) irreduzibel (exakte Faktorisierung). `3x2x27-r133-f2t-g2-readable.json` enthält die üblichen Polynombruchstrings (Operator ^ = Potenz); `3x2x27-r133-f2t-g2.json` enthält die bei der Rechnung verwendete Bitkodierung n/d (Dezimalzahlen sind Bitmuster der Polynome, nicht gewöhnliche rationale Zahlen). `verify_readable.py` parst sämtliche 18753 lesbaren Koeffizienten erneut und vergleicht sie exakt mit dem unabhängig geprüften Bit-JSON. Die Kernkoeffizienten in `core-f2t.json` sind ebenfalls Bitkodierung.

H: vollständige Kontrolle per GF(4)-Reduktion als untere Schranke für lokale Restriktionsränge; die 613 nichtleeren Ausnahmemengen werden symbolisch exakt nachgerechnet. 536870912 Teilmengen, keine Verletzung. Gleiches Vorgehen wie in der vorigen Q-Anhebung.

**Körperreichweite (Spezialisierungsrechnung):** Sei K ein Körper der Charakteristik 2 mit mindestens drei Elementen. Wähle a in K außerhalb {0,1}. Ist keiner der beiden zusätzlichen Faktoren bei a null, spezialisiert das symbolische Verfahren direkt. Falls einer null ist, enthält K einen Teilkörper GF(2^4) bzw. GF(2^10); beide enthalten GF(4). Dann das GF(4)-Zertifikat verwenden. Also ist jeder Körper K != GF(2) in Charakteristik 2 abgedeckt. Der einzige verbleibende Körper ist GF(2), nicht mehr eine ganze Charakteristik oder eine unbestimmte Menge von Erweiterungsgraden.

## 4. GF(2): bester Abstand und Suchabdeckung

Die bisherige Pappus-Startgeometrie existiert über GF(2) nicht; 15000 Versuche der direkten Fano-Variante des alten Kreuzungspunkt-mutate liefern in dieser konkreten Startgeometrie keine neuen farbigen Punkte (geometry_fail). Daher zusätzliche Fano-Suche über beliebige geordnete Dreipunkttripel `(a,b,a+b)`, a,b verschieden und nicht null, mit getrennten Wiederholungen und zufälligen lokalen Gewichtsunterräumen. Für GF(2) gibt es genau 42 solche geordneten Tripel. Die binären Gewichte werden als vier Bit kodiert. Alle in der Hauptsuche erlaubten Spalten haben mindestens zwei Einsen (11 Möglichkeiten). Die späteren erweiterten Läufe lassen alle 15 nichtverschwindenden Spalten zu; eine etwaige Lösung wäre gesondert auf eine geeignete Gewichtsbasis zu prüfen.

| Suchklasse | Bewertete Fälle | Ergebnis |
|---|---:|---|
| Fano-Stichprobe (5 Modi) | 200000 | 25531 mit D=35,e=4; kleinstes x=6, aber Dactual=36 beim gespeicherten x=6-Kandidaten |
| Annealing I, feste Startdaten, 11 Spalten | 2000000 | bester streng ranggeprüfter x=2; gespeicherter x=2-Kern verletzt H |
| Annealing II, auch neue Farbpunktmengen, 11 Spalten | 10000000 | bester streng ranggeprüfter x=1; H bestanden |
| Vollständige 1- und 2-Term-Umgebung des x=1-Kerns | 86296895 | 459100 mit D=35,e=4, lokalen Rangbudgets; kein gültiger x=0-Volltreffer |
| Dreieränderungen: gleiche Multimenge der geometrischen Tripel, sämtliche Gewichtsfüllungen der drei geänderten Terme | 23875520 | 5538054 mit D=35,e=4, lokalen Rangbudgets; kein gültiger x=0-Volltreffer |
| Zwei erweiterte Annealing-Läufe, alle 15 nichtnull Spalten | 20000000 | bester streng ranggeprüfter x=1, kein x=0-Volltreffer |

Zusätzlicher früher Python-Annealing-Lauf `fano_hill.py` vorzeitig durch schnellere C++-Version ersetzt; nicht in obigen abgeschlossenen Laufzahlen gezählt. Alle obigen Zählungen sind Testvorgänge (bei Stichproben mögliche Wiederholungen), keine Anzahlen von Isomorphieklassen. Die vollständige 1-/2-Term-Umgebung enthält exakt 29*461 + binom(29,2)*461^2 Fälle, da jeder Term 42*11 mögliche Paare aus Geometrie und Gewichtsspalte besitzt. Sie ist nur lokal um den gespeicherten x=1-Kern erschöpfend, nicht für alle GF(2)-Kerne.

**Bester H-geprüfter Kern `core-gf2-best1.json`:**

| Größe | Wert |
|---|---:|
| ell,m,e | 29,27,4 |
| D erzeugt / tatsächlich | 35 / 35 |
| Dtilde, etilde | 67, 10 |
| formales σ | 0 |
| x | 1 |
| Farbränge | 19,16,17 |
| dim W | 52 |
| dim(W+Q) | 80 |
| tatsächliche U-Kodimension | 1 |
| minimaler rechter Termrang | 2 |
| private Terme | 0 |
| H | alle 536870912 Teilmengen bestanden |

Ein unabhängiger direkter Quotientenrangtest mit der bisherigen Python-Feldarithmetik bestätigt den C++-Befund (`gf2-best-ranks.txt`). Der Abstand (x, tatsächl. σ)=(1,1) ist damit konkret erreicht. Kein JSON-Tensorverfahren über GF(2) behauptet; die Kern-JSON ist ausdrücklich kein Tensorzertifikat. Der frühere x=2-Kern ist als Vergleich enthalten, verletzt aber H und wird nicht als bester H-geprüfter Kandidat gewertet.

## 5. Dateien und Reproduktion

Alle neuen Tensorzertifikate `3x2x27-r133-*.json` (neun endliche, vier rationale Varianten und ein symbolisches Verfahren in zwei Kodierungen) sowie Kern-JSONs, ausführbarer Code und unveränderte Rohausgaben befinden sich im ZIP. Die wichtigsten Einzelzertifikate sind `3x2x27-r133-q-23.json`, `3x2x27-r133-gf3-g2.json`, `3x2x27-r133-gf4-g2.json`, `3x2x27-r133-f2t-g2-readable.json`. Für die symbolische Routine zuerst die Bitdatei prüfen. Python 3, NumPy, SymPy, C++17.

```sh
# endliche Felder (fixe Seeds)
for q in 3 4 5; do python mutate_new.py "$q" 15000; done
python primes.py 31 47 61 67 109 31189
# rationale Lifts und Nenneroptimierung
python rational2.py
python rational_small.py 3
python rational_small.py 5
python rational_pivots.py
python verify_new.py
# symbolische Rechnung und unabhängige Identitätsprüfung
python symbolic_fast.py
python verify_symbolic.py 3x2x27-r133-f2t-g2.json
python verify_readable.py
# H-Kontrollen
g++ -O3 -march=native -std=c++17 hcheck_ext.cpp -o hcheck_ext
g++ -O3 -march=native -std=c++17 hcheck_prime.cpp -o hcheck_prime
python check_h.py candidate-3-mutate-0-0.json candidate-4-mutate-0-0.json candidate-5-mutate-0-0.json core-gf2-best1.json
python check_h_prime.py core-gf31.json core-gf47.json core-gf61.json core-gf67.json core-gf109.json core-gf31189.json
python h_symbolic.py
python h_rational_new.py 3 5
# GF(2)
python fano2.py 15000
python fano_search.py 200000
for prog in fano_opt fano_opt2 fano_opt_all fano_near fano_near3; do g++ -O3 -march=native -std=c++17 "$prog.cpp" -o "$prog"; done
./fano_opt 1000 < fano-start.txt > fano-opt.txt
./fano_opt2 5000 < fano-start2.txt > fano-opt2.txt
python extract_gf2.py
for i in 0 1 2 3; do ./fano_near "$i" 4 < fano-near-start.txt > "near$i.txt"; done
for i in 0 1 2 3; do ./fano_near3 "$i" 4 < fano-near-start.txt > "near3-$i.txt"; done
for s in 20261212 381228; do ./fano_opt_all 5000 "$s" < fano-start3.txt > "opt-all-$s.txt"; done
```

Die H-Prüfung für den alternativen GF(7)-Lift hat denselben rationalen Gewichtsraum wie der vorherige Q-Lift, daher denselben H-Befund; Geometrieänderung betrifft H nicht. `repo-blob-check.txt` dokumentiert die Übereinstimmung der alten Zertifikate mit main; diese alten Tensorzertifikate werden im neuen ZIP nicht dupliziert. Alle neuen Rang- und Brent-Rohausgaben in den entsprechenden `.txt`-Dateien; Hashes zusätzlich in `SHA256SUMS.txt`.

## Abbruch und Status

Vor Ablauf des 45-Minuten-Limits nach den beschriebenen abgeschlossenen Suchläufen beendet; nicht behauptet, volle 45 Minuten gerechnet zu haben. Suchklassen, Seeds, Stichprobenumfänge, rationaler Lift und Basiswahl sind eigene Entscheidungen. Keine erschöpfende globale GF(2)-Suche, keine Nichtexistenzbehauptung, keine Lean-Formalisation, kein Statuswechsel, keine Repo-Änderung. Alle ungeraden Charakteristiken und alle Körper der Charakteristik 2 außer GF(2) abgedeckt. Einzige verbleibende Ausnahme: GF(2), bester H-geprüfter Abstand (1,1).

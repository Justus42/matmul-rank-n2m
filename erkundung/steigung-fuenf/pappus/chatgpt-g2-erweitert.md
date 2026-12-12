Außerhalb der Stufen, ungeprüft, kein Status.

# G2 unter 14 — erweiterte Geometrie- und Rangmustersuche bei ℓ = 13 und 12

**Gerechnet, kein Treffer.** Über GF(7), GF(11), GF(13) ist der beste Abstand bei beiden Breiten (x, σ_formal) = (1,0). 108.000 Hauptziehungen, 2.894 ranggeprüfte Blöcke, sämtlich x = 1. Je Feld und Breite ein unabhängig vollständig geprüfter H-Zeuge; sieben zusätzliche vollständig geprüfte Zeugen. Alle 329 regulär gespeicherten H-geprüften Kandidaten wurden unabhängig hinsichtlich W, U und der konkreten Q-Relation geprüft. Bei ℓ = 13 trägt die eindeutige Q-Relation auf 5–7 Termen, bei ℓ = 12 auf 5–6. Auch bei zwei nachweislich nicht aus der L9-Geradenfamilie stammenden Zeugen bleibt der Defekt 1. Kein Tensorverfahren mit 59 bzw. 54 Produkten, kein Ausschluss für die ganze Klasse.

## 1. Lesestand

`Justus42/matmul-rank-n2m` @ [`a5496c5f109476f95cb09bcdb898197a7651236e`](https://github.com/Justus42/matmul-rank-n2m/commit/a5496c5f109476f95cb09bcdb898197a7651236e). Gelesen unter `erkundung/steigung-fuenf/pappus/`:

- `chatgpt-g2-unter-14.md` (letzter Lauf und dessen Q-Relationen);
- `chatgpt-g2-klein.md`;
- `claude/fable-dichte-bloecke-codes.md`, insbesondere §§1, 3, 5, zusätzlich §2 (B1/B2);
- `begleitchat-lesenotiz-fable-dichte-bloecke.md`, insbesondere §2;
- die Köpfe der beiden Referenz-JSONs `chatgpt-g2-unter-14-best-7-13-701.json` und `3x2x13-r64-gf7-g2-small.json`.

Der Quellcode des letzten Laufs (`search.py`, `check.py`) war als lokale Begleitdatei verfügbar und wurde übernommen bzw. erweitert. Nur Lesezugriffe; kein Push, kein PR, kein Merge. Kein Lift und keine Lean-Arbeit.

## 2. Zielparameter und Vorfilter

Im Regime N_c = M|_{Ω_c} mit fächererzeugtem N und e = 2 gelten bei formalem σ = 0:

D = ℓ+3, m = ℓ−1, D̃ = 2D (B1), x = 3m−dim U = ẽ−6.

| ℓ | m | D | D̃ | Soll-ẽ | Soll-W | Soll-U | Soll-Q modulo W | Zielprodukte |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 13 | 12 | 16 | 32 | 6 | 23 | 36 | 13 | 59 |
| 12 | 11 | 15 | 30 | 6 | 21 | 33 | 12 | 54 |

Die Defektkennzahlen δ = ℓ−6 sind 7 bzw. 6. Die Schranke δ ≥ 7 aus Claim A wird **nicht** auf m = 11 angewandt (Lesenotiz §2).

**Vorfilter aus Fable:** Mindestens ein farbiger Punkt mit lokalem Rang 1 (Vollrang-Regime aus §5); pro Punkt k_c ∈ {1,2}, Grad ≥ 2 k_c, Σ k_c = D. Bei zwei farbigen Punkten verschiedener Farben höchstens zwei gemeinsame Terme; bei genau zwei müssen die Gewichtsspalten unabhängig sein (Paarlemma). An einem Punkt mit zwei Geraden müssen beide Geraden den vollen lokalen Spaltenraum liefern. Für drei Geraden werden in Lauf B insbesondere die Rang-2-Typen mit Multiplizitäten (2,1,1) durch Ungleichheitsbedingungen an den beiden einfachen Richtungen und an den beiden Spalten der doppelten Gerade vorgefiltert. Bei Rang 1 müssen alle Gewichtsspalten dieselbe Richtung haben. Danach wird der Punktsatz nicht nur über seine erinnerte Klassifikation verwendet, sondern direkt gerechnet:

rank((a_t ⊗ η_t)_{t∈Ω_c}) = 2 k_c.

Dieser exakte B1-Test wird an sämtlichen Punkten ausgeführt, auch bei vier oder mehr Geraden. Die Schranke für das Vollrang-Regime und das Paarlemma werden als notwendige Zielbedingungen benutzt, nicht als globale Aussagen über Kerne mit x > 0. Kandidaten, die diese Vorfilter verletzen, werden folglich in der Abstandsstatistik nicht erfasst. Nach B1: tatsächliches e = D−rank N = 2, tatsächliche Fächerdimensionen, Injektivität F_t → F/N (Rang 2 je rechter Term). Schließlich x über die Nullität des Schlupfformsystems. H für ausgewählte gespeicherte Zeugen vollständig.

## 3. Erweiterter Suchraum und festes Budget

Drei Hauptläufe je (p, ℓ), je 5.000 + 8.000 + 5.000 Ziehungen. Erst alle drei Felder bei ℓ=13; nach deren negativem Ergebnis alle drei bei ℓ=12. Alle Gewichte werden in projektiver Normalform aus (1,a), a=0,…,p−1, und (0,1) gezogen. Damit sind auch private Terme in der ausgegebenen Gewichtsbasis erlaubt. Das ist basisabhängig: Sind höchstens p−1 Richtungen belegt, kann ein GL₂-Basiswechsel die zwei Koordinatenrichtungen unbenutzt machen. Die Zulassung privater Terme ist daher keine Garantie neuer Isomorphieklassen. Die geometrische Erweiterung ist davon unabhängig.

**A (`search_initial.py`, 5.000 je Feld/Breite):** L9 sowie multiplikative Dreiecksnetze der verfügbaren Ordnungen 2–5 und additive Netze der Ordnungen 2–4 (rechteckige Auswahl von Summenzellen). Zufallswiederholungen, ausgelassene Zellen, Stichproben ohne Zurücklegen aus zweifachen Zellen. Ein Modus benutzt bis drei disjunkte Paare; andere Modi bis zehn aufeinanderfolgende Paarumhängungen, auch überlappend und an bereits existierende Punkte. Vereinigung der Komponenten an Rang-eins-Punkten. Höchstens 16 zufällig ausgewählte Rangmuster je Geometrie, acht Richtungsziehungen je Muster.

**B (`search.py`, 8.000):** Zusätzlich gezielte farbweise Umgruppierung der alten und der in A gespeicherten Kerne; für ℓ=12 auch der 13er-Kerne aus allen drei Läufen. Zufällige Entfernung bzw. Ergänzung von Termen auf die Zielbreite. Pro Schritt zwei bis vier existierende Gruppen einer Farbe wählen, alle gemeinsamen Schnittpunkte der enthaltenen Geraden erzeugen und einen randomisierten exakten Cover der betreffenden Terme finden. Jede neue Gruppe benutzt mindestens zwei verschiedene Geraden; Gruppen mit mehr als sieben Termen werden hier nicht erzeugt. Bis acht Umgruppierungsschritte, 150 Rekursionsknoten je Cover. Erfolgsschritte zählen nur tatsächlich veränderte Punktzuordnungen. Zusätzlich zur Gleichheit in Rang-1-Komponenten werden die aus den Punkt-/Paarbedingungen folgenden Ungleichheiten als Graphfärbung erzwungen; zwölf Richtungsziehungen je Muster. Gesonderte Mutation-/Regroup-Statistik: Vier erfolgreiche Umgruppierungen sind nicht dasselbe wie vier disjunkte Mutationspaare.

**C (`partitions.py`, 5.000):** Unabhängig von vorgegebenen gefärbten Tripeln. Ziehe 6–11 verschiedene Geraden aus L9, Dreiecksnetzen, additiven Netzen, dualen Gittern, Vereinigung dreier dualer Geraden und einer L9-Familie mit potenziell ersetzter Gerade; höchstens zwei Terme je geometrischer Gerade. Ziehe Gewichtsrichtungen (auf doppelter Gerade verschieden; oft eine häufige gemeinsame Richtung). Berechne alle Schnittpunkte und alle nichtleeren lokalen Teilgruppen mit B1 und mindestens zwei geometrischen Geraden. Ziehe bis 100 disjunkte Punktpartitionen je Farbe, mit höchstens 3.000 Rekursionsknoten; kombiniere drei Partitionen mit verschiedenen Punkten je Term, Paarlemma und Σ k_c = D. Höchstens acht weiter geprüfte Partitionstripel je Ziehung. Das Verfahren kann beliebige farbige Punktpartitionen der gezogenen Geraden erzeugen, vorbehaltlich der genannten Caps; es setzt keine L9-Inzidenzen zwischen den Farben voraus.

Die drei Suchmethoden sind eigenständige Stichprobenstrategien; keine Aufzählung aller Isomorphieklassen. Die Seeds und Logs sind im ZIP festgehalten. Vor dem Hauptbudget gab es kleine technische Testläufe (100, 300, 300 Ziehungen bei GF(7), ℓ=13); sie sind in den Hauptzahlen nicht enthalten. Die lokale Seed-Population für B ist im ZIP eingefroren.

## 4. Hauptstatistik

Jede Zeile enthält exakt 18.000 Ziehungen; Spalte A/B/C zählt Blöcke nach B1, e=2, tatsächlichen Fächerdimensionen und rechtem Termrang 2. Alle ranggeprüften Blöcke in dieser Tabelle haben x=1 und σ_formal=0. Kein x=0 in irgendeinem Haupt- oder Testlauf.

| ℓ | p | A | B | C | Summe | Beste (x, σ_formal) | x=0 |
|---:|---:|---:|---:|---:|---:|---|---:|
| 13 | 7 | 8 | 396 | 360 | 764 | (1,0) | 0 |
| 13 | 11 | 27 | 648 | 151 | 826 | (1,0) | 0 |
| 13 | 13 | 31 | 660 | 230 | 921 | (1,0) | 0 |
| **13 gesamt** | | **66** | **1704** | **741** | **2511** | | **0** |
| 12 | 7 | 26 | 120 | 2 | 148 | (1,0) | 0 |
| 12 | 11 | 19 | 132 | 2 | 153 | (1,0) | 0 |
| 12 | 13 | 34 | 48 | 0 | 82 | (1,0) | 0 |
| **12 gesamt** | | **79** | **300** | **4** | **383** | | **0** |
| **Gesamt** | | **145** | **2004** | **745** | **2894** | | **0** |

C bei ℓ=12 hat vier x=1-Blöcke, jedoch keinen davon als H-Zeugen gespeichert (H-Filter); die H-geprüften Zeugen bei dieser Breite stammen aus A/B. C bei ℓ=13: 430 L9, 156 Dreiecksnetz, 59 additiv, 20 duales Gitter, 6 duale Geraden, 70 potenziell perturbierte L9-Geometrien. Diese Herkunftsklassen sind nicht paarweise isomorphiefrei.

### 4.1 Mehr als drei Mutations-/Umgruppierungsschritte

| ℓ | p | A+B: Ziehungen mit ≥4 Schritten | A+B: ranggeprüft mit ≥4 Schritten | A+B: ranggeprüft mit privaten Termen |
|---:|---:|---:|---:|---:|
| 13 | 7 | 6394 | 0 | 328 |
| 13 | 11 | 6506 | 12 | 411 |
| 13 | 13 | 6633 | 12 | 336 |
| 12 | 7 | 6475 | 0 | 116 |
| 12 | 11 | 6485 | 4 | 97 |
| 12 | 13 | 6652 | 0 | 53 |

Die 24 Blöcke mit ≥4 Schritten bei ℓ=13 sind aus zwei B-Geometrieziehungen mit vier erfolgreichen Umgruppierungen, je zwölf Gewichtszuteilungen. Die vier bei ℓ=12 stammen aus einer A-Geometrie mit vier Paarumhängungen. Der Großteil der stark mutierten Geometrien scheitert an lokalen Vorfiltern, daher keine gute Abdeckung aller stark mutierten zulässigen Kerne. Zur Sicherung dieser Kandidaten wurden genau die drei relevanten Läufe mit unverändertem Seed und zusätzlichem Logging wiederholt (`high_recheck_*.py`); sie zählen nicht als zusätzliche Hauptziehungen. 23/24 bei ℓ=13, 3/4 bei ℓ=12 bestanden H. Alle 28 wurden unabhängig hinsichtlich Q-Rang und Relation geprüft; die H-geprüften haben Q-Trägergröße 5 oder 6. Je ein solcher Zeuge pro betreffender Feld/Breiten-Kombination wurde zusätzlich mit dem vollständigen unabhängigen Prüfer überprüft (§5).

### 4.2 Tatsächlich neue Geradenanordnungen

Nicht jede anders erzeugte Anordnung ist eine neue projektive Geometrie. Deshalb die Inzidenzsignatur aller Schnittpunkte der neun verschiedenen geometrischen Geraden berechnet (nicht nur der als farbig gewählten Punkte), verglichen mit sämtlichen L9-Parametersätzen t,v ≠ 0,1 des jeweiligen Feldes:

- `best-7-13-7135-dual-pencil-934-1.json` (GF(7), duale Geraden): 12 Doppelschnittpunkte, 8 Dreifachschnittpunkte.
- `best-13-13-13135-additive-3218-1.json` (GF(13), additives Netz): ebenfalls 12 Doppel-, 8 Dreifachschnittpunkte.

Die möglichen L9-Multiplizitätssignaturen in beiden Feldern sind (Doppel,Dreifach) = (9,9), (6,10), (0,12). Daher sind die beiden genannten Geradenmengen **nicht projektiv äquivalent zu einer vollständigen L9-Geradenmenge der bisher benutzten Familie**. Das ist ein exakter Invariantentest, keine volle Isomorphieklassifikation. Beide haben e=2, D=16, D̃=32, alle 8192 H-Tests bestanden und (x,σ_formal)=(1,0), Q-Trägergröße 5. Weitere Zeugen aus dualem Gitter und perturbierter L9-Herkunft haben mit L9 kompatible Signaturen; für sie keine Nichtäquivalenzaussage. Reproduktion `signatures.py`, `signatures.txt`.

## 5. Unabhängige vollständige Prüfung der 13 ausgewählten Zeugen

`check.py` aus dem letzten Lauf verwendet nur Python-Integer, keine Sucharithmetik, bildet den formalen Raum modulo K³⊗N ohne Übernahme der Schlupfform- oder Quotientenbasis der Suche. Alle ausgewählten JSONs haben tatsächlichen lokalen D-Wert, D̃=2D, e=2, Rang 2 jedes rechten Terms und direkte Farben. H über sämtliche Teilmengen; minimale Differenz 0, keine Verletzung. `independent.txt` (10 Zeugen) und `independent-high.txt` (3 Zeugen) enthalten die vollständigen lokalen Daten und Relationen.

| ℓ | p | D | D̃ | rank N | P₁,P₂,P₃ | W | Q mod W | U | H-Tests | Fehler H |
|---:|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|
| 13 | 7 | 16 | 32 | 14 | 7,8,8 | 23 | 12 | 35 | 8192 | 0 |
| 13 | 11 | 16 | 32 | 14 | 7,8,8 | 23 | 12 | 35 | 8192 | 0 |
| 13 | 13 | 16 | 32 | 14 | 7,8,8 | 23 | 12 | 35 | 8192 | 0 |
| 12 | 7 | 15 | 30 | 13 | 7,7,7 | 21 | 11 | 32 | 4096 | 0 |
| 12 | 11 | 15 | 30 | 13 | 7,7,7 | 21 | 11 | 32 | 4096 | 0 |
| 12 | 13 | 15 | 30 | 13 | 7,7,7 | 21 | 11 | 32 | 4096 | 0 |

Die weiteren sieben Zeugen haben dieselben Ränge ihrer Breite, bis auf Farbpermutation. Die sechs Haupt-JSONs sind im Verzeichnis `beste-kerne/` im gleichen Schlüsselschema wie der Referenzkern abgelegt, ohne Suchmetadaten-Zusatzfelder. Zuordnung zum Rohdateinamen:

| ℓ | p | Rohdatei | private Terme in ausgegebener Basis |
|---:|---:|---|---:|
| 13 | 7 | `best-7-13-7131-L9-1476-6.json` | 11 |
| 13 | 11 | `best-11-13-11133-regroup-192-16.json` | 11 |
| 13 | 13 | `best-13-13-13135-L9-528-1.json` | 10 |
| 12 | 7 | `best-7-12-7123-regroup-2667-9.json` | 10 |
| 12 | 11 | `best-11-12-11121-L9-246-6.json` | 8 |
| 12 | 13 | `best-13-12-13123-regroup-231-9.json` | 9 |

Unter gleich guten H-geprüften Blöcken mit Q-Trägergröße 5 wurde hier maximale Zahl privater Terme in der jeweiligen Basis gewählt. Diese Auswahl ist bewusst nicht isomorphieinvariant. Weitere sieben JSONs in `beste-kerne/`: die vier Herkunftsklassen aus §4.2/§3 C und die drei Mehrfachmutation-/Umgruppierungszeugen aus §4.1.

## 6. Q-Relation: wieder kleiner Träger

Die folgenden Koeffizienten sind 0-basiert, q_t=g_t⊗ρ_t bei der Wahl g_t+h_t = normierter dritter Eckpunkt. Jede Zeile wurde separat durch Elimination mit Herkunftskoeffizienten konstruiert und im formalen Raum verifiziert: Σ_t a_t q_t ∈ W. Weil dim((W+Q)/W) = ℓ−1, ist die Relation jeweils bis auf Skalar eindeutig.

- ℓ=13, GF(7): (5,0,6,0,2,2,0,1,0,0,0,0,0).
- ℓ=13, GF(11): (7,0,4,4,0,0,0,0,0,0,0,10,1).
- ℓ=13, GF(13): (0,7,0,0,0,1,6,12,0,1,0,0,0).
- ℓ=12, GF(7): (0,4,3,4,4,0,1,0,0,0,0,0).
- ℓ=12, GF(11): (10,0,0,9,0,0,0,2,0,10,1,0).
- ℓ=12, GF(13): (7,0,5,0,0,0,2,3,0,0,0,1).

Alle sechs haben Trägergröße 5. Über die sechs besten Zeugen hinaus wurde für sämtliche regulär gespeicherten H-Zeugen mit `support.py` eine unabhängige skalare Elimination gerechnet: W, U und konkrete Q-Relation; der relationale Rest wurde noch einmal durch separaten Rangtest gegen W+K³⊗N geprüft. Alle haben die erwarteten W/U-Ränge, genau eine Relation und die nachfolgende Verteilung (H für alle in der Suche, separat vollständig nur für die 13 ausgewählten Zeugen).

| ℓ | p | gespeicherte H-Zeugen | Q-Träger 5 | Q-Träger 6 | Q-Träger 7 |
|---:|---:|---:|---:|---:|---:|
| 13 | 7 | 73 | 50 | 18 | 5 |
| 13 | 11 | 34 | 11 | 21 | 2 |
| 13 | 13 | 75 | 53 | 20 | 2 |
| **13 gesamt** | | **182** | **114** | **59** | **9** |
| 12 | 7 | 59 | 42 | 17 | 0 |
| 12 | 11 | 40 | 24 | 16 | 0 |
| 12 | 13 | 48 | 25 | 23 | 0 |
| **12 gesamt** | | **147** | **91** | **56** | **0** |

Die zusätzlich gespeicherten 26 H-geprüften Mehrfachmutation-/Umgruppierungsblöcke sind nicht in dieser Tabelle enthalten; 17 Träger der Größe 5 und 6 Träger der Größe 6 bei ℓ=13, drei Träger der Größe 5 bei ℓ=12. Die 329 regulären Speicherungen sind nicht repräsentativ für alle Kandidaten und nicht notwendigerweise paarweise verschieden. `supports.json`, `supports.txt`, `high-supports.json` geben sämtliche Vektoren aus.

**Befund:** Der Rangdefekt ist in den ausgewählten Blöcken vollständig auf Q modulo W beschränkt. Keine Farbabzüge, keine fehlenden lokalen Fächer, kein Verstoß gegen H. Bei ℓ=13 und 12 ist ẽ=7 statt 6. Die kurze Relation findet sich auch außerhalb der vollständigen L9-Geradenfamilie. Vorsicht: Ein Q-Träger mit fünf Termen bedeutet Σ a_t q_t ∈ W des Gesamtblocks; daraus folgt nicht, dass die zugehörigen fünf Terme allein einen abhängigen Teilkern bilden. Die Herkunft der benötigten W- und N-Anteile wurde nicht lokalisiert. Kein allgemeiner Satz über x oder die Trägergröße.

## 7. Reproduktion und Abbruch

Python 3.13.5, NumPy 2.3.5, Numba 0.65.1. Die ursprüngliche Rangroutine aus `old_search.py` wird nur in der Suche verwendet; die beiden unabhängigen Prüfer verwenden skalare Ganzzahlarithmetik. Die eingefrorenen Seed-Ordner `seeds/` und `seeds12/` sind Teil der Reproduktion. Die Rohdateien aller Hauptläufe, alle regulär gespeicherten H-Kandidaten, zusätzlich die High-Kandidaten und die ausgewählten Referenzkerne liegen im ZIP. In den Suchlogs ist der Zeitwert hardwareabhängig; die Zahl der Ziehungen ist fix.

```sh
for L in 13 12; do
  for p in 7 11 13; do
    python -u search_initial.py "$p" "$L" 5000 "${p}${L}1"
    python -u search.py "$p" "$L" 8000 "${p}${L}3"
    python -u partitions.py "$p" "$L" 5000 "${p}${L}5"
  done
done
python -u high_recheck_targeted.py 11 13 8000 11133
python -u high_recheck_targeted.py 13 13 8000 13133
python -u high_recheck_initial.py 11 12 5000 11121
python support.py
python high_supports.py
python signatures.py
python check.py $(python -c 'import json;print(" ".join(x["file"] for x in json.load(open("selected.json"))))')
python check.py high-11-13-11133-843-1.json high-13-13-13133-7467-1.json high-11-12-11121-1466-1.json
```

Die Stichprobenbudgets, die Wahl der Geradenpopulationen, die Caps für Gewichtsrichtungen und Partitionen, die Auswahl der gespeicherten Zeugen und der zusätzliche Invariantentest sind eigene Entscheidungen. Nicht erschöpfend: beliebige Geradenanordnungen in PG(2,p), sämtliche Rangmuster und Gewichtszuweisungen, mehrfache bzw. noch stärker überlappende Mutationen, beliebig viele Terme auf einer Gerade (insbesondere C beschränkt auf 2), größere lokale Umgruppierungen, lokale Codes N_c ⊋ M|_c, Nichtfächerrelationen. Auch innerhalb der gewählten Familien keine vollständige Aufzählung. Bei ℓ=12 ist C besonders dünn besetzt; die negativen Messungen dort sind schwächer als bei ℓ=13. H wurde nicht für alle 2.894 Blöcke vollständig enumeriert. Keine Aussage über andere Körper.

**Abbruch:** festes Hauptbudget für beide Breiten ausgeschöpft. Weil kein x=0-Block vorliegt, kein Tensor-JSON und keine Brent-Prüfung eines Zielverfahrens. Die mitgelieferten JSONs sind Kerne, keine Matrixmultiplikationsverfahren. Kein Lift, keine Lean-Arbeit, keine Repo-Änderung und kein Statuswechsel.

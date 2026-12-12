Außerhalb der Stufen, ungeprüft, kein Status.

# Moonshot B69 — binärer Block außerhalb der gewichtserzeugten Klasse

**Gerechnet (Programm), 12.12.2026. Ergebnis negativ in den untersuchten Familien; kein allgemeiner Ausschluss.** Kein Verfahren für ⟨3,2,14⟩ mit 69 Produkten über F₂ gefunden. Der kleinste tatsächlich gemessene Q-Defekt ist eins. Es gibt Kandidaten mit fünf zusätzlichen lokalen Dimensionen, D=18, e=2, W-Rang 27, aber U-Rang 41, und Kandidaten mit U-Rang 42, aber W-Rang 28 und einer Q-Abhängigkeit. Ein besonders kleiner Defektträger besteht aus zwei identischen vollständigen Rahmen. In einer weiteren Familie wurde auch eine echte zusätzliche rechte Relation außerhalb des von den Fächern erzeugten Raums gemessen.

**Neu gegenüber der Lesebasis:** vollständiger Ausschluss der 69er-Konstruktion durch Streichung beliebiger zwei der 17 Rang-zwei-Terme des konkreten binären F1-Kerns und anschließenden beliebigen zweidimensionalen rechten Quotienten. Das gilt auch für Quotienten, die nicht von Fächerrelationen erzeugt werden. Der Ausschluss betrifft nur diese feste Ausgangskonstruktion und den direkten Ergänzungsmechanismus, nicht alle 69-Produkte-Verfahren. Außerdem: unabhängige lokale Relationserzeugung an neu aufgebauten 15-Term-Geometrien, 100.000 randomisierte Greedy-Läufe, anschließend erschöpfende Quotiententests an deren besten Zwischenständen.

## 1. Lesestand, Umfang und technische Grenzen

Repo: `Justus42/matmul-rank-n2m`; festgelegter [Commit ba0038d54d90ba070da2875aad9db7e86b252129](https://github.com/Justus42/matmul-rank-n2m/commit/ba0038d54d90ba070da2875aad9db7e86b252129). Ausschließlich lesende GitHub-Abfragen; keine Repo-Änderung, kein Push, keine Lean-Arbeit. Der direkte Git-Klon im Rechencontainer war wegen fehlender DNS-Auflösung nicht möglich. Die Quelltexte wurden über die GitHub-Schnittstelle am festgelegten Ref abgerufen. Der folgende Code ist eigenständig, verwendet nur die eingebetteten Daten und benötigt keinen Repo-Zugriff. Aus den längeren Quellen wurden die auftragsrelevanten Abschnitte und die zentralen Such-/Rangfunktionen ausgewertet; dies ist keine vollständige erneute Gegenlesung aller Beweise oder SAT-Kodierungen.

Alle Pfade relativ zu `erkundung/steigung-fuenf/pappus/`:

| Datei | Blob-SHA |
|---|---|
| `claude/fable-dichte-bloecke-codes.md` | `67c72393c192646d49320ca06f4fb196aebe5fc8` |
| `claude/fable-eine-relation.md` | `577855fb567334b390b6c4f87b0652ac8b575c08` |
| `chatgpt-gegenlesung-eine-relation.md` | `e1a6f9d22ec8b26523f5d7eed5cb17eac0058eef` |
| `chatgpt-gegenlesung-satz-k-l.md` | `4518a6a64df4a6c07f8ea4e86c894feea72ac014` |
| `begleitchat-lesenotiz-fable-dichte-bloecke.md` | `3c5f82e48df3efb5402d16127c78f1121a66aeac` |
| `chatgpt-fano-f1.md` | `2fa391ce76bc1871a0923491f4af7e3a9710c1e0` |
| `3x2x16-r79-gf2.json` | `3dbe585a80a448dc1689a49288b8f0ce3579bd9a` |
| `chatgpt-pappus-m7.md` | `e5ef7d64874519d4445202fe4bc09bec05405721` |
| `antigravity-fano-sat/LIESMICH.md` | `9fc998b9cc939a89f051fac3a0c887e337c56044` |
| `antigravity-fano-sat/sat_cegar3.py` | `7ee67c0ad43fce047ead5cf3d9e554ada7676bd9` |
| `antigravity-fano-sat/search_model2_d16.py` | `236a69a1648c2b06bed0054a774d7b79d6190d96` |
| `antigravity-fano-sat/check_model2_d15.py` | `e85fec6e3c0a2d510b596213c1d0422993e3bfff` |
| `antigravity-fano-sat/check_delta2_and_orbits.py` | `d2404d53a12fcfa038260ded84dd329d3f182423` |
| `antigravity-fano-sat/model1_gf2_e2_ell14_best1_orbits.json` | `e07ed271fae049187c45c9216b8af8497821471d` |

[PR #1015](https://github.com/Justus42/matmul-rank-n2m/pull/1015) speichert die drei Orbit-Repräsentanten und die frühere SAT-Suche. [PR #1025](https://github.com/Justus42/matmul-rank-n2m/pull/1025) liefert die Warnung vor GKS/J als Ersatz für direkte Rangrechnungen. In diesem Lauf gibt es keinen Filter aus Satz K/L, kein GKS- oder H-Kriterium und keine ungeprüfte Kapazitätsschranke aus 𝔐. Alle Entscheidungen erfolgen anhand tatsächlich berechneter Räume. Antigravity-SAT wurde nicht erneut ausgeführt: `pysat`, `z3` und `ortools` waren in der lokalen Umgebung nicht verfügbar. Stattdessen exakte GF(2)-Bitelimination in Python und C++ sowie vollständige Aufzählungen der unten abgegrenzten Teilfamilien. Der Einzelinteraktionslauf endete deutlich vor zwei Stunden; keine fortlaufende Rechnung im Hintergrund. Kein Treffer, daher keine B69-JSON und keine behauptete B69-Brent-Prüfung.

## 2. Allgemeiner direkter Quotienten- und Ergänzungstest

**Hergeleitet und implementiert.** Für jeden Term t werden die linken Spalten g_t,h_t ∈ F₂³ und die rechten Zeilen r_t,s_t ∈ R betrachtet. Beide Paare müssen Rang zwei haben. Die dritte linke Spalte ist g+h, die dritte rechte Zeile r+s. Erzeuge in F₂³⊗R die vier Familien

- Q_t = g_t⊗r_t,
- P_{1,t} = g_t⊗s_t,
- P_{2,t} = h_t⊗r_t,
- P_{3,t} = (g_t+h_t)⊗(r_t+s_t).

W = P₁+P₂+P₃, U=W+Q. Prüfe getrennt

- `qdef = ℓ + dim W − dim U` (Kern der Q-Abbildung modulo W),
- `cross = Σ_i dim P_i − dim W` (Verlust der Farbdirektheit),
- `σ_actual = 3m − dim U` (tatsächlicher Gesamtrangdefekt),
- `x = 4ℓ − dim U − D` (Dimension von Rel/Fan im formalen 4ℓ-Koordinatenraum).

Die drei Defektzahlen sind nicht gleichbedeutend. Insbesondere beweist σ_actual=0 nicht die Q-Unabhängigkeit. Für die verwendete C5-Ergänzung sind `qdef=0`, `cross=0` und Rang zwei aller linken/rechten Rahmen die direkten Eingangskriterien; die Zeilen sollen den gesamten rechten Raum R aufspannen. Keine Voraussetzung N_c=M|_c.

Für einen farbigen Punkt c seien Ω_c seine Termindizes und y_{c,t} die zugehörigen rechten Eckzeilen. Dann werden die **tatsächlichen** Räume berechnet:

```
N_c = ker(F₂^{Ω_c} -> R, n |-> Σ_t n_t y_{c,t})
M = {w ∈ F₂^ℓ : w|_{Ω_c} ∈ N_c für jedes c}
D = Σ_c dim N_c; e = dim M
D0 = Σ_c dim(M|_{Ω_c}); Δ = D−D0
```

Jede lokale Relation wird in den formalen rechten 2ℓ-Raum eingebettet. Der Rang ihres Gesamtspanns N_fan wird explizit geprüft. Wegen der einzigen Dreieckskopplung am Term (r+s+(r+s)=0) gilt rank N_fan = D−e. Die volle rechte Relationsdimension ist 2ℓ−m; ihre Differenz zu D−e misst zusätzliche Nichtfächerrelationen auf der rechten Seite. Das ist von `x` im 4ℓ-Raum zu unterscheiden.

Die formale Fächerbilanz σ_f=2ℓ−2D+3e wird nur als solche ausgegeben. Allgemein ist σ0=3m−4ℓ+D und σ_actual=σ0+x. Erst wenn m=2ℓ−D+e, ist σ0=σ_f. Die Daten unten enthalten tatsächlich einen Fall, wo dies nicht gilt (C). Weder die 𝔐-Kapazitäten noch die Identität σ_actual=x werden außerhalb ihrer Voraussetzungen verwendet. `capacity.py` bestimmt an den Zeugen zusätzlich die tatsächlichen lokalen Schur-Ränge dim(N_c*L_c), deren Summe D̃, den globalen Schnittdimension ẽ, die Rang-/Graddefizite und die Rangsumme der Restriktionen auf jedes Punktpaar. Sie werden als Messwerte, nicht als globale Ausschlussfilter, verwendet.

**Ergänzung auch bei σ_actual>0.** Bei Q-Unabhängigkeit und Farbdirektheit wähle eine Basis von U aus allen Q_t und aus Eckvektoren, getrennt nach Farben. Ergänze diese durch Koordinatenvektoren e_a⊗e_b (also weitere zerlegbare Funktionale) zu einer Basis des ganzen 3m-Raums. Die üblichen C5-Korrekturen verwenden zwei Produkte pro ausgewähltem Eckvektor. Die zusätzlichen Koordinatenbasisvektoren benötigen genau zwei Produkte (die beiden inneren Matrixindices), mit dem jeweiligen dualen Ausgabevektor. Ihre dualen Ausgabevektoren annihilieren sämtliche ursprünglichen Q- und Eckvektoren, daher entstehen keine weiteren Korrekturen. Insgesamt ℓ+2(3m−ℓ)=6m−ℓ Produkte, selbst wenn U vorher nicht voll war. Diese Erweiterung der direkten Ergänzungsroutine ist durch den 9-Term-Fano-Keim mit σ_actual=1 positiv getestet (45 Produkte, alle 2916 Brent-Einträge stimmen). Sie ist kein 69er-Treffer. Code siehe `diagnose.py`.

### 2.1 Monotonie als sichere CEGAR-artige Abbruchregel

Sei L ein rechter Quotientenunterraum. Der Übergang R→R/L induziert eine lineare Abbildung

```
(F₂³⊗R)/W -> (F₂³⊗(R/L))/W_L.
```

Die Q-Abbildung im neuen Quotienten ist die Komposition der alten Q-Abbildung mit dieser Abbildung. Also kann qdef unter weiteren rechten Quotienten nicht sinken. Ebenso kann der Rang eines einzelnen rechten Zweierrahmens nicht wieder steigen. Das ist ein direkter Quotientenbeweis, unabhängig von 𝔐. Daher sind verlorene Q-Richtungen und Rang-zwei-Verluste sichere Ausschlussgründe, wenn nur weitere rechte Relationen hinzugefügt werden. Wichtig: Dies schließt nicht Umstrukturierungen aus, die alte Relationen aufgeben oder die Geometrie ändern.

## 3. Kontrollen

**Gerechnet.** Die 79 Produkte der Originaldatei wurden direkt über die GitHub-Schnittstelle eingelesen und in einer separaten JavaScript-Schleife komponentenweise geprüft: 192 Matrixeinheitenpaare, 9216 Brent-Gleichungen, 0 Fehler. Aus den ersten 17 Produkten wurden die vier Rahmenkoordinaten extrahiert (eingebettet als F1 in den Skripten). Die eigenständige Python-Ergänzung aus diesem Kern erzeugt wiederum 79 Produkte und besteht zwei Prüfungen: direkte Matrixeinheitenprüfung und ganzzahlige Tensorakkumulation mit anschließender Parität. Beide liefern 0 Abweichungen. Die Rechenbasis muss nicht identisch mit der ursprünglichen Dualbasis sein.

| Kontrolle | ℓ | m | D | e | P-Ränge | W | U | qdef | x | σ_actual |
|---|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|
| F1-79er | 17 | 16 | 20 | 2 | 11,11,9 | 31 | 48 | 0 | 0 | 0 |
| Orbit 0 (#1015) | 14 | 13 | 17 | 2 | 8,8,9 | 25 | 38 | 1 | 1 | 1 |
| Orbit 1 (#1015) | 14 | 13 | 17 | 2 | 8,8,9 | 25 | 38 | 1 | 1 | 1 |
| Orbit 2 (#1015) | 14 | 13 | 17 | 2 | 8,8,9 | 25 | 38 | 1 | 1 | 1 |

Alle drei Orbits wurden aus den 14 gefärbten Tripeln und beiden Gewichtswörtern im formalen rechten 28-Raum aufgebaut; nicht aus den vorgegebenen Rangzahlen. Alle behalten Rang zwei. D̃=34, ẽ=7 in allen drei Orbits. Die eindeutigen Q-Relationen sind (0-basierte Indizes) Orbit 0: {5,6,7,8,10,11,12,13}; Orbit 1/2: {4,5,6,7,9,10,11,12}. Damit ist die frühere Rangbarriere direkt reproduziert. Die orbitweite SAT-Klassifikation selbst wurde nicht neu geprüft.

## 4. Suche I: beliebige zwei Streichungen aus dem 79er, lokale Erweiterungen

**Vollständige Teilfamilie.** Streiche zwei der 17 F1-Terme (136 Möglichkeiten). Für jede Streichung bleibt der Spann der rechten Zeilen tatsächlich 16-dimensional. An jedem noch vorhandenen farbigen Punkt werden alle nichtnull Vektoren des Spanns seiner rechten Eckzeilen erzeugt. Führe für jedes Paar unabhängiger solcher Vektoren a,b den Quotienten R/⟨a,b⟩ aus; dedupliziere die Ebene anhand {a,b,a+b}. Die Vektoren dürfen von verschiedenen Punkten stammen. Auch wenn sie aus einem Punkt stammen, kann das Hinzufügen weitere lokale Relationen an anderen Punkten erzeugen. Die actual codes werden daher nach dem Quotienten neu bestimmt. Kein D-, e-, B1- oder H-Vorfilter.

Die direkte Rangrechnung nutzt rank(W+F₂³⊗L)−3 dim L und dieselbe Formel für U und die drei Farben. Dabei ist L die rechte Quotientenebene, nicht eine Gewichtslinie. Die Zuordnung zu den best cases wird im Python-Quotienten unabhängig gegenkontrolliert.

| Größe | Zahl |
|---|---:|
| Streichungen | 136 |
| verschiedene lokale Quotientenebenen je Streichung, summiert | 385.111 |
| davon Rang-zwei-Verlust | 298.598 |
| tatsächlich rangzweierhaltend | 86.513 |
| qdef=1 | 1.758 |
| qdef=2 | 49.036 |
| qdef=3 | 32.414 |
| qdef=4 | 3.305 |
| qdef=0 | 0 |

Die untersuchten Erweiterungsdimensionen sind **nachgerechnet**, nicht die Zahl hinzugefügter formaler Erzeuger:

| Δ | Kandidaten |
|---:|---:|
| 4 | 58 |
| 5 | 116 |
| 6 | 12.786 |
| 7 | 19.169 |
| 14 | 260 |
| 16 | 54.124 |

Die Erweiterungen liegen an vier bis elf verschiedenen farbigen Punkten. Tatsächliches e=0: 54.124; e=1: 32.215; e=2: 174. Also keine bloße Wiederholung der Klasse 𝔐. Die kleinsten Δ=1,2,3 kommen in dieser festen Streichungs-/Quotientenfamilie nicht vor; diese Werte sind damit nicht allgemein ausgeschlossen. Die ausführliche Kreuztabelle (qdef,e,Δ,Anzahl erweiterter Punkte) steht in den Rohdaten.

## 5. Suche II: vollständige beliebige zweidimensionale rechte Quotienten derselben 136 Streichungen

**Vollständiger Ausschluss, nicht nur lokale Ebene.** Für jeden verbliebenen 15-Term-Kern sind alle 65.535 nichtnull Richtungen v des rechten 16-Raums betrachtet. Verwirf v, wenn ein Zweierrahmen dadurch Rang verliert oder Q-Unabhängigkeit verloren geht. Eine mögliche gute Ebene muss aus drei zulässigen nichtnull Richtungen bestehen: andernfalls könnte die spätere Quotientierung die verlorene Q-Richtung bzw. den Rangverlust nicht reparieren (§2.1).

Alle Ebenen werden durch die eindeutig sortierte Folge a<b<a+b aufgezählt. Nach dem notwendigen Einzeldirektionsfilter wurden 266.584 Einzelrichtungen (summiert über 136 Kerne) und 8.616.736 Ebenen übrig gelassen. Für jede dieser Ebenen wurde der vollständige Quotientenrang von U und W, sowie Farbdirektheit berechnet. **Keine einzige hat qdef=0.** Insbesondere ist auch die allgemeinere Ergänzung mit σ_actual>0 nicht möglich.

Das ist ein erschöpfender Ausschluss aller zweidimensionalen rechten Quotienten dieser 136 konkreten Streichungen, einschließlich solcher, die nicht von lokalen Richtungen erzeugt werden. Er sagt nichts über andere Ausgangsrahmen, Änderungen der linken Geometrie nach der Streichung, neue 15-Term-Kerne oder 69-Produkte-Verfahren ohne dieses Kernregime. Die 8.616.736 sind nicht die Anzahl aller Ebenen im 16-Raum, sondern die Anzahl nach dem bewiesenen notwendigen Filter; es gibt keine Stichprobenlücke innerhalb dieser Familie.

## 6. Suche III: neu erzeugte lokale Codes und Nichtfächerrelationen

Hier ist der formale rechte Raum F₂³⁰, mit r_t,s_t als unabhängigen formalen Basisvektoren. Für feste linke Geometrie wird ein Relationsunterraum R_N sukzessive aufgebaut. Am Anfang sind W und U die tatsächlichen Spanne der formal erzeugten Eck- und Q-Vektoren. Eine weitere rechte Relation v fügt den drei Tensor-Kopien je v hinzu. Der Zustand enthält die drei Ränge direkt; kein Rückgriff auf σ_f oder das Gewichtscode-Modell als Ersatz für die Rangrechnung.

### 6.1 Erschöpfende kleine Startfamilien für Gewichtserweiterungen

Ziel: zunächst zwei Gewichtswörter verwenden, dann beliebige lokale Zusatzrelationen (auch an verschiedenen Punkten); für rank R_N=14 oder 15 wären alle Möglichkeiten für ein bzw. zwei unabhängige lokale Zusatzrichtungen getestet worden. Vorfilter ausschließlich tatsächliche Rang- und Quotientenbedingungen. Die Startfamilien sind vollständig durchlaufen:

- Alle drei Orbit-Repräsentanten, je ein beliebiger neuer Fano-Term (42 Möglichkeiten), alle vier neuen Gewichtsspalten einschließlich null, höchstens eine Änderung einer Gewichtsspalte. 30.744 Programmdurchläufe inkl. Mehrfachzählungen.
- Alle 136 F1-Streichungen; zwei beschränkte Gewichtsmutationen an beliebigen Stellen mit allen binären Zweieränderungen einschließlich null. 506.056 Programmdurchläufe inkl. Mehrfachzählungen.

| Startfamilie | rank R_N>16 | rank R_N<14 | Rang-zwei-Verlust im Rest | Q-Defekt im Rest | zulässig |
|---|---:|---:|---:|---:|---:|
| Orbit + 1 | 21.630 | 0 | 2.550 | 6.564 | 0 |
| F1 − 2 | 504.718 | 0 | 1.120 | 218 | 0 |

Deshalb gab es in genau diesen Startfamilien keine erweiterbaren Basiszustände. Diese Rechnung ersetzt keine SAT-Klassifikation für ℓ=15, e=2, Δ=1,2,3. Änderungen an mehr Gewichtsspalten oder völlig neue Gewichtswörter bleiben offen.

### 6.2 Stichproben: unabhängig von Gewichten erzeugte lokale Codes

**Randomisierte Greedy-Stichprobe, nicht vollständig.** 100.000 deterministisch reproduzierbare Läufe (`mt19937`, Seed 691225). Startgeometrien: F1 minus zwei zufällige Terme oder Orbit plus ein zufälliger Term; 0 bis 4 zufällige weitere Änderungen linker Rahmen. Wiederholte Tripel sind erlaubt. Keine vorgegebenen Gewichte. Alle nichttrivialen formalen Relationen in den Fächerräumen werden erzeugt, zufällig gemischt und einzeln aufgenommen, falls die echte Q-Abbildung injektiv bleibt und kein rechter Rahmen Rang verliert. Damit werden lokale Codes an mehreren Punkten unabhängig gewählt. Rang 16 wäre das Ziel m=14.

19.840.487 unabhängige Erweiterungsversuche (die jeweils den rechten Relationsrang erhöhen würden) wurden direkt geprüft. Kein Greedy-Lauf erreicht rank R_N=16. Endränge:

| rank R_N | m (formal) | Läufe |
|---:|---:|---:|
| 15 | 15 | 3.868 |
| 14 | 16 | 35.059 |
| 13 | 17 | 40.924 |
| 12 | 18 | 16.498 |
| 11 | 19 | 3.244 |
| 10 | 20 | 378 |
| 9 | 21 | 26 |
| 8 | 22 | 3 |

**Vollständiger letzter Erweiterungsschritt, bedingt auf diese Zwischenstände.** Alle 3.868 Zustände mit rank R_N=15 wurden anschließend auf jede der 32.767 nichtnull rechten Quotientenrichtungen geprüft (126.742.756 Richtungen insgesamt). Das sind beliebige rechte Relationen, nicht nur lokale Fächerrelationen. Vorherige W/U/Farbränge: 3.862 mit (W,U,cross)=(30,45,0), 6 mit (29,44,1). Keine einzige Erweiterungsrichtung erhält Q-Unabhängigkeit und alle Rang-zwei-Rahmen. Damit ist der letzte Schritt bei diesen Zwischenständen vollständig ausgeschlossen.

### 6.3 Stichproben plus vollständiger zweiter Erweiterungsschritt

Zusätzlich wurden die ersten 256 rank-14-Endzustände einer reproduzierbaren Stichprobe von 1.000 Greedy-Läufen ausgewählt. Für jeden dieser m=16-Zwischenstände wurden alle 65.535 Richtungen (16.776.960 insgesamt) geprüft. Das Histogramm der rangzweierhaltenden, Q-injektivitätserhaltenden Richtungen je Zustand ist:

| zulässige Einzelrichtungen | Zustände |
|---:|---:|
| 0 | 170 |
| 2 | 6 |
| 4 | 15 |
| 8 | 19 |
| 16 | 36 |
| 20 | 1 |
| 32 | 9 |

In keinem der 256 Fälle enthalten die zulässigen Richtungen ein vollständiges Tripel a,b,a+b. Folglich bleibt keine zweidimensionale Quotientenebene für den zweiten Schritt übrig. Vollständiger Ausschluss für diese 256 Zustände; die Stichprobe der Zustände selbst ist nicht vollständig. Im Code steht eine Begrenzung auf eine Million Ebenen je Zustand; sie wurde in keinem dieser Läufe erreicht (0 abgeschnittene Zustände).

## 7. Beste Kerne, tatsächliche Relationsräume und Schnittdiagnose

Die folgenden fünf repräsentativen Zeugen kommen aus Suche I. A ist am Ziel W=27, B hat vollen Gesamtrang und Farbdirektheit, C enthält zusätzlich eine echte Nichtfächerrelation im rechten Raum, D hat e=0 und Δ=16, E hat einen zusätzlichen Verlust der Farbdirektheit. **Kein einziger erfüllt den direkten Ergänzungstest.**

| Zeuge | entfernte F1-Terme; Quotientenbasis | m | P | W | U | D | e | Δ | x | qdef | σ_actual | cross |
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| A | 2,5; 3689,53767 | 14 | 10,9,8 | 27 | 41 | 18 | 2 | 5 | 1 | 1 | 1 | 0 |
| B | 0,1; 2281,49927 | 14 | 10,10,8 | 28 | 42 | 17 | 1 | 6 | 1 | 1 | 0 | 0 |
| C | 2,4; 3689,53767 | 14 | 10,10,8 | 28 | 42 | 17 | 2 | 4 | 1 | 1 | 0 | 0 |
| D | 0,10; 3689,41040 | 14 | 10,11,8 | 28 | 42 | 16 | 0 | 16 | 2 | 1 | 0 | 1 |
| E | 0,6; 3689,41040 | 14 | 10,10,8 | 27 | 41 | 17 | 1 | 7 | 2 | 1 | 1 | 1 |

Die angegebenen Dezimalzahlen kodieren binäre Bitvektoren in der unveränderten 16-dimensionalen Originalbasis des F1-Kerns. Die Termindizes sind 0-basiert; die Streichungsindizes beziehen sich auf die Originaldatei, die Relationsträger unten auf die neue 15er-Liste.

| Zeuge | D̃ | ẽ | rank N_fan | rank N_total | σ_f | σ0 | erweiterte Punkte | Σ(2k_c−k̃_c) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| A | 33 | 4 | 16 | 16 | 0 | 0 | 5 | 3 |
| B | 34 | 4 | 16 | 16 | −1 | −1 | 6 | 0 |
| C | 31 | 4 | 15 | 16 | 2 | −1 | 4 | 3 |
| D | 31 | 1 | 16 | 16 | −2 | −2 | 9 | 1 |
| E | 34 | 5 | 16 | 16 | −1 | −1 | 7 | 0 |

Hier ist k_c=dim N_c, k̃_c=dim(N_c*L_c). Die volle lokale Kapazitäts-/Paarrestriktionstabelle wird durch `capacity.py` erzeugt. A und B bestehen alle tatsächlichen Paar-Rangsummenprüfungen, C hat zwei Einzelfallverluste, D keinen, E einen. B hat keinen lokalen B1-Defekt, aber dennoch qdef=1. Das ist ein direktes Beispiel dafür, warum eine lokale Kapazitätsrechnung den tatsächlichen Quotiententest nicht ersetzt. C illustriert die Gefahr der alten Bilanz: m=14, rank N_total=16, rank N_fan=15; also eine zusätzliche rechte Nichtfächerrelation, σ_f=2, während σ_actual=0. Die formale Fächerbilanz ist hier nicht die tatsächliche Lücke.

### 7.1 Konkreter kleinstmöglicher Relationsträger in A und C

**Gerechnet.** A hat nach dem Quotienten zwei vollständig identische Rahmen an den neuen Termen 0 und 7:

```
(g,h,r,s)_0 = (g,h,r,s)_7 = (1,5,2304,3968)
```

Folglich Q_0+Q_7=0, schon als Vektorgleichung, nicht nur modulo W. Der zweielementige Teilkern trägt genau diesen Defekt. Seine vier Erzeuger spannen Rang 4, seine W-Ecken Rang 3; D'=3 und x'=8−4−3=1. Jeder einzelne Term ist rangzwei und hat qdef=0, also ist der Zweitermträger minimal. In der vollen 15er-Liste ergibt sich dieselbe Q-Relation mit Bitmaske 129. Auch bei C ist {0,7} der minimale Defektträger. Das beweist keinen Ausschluss außerhalb der beiden Rahmen und der jeweiligen Quotienten; es identifiziert aber den konkreten Reparaturbedarf (die beiden rechten Rahmen müssen verschieden bleiben).

### 7.2 B: voller Gesamtrang, keine lokale B1-Lücke, dennoch echte Q-Abhängigkeit

B hat Q-Koeffiziententräger {2,3,5,6,7,8}. Dieser Träger allein muss nicht sämtliche benötigten Eckkoeffizienten tragen. Die Nichtfächerrelation hat in der gewählten Repräsentantenbasis Termträger {1,2,3,4,5,6,7,8}. Es gibt zwei kleinste Teilkerne mit qdef>0 bzw. x>0:

```
{1,2,3,5,6,7,8}
{2,3,4,5,6,7,8}
```

Für A, B und C wurden jeweils alle 32.767 nichtleeren Teilmengen auf ihren tatsächlichen W-/U-Rang, D' und x' geprüft. Zahl der defekten Teilmengen: A 8.192, B 384, C 8.192. Die beiden minimalen B-Träger sind damit nicht bloß greedy-minimal, sondern größenminimal. Die Rechnungen verwenden die eingeschränkten tatsächlichen rechten Zeilen; der Quotient wird nicht künstlich durch Weglassen von Bedingungen aus 𝔐 vergrößert. Die Teilmengenhistogramme stehen im Anhang.

### 7.3 Einschätzung und offen

- Der F1-Kern lässt sich durch bloße Streichung zweier Terme plus weiteren rechten Quotienten nicht zum B69 verkürzen, selbst bei beliebigen Nichtfächerrelationen. Eine neue Geometrie oder der Austausch (statt nur Hinzufügen) früherer Relationen ist nötig, wenn man in diesem Kernregime bleibt.
- Der aussichtsreichste konkrete Befund ist A: alle Zielwerte bis auf eine Q-Richtung. Seine Erweiterungen an fünf Punkten lösen aber einen vollständigen Rahmenkollaps aus. Eine Reparatur muss mindestens eine dieser identischen rechten Rahmenzeilen wieder trennen und zugleich 14 rechte Dimensionen, Farbdirektheit und Q-Injektivität bewahren. Ein weiterer Quotient allein kann dies nicht.
- B zeigt den anderen Defekttyp: Q hängt von Eckfunktionen ab, obwohl U bereits vollen Rang hat, alle B1-Schur-Ränge lokal maximal und die Farbsumme direkt sind. Der direkte Q-Test ist zwingend.
- Der nächste gezielte Suchschritt wäre eine Rückwärts-/Austauschsuche im rechten Relationsgrassmannian: vom rank-16-Relationsraum A/B je eine Relation aufgeben und eine andere einfügen, dabei auch unabhängige Änderungen mehrerer N_c zulassen. Geeignet sind CEGAR-Klauseln aus den tatsächlich gefundenen Q-Relationsträgern, nicht aus hypothetischer Gewichtsklassenzugehörigkeit. Nicht ausgeführt in diesem Lauf. Ebenso offen: vollständige SAT-Suche für allgemeine 15-Term-Geometrien, kleine Δ=1,2,3 außerhalb der festen Startfamilien, und Verfahren ganz ohne C5-/Fächerkernregime.

**Schlussurteil:** B69 offen. Die gemessene Barriere ist qdef≥1 in allen abgeschlossenen Teilfamilien; aus den Stichproben folgt keine allgemeine Ranguntergrenze von 70. Für die Einreichung ergibt sich kein neuer binärer Obergrenzensatz.

## 8. Reproduktion

Umgebung: Python 3.13.5, g++ 14.2.0, C++17 (`unsigned __int128` für die 90 formalen Tensorkoordinaten). Kein Gleitkomma, keine Zufallsbibliothek außer C++ `mt19937` in den ausdrücklich als Stichprobe gekennzeichneten Läufen. Alle Quelltexte unten in getrennte Dateien mit dem jeweils angegebenen Namen in dasselbe lokale Arbeitsverzeichnis kopieren.

```sh
g++ -O3 -std=c++17 scan.cpp -o scan
./scan > scan.txt
g++ -O3 -std=c++17 delta.cpp -o delta
./delta > delta.txt
g++ -O3 -std=c++17 allproj.cpp -o allproj
./allproj > allproj.txt
g++ -O3 -std=c++17 local.cpp -o local
./local 0 > local0.txt
./local 1 > local1.txt
./local 3 100000 > local3-large.txt
./local 4 1000 > local4.txt
python diagnose.py > diagnose.txt
python capacity.py > capacity.txt
```

`search.py` ist die Python-Bitbibliothek und enthält auch eine langsamere Vorversion der lokalen Streichungssuche; für den vollständigen Lauf die C++-Programme verwenden. `diagnose.py` rekonstruiert alle Kontrollen und Zeugen aus den eingebetteten Rahmen, liefert `diagnose.json` und prüft die eigenständige Ergänzung des 79ers und des kleineren Fano-Keims. `capacity.py` erzeugt die volle lokale Kapazitätstabelle in `capacity.json`. Die ursprüngliche 79er-JSON kann zusätzlich direkt aus dem festgelegten Commit geladen und mit `diagnose.verify` geprüft werden. `allproj.cpp` inkludiert `scan.cpp`; die Compilerwarnung über `oldmain` betrifft nur die unbenutzte umbenannte Funktion.

### 8.1 Programme (vollständig)

#### `search.py`

```python
from itertools import combinations,product
from collections import defaultdict,Counter
from functools import reduce
from operator import xor
import json,random,time
X=lambda seq:reduce(xor,seq,0)
def bits(x):
 while x:
  b=x&-x;yield b.bit_length()-1;x^=b
def basis(rows):
 B={}
 for x in rows:
  while x:
   k=x.bit_length()-1
   if k in B:x^=B[k]
   else:B[k]=x;break
 return B
def rank(rows):return len(basis(rows))
def reducev(x,B):
 for k in sorted(B,reverse=True):
  if x>>k&1:x^=B[k]
 return x
def span(rows):
 s=[0]
 for r in basis(rows).values():s += [v^r for v in s]
 return s
def quotient(rows,n):
 B=basis(rows);free=[i for i in range(n) if i not in B]; im=[sum(((reducev(1<<j,B)>>k)&1)<<i for i,k in enumerate(free)) for j in range(n)]
 return im,len(free)
def apply(x,im):return X(im[i] for i in bits(x))
def null(rows,n):
 # kernel of equations over bit variables
 B=basis(rows);free=[i for i in range(n) if i not in B];out=[]
 for j in free:
  x=1<<j
  for k in sorted(B):
   if (B[k]&x).bit_count()%2:x|=1<<k
  out.append(x)
 return out
def outer(g,r,m):return X(r<<(i*m) for i in bits(g))
def groups(c):
 d=defaultdict(list)
 for j,(g,h,r,s) in enumerate(c):
  for i,(p,v) in enumerate(((g,s),(h,r),(g^h,r^s))):d[i,p].append((j,v))
 return d
def measure(c,m,details=False):
 ell=len(c); z=[[],[],[],[]]
 for g,h,r,s in c:
  for b,(a,v) in zip(z,((g,r),(g,s),(h,r),(g^h,r^s))):b.append(outer(a,v,m))
 W=sum(z[1:],[]);rw=rank(W);ru=rank(z[0]+W);p=[rank(a) for a in z[1:]]
 mr=rank([v for _,_,r,s in c for v in (r,s)]);bad=sum(not r or not s or r==s for _,_,r,s in c)
 out=dict(ell=ell,m=mr,P=p,W=rw,U=ru,qdef=ell+rw-ru,defU=3*m-ru,cross=sum(p)-rw,bad=bad)
 if details:
  N={};constraints=[]
  for (i,p),jv in groups(c).items():
   ids,vs=zip(*jv);eq=[sum(((v>>k)&1)<<j for j,v in jv) for k in range(m)];N[i,p]=null(eq,ell) # replace by supported null
   mask=sum(1<<j for j in ids);N[i,p]=null(eq+[1<<j for j in range(ell) if not mask>>j&1],ell);constraints+=eq
  M=null(constraints,ell);D=sum(map(len,N.values()));e=len(M);out.update(D=D,e=e,delta=sum(len(v)-rank([w&sum(1<<j for j,_ in groups(c)[k]) for w in M]) for k,v in N.items()),x=4*ell-D-ru, sigma=3*m-ru, N={str(k):v for k,v in N.items()},M=M)
 return out
def project(c,rel,m):
 im,d=quotient(rel,m);return [(g,h,apply(r,im),apply(s,im)) for g,h,r,s in c],d
def formal(gh):return [(g,h,1<<(2*j),1<<(2*j+1)) for j,(g,h) in enumerate(gh)]
def localquot(gh,M,extra=[]):
 c=formal(gh);rels=[]
 for (i,p),jv in groups(c).items():
  for w in M:rels.append(X(v for j,v in jv if w>>j&1))
 rels+=extra
 return project(c,rels,2*len(gh))
F1=[(1,5,49927,52206),(1,6,2176,52096),(1,7,58,110),(2,5,49923,3),(2,6,2184,1),(2,7,26,2),(3,5,4,80),(3,6,8,16),(3,7,32,64),(1,5,4352,6016),(1,4,29696,56320),(2,6,128,1536),(2,5,256,512),(2,4,13312,1024),(3,6,2048,40960),(3,5,4096,8192),(3,4,16384,32768)]
ORB=[([(1,2),(1,5),(1,6),(2,5),(2,6),(5,1),(5,1),(5,2),(5,2),(5,6),(6,1),(6,1),(6,2),(6,2)], [1,1,1,1,1,2,3,2,3,1,2,3,2,3]), ([(1,2),(1,6),(2,5),(2,6),(5,1),(5,1),(5,2),(5,2),(5,6),(6,1),(6,1),(6,2),(6,2),(6,5)],[1,1,1,1,2,3,2,3,1,2,3,2,3,1]), ([(1,2),(1,5),(2,1),(2,6),(5,1),(5,1),(5,2),(5,2),(5,6),(6,1),(6,1),(6,2),(6,2),(6,5)],[1,1,1,1,2,3,2,3,1,2,3,2,3,1])]
# point indices are translated to actual 3-bit vectors, reversing orientation of source coordinates immaterial.
ORB=[([(a+1,b+1) for a,b in gh], [sum(((v>>i)&1)<<j for j,v in enumerate(w)) for i in range(2)]) for gh,w in ORB]
def short(c,keep):
 b=list(basis(v for _,_,r,s in c for v in (r,s)).values());n=len(b);mp={v:i for i,v in enumerate(b)}
 # simple basis coordinates using augmented elimination
 B={}
 for i,v in enumerate(b):
  x,y=v,1<<i
  while x:
   k=x.bit_length()-1
   if k in B:a,t=B[k];x^=a;y^=t
   else:B[k]=(x,y);break
 def coord(v):
  y=0
  while v:
   a,t=B[v.bit_length()-1];v^=a;y^=t
  return y
 return [(g,h,coord(r),coord(s)) for g,h,r,s in c],n
def local_dirs(c):return sorted({v for jv in groups(c).values() for v in span(v for _,v in jv) if v})
def ishit(s):return s['m']==14 and not s['bad'] and not s['qdef'] and not s['cross'] and s['W']==27 and s['U']==42
BEST={};hist=Counter();tested=0

def record(c,m,origin):
 global tested
 s=measure(c,m);tested+=1
 if m!=14 or s['m']!=14 or s['bad']:return False
 hist[(s['qdef'],s['defU'],s['cross'],s['W'])]+=1
 key=(s['qdef'],s['defU'],s['cross'],abs(s['W']-27))
 if key not in BEST:
  full=measure(c,m,True);BEST[key]=dict(origin=origin,core=c,stats=full)
  if key==min(BEST):print('BEST',key,origin,full,flush=True)
 if ishit(s):
  print('HIT',origin,flush=True);return True
 return False

def main():
 print('F1',measure(F1,16,True),flush=True)
 for i,(gh,M) in enumerate(ORB):
  c,m=localquot(gh,M);print('orbit',i,measure(c,m,True),flush=True)
 # Fixed F1 deletion geometry, two-dimensional quotients generated by local directions.
 for rem in combinations(range(17),2):
  c=[t for j,t in enumerate(F1) if j not in rem]; c,m=short(c,None)
  if m<14 or m>16:continue
  dirs=local_dirs(c); seen=set()
  if m==14:sets=[()]
  elif m==15:sets=[(v,) for v in dirs]
  else:sets=combinations(dirs,2)
  for rel in sets:
   if len(rel)==2:
    k=tuple(sorted([*rel,X(rel)]));
    if k in seen:continue
    seen.add(k)
   cc,d=project(c,rel,m)
   if record(cc,d,('F1 delete',rem,'m0',m,'rel',rel)):break
  if any(k[0:3]==(0,0,0) and k[3]==0 for k in BEST):break
 print('F1 total tested',tested,'hist',sorted(hist.items()),flush=True)
 json.dump(dict(tested=tested,hist=[(k,v) for k,v in hist.items()],best=list(BEST.values())),open('results.json','w'),indent=2)
if __name__=='__main__':main()

```

#### `scan.cpp`

```cpp
#include <bits/stdc++.h>
using namespace std; using U=uint64_t;
struct B{ U a[48]={};int n=0;void add(U x){while(x){int k=63-__builtin_clzll(x);if(a[k])x^=a[k];else{a[k]=x;n++;break;}}}};
U out(int g,int r){U x=0;for(int i=0;i<3;i++)if(g>>i&1)x^=U(r)<<(16*i);return x;}
int F[17][4]={{1,5,49927,52206},{1,6,2176,52096},{1,7,58,110},{2,5,49923,3},{2,6,2184,1},{2,7,26,2},{3,5,4,80},{3,6,8,16},{3,7,32,64},{1,5,4352,6016},{1,4,29696,56320},{2,6,128,1536},{2,5,256,512},{2,4,13312,1024},{3,6,2048,40960},{3,5,4096,8192},{3,4,16384,32768}};
int main(){map<array<int,4>,long long>hist;map<array<int,4>,array<int,4>>rep;long long tests=0,bad=0;int hits=0;for(int i=0;i<17;i++)for(int j=i+1;j<17;j++){
 B W,T,P[3];set<int>ds;vector<int>local[3][8];vector<int>term;
 for(int k=0;k<17;k++)if(k!=i&&k!=j){auto [g,h,r,s]=F[k];term.insert(term.end(),{r,s,r^s});int x[]={g,h,g^h},y[]={s,r,r^s};for(int c=0;c<3;c++){U z=out(x[c],y[c]);P[c].add(z);W.add(z);T.add(z);local[c][x[c]].push_back(y[c]);}T.add(out(g,r));}
 for(int c=0;c<3;c++)for(int p=1;p<8;p++){set<int>sp={0};for(int v:local[c][p]){vector<int>z;for(int t:sp)z.push_back(t^v);sp.insert(z.begin(),z.end());}sp.erase(0);ds.insert(sp.begin(),sp.end());}
 set<array<int,3>> seen;for(int a:ds)for(int b:ds)if(a<b){array<int,3>q={a,b,a^b};sort(q.begin(),q.end());if(!seen.insert(q).second)continue;tests++;if(any_of(term.begin(),term.end(),[&](int x){return x==a||x==b||x==(a^b);})){bad++;continue;}
 B w=W,t=T,p[3]={P[0],P[1],P[2]};for(int c=0;c<3;c++)for(int v:{a,b}){U z=U(v)<<(16*c);w.add(z);t.add(z);for(auto &u:p)u.add(z);}int rw=w.n-6,ru=t.n-6,cross=p[0].n+p[1].n+p[2].n-18-rw;array<int,4>key={15+rw-ru,42-ru,cross,rw};hist[key]++;rep.try_emplace(key,array<int,4>{i,j,a,b});if(key==array<int,4>{0,0,0,27}){cout<<"HIT "<<i<<' '<<j<<' '<<a<<' '<<b<<endl;hits++;}}
 }
 cout<<"tests "<<tests<<" bad "<<bad<<" hits "<<hits<<endl;for(auto [k,v]:hist){for(auto x:k)cout<<x<<' ';cout<<v<<" : ";for(auto x:rep[k])cout<<x<<' ';cout<<'\n';}}

```

#### `delta.cpp`

```cpp
#include <bits/stdc++.h>
using namespace std; using U=uint64_t;
struct B{ U a[48]={};int n=0;void add(U x){while(x){int k=63-__builtin_clzll(x);if(a[k])x^=a[k];else{a[k]=x;n++;break;}}}};
U out(int g,int r){U x=0;for(int i=0;i<3;i++)if(g>>i&1)x^=U(r)<<(16*i);return x;}
int F[17][4]={{1,5,49927,52206},{1,6,2176,52096},{1,7,58,110},{2,5,49923,3},{2,6,2184,1},{2,7,26,2},{3,5,4,80},{3,6,8,16},{3,7,32,64},{1,5,4352,6016},{1,4,29696,56320},{2,6,128,1536},{2,5,256,512},{2,4,13312,1024},{3,6,2048,40960},{3,5,4096,8192},{3,4,16384,32768}};
U red(U x,const B& b){for(int k=47;k>=0;k--)if(b.a[k] && (x>>k&1))x^=b.a[k];return x;}
map<array<int,4>,long long> dh;map<array<int,4>,array<int,4>> dr;
void stats(int i,int j,int a,int b,int qdef){B ker;ker.add(a);ker.add(b);B global;vector<int>ids[3][8];vector<int>vv[3][8];for(int k=0,t=0;k<17;k++)if(k!=i&&k!=j){auto[g,h,r,s]=F[k];int x[]={g,h,g^h},y[]={s,r,r^s};for(int c=0;c<3;c++){ids[c][x[c]].push_back(t);vv[c][x[c]].push_back(red(y[c],ker));}t++;}int D=0;int dloc[3][8]={};for(int c=0;c<3;c++)for(int p=1;p<8;p++){auto&v=vv[c][p];auto&z=ids[c][p];B r;for(int x:v)r.add(x);D+=dloc[c][p]=v.size()-r.n;for(int k=0;k<16;k++){int eq=0;for(int h=0;h<(int)v.size();h++)if(v[h]>>k&1)eq|=1<<z[h];global.add(eq);}}
 vector<int>M;for(int k=0;k<15;k++)if(!global.a[k]){int x=1<<k;for(int p=0;p<15;p++)if(global.a[p]&&(__builtin_popcountll(global.a[p]&x)%2))x|=1<<p;M.push_back(x);}int D0=0,points=0;for(int c=0;c<3;c++)for(int p=1;p<8;p++){int mask=0;for(int x:ids[c][p])mask|=1<<x;B r;for(int x:M)r.add(x&mask);D0+=r.n;points+=(dloc[c][p]>r.n);}array<int,4>key={qdef,(int)M.size(),D-D0,points};dh[key]++;dr.try_emplace(key,array<int,4>{i,j,a,b});}
int main(){map<array<int,4>,long long>hist;map<array<int,4>,array<int,4>>rep;long long tests=0,bad=0;int hits=0;for(int i=0;i<17;i++)for(int j=i+1;j<17;j++){
 B W,T,P[3];set<int>ds;vector<int>local[3][8];vector<int>term;
 for(int k=0;k<17;k++)if(k!=i&&k!=j){auto [g,h,r,s]=F[k];term.insert(term.end(),{r,s,r^s});int x[]={g,h,g^h},y[]={s,r,r^s};for(int c=0;c<3;c++){U z=out(x[c],y[c]);P[c].add(z);W.add(z);T.add(z);local[c][x[c]].push_back(y[c]);}T.add(out(g,r));}
 for(int c=0;c<3;c++)for(int p=1;p<8;p++){set<int>sp={0};for(int v:local[c][p]){vector<int>z;for(int t:sp)z.push_back(t^v);sp.insert(z.begin(),z.end());}sp.erase(0);ds.insert(sp.begin(),sp.end());}
 set<array<int,3>> seen;for(int a:ds)for(int b:ds)if(a<b){array<int,3>q={a,b,a^b};sort(q.begin(),q.end());if(!seen.insert(q).second)continue;tests++;if(any_of(term.begin(),term.end(),[&](int x){return x==a||x==b||x==(a^b);})){bad++;continue;}
 B w=W,t=T,p[3]={P[0],P[1],P[2]};for(int c=0;c<3;c++)for(int v:{a,b}){U z=U(v)<<(16*c);w.add(z);t.add(z);for(auto &u:p)u.add(z);}int rw=w.n-6,ru=t.n-6,cross=p[0].n+p[1].n+p[2].n-18-rw;array<int,4>key={15+rw-ru,42-ru,cross,rw};stats(i,j,a,b,key[0]);hist[key]++;rep.try_emplace(key,array<int,4>{i,j,a,b});if(key==array<int,4>{0,0,0,27}){cout<<"HIT "<<i<<' '<<j<<' '<<a<<' '<<b<<endl;hits++;}}
 }
 for(auto [k,v]:dh){cout<<"delta ";for(int x:k)cout<<x<<" ";cout<<v<<" : ";for(int x:dr[k])cout<<x<<" ";cout<<"\n";}cout<<"tests "<<tests<<" bad "<<bad<<" hits "<<hits<<endl;for(auto [k,v]:hist){for(auto x:k)cout<<x<<' ';cout<<v<<" : ";for(auto x:rep[k])cout<<x<<' ';cout<<'\n';}}

```

#### `allproj.cpp`

```cpp
#define main oldmain
#include "scan.cpp"
#undef main
U red(U x,const B& b){for(int k=47;k>=0;k--)if(b.a[k] && (x>>k&1))x^=b.a[k];return x;}
int rank3(U a,U b,U c){int n=0;U v[]={a,b,c};for(int i=0;i<3;i++){if(!v[i])continue;n++;int k=63-__builtin_clzll(v[i]);for(int j=i+1;j<3;j++)if(v[j]>>k&1)v[j]^=v[i];}return n;}
int main(){map<array<int,4>,long long>hist;map<array<int,4>,array<int,4>>rep;long long tests=0,bad=0,ones=0;int hits=0;for(int i=0;i<17;i++)for(int j=i+1;j<17;j++){
 B W,T,P[3];set<int>ds;vector<int>local[3][8];set<int>term;
 for(int k=0;k<17;k++)if(k!=i&&k!=j){auto [g,h,r,s]=F[k];term.insert({r,s,r^s});int x[]={g,h,g^h},y[]={s,r,r^s};for(int c=0;c<3;c++){U z=out(x[c],y[c]);P[c].add(z);W.add(z);T.add(z);local[c][x[c]].push_back(y[c]);}T.add(out(g,r));}
 vector<int>good;bool isgood[65536]={};for(int v=1;v<65536;v++)if(!term.count(v)){
 U a=red(v,W),b=red(U(v)<<16,W),c=red(U(v)<<32,W),A=red(v,T),Bv=red(U(v)<<16,T),C=red(U(v)<<32,T);
 if(rank3(a,b,c)==rank3(A,Bv,C)){good.push_back(v);isgood[v]=true;}}
 ones+=good.size();cout<<"one "<<i<<' '<<j<<' '<<good.size()<<endl;
 for(int a:good)for(int b:good)if(a<b&&(a^b)>b&&isgood[a^b]){tests++;
 B w=W,t=T,p[3]={P[0],P[1],P[2]};for(int c=0;c<3;c++)for(int v:{a,b}){U z=U(v)<<(16*c);w.add(z);t.add(z);for(auto &u:p)u.add(z);}int rw=w.n-6,ru=t.n-6,cross=p[0].n+p[1].n+p[2].n-18-rw;array<int,4>key={15+rw-ru,42-ru,cross,rw};hist[key]++;rep.try_emplace(key,array<int,4>{i,j,a,b});if(key==array<int,4>{0,0,0,27}){cout<<"HIT "<<i<<' '<<j<<' '<<a<<' '<<b<<endl;hits++;}}
 }
 cout<<"tests "<<tests<<" one "<<ones<<" hits "<<hits<<endl;for(auto [k,v]:hist){for(auto x:k)cout<<x<<' ';cout<<v<<" : ";for(auto x:rep[k])cout<<x<<' ';cout<<'\n';}}

```

#### `local.cpp`

```cpp
#include <bits/stdc++.h>
using namespace std; using U=__uint128_t;using I=uint32_t;
int hi(U v){auto h=uint64_t(v>>64);return h?127-__builtin_clzll(h):63-__builtin_clzll(uint64_t(v));}
template<int N>struct B{U a[N]={};int n=0;bool add(U x){while(x){int k=hi(x);if(a[k])x^=a[k];else{a[k]=x;n++;return true;}}return false;}U red(U x)const{for(int k=N-1;k>=0;k--)if(a[k]&&(x>>k&1))x^=a[k];return x;}};
U out(int g,I r){U x=0;for(int i=0;i<3;i++)if(g>>i&1)x^=U(r)<<(30*i);return x;}
struct Geo{vector<pair<int,int>> gh;vector<vector<I>> fan;vector<I> cand,term;B<90> W,T,P[3];Geo(vector<pair<int,int>> g):gh(g){vector<I>f[3][8];for(int j=0;j<15;j++){auto[a,b]=gh[j];I r=1u<<(2*j),s=r<<1;term.insert(term.end(),{r,s,r^s});int x[]={a,b,a^b};I y[]={s,r,r^s};for(int c=0;c<3;c++){f[c][x[c]].push_back(y[c]);U z=out(x[c],y[c]);W.add(z);T.add(z);P[c].add(z);}T.add(out(a,r));}for(auto&c:f)for(auto&p:c)if(!p.empty()){fan.push_back(p);vector<I>sp={0};for(I v:p){int n=sp.size();for(int i=0;i<n;i++)sp.push_back(v^sp[i]);}for(I v:sp)if(__builtin_popcount(v)>1)cand.push_back(v);}sort(cand.begin(),cand.end());cand.erase(unique(cand.begin(),cand.end()),cand.end());}
};
struct State{B<30> R;B<90> W,T;State(const Geo&g):W(g.W),T(g.T){}bool add(I v){if(!R.add(v))return false;for(int c=0;c<3;c++){U x=U(v)<<(30*c);W.add(x);T.add(x);}return true;}int qdef()const{return 15+W.n-T.n;}int gap()const{return 90-T.n;}bool good(const Geo&g)const{if(qdef())return false;for(I v:g.term)if(!R.red(v))return false;return true;}int cross(const Geo&g)const{int p=0;for(auto a:g.P){for(U v:R.a)if(v)for(int c=0;c<3;c++)a.add(v<<(30*c));p+=a.n-3*R.n;}return p-(W.n-3*R.n);}};
map<array<int,3>,long long> basehist;
long long bases=0,eligible=0,ext=0,hit=0;map<array<int,4>,long long>hist;map<array<int,4>,string> reps;mt19937 rng(691225);bool save(const Geo&g,const State&s,vector<I>M,vector<I>extra,string origin){if(s.R.n!=16)return false;int cross=s.cross(g),rw=s.W.n-48,ru=s.T.n-48;array<int,4>k={s.qdef(),42-ru,cross,rw};hist[k]++;if(!reps.count(k)){ostringstream o;o<<origin<<" gh ";for(auto[a,b]:g.gh)o<<a<<','<<b<<' ';o<<" M ";for(auto v:M)o<<v<<' ';o<<" extra ";for(auto v:extra)o<<v<<' ';o<<" R ";for(auto v:s.R.a)if(v)o<<uint32_t(v)<<' ';reps[k]=o.str();if(s.qdef()<=1)cout<<"BEST "<<k[0]<<' '<<k[1]<<' '<<k[2]<<' '<<k[3]<<" : "<<o.str()<<endl;}if(s.qdef()==0&&cross==0){hit++;cout<<"HIT "<<reps[k]<<endl;return true;}return false;}
void base(const Geo&g,const vector<I>&M,string origin,bool all2=true){bases++;State s(g);for(auto& f:g.fan)for(I w:M){I r=0;for(I v:f){int j=__builtin_ctz(v)/2;if(w>>j&1)r^=v;}s.add(r);}bool termbad=false;for(auto v:g.term)if(!s.R.red(v)){termbad=true;break;}basehist[{s.R.n,s.qdef(),termbad}]++;if(s.R.n>16||s.R.n<14)return;bool good=s.good(g);if(s.R.n==16){if(good)save(g,s,M,{},origin);else if(s.qdef()<=1){bool bad=false;for(auto v:g.term)if(!s.R.red(v))bad=true;if(!bad)save(g,s,M,{},origin);}return;}if(!good)return;eligible++;vector<I>seen;set<I>dedup;for(I r:g.cand){I a=uint32_t(s.R.red(r));if(!a||!dedup.insert(a).second)continue;State t=s;t.add(r);ext++;if(!t.good(g))continue;if(t.R.n==16){save(g,t,M,{r},origin);if(hit)return;}else if(all2){set<I>dedup2;for(I v:g.cand){I b=uint32_t(t.R.red(v));if(!b||!dedup2.insert(b).second)continue;State u=t;u.add(v);ext++;if(u.good(g)){save(g,u,M,{r,v},origin);if(hit)return;}}}}}
int rank3(U a,U b,U c){int n=0;U v[]={a,b,c};for(int i=0;i<3;i++){if(!v[i])continue;n++;int k=hi(v[i]);for(int j=i+1;j<3;j++)if(v[j]>>k&1)v[j]^=v[i];}return n;}
long long arbitrary=0,arbgood=0;map<array<int,3>,long long>pre15;
void nonfan(const Geo&g,const State&s,vector<I> extra,string origin){
 if(s.R.n!=15)return;pre15[{s.W.n-45,s.T.n-45,s.cross(g)}]++;
 vector<int>free;for(int j=0;j<30;j++)if(!s.R.a[j])free.push_back(j);assert(free.size()==15);
 U rw[3][15],rt[3][15];for(int c=0;c<3;c++)for(int j=0;j<15;j++){U x=U(1)<<(free[j]+30*c);rw[c][j]=s.W.red(x);rt[c][j]=s.T.red(x);}
 set<I>bad;for(I v:g.term)bad.insert(uint32_t(s.R.red(v)));
 I v=0;U w[3]={},t[3]={};for(int k=1;k<(1<<15);k++){int j=__builtin_ctz(k);v^=1u<<free[j];for(int c=0;c<3;c++){w[c]^=rw[c][j];t[c]^=rt[c][j];}arbitrary++;if(bad.count(v))continue;
 int q=rank3(w[0],w[1],w[2])-rank3(t[0],t[1],t[2]);if(q!=0)continue;arbgood++;
 State u=s;u.add(v);assert(u.qdef()==0);auto ex=extra;ex.push_back(v);save(g,u,{},ex,origin);if(hit)return;}
}
long long rank14samples=0,rank14ones=0,rank14pairs=0,rank14full=0,rank14truncated=0,rank14passed=0;map<int,long long>rank14hist;
void nonfan2(const Geo&g,const State&s,vector<I> extra,string origin){
 if(s.R.n!=14)return;rank14samples++;vector<int>free;for(int j=0;j<30;j++)if(!s.R.a[j])free.push_back(j);assert(free.size()==16);
 U rw[3][16],rt[3][16];for(int c=0;c<3;c++)for(int j=0;j<16;j++){U x=U(1)<<(free[j]+30*c);rw[c][j]=s.W.red(x);rt[c][j]=s.T.red(x);}
 set<I>bad;for(I v:g.term)bad.insert(uint32_t(s.R.red(v)));
 vector<I>good;vector<I>vs(65536);vector<array<U,3>> Wv(65536),Tv(65536);vector<bool>isgood(65536);
 for(int k=1;k<65536;k++){int j=__builtin_ctz(k),h=k&(k-1);vs[k]=vs[h]^(1u<<free[j]);for(int c=0;c<3;c++){Wv[k][c]=Wv[h][c]^rw[c][j];Tv[k][c]=Tv[h][c]^rt[c][j];}rank14ones++;if(bad.count(vs[k]))continue;if(rank3(Wv[k][0],Wv[k][1],Wv[k][2])==rank3(Tv[k][0],Tv[k][1],Tv[k][2])){good.push_back(k);isgood[k]=true;}}
 rank14hist[good.size()]++;long long tried=0;bool trunc=false;for(I a:good){for(I b:good)if(a<b&&(a^b)>b&&isgood[a^b]){if(tried>=1000000){trunc=true;break;}tried++;rank14pairs++;
 B<90> bw,bt;for(U v:Wv[a])bw.add(v);for(U v:Wv[b])bw.add(v);for(U v:Tv[a])bt.add(v);for(U v:Tv[b])bt.add(v);if(bw.n!=bt.n)continue;rank14passed++;State u=s;u.add(vs[a]);u.add(vs[b]);assert(u.qdef()==0&&u.R.n==16);auto ex=extra;ex.push_back(vs[a]);ex.push_back(vs[b]);save(g,u,{},ex,origin);if(hit)return;}if(trunc)break;}if(trunc)rank14truncated++;else rank14full++;
}
vector<pair<int,int>> F={{1,5},{1,6},{1,7},{2,5},{2,6},{2,7},{3,5},{3,6},{3,7},{1,5},{1,4},{2,6},{2,5},{2,4},{3,6},{3,5},{3,4}};
vector<vector<pair<int,int>>> O={{{2,3},{2,6},{2,7},{3,6},{3,7},{6,2},{6,2},{6,3},{6,3},{6,7},{7,2},{7,2},{7,3},{7,3}},{{2,3},{2,7},{3,6},{3,7},{6,2},{6,2},{6,3},{6,3},{6,7},{7,2},{7,2},{7,3},{7,3},{7,6}},{{2,3},{2,6},{3,2},{3,7},{6,2},{6,2},{6,3},{6,3},{6,7},{7,2},{7,2},{7,3},{7,3},{7,6}}};
vector<array<I,2>> OM={{11103,15840},{13743,7920},{13743,7920}}; // bases measured from actual orbit data
vector<I> compress(I w,int i,int j){I z=0;for(int k=0,l=0;k<17;k++)if(k!=i&&k!=j){z|=((w>>k)&1)<<l++;}return {z};}
int main(int argc,char**argv){int mode=argc>1?atoi(argv[1]):0; if(mode==0){for(int o=0;o<3&&!hit;o++)for(int a=1;a<8&&!hit;a++)for(int b=1;b<8&&!hit;b++)if(a!=b){auto gh=O[o];gh.emplace_back(a,b);Geo g(gh);for(int w=0;w<4&&!hit;w++)for(int j=-1;j<15&&!hit;j++)for(int v=0;v<(j<0?1:4)&&!hit;v++){I x=OM[o][0]|((w&1)<<14),y=OM[o][1]|((w>>1)<<14);if(j>=0){x^=(v&1)<<j;y^=(v>>1)<<j;}base(g,{x,y},"orbit+1 "+to_string(o));}}}else if(mode==1){for(int i=0;i<17&&!hit;i++)for(int j=i+1;j<17&&!hit;j++){auto gh=F;gh.erase(gh.begin()+j);gh.erase(gh.begin()+i);Geo g(gh);I a=compress(131069,i,j)[0],b=compress(130562,i,j)[0];for(int k=-1;k<15&&!hit;k++)for(int l=0;l<(k<0?1:4)&&!hit;l++)for(int n=-1;n<15&&!hit;n++)for(int v=0;v<(n<0?1:4)&&!hit;v++){I x=a,y=b;if(k>=0){x^=(l&1)<<k;y^=(l>>1)<<k;}if(n>=0){x^=(v&1)<<n;y^=(v>>1)<<n;}base(g,{x,y},"F1 del "+to_string(i)+" "+to_string(j));}}}else if(mode==2||mode==3||mode==4){ // completely local greedy sampling, no imposed global weights
 int N=argc>2?atoi(argv[2]):1000;for(int n=0;n<N&&!hit;n++){
  vector<pair<int,int>> gh;if(n%3==0){gh=F;int i=rng()%17;gh.erase(gh.begin()+i);gh.erase(gh.begin()+rng()%16);}else{gh=O[rng()%3];int a=1+rng()%7,b=1+rng()%7;while(a==b)b=1+rng()%7;gh.emplace_back(a,b);}int mut=n%5;while(mut--){int i=rng()%15,a=1+rng()%7,b=1+rng()%7;while(a==b)b=1+rng()%7;gh[i]={a,b};}
  Geo g(gh);State s(g);vector<I> extra;vector<I> cand=g.cand;shuffle(cand.begin(),cand.end(),rng);for(I v:cand){State t=s;if(!t.add(v))continue;ext++;if(!t.good(g))continue;s=t;extra.push_back(v);if(s.R.n==16){save(g,s,{},extra,"local greedy "+to_string(n));break;}}bases++;hist[{99,16-s.R.n,0,0}]++;if(mode==3&&s.R.n==15)nonfan(g,s,extra,"local+nonfan "+to_string(n));if(mode==4&&s.R.n==14&&rank14samples<256)nonfan2(g,s,extra,"local+2nonfan "+to_string(n));}}
 for(auto[k,v]:basehist)cout<<"basehist "<<k[0]<<" "<<k[1]<<" "<<k[2]<<" "<<v<<endl;cout<<"rank14 "<<rank14samples<<" ones "<<rank14ones<<" pairs "<<rank14pairs<<" passed "<<rank14passed<<" full "<<rank14full<<" truncated "<<rank14truncated<<endl;for(auto[k,v]:rank14hist)cout<<"rank14hist "<<k<<" "<<v<<endl;cout<<"arbitrary "<<arbitrary<<" arbgood "<<arbgood<<endl;for(auto[k,v]:pre15)cout<<"pre15 "<<k[0]<<" "<<k[1]<<" "<<k[2]<<" "<<v<<endl;cout<<"TOTAL bases "<<bases<<" eligible "<<eligible<<" ext "<<ext<<" hit "<<hit<<endl;for(auto[k,v]:hist){for(auto x:k)cout<<x<<' ';cout<<v<<" : "<<reps[k]<<'\n';}}

```

#### `diagnose.py`

```python
from search import *
from pathlib import Path

def generator_rows(c,m):
 return [[outer(g,r,m) for g,h,r,s in c],[outer(g,s,m) for g,h,r,s in c],[outer(h,r,m) for g,h,r,s in c],[outer(g^h,r^s,m) for g,h,r,s in c]]
def dot(x,y):return (x&y).bit_count()%2
def direct_rel(c,m):
 ell=len(c); z=generator_rows(c,m);rows=sum(z,[]);R=null([sum(((v>>k)&1)<<i for i,v in enumerate(rows)) for k in range(3*m)],4*ell)
 s=measure(c,m,True); fan=basis(v<<((int(k[1])+1)*ell) for k,vv in s['N'].items() for v in vv);assert len(fan)==s['D'];assert all(not X(rows[i] for i in bits(v)) for v in fan.values())
 reps=list(basis(reducev(v,fan) for v in R).values());assert len(reps)==s['x']; qcoeff=list(basis(v&((1<<ell)-1) for v in R).values());assert len(qcoeff)==s['qdef']
 return dict(relbasis=R,nonfan_relation_reps=reps,Q_coeff=qcoeff,Q_support=[list(bits(v)) for v in qcoeff],nonfan_term_support=[sorted({i%ell for i in bits(v)}) for v in reps])
def complete(c,m):
 # General completion: if Q independent mod W and colors direct, supplement Q+W
 # to a full basis by coordinate rank-one functionals. Every missing direction costs 2.
 ell=len(c);z=generator_rows(c,m);rows=sum(z,[]);s=measure(c,m)
 assert s['m']==m and not s['qdef'] and not s['cross'] and not s['bad']
 B={};chosen=[]
 for i,v in enumerate(rows+[1<<j for j in range(3*m)]):
  x=reducev(v,B)
  if x:B[x.bit_length()-1]=x;chosen.append(i)
 assert len(chosen)==3*m and chosen[:ell]==list(range(ell))
 allrows=rows+[1<<j for j in range(3*m)];bc=[allrows[i] for i in chosen]
 # Inverse of row matrix: solve independently for each basis functional.
 d=3*m;dual=[]
 for j in range(d):
  eq=[v|((i==j)<<d) for i,v in enumerate(bc)];b=basis(eq) if False else None
  # eliminate only on the left d columns, keep augmented RHS separately
  B2={}
  for i,v in enumerate(bc):
   t=int(i==j)
   while v:
    k=v.bit_length()-1
    if k in B2:x,y=B2[k];v^=x;t^=y
    else:B2[k]=(v,t);break
   assert v or not t
  assert len(B2)==d
  ans=0
  for k in sorted(B2):
   v,t=B2[k]
   if dot(v,ans)^t:ans|=1<<k
  dual.append(ans)
 assert all(dot(x,y)==int(i==j) for i,x in enumerate(bc) for j,y in enumerate(dual))
 def mat(v,nr,nc):return [[str((v>>(i*nc+j))&1) for j in range(nc)] for i in range(nr)]
 terms=[]
 def add(u,v,w):terms.append(dict(u=mat(u,3,2),v=mat(v,2,m),w=mat(w,3,m)))
 for (g,h,r,s),v in zip(c,dual):add(outer(g,1,2)^outer(h,2,2),r^(s<<m),v)
 forms={1:((3,2),(1,3)),2:((2,3),(3,1)),3:((2,2),(1,1))}
 for p,v in zip(chosen[ell:],dual[ell:]):
  if p>=4*ell:
   a,b=divmod(p-4*ell,m);x,y=1<<a,1<<b
   add(outer(x,1,2),y,v);add(outer(x,2,2),y<<m,v);continue
  color,i=divmod(p,ell);g,h,r,s=c[i];x,y=((g,r),(g,s),(h,r),(g^h,r^s))[color]
  adj=v^X(t for row,t in zip(z[color],dual[:ell]) if dot(row,v))
  for (u,b),o in zip(forms[color],(adj,v)):add(outer(x,u,2),outer(b,y,m),o)
 assert len(terms)==6*m-ell
 return dict(format_version=1,id=f'3x2x{m}-r{len(terms)}-gf2',n=3,k=2,m=m,rank=len(terms),ring='GF(2)',products=terms)
def verify(d):
 m=d['m'];T=[[list(map(int,sum(p[k],[]))) for k in 'uvw'] for p in d['products']];err=bad=0;counts=Counter()
 for a,b in product(range(6),range(2*m)):
  z=[X(t[0][a]&t[1][b]&t[2][k] for t in T) for k in range(3*m)];e=sum(v!=int(a%2==b//m and k==(a//2)*m+b%m) for k,v in enumerate(z));err+=e;bad+=bool(e)
 for t in T:counts.update(product(*[[i for i,v in enumerate(x) if v] for x in t]))
 odd={k for k,v in counts.items() if v%2};target={(2*i+j,m*j+l,m*i+l) for i,j,l in product(range(3),range(2),range(m))}
 return dict(rank=d['rank'],pairs=12*m,bad_pairs=bad,brent=36*m*m,errors=err,integer_odd=len(odd),integer_mismatches=len(odd^target))
def subsets(c,m):
 n=len(c);z=generator_rows(c,m);gg=groups(c);local=[]
 for jv in gg.values():
  ids,vs=zip(*jv); rows=[]
  for j in range(1<<len(ids)):
   mask=sum(1<<i for k,i in enumerate(ids) if j>>k&1);v=[v for k,v in enumerate(vs) if j>>k&1];rows.append((mask,len(v)-rank(v)))
  local.append((sum(1<<i for i in ids),dict(rows)))
 hh=Counter();bestq=bestx=n+1;qs=[];xs=[]
 for mask in range(1,1<<n):
  idx=list(bits(mask));l=len(idx);w=rank([z[k][j] for k in (1,2,3) for j in idx]);u=rank([z[k][j] for k in (0,1,2,3) for j in idx]);D=sum(tab[mask&cm] for cm,tab in local);q=l+w-u;x=4*l-D-u;hh[(l,q,x)]+=1
  if q and l<=bestq:
   if l<bestq:bestq=l;qs=[]
   qs.append(idx)
  if x and l<=bestx:
   if l<bestx:bestx=l;xs=[]
   xs.append(idx)
 return dict(subsets=(1<<n)-1,min_q_size=bestq,min_q_supports=qs,min_x_size=bestx,min_x_supports=xs,hist=[(k,v) for k,v in sorted(hh.items())])

if __name__=='__main__':
 out={};d=complete(F1,16);out['control_completion']=verify(d);assert not out['control_completion']['errors'];assert not out['control_completion']['integer_mismatches'];out['control_core']=measure(F1,16,True)
 # Deliberately test general completion with sigma>0 on one Fano seed.
 # Seed itself has ell=9,m=9,W=17,U=26<27 and Q independent, color-direct.
 gh=[(g,h) for g in [1,2,3] for h in [5,6,7]];seed,sm=localquot(gh,[511]);out['seed_core']=measure(seed,sm,True);out['seed_completion']=verify(complete(seed,sm));assert not out['seed_completion']['errors'];assert not out['seed_completion']['integer_mismatches']
 for i,(gh,M) in enumerate(ORB):
  c,m=localquot(gh,M);out['orbit'+str(i)]=dict(core=c,stats=measure(c,m,True),relations=direct_rel(c,m))
 for label,(i,j,a,b) in {'A':(2,5,3689,53767),'B':(0,1,2281,49927),'C':(2,4,3689,53767),'D':(0,10,3689,41040),'E':(0,6,3689,41040)}.items():
  c,m=project([t for k,t in enumerate(F1) if k not in (i,j)],[a,b],16);s=measure(c,m,True);s.update(sigma_f=2*len(c)-2*s['D']+3*s['e'],sigma0=3*m-4*len(c)+s['D'],rankN_fan=s['D']-s['e'],nonfan_right_dim=2*len(c)-m-(s['D']-s['e']));z=dict(source=(i,j,a,b),core=c,stats=s,relations=direct_rel(c,m));out[label]=z
  if label in 'ABC':z['subsets']=subsets(c,m)
  print(label,s['D'],s['e'],s['delta'],s['W'],s['U'],s['x'],s['qdef'],z['relations']['Q_support'],z.get('subsets',{}).get('min_q_supports'),flush=True)
 Path('diagnose.json').write_text(json.dumps(out,indent=2));print('verified control',out['control_completion'],'seed',out['seed_completion'])

```

#### `capacity.py`

```python
from search import *
from pathlib import Path

def dot(x,y):return (x&y).bit_count()%2
def capacity(c,m):
 s=measure(c,m,True);ell=len(c);G=groups(c);N={k:s['N'][str(k)] for k in G};M=s['M'];nt={};normal=[next(i for i in range(1,8) if not dot(i,g) and not dot(i,h)) for g,h,r,t in c];mask=[sum(1<<j for j,v in enumerate(normal) if v>>k&1) for k in range(3)];global_eq=[];local=[];fan_rows=[]
 for (i,p),jv in G.items():
  ids=[j for j,v in jv];cm=sum(1<<j for j in ids);nc=N[i,p];nt[i,p]=list(basis(v&a for v in nc for a in mask).values());k=len(nc);kt=len(nt[i,p]);r0=rank([v&cm for v in M]);local.append(dict(color=i,point=p,ids=ids,d=len(ids),k=k,k0=r0,extra=k-r0,kt=kt,degree_slack=len(ids)-2*k,B1_def=2*k-kt));global_eq+= [v&cm for v in null(nt[i,p],ell) if v&cm]
  for v in nc:
   fan_rows.append(X(((1<<(2*j+1)) if i==0 else (1<<(2*j)) if i==1 else (3<<(2*j))) for j in bits(v)))
 dt=sum(map(len,nt.values()));et=ell-rank(global_eq);pairs=[]
 for (i,p),(k,q) in combinations(G,2):
  if i==k:continue
  ids=sorted({j for j,v in G[i,p]}&{j for j,v in G[k,q]});cm=sum(1<<j for j in ids)
  if ids:
   r=rank([v&cm for v in N[i,p]+N[k,q]]);pairs.append(dict(a=(i,p),b=(k,q),ids=ids,rank=r,defect=len(ids)-r))
 rf=rank(fan_rows);assert rf==s['D']-s['e'];assert rf<=2*ell-m
 return dict(Dtilde=dt,etilde=et,formula_x=2*s['D']-dt+et-3*s['e'],rankNfan=rf,rankNtotal=2*ell-m,additional_nonfan_right=2*ell-m-rf,local=local,pairs=pairs)
if __name__=='__main__':
 p=Path('diagnose.json');d=json.loads(p.read_text());C={}
 C['control']=capacity(F1,16)
 for k in ('orbit0','orbit1','orbit2','A','B','C','D','E'):
  x=d[k];C[k]=capacity(x['core'],x['stats']['m'])
 for k,c in C.items():print(k,'Dtilde',c['Dtilde'],'etilde',c['etilde'],'formula_x',c['formula_x'],'fan/right',c['rankNfan'],c['rankNtotal'],'points_extra',sum(v['extra']>0 for v in c['local']),'local_B1_def',sum(v['B1_def'] for v in c['local']),'pair_def',[(p['ids'],p['defect']) for p in c['pairs'] if p['defect']])
 Path('capacity.json').write_text(json.dumps(C,indent=2))

```

### 8.2 Rohdaten der Rechenläufe

#### `scan.txt`

```text
tests 385111 bad 298598 hits 0
1 0 0 28 1678 : 0 1 2281 49927 
1 0 1 28 51 : 0 5 3689 41040 
1 1 0 27 20 : 2 5 3689 53767 
1 1 1 27 9 : 0 6 3689 41040 
2 0 0 29 38712 : 0 1 136 514 
2 1 0 28 9967 : 0 1 3689 53767 
2 1 1 28 273 : 0 1 3689 41040 
2 2 0 27 66 : 0 2 4100 8272 
2 2 1 27 18 : 0 2 3689 41040 
3 1 0 29 25246 : 0 1 136 260 
3 2 0 28 6913 : 0 1 1537 2056 
3 2 1 28 171 : 0 1 1537 40976 
3 3 0 27 30 : 0 2 1537 2056 
3 3 1 27 54 : 0 2 1537 40976 
4 2 0 29 2439 : 0 1 513 2056 
4 3 0 28 866 : 0 2 136 513 

```

#### `delta.txt`

```text
delta 1 0 16 9 13 : 0 10 3689 41040 
delta 1 0 16 10 24 : 4 10 1537 40976 
delta 1 0 16 11 5 : 0 11 3689 41040 
delta 1 1 6 5 4 : 0 5 3689 41040 
delta 1 1 6 6 10 : 0 1 2281 49927 
delta 1 1 7 5 60 : 9 10 1026 8208 
delta 1 1 7 6 559 : 0 3 3 136 
delta 1 1 7 7 1011 : 0 2 58 260 
delta 1 1 14 8 7 : 2 10 3689 53767 
delta 1 1 14 9 16 : 2 16 515 49152 
delta 1 1 14 10 14 : 0 16 515 49152 
delta 1 1 14 11 2 : 4 15 3689 53767 
delta 1 2 4 4 13 : 2 4 3689 53767 
delta 1 2 5 5 20 : 2 5 3689 53767 
delta 2 0 16 8 1293 : 0 9 136 514 
delta 2 0 16 9 8160 : 0 9 136 1760 
delta 2 0 16 10 14592 : 0 1 136 514 
delta 2 0 16 11 6823 : 0 1 136 6126 
delta 2 1 6 4 212 : 2 4 260 8208 
delta 2 1 6 5 3738 : 0 5 2 136 
delta 2 1 6 6 4180 : 0 1 3689 53767 
delta 2 1 7 5 801 : 2 5 260 1760 
delta 2 1 7 6 5794 : 0 2 58 136 
delta 2 1 7 7 3205 : 0 2 58 1760 
delta 2 1 14 8 18 : 2 10 1537 2056 
delta 2 1 14 9 47 : 0 10 1537 2056 
delta 2 1 14 10 61 : 0 11 2056 40976 
delta 2 1 14 11 11 : 0 14 1537 2056 
delta 2 2 4 4 35 : 0 5 1537 2056 
delta 2 2 5 5 66 : 0 2 4100 8272 
delta 3 0 16 8 1387 : 0 9 136 513 
delta 3 0 16 9 6061 : 0 9 136 260 
delta 3 0 16 10 9806 : 0 1 136 260 
delta 3 0 16 11 3740 : 0 1 136 52096 
delta 3 1 6 4 542 : 0 5 136 8208 
delta 3 1 6 5 2223 : 0 5 136 260 
delta 3 1 6 6 1658 : 0 5 260 513 
delta 3 1 7 5 1783 : 0 2 136 514 
delta 3 1 7 6 4187 : 0 2 136 260 
delta 3 1 7 7 903 : 0 2 260 3593 
delta 3 1 14 8 12 : 0 9 1537 2056 
delta 3 1 14 9 24 : 1 2 1537 2056 
delta 3 1 14 10 41 : 0 1 1537 2056 
delta 3 1 14 11 7 : 0 14 4100 8272 
delta 3 2 4 4 10 : 2 3 1537 2056 
delta 3 2 5 5 30 : 0 2 1537 2056 
delta 4 0 16 8 228 : 0 9 513 2056 
delta 4 0 16 9 626 : 0 9 513 3593 
delta 4 0 16 10 1083 : 0 1 513 2056 
delta 4 0 16 11 283 : 0 12 136 4100 
delta 4 1 6 4 85 : 0 5 136 8256 
delta 4 1 6 5 108 : 2 3 1025 1760 
delta 4 1 6 6 26 : 3 8 1025 3593 
delta 4 1 7 5 451 : 0 2 136 513 
delta 4 1 7 6 372 : 0 2 136 3593 
delta 4 1 7 7 43 : 0 6 3593 8208 
tests 385111 bad 298598 hits 0
1 0 0 28 1678 : 0 1 2281 49927 
1 0 1 28 51 : 0 5 3689 41040 
1 1 0 27 20 : 2 5 3689 53767 
1 1 1 27 9 : 0 6 3689 41040 
2 0 0 29 38712 : 0 1 136 514 
2 1 0 28 9967 : 0 1 3689 53767 
2 1 1 28 273 : 0 1 3689 41040 
2 2 0 27 66 : 0 2 4100 8272 
2 2 1 27 18 : 0 2 3689 41040 
3 1 0 29 25246 : 0 1 136 260 
3 2 0 28 6913 : 0 1 1537 2056 
3 2 1 28 171 : 0 1 1537 40976 
3 3 0 27 30 : 0 2 1537 2056 
3 3 1 27 54 : 0 2 1537 40976 
4 2 0 29 2439 : 0 1 513 2056 
4 3 0 28 866 : 0 2 136 513 

```

#### `allproj.txt`

```text
one 0 1 28
one 0 2 8216
one 0 3 12318
one 0 4 8216
one 0 5 36
one 0 6 0
one 0 7 36
one 0 8 8216
one 0 9 24
one 0 10 36
one 0 11 36
one 0 12 40
one 0 13 28
one 0 14 40
one 0 15 28
one 0 16 36
one 1 2 24
one 1 3 32
one 1 4 24
one 1 5 36
one 1 6 36
one 1 7 40
one 1 8 24
one 1 9 36
one 1 10 44
one 1 11 24
one 1 12 24
one 1 13 24
one 1 14 36
one 1 15 28
one 1 16 24
one 2 3 44
one 2 4 0
one 2 5 8216
one 2 6 8216
one 2 7 28
one 2 8 0
one 2 9 36
one 2 10 40
one 2 11 24
one 2 12 28
one 2 13 24
one 2 14 36
one 2 15 24
one 2 16 24
one 3 4 8240
one 3 5 12336
one 3 6 16428
one 3 7 64
one 3 8 44
one 3 9 64
one 3 10 56
one 3 11 44
one 3 12 24
one 3 13 36
one 3 14 36
one 3 15 28
one 3 16 32
one 4 5 8224
one 4 6 36
one 4 7 8220
one 4 8 0
one 4 9 44
one 4 10 48
one 4 11 24
one 4 12 36
one 4 13 24
one 4 14 56
one 4 15 36
one 4 16 24
one 5 6 32
one 5 7 8208
one 5 8 8220
one 5 9 36
one 5 10 36
one 5 11 52
one 5 12 44
one 5 13 40
one 5 14 60
one 5 15 36
one 5 16 44
one 6 7 8232
one 6 8 8216
one 6 9 28
one 6 10 40
one 6 11 36
one 6 12 28
one 6 13 24
one 6 14 36
one 6 15 24
one 6 16 28
one 7 8 8216
one 7 9 56
one 7 10 60
one 7 11 52
one 7 12 44
one 7 13 44
one 7 14 60
one 7 15 36
one 7 16 40
one 8 9 32
one 8 10 36
one 8 11 24
one 8 12 36
one 8 13 24
one 8 14 40
one 8 15 28
one 8 16 24
one 9 10 8220
one 9 11 8240
one 9 12 8222
one 9 13 44
one 9 14 56
one 9 15 8228
one 9 16 44
one 10 11 56
one 10 12 44
one 10 13 8242
one 10 14 8232
one 10 15 44
one 10 16 8234
one 11 12 8216
one 11 13 0
one 11 14 8224
one 11 15 36
one 11 16 0
one 12 13 8216
one 12 14 0
one 12 15 0
one 12 16 8216
one 13 14 36
one 13 15 8216
one 13 16 0
one 14 15 0
one 14 16 8216
one 15 16 8216
tests 8616736 one 266584 hits 0
1 0 0 28 56 : 0 3 2281 6126 
1 0 1 28 722 : 0 3 3 800 
1 0 2 28 842 : 0 3 800 18569 
2 0 0 29 49206 : 0 3 7 6121 
2 0 1 29 177740 : 0 3 7 800 
2 0 2 29 546 : 1 2 284 31235 
2 1 0 28 4 : 10 13 260 53763 
2 1 1 28 12 : 10 13 260 53787 
2 1 2 28 24 : 0 3 800 49210 
3 0 0 30 8387584 : 3 6 4 41 

```

#### `local0.txt`

```text
basehist 15 1 0 5211
basehist 15 2 0 1112
basehist 15 2 1 1800
basehist 15 3 0 241
basehist 15 3 1 750
basehist 17 2 0 36
basehist 17 2 1 8652
basehist 17 3 0 4
basehist 17 3 1 6792
basehist 17 4 1 2402
basehist 18 3 1 32
basehist 18 4 1 212
basehist 18 5 1 80
basehist 19 4 1 2464
basehist 19 5 1 956
arbitrary 0 arbgood 0
TOTAL bases 30744 eligible 0 ext 0 hit 0

```

#### `local1.txt`

```text
basehist 16 2 0 32
basehist 16 2 1 126
basehist 16 3 1 906
basehist 16 4 0 186
basehist 16 4 1 88
basehist 17 1 0 8
basehist 17 2 0 4460
basehist 17 2 1 572
basehist 17 3 0 156
basehist 17 3 1 2366
basehist 17 4 0 5114
basehist 17 4 1 20922
basehist 17 5 1 2468
basehist 17 6 0 450
basehist 17 6 1 17184
basehist 18 3 1 392
basehist 18 4 0 6768
basehist 18 4 1 108710
basehist 18 5 0 36
basehist 18 5 1 6334
basehist 18 6 0 578
basehist 18 6 1 155930
basehist 18 7 1 3412
basehist 18 8 0 4
basehist 18 8 1 34542
basehist 19 4 1 282
basehist 19 5 1 6208
basehist 19 6 0 46
basehist 19 6 1 65090
basehist 19 7 0 2
basehist 19 7 1 19586
basehist 19 8 1 34326
basehist 19 9 1 2114
basehist 20 6 1 16
basehist 20 7 1 1056
basehist 20 8 1 5018
basehist 20 9 1 568
arbitrary 0 arbgood 0
TOTAL bases 506056 eligible 0 ext 0 hit 0

```

#### `local3-large.txt`

```text
arbitrary 126742756 arbgood 0
pre15 29 44 1 6
pre15 30 45 0 3862
TOTAL bases 100000 eligible 0 ext 19840487 hit 0
99 1 0 0 3868 : 
99 2 0 0 35059 : 
99 3 0 0 40924 : 
99 4 0 0 16498 : 
99 5 0 0 3244 : 
99 6 0 0 378 : 
99 7 0 0 26 : 
99 8 0 0 3 : 

```

#### `local4.txt`

```text
rank14 256 ones 16776960 pairs 0 passed 0 full 256 truncated 0
rank14hist 0 170
rank14hist 2 6
rank14hist 4 15
rank14hist 8 19
rank14hist 16 36
rank14hist 20 1
rank14hist 32 9
arbitrary 0 arbgood 0
TOTAL bases 1000 eligible 0 ext 198553 hit 0
99 1 0 0 46 : 
99 2 0 0 374 : 
99 3 0 0 381 : 
99 4 0 0 165 : 
99 5 0 0 32 : 
99 6 0 0 2 : 

```

#### `diagnose.txt`

```text
A 18 2 5 27 41 1 1 [[0, 7]] [[0, 7]]
B 17 1 6 28 42 1 1 [[2, 3, 5, 6, 7, 8]] [[1, 2, 3, 5, 6, 7, 8], [2, 3, 4, 5, 6, 7, 8]]
C 17 2 4 28 42 1 1 [[0, 7]] [[0, 7]]
D 16 0 16 28 42 2 1 [[5, 12]] None
E 17 1 7 27 41 2 1 [[3, 4, 5, 6, 8, 9]] None
verified control {'rank': 79, 'pairs': 192, 'bad_pairs': 0, 'brent': 9216, 'errors': 0, 'integer_odd': 96, 'integer_mismatches': 0} seed {'rank': 45, 'pairs': 108, 'bad_pairs': 0, 'brent': 2916, 'errors': 0, 'integer_odd': 54, 'integer_mismatches': 0}

```

#### `capacity.txt`

```text
control Dtilde 40 etilde 6 formula_x 0 fan/right 18 18 points_extra 0 local_B1_def 0 pair_def []
orbit0 Dtilde 34 etilde 7 formula_x 1 fan/right 15 15 points_extra 0 local_B1_def 0 pair_def []
orbit1 Dtilde 34 etilde 7 formula_x 1 fan/right 15 15 points_extra 0 local_B1_def 0 pair_def []
orbit2 Dtilde 34 etilde 7 formula_x 1 fan/right 15 15 points_extra 0 local_B1_def 0 pair_def []
A Dtilde 33 etilde 4 formula_x 1 fan/right 16 16 points_extra 5 local_B1_def 3 pair_def []
B Dtilde 34 etilde 4 formula_x 1 fan/right 16 16 points_extra 6 local_B1_def 0 pair_def []
C Dtilde 31 etilde 4 formula_x 1 fan/right 15 16 points_extra 4 local_B1_def 3 pair_def [([6], 1), ([3], 1)]
D Dtilde 31 etilde 1 formula_x 2 fan/right 16 16 points_extra 9 local_B1_def 1 pair_def []
E Dtilde 34 etilde 5 formula_x 2 fan/right 16 16 points_extra 7 local_B1_def 0 pair_def [([1], 1)]

```

### 8.3 Vollständige Kerne, lokale Codes und Relationsdaten

Alle Bitmasken sind Dezimalzahlen. Pro Rahmen die Folge `(g,h,r,s)`; jede N_c-Maske ist auf den globalen Termindex bezogen. Farben 0,1,2 entsprechen P₁,P₂,P₃. Die Rel-Masken verwenden vier Blöcke der Länge ℓ in der Reihenfolge Q,P₁,P₂,P₃. Die vollständigen Teilmengenhistogramme sind ebenfalls enthalten.

```json
{
  "control_completion": {
    "rank": 79,
    "pairs": 192,
    "bad_pairs": 0,
    "brent": 9216,
    "errors": 0,
    "integer_odd": 96,
    "integer_mismatches": 0
  },
  "control_core": {
    "ell": 17,
    "m": 16,
    "P": [
      11,
      11,
      9
    ],
    "W": 31,
    "U": 48,
    "qdef": 0,
    "defU": 0,
    "cross": 0,
    "bad": 0,
    "D": 20,
    "e": 2,
    "delta": 0,
    "x": 0,
    "sigma": 0,
    "N": {
      "(0, 1)": [
        1541,
        1538
      ],
      "(1, 5)": [
        73,
        37376
      ],
      "(2, 4)": [
        273,
        2560
      ],
      "(1, 6)": [
        18434,
        18576
      ],
      "(2, 7)": [
        69634,
        69640
      ],
      "(1, 7)": [
        292
      ],
      "(2, 6)": [
        68,
        40960
      ],
      "(0, 2)": [
        56,
        14336
      ],
      "(2, 5)": [
        160,
        17408
      ],
      "(0, 3)": [
        448,
        114688
      ],
      "(1, 4)": [
        74752
      ]
    },
    "M": [
      131069,
      130562
    ]
  },
  "seed_core": {
    "ell": 9,
    "m": 9,
    "P": [
      6,
      6,
      5
    ],
    "W": 17,
    "U": 26,
    "qdef": 0,
    "defU": 1,
    "cross": 0,
    "bad": 0,
    "D": 10,
    "e": 1,
    "delta": 0,
    "x": 0,
    "sigma": 1,
    "N": {
      "(0, 1)": [
        7
      ],
      "(1, 5)": [
        73
      ],
      "(2, 4)": [
        273
      ],
      "(1, 6)": [
        146
      ],
      "(2, 7)": [
        10
      ],
      "(1, 7)": [
        292
      ],
      "(2, 6)": [
        68
      ],
      "(0, 2)": [
        56
      ],
      "(2, 5)": [
        160
      ],
      "(0, 3)": [
        448
      ]
    },
    "M": [
      511
    ]
  },
  "seed_completion": {
    "rank": 45,
    "pairs": 108,
    "bad_pairs": 0,
    "brent": 2916,
    "errors": 0,
    "integer_odd": 54,
    "integer_mismatches": 0
  },
  "orbit0": {
    "core": [
      [
        2,
        3,
        1,
        2
      ],
      [
        2,
        6,
        4,
        8
      ],
      [
        2,
        7,
        16,
        10
      ],
      [
        3,
        6,
        4,
        32
      ],
      [
        3,
        7,
        64,
        32
      ],
      [
        6,
        2,
        128,
        256
      ],
      [
        6,
        2,
        512,
        1024
      ],
      [
        6,
        3,
        2048,
        339
      ],
      [
        6,
        3,
        4096,
        1107
      ],
      [
        6,
        7,
        80,
        83
      ],
      [
        7,
        2,
        128,
        2541
      ],
      [
        7,
        2,
        512,
        5741
      ],
      [
        7,
        3,
        2049,
        2541
      ],
      [
        7,
        3,
        4097,
        5741
      ]
    ],
    "stats": {
      "ell": 14,
      "m": 13,
      "P": [
        8,
        8,
        9
      ],
      "W": 25,
      "U": 38,
      "qdef": 1,
      "defU": 1,
      "cross": 0,
      "bad": 0,
      "D": 17,
      "e": 2,
      "delta": 0,
      "x": 1,
      "sigma": 1,
      "N": {
        "(0, 2)": [
          7
        ],
        "(1, 3)": [
          8449,
          12672
        ],
        "(2, 1)": [
          513
        ],
        "(1, 6)": [
          10
        ],
        "(2, 4)": [
          8274,
          12384
        ],
        "(1, 7)": [
          532
        ],
        "(2, 5)": [
          2316,
          3456
        ],
        "(0, 3)": [
          24
        ],
        "(0, 6)": [
          672,
          832
        ],
        "(1, 2)": [
          1056,
          2112
        ],
        "(0, 7)": [
          5120,
          10240
        ]
      },
      "M": [
        11103,
        15840
      ]
    },
    "relations": {
      "relbasis": [
        67558117786795488,
        114688,
        393216,
        11010048,
        13631488,
        83886080,
        167772160,
        2268011167744,
        2684354560,
        142807662592,
        283467841536,
        566935683072,
        3401614098432,
        2256197860196352,
        36389436832874496,
        10185875719716864,
        54465407993511936,
        15199648742375424
      ],
      "nonfan_relation_reps": [
        2111191226269152
      ],
      "Q_coeff": [
        15840
      ],
      "Q_support": [
        [
          5,
          6,
          7,
          8,
          10,
          11,
          12,
          13
        ]
      ],
      "nonfan_term_support": [
        [
          5,
          6,
          7,
          8,
          10,
          11,
          12,
          13
        ]
      ]
    }
  },
  "orbit1": {
    "core": [
      [
        2,
        3,
        1,
        2
      ],
      [
        2,
        7,
        4,
        2
      ],
      [
        3,
        6,
        8,
        16
      ],
      [
        3,
        7,
        32,
        16
      ],
      [
        6,
        2,
        64,
        128
      ],
      [
        6,
        2,
        256,
        512
      ],
      [
        6,
        3,
        1024,
        2048
      ],
      [
        6,
        3,
        4096,
        2688
      ],
      [
        6,
        7,
        36,
        2176
      ],
      [
        7,
        2,
        64,
        3166
      ],
      [
        7,
        2,
        256,
        7070
      ],
      [
        7,
        3,
        1025,
        1265
      ],
      [
        7,
        3,
        4097,
        4913
      ],
      [
        7,
        6,
        8,
        2223
      ]
    ],
    "stats": {
      "ell": 14,
      "m": 13,
      "P": [
        8,
        8,
        9
      ],
      "W": 25,
      "U": 38,
      "qdef": 1,
      "defU": 1,
      "cross": 0,
      "bad": 0,
      "D": 17,
      "e": 2,
      "delta": 0,
      "x": 1,
      "sigma": 1,
      "N": {
        "(0, 2)": [
          3
        ],
        "(1, 3)": [
          4225,
          6336
        ],
        "(2, 1)": [
          8449
        ],
        "(1, 7)": [
          266
        ],
        "(2, 5)": [
          1158,
          1728
        ],
        "(0, 3)": [
          12
        ],
        "(1, 6)": [
          8196
        ],
        "(2, 4)": [
          4136,
          6192
        ],
        "(0, 6)": [
          336,
          416
        ],
        "(1, 2)": [
          528,
          1056
        ],
        "(0, 7)": [
          10752,
          13312
        ]
      },
      "M": [
        13743,
        7920
      ]
    },
    "relations": {
      "relbasis": [
        33779058893397744,
        49152,
        196608,
        5505024,
        6815744,
        176160768,
        218103808,
        1134139801600,
        71403831296,
        2200096997376,
        141733920768,
        283467841536,
        1700807049216,
        37159094972317696,
        5092937859858432,
        18190320369926144,
        27232703996755968,
        7599824371187712
      ],
      "nonfan_relation_reps": [
        1055595613134576
      ],
      "Q_coeff": [
        7920
      ],
      "Q_support": [
        [
          4,
          5,
          6,
          7,
          9,
          10,
          11,
          12
        ]
      ],
      "nonfan_term_support": [
        [
          4,
          5,
          6,
          7,
          9,
          10,
          11,
          12
        ]
      ]
    }
  },
  "orbit2": {
    "core": [
      [
        2,
        3,
        1,
        2
      ],
      [
        2,
        6,
        4,
        2
      ],
      [
        3,
        2,
        8,
        16
      ],
      [
        3,
        7,
        32,
        16
      ],
      [
        6,
        2,
        64,
        128
      ],
      [
        6,
        2,
        256,
        512
      ],
      [
        6,
        3,
        1024,
        2048
      ],
      [
        6,
        3,
        4096,
        2688
      ],
      [
        6,
        7,
        32,
        2176
      ],
      [
        7,
        2,
        72,
        3144
      ],
      [
        7,
        2,
        264,
        7048
      ],
      [
        7,
        3,
        1025,
        1271
      ],
      [
        7,
        3,
        4097,
        4919
      ],
      [
        7,
        6,
        4,
        2239
      ]
    ],
    "stats": {
      "ell": 14,
      "m": 13,
      "P": [
        8,
        8,
        9
      ],
      "W": 25,
      "U": 38,
      "qdef": 1,
      "defU": 1,
      "cross": 0,
      "bad": 0,
      "D": 17,
      "e": 2,
      "delta": 0,
      "x": 1,
      "sigma": 1,
      "N": {
        "(0, 2)": [
          3
        ],
        "(1, 3)": [
          4225,
          6336
        ],
        "(2, 1)": [
          8453
        ],
        "(1, 6)": [
          8194
        ],
        "(2, 4)": [
          4138,
          6192
        ],
        "(0, 3)": [
          12
        ],
        "(1, 2)": [
          1060,
          1584
        ],
        "(1, 7)": [
          264
        ],
        "(0, 6)": [
          336,
          416
        ],
        "(2, 5)": [
          576,
          1152
        ],
        "(0, 7)": [
          10752,
          13312
        ]
      },
      "M": [
        13743,
        7920
      ]
    },
    "relations": {
      "relbasis": [
        33779058893397744,
        49152,
        196608,
        5505024,
        6815744,
        176160768,
        218103808,
        1134139801600,
        2199560126464,
        284541583360,
        70866960384,
        425201762304,
        1700807049216,
        37176687158362112,
        18199116462948352,
        27232703996755968,
        2533274790395904,
        5066549580791808
      ],
      "nonfan_relation_reps": [
        1055595613134576
      ],
      "Q_coeff": [
        7920
      ],
      "Q_support": [
        [
          4,
          5,
          6,
          7,
          9,
          10,
          11,
          12
        ]
      ],
      "nonfan_term_support": [
        [
          4,
          5,
          6,
          7,
          9,
          10,
          11,
          12
        ]
      ]
    }
  },
  "A": {
    "source": [
      2,
      5,
      3689,
      53767
    ],
    "core": [
      [
        1,
        5,
        2304,
        3968
      ],
      [
        1,
        6,
        1769,
        4078
      ],
      [
        2,
        5,
        2308,
        3
      ],
      [
        2,
        6,
        1761,
        1
      ],
      [
        3,
        5,
        4,
        80
      ],
      [
        3,
        6,
        8,
        16
      ],
      [
        3,
        7,
        32,
        64
      ],
      [
        1,
        5,
        2304,
        3968
      ],
      [
        1,
        4,
        15360,
        110
      ],
      [
        2,
        6,
        128,
        1536
      ],
      [
        2,
        5,
        256,
        512
      ],
      [
        2,
        4,
        7168,
        1024
      ],
      [
        3,
        6,
        1641,
        14855
      ],
      [
        3,
        5,
        2048,
        4096
      ],
      [
        3,
        4,
        8192,
        10759
      ]
    ],
    "stats": {
      "ell": 15,
      "m": 14,
      "P": [
        10,
        9,
        8
      ],
      "W": 27,
      "U": 41,
      "qdef": 1,
      "defU": 1,
      "cross": 0,
      "bad": 0,
      "D": 18,
      "e": 2,
      "delta": 5,
      "x": 1,
      "sigma": 1,
      "N": {
        "(0, 1)": [
          129,
          386
        ],
        "(1, 5)": [
          9217,
          9236,
          9344
        ],
        "(2, 4)": [
          513,
          584,
          640
        ],
        "(1, 6)": [
          4610,
          4648
        ],
        "(2, 7)": [
          17410,
          17412
        ],
        "(0, 2)": [
          3584
        ],
        "(0, 3)": [
          112,
          28672
        ],
        "(2, 6)": [
          10240
        ],
        "(2, 5)": [
          4352
        ],
        "(1, 7)": [],
        "(1, 4)": [
          18688
        ]
      },
      "M": [
        129,
        32642
      ],
      "sigma_f": 0,
      "sigma0": 0,
      "rankN_fan": 16,
      "nonfan_right_dim": 0
    },
    "relations": {
      "relbasis": [
        129,
        4227072,
        12648448,
        3670016,
        117440512,
        939524096,
        9896678391808,
        4949949808640,
        9917079486464,
        4990751997952,
        10033043603456,
        20066087206912,
        18049582881570816,
        612559918066565120,
        612630286810742784,
        20547673299877888,
        22517998136852480,
        153122387330596864,
        360287970189639680
      ],
      "nonfan_relation_reps": [
        129
      ],
      "Q_coeff": [
        129
      ],
      "Q_support": [
        [
          0,
          7
        ]
      ],
      "nonfan_term_support": [
        [
          0,
          7
        ]
      ]
    },
    "subsets": {
      "subsets": 32767,
      "min_q_size": 2,
      "min_q_supports": [
        [
          0,
          7
        ]
      ],
      "min_x_size": 2,
      "min_x_supports": [
        [
          0,
          7
        ]
      ],
      "hist": [
        [
          [
            1,
            0,
            0
          ],
          15
        ],
        [
          [
            2,
            0,
            0
          ],
          104
        ],
        [
          [
            2,
            1,
            1
          ],
          1
        ],
        [
          [
            3,
            0,
            0
          ],
          442
        ],
        [
          [
            3,
            1,
            1
          ],
          13
        ],
        [
          [
            4,
            0,
            0
          ],
          1287
        ],
        [
          [
            4,
            1,
            1
          ],
          78
        ],
        [
          [
            5,
            0,
            0
          ],
          2717
        ],
        [
          [
            5,
            1,
            1
          ],
          286
        ],
        [
          [
            6,
            0,
            0
          ],
          4290
        ],
        [
          [
            6,
            1,
            1
          ],
          715
        ],
        [
          [
            7,
            0,
            0
          ],
          5148
        ],
        [
          [
            7,
            1,
            1
          ],
          1287
        ],
        [
          [
            8,
            0,
            0
          ],
          4719
        ],
        [
          [
            8,
            1,
            1
          ],
          1716
        ],
        [
          [
            9,
            0,
            0
          ],
          3289
        ],
        [
          [
            9,
            1,
            1
          ],
          1716
        ],
        [
          [
            10,
            0,
            0
          ],
          1716
        ],
        [
          [
            10,
            1,
            1
          ],
          1287
        ],
        [
          [
            11,
            0,
            0
          ],
          650
        ],
        [
          [
            11,
            1,
            1
          ],
          715
        ],
        [
          [
            12,
            0,
            0
          ],
          169
        ],
        [
          [
            12,
            1,
            1
          ],
          286
        ],
        [
          [
            13,
            0,
            0
          ],
          27
        ],
        [
          [
            13,
            1,
            1
          ],
          78
        ],
        [
          [
            14,
            0,
            0
          ],
          2
        ],
        [
          [
            14,
            1,
            1
          ],
          13
        ],
        [
          [
            15,
            1,
            1
          ],
          1
        ]
      ]
    }
  },
  "B": {
    "source": [
      0,
      1,
      2281,
      49927
    ],
    "core": [
      [
        1,
        7,
        58,
        110
      ],
      [
        2,
        5,
        4,
        3
      ],
      [
        2,
        6,
        97,
        1
      ],
      [
        2,
        7,
        26,
        2
      ],
      [
        3,
        5,
        4,
        80
      ],
      [
        3,
        6,
        8,
        16
      ],
      [
        3,
        7,
        32,
        64
      ],
      [
        1,
        5,
        2304,
        3968
      ],
      [
        1,
        4,
        15360,
        4078
      ],
      [
        2,
        6,
        128,
        1536
      ],
      [
        2,
        5,
        256,
        512
      ],
      [
        2,
        4,
        7168,
        1024
      ],
      [
        3,
        6,
        233,
        13063
      ],
      [
        3,
        5,
        2048,
        4096
      ],
      [
        3,
        4,
        8192,
        8967
      ]
    ],
    "stats": {
      "ell": 15,
      "m": 14,
      "P": [
        10,
        10,
        8
      ],
      "W": 28,
      "U": 42,
      "qdef": 1,
      "defU": 0,
      "cross": 0,
      "bad": 0,
      "D": 17,
      "e": 1,
      "delta": 6,
      "x": 1,
      "sigma": 0,
      "N": {
        "(0, 1)": [
          385
        ],
        "(1, 7)": [
          73
        ],
        "(2, 6)": [
          17,
          10240
        ],
        "(0, 2)": [
          14,
          3584
        ],
        "(1, 5)": [
          18,
          9344
        ],
        "(2, 7)": [
          17410
        ],
        "(1, 6)": [
          4644
        ],
        "(2, 4)": [
          68,
          640
        ],
        "(2, 5)": [
          40,
          4352
        ],
        "(0, 3)": [
          112,
          28672
        ],
        "(1, 4)": [
          18688
        ]
      },
      "M": [
        32767
      ],
      "sigma_f": -1,
      "sigma0": -1,
      "rankN_fan": 16,
      "nonfan_right_dim": 0
    },
    "relations": {
      "relbasis": [
        165537033255780844,
        12615680,
        458752,
        3670016,
        117440512,
        939524096,
        78383153152,
        19327352832,
        4986457030656,
        10033043603456,
        20066087206912,
        598134325510144,
        612559918066565120,
        2392537302040576,
        1407374883553280,
        22517998136852480,
        153122387330596864,
        360287970189639680
      ],
      "nonfan_relation_reps": [
        13933468767093228
      ],
      "Q_coeff": [
        492
      ],
      "Q_support": [
        [
          2,
          3,
          5,
          6,
          7,
          8
        ]
      ],
      "nonfan_term_support": [
        [
          1,
          2,
          3,
          4,
          5,
          6,
          7,
          8
        ]
      ]
    },
    "subsets": {
      "subsets": 32767,
      "min_q_size": 7,
      "min_q_supports": [
        [
          1,
          2,
          3,
          5,
          6,
          7,
          8
        ],
        [
          2,
          3,
          4,
          5,
          6,
          7,
          8
        ]
      ],
      "min_x_size": 7,
      "min_x_supports": [
        [
          1,
          2,
          3,
          5,
          6,
          7,
          8
        ],
        [
          2,
          3,
          4,
          5,
          6,
          7,
          8
        ]
      ],
      "hist": [
        [
          [
            1,
            0,
            0
          ],
          15
        ],
        [
          [
            2,
            0,
            0
          ],
          105
        ],
        [
          [
            3,
            0,
            0
          ],
          455
        ],
        [
          [
            4,
            0,
            0
          ],
          1365
        ],
        [
          [
            5,
            0,
            0
          ],
          3003
        ],
        [
          [
            6,
            0,
            0
          ],
          5005
        ],
        [
          [
            7,
            0,
            0
          ],
          6433
        ],
        [
          [
            7,
            1,
            1
          ],
          2
        ],
        [
          [
            8,
            0,
            0
          ],
          6420
        ],
        [
          [
            8,
            1,
            1
          ],
          15
        ],
        [
          [
            9,
            0,
            0
          ],
          4956
        ],
        [
          [
            9,
            1,
            1
          ],
          49
        ],
        [
          [
            10,
            0,
            0
          ],
          2912
        ],
        [
          [
            10,
            1,
            1
          ],
          91
        ],
        [
          [
            11,
            0,
            0
          ],
          1260
        ],
        [
          [
            11,
            1,
            1
          ],
          105
        ],
        [
          [
            12,
            0,
            0
          ],
          378
        ],
        [
          [
            12,
            1,
            1
          ],
          77
        ],
        [
          [
            13,
            0,
            0
          ],
          70
        ],
        [
          [
            13,
            1,
            1
          ],
          35
        ],
        [
          [
            14,
            0,
            0
          ],
          6
        ],
        [
          [
            14,
            1,
            1
          ],
          9
        ],
        [
          [
            15,
            1,
            1
          ],
          1
        ]
      ]
    }
  },
  "C": {
    "source": [
      2,
      4,
      3689,
      53767
    ],
    "core": [
      [
        1,
        5,
        2304,
        3968
      ],
      [
        1,
        6,
        1769,
        4078
      ],
      [
        2,
        5,
        2308,
        3
      ],
      [
        2,
        7,
        26,
        2
      ],
      [
        3,
        5,
        4,
        80
      ],
      [
        3,
        6,
        8,
        16
      ],
      [
        3,
        7,
        32,
        64
      ],
      [
        1,
        5,
        2304,
        3968
      ],
      [
        1,
        4,
        15360,
        110
      ],
      [
        2,
        6,
        128,
        1536
      ],
      [
        2,
        5,
        256,
        512
      ],
      [
        2,
        4,
        7168,
        1024
      ],
      [
        3,
        6,
        1641,
        14855
      ],
      [
        3,
        5,
        2048,
        4096
      ],
      [
        3,
        4,
        8192,
        10759
      ]
    ],
    "stats": {
      "ell": 15,
      "m": 14,
      "P": [
        10,
        10,
        8
      ],
      "W": 28,
      "U": 42,
      "qdef": 1,
      "defU": 0,
      "cross": 0,
      "bad": 0,
      "D": 17,
      "e": 2,
      "delta": 4,
      "x": 1,
      "sigma": 0,
      "N": {
        "(0, 1)": [
          129,
          386
        ],
        "(1, 5)": [
          9217,
          9236,
          9344
        ],
        "(2, 4)": [
          513,
          640
        ],
        "(1, 6)": [
          4610
        ],
        "(2, 7)": [
          17410,
          17412
        ],
        "(0, 2)": [
          3584
        ],
        "(1, 7)": [],
        "(2, 5)": [
          40,
          4352
        ],
        "(0, 3)": [
          112,
          28672
        ],
        "(2, 6)": [
          10240
        ],
        "(1, 4)": [
          18688
        ]
      },
      "M": [
        129,
        32642
      ],
      "sigma_f": 2,
      "sigma0": -1,
      "rankN_fan": 15,
      "nonfan_right_dim": 1
    },
    "relations": {
      "relbasis": [
        129,
        4227072,
        12648448,
        3670016,
        117440512,
        939524096,
        9896678391808,
        4949949808640,
        9917079486464,
        10033043603456,
        20066087206912,
        18049582881570816,
        612559918066565120,
        612630286810742784,
        1407374883553280,
        22517998136852480,
        153122387330596864,
        360287970189639680
      ],
      "nonfan_relation_reps": [
        129
      ],
      "Q_coeff": [
        129
      ],
      "Q_support": [
        [
          0,
          7
        ]
      ],
      "nonfan_term_support": [
        [
          0,
          7
        ]
      ]
    },
    "subsets": {
      "subsets": 32767,
      "min_q_size": 2,
      "min_q_supports": [
        [
          0,
          7
        ]
      ],
      "min_x_size": 2,
      "min_x_supports": [
        [
          0,
          7
        ]
      ],
      "hist": [
        [
          [
            1,
            0,
            0
          ],
          15
        ],
        [
          [
            2,
            0,
            0
          ],
          104
        ],
        [
          [
            2,
            1,
            1
          ],
          1
        ],
        [
          [
            3,
            0,
            0
          ],
          442
        ],
        [
          [
            3,
            1,
            1
          ],
          13
        ],
        [
          [
            4,
            0,
            0
          ],
          1287
        ],
        [
          [
            4,
            1,
            1
          ],
          78
        ],
        [
          [
            5,
            0,
            0
          ],
          2717
        ],
        [
          [
            5,
            1,
            1
          ],
          286
        ],
        [
          [
            6,
            0,
            0
          ],
          4290
        ],
        [
          [
            6,
            1,
            1
          ],
          715
        ],
        [
          [
            7,
            0,
            0
          ],
          5148
        ],
        [
          [
            7,
            1,
            1
          ],
          1287
        ],
        [
          [
            8,
            0,
            0
          ],
          4719
        ],
        [
          [
            8,
            1,
            1
          ],
          1716
        ],
        [
          [
            9,
            0,
            0
          ],
          3289
        ],
        [
          [
            9,
            1,
            1
          ],
          1716
        ],
        [
          [
            10,
            0,
            0
          ],
          1716
        ],
        [
          [
            10,
            1,
            1
          ],
          1287
        ],
        [
          [
            11,
            0,
            0
          ],
          650
        ],
        [
          [
            11,
            1,
            1
          ],
          715
        ],
        [
          [
            12,
            0,
            0
          ],
          169
        ],
        [
          [
            12,
            1,
            1
          ],
          286
        ],
        [
          [
            13,
            0,
            0
          ],
          27
        ],
        [
          [
            13,
            1,
            1
          ],
          78
        ],
        [
          [
            14,
            0,
            0
          ],
          2
        ],
        [
          [
            14,
            1,
            1
          ],
          13
        ],
        [
          [
            15,
            1,
            1
          ],
          1
        ]
      ]
    }
  },
  "D": {
    "source": [
      0,
      10,
      3689,
      41040
    ],
    "core": [
      [
        1,
        6,
        1769,
        13753
      ],
      [
        1,
        7,
        58,
        110
      ],
      [
        2,
        5,
        13139,
        3
      ],
      [
        2,
        6,
        1761,
        1
      ],
      [
        2,
        7,
        26,
        2
      ],
      [
        3,
        5,
        4,
        80
      ],
      [
        3,
        6,
        8,
        16
      ],
      [
        3,
        7,
        32,
        64
      ],
      [
        1,
        5,
        2304,
        3968
      ],
      [
        2,
        6,
        128,
        1536
      ],
      [
        2,
        5,
        256,
        512
      ],
      [
        2,
        4,
        7168,
        1024
      ],
      [
        3,
        6,
        1641,
        80
      ],
      [
        3,
        5,
        2048,
        4096
      ],
      [
        3,
        4,
        8192,
        4176
      ]
    ],
    "stats": {
      "ell": 15,
      "m": 14,
      "P": [
        10,
        11,
        8
      ],
      "W": 28,
      "U": 42,
      "qdef": 1,
      "defU": 0,
      "cross": 1,
      "bad": 0,
      "D": 16,
      "e": 0,
      "delta": 16,
      "x": 2,
      "sigma": 0,
      "N": {
        "(0, 1)": [],
        "(1, 6)": [
          4609,
          4680
        ],
        "(2, 7)": [
          17409,
          17412
        ],
        "(1, 7)": [
          146
        ],
        "(2, 6)": [
          34,
          10240
        ],
        "(0, 2)": [
          28,
          3584
        ],
        "(1, 5)": [
          9472
        ],
        "(2, 4)": [
          648,
          768
        ],
        "(2, 5)": [
          80
        ],
        "(0, 3)": [
          24608,
          24768,
          28672
        ],
        "(1, 4)": []
      },
      "M": [],
      "sigma_f": -2,
      "sigma0": -2,
      "rankN_fan": 16,
      "nonfan_right_dim": 0
    },
    "relations": {
      "relbasis": [
        145245521194258464,
        34244689428480,
        917504,
        806354944,
        811597824,
        117440512,
        939524096,
        4948876066816,
        156766306304,
        5025111736320,
        10170482556928,
        612524733694476288,
        1196268651020288,
        612630286810742784,
        22799473113563136,
        2814749767106560,
        27021597764222976,
        360287970189639680
      ],
      "nonfan_relation_reps": [
        144186142010380320,
        20623385591808
      ],
      "Q_coeff": [
        4128
      ],
      "Q_support": [
        [
          5,
          12
        ]
      ],
      "nonfan_term_support": [
        [
          0,
          1,
          5,
          9,
          12
        ],
        [
          0,
          1,
          2,
          5,
          8,
          9,
          11,
          14
        ]
      ]
    }
  },
  "E": {
    "source": [
      0,
      6,
      3689,
      41040
    ],
    "core": [
      [
        1,
        6,
        1769,
        13753
      ],
      [
        1,
        7,
        58,
        110
      ],
      [
        2,
        5,
        13139,
        3
      ],
      [
        2,
        6,
        1761,
        1
      ],
      [
        2,
        7,
        26,
        2
      ],
      [
        3,
        6,
        8,
        16
      ],
      [
        3,
        7,
        32,
        64
      ],
      [
        1,
        5,
        2304,
        3968
      ],
      [
        1,
        4,
        15360,
        14905
      ],
      [
        2,
        6,
        128,
        1536
      ],
      [
        2,
        5,
        256,
        512
      ],
      [
        2,
        4,
        7168,
        1024
      ],
      [
        3,
        6,
        1641,
        80
      ],
      [
        3,
        5,
        2048,
        4096
      ],
      [
        3,
        4,
        8192,
        4176
      ]
    ],
    "stats": {
      "ell": 15,
      "m": 14,
      "P": [
        10,
        10,
        8
      ],
      "W": 27,
      "U": 41,
      "qdef": 1,
      "defU": 1,
      "cross": 1,
      "bad": 0,
      "D": 17,
      "e": 1,
      "delta": 7,
      "x": 2,
      "sigma": 1,
      "N": {
        "(0, 1)": [
          385
        ],
        "(1, 6)": [
          4609,
          4648
        ],
        "(2, 7)": [
          17409,
          17412
        ],
        "(1, 7)": [
          82
        ],
        "(2, 6)": [
          10240
        ],
        "(0, 2)": [
          28,
          3584
        ],
        "(1, 5)": [
          9344
        ],
        "(2, 4)": [
          584,
          640
        ],
        "(2, 5)": [
          48,
          4352
        ],
        "(0, 3)": [
          24672,
          28672
        ],
        "(1, 4)": [
          18688
        ]
      },
      "M": [
        32641
      ],
      "sigma_f": -1,
      "sigma0": -1,
      "rankN_fan": 16,
      "nonfan_right_dim": 0
    },
    "relations": {
      "relbasis": [
        147497389738427256,
        12615680,
        34175969263616,
        34175969918976,
        808452096,
        117440512,
        939524096,
        4948876066816,
        88046829568,
        4990751997952,
        10033043603456,
        20066087206912,
        612524733694476288,
        612630286810742784,
        20547673299877888,
        1688849860263936,
        22517998136852480,
        153122387330596864,
        360287970189639680
      ],
      "nonfan_relation_reps": [
        11822526700618616,
        969613148160
      ],
      "Q_coeff": [
        888
      ],
      "Q_support": [
        [
          3,
          4,
          5,
          6,
          8,
          9
        ]
      ],
      "nonfan_term_support": [
        [
          0,
          1,
          2,
          3,
          4,
          5,
          6,
          7,
          8,
          9
        ],
        [
          0,
          1,
          2,
          5,
          6,
          7,
          8,
          9
        ]
      ]
    }
  }
}
```

### 8.4 Tatsächliche lokale Kapazitäten

`degree_slack=d−2k`; `B1_def=2k−kt`; `extra=k−k0`. Für jedes Paar wird der Rang der Summe der tatsächlichen restriktierten Codes angegeben. Diese Daten sind Messwerte, nicht übertragene 𝔐-Schranken.

```json
{
  "control": {"Dtilde": 40, "etilde": 6, "formula_x": 0, "rankNfan": 18, "rankNtotal": 18, "additional_nonfan_right": 0, "local": [{"color": 0, "point": 1, "ids": [0, 1, 2, 9, 10], "d": 5, "k": 2, "k0": 2, "extra": 0, "kt": 4, "degree_slack": 1, "B1_def": 0}, {"color": 1, "point": 5, "ids": [0, 3, 6, 9, 12, 15], "d": 6, "k": 2, "k0": 2, "extra": 0, "kt": 4, "degree_slack": 2, "B1_def": 0}, {"color": 2, "point": 4, "ids": [0, 4, 8, 9, 11], "d": 5, "k": 2, "k0": 2, "extra": 0, "kt": 4, "degree_slack": 1, "B1_def": 0}, {"color": 1, "point": 6, "ids": [1, 4, 7, 11, 14], "d": 5, "k": 2, "k0": 2, "extra": 0, "kt": 4, "degree_slack": 1, "B1_def": 0}, {"color": 2, "point": 7, "ids": [1, 3, 12, 16], "d": 4, "k": 2, "k0": 2, "extra": 0, "kt": 4, "degree_slack": 0, "B1_def": 0}, {"color": 1, "point": 7, "ids": [2, 5, 8], "d": 3, "k": 1, "k0": 1, "extra": 0, "kt": 2, "degree_slack": 1, "B1_def": 0}, {"color": 2, "point": 6, "ids": [2, 6, 13, 15], "d": 4, "k": 2, "k0": 2, "extra": 0, "kt": 4, "degree_slack": 0, "B1_def": 0}, {"color": 0, "point": 2, "ids": [3, 4, 5, 11, 12, 13], "d": 6, "k": 2, "k0": 2, "extra": 0, "kt": 4, "degree_slack": 2, "B1_def": 0}, {"color": 2, "point": 5, "ids": [5, 7, 10, 14], "d": 4, "k": 2, "k0": 2, "extra": 0, "kt": 4, "degree_slack": 0, "B1_def": 0}, {"color": 0, "point": 3, "ids": [6, 7, 8, 14, 15, 16], "d": 6, "k": 2, "k0": 2, "extra": 0, "kt": 4, "degree_slack": 2, "B1_def": 0}, {"color": 1, "point": 4, "ids": [10, 13, 16], "d": 3, "k": 1, "k0": 1, "extra": 0, "kt": 2, "degree_slack": 1, "B1_def": 0}], "pairs": [{"a": [0, 1], "b": [1, 5], "ids": [0, 9], "rank": 2, "defect": 0}, {"a": [0, 1], "b": [2, 4], "ids": [0, 9], "rank": 2, "defect": 0}, {"a": [0, 1], "b": [1, 6], "ids": [1], "rank": 1, "defect": 0}, {"a": [0, 1], "b": [2, 7], "ids": [1], "rank": 1, "defect": 0}, {"a": [0, 1], "b": [1, 7], "ids": [2], "rank": 1, "defect": 0}, {"a": [0, 1], "b": [2, 6], "ids": [2], "rank": 1, "defect": 0}, {"a": [0, 1], "b": [2, 5], "ids": [10], "rank": 1, "defect": 0}, {"a": [0, 1], "b": [1, 4], "ids": [10], "rank": 1, "defect": 0}, {"a": [1, 5], "b": [2, 4], "ids": [0, 9], "rank": 2, "defect": 0}, {"a": [1, 5], "b": [2, 7], "ids": [3, 12], "rank": 2, "defect": 0}, {"a": [1, 5], "b": [2, 6], "ids": [6, 15], "rank": 2, "defect": 0}, {"a": [1, 5], "b": [0, 2], "ids": [3, 12], "rank": 2, "defect": 0}, {"a": [1, 5], "b": [0, 3], "ids": [6, 15], "rank": 2, "defect": 0}, {"a": [2, 4], "b": [1, 6], "ids": [4, 11], "rank": 2, "defect": 0}, {"a": [2, 4], "b": [1, 7], "ids": [8], "rank": 1, "defect": 0}, {"a": [2, 4], "b": [0, 2], "ids": [4, 11], "rank": 2, "defect": 0}, {"a": [2, 4], "b": [0, 3], "ids": [8], "rank": 1, "defect": 0}, {"a": [1, 6], "b": [2, 7], "ids": [1], "rank": 1, "defect": 0}, {"a": [1, 6], "b": [0, 2], "ids": [4, 11], "rank": 2, "defect": 0}, {"a": [1, 6], "b": [2, 5], "ids": [7, 14], "rank": 2, "defect": 0}, {"a": [1, 6], "b": [0, 3], "ids": [7, 14], "rank": 2, "defect": 0}, {"a": [2, 7], "b": [0, 2], "ids": [3, 12], "rank": 2, "defect": 0}, {"a": [2, 7], "b": [0, 3], "ids": [16], "rank": 1, "defect": 0}, {"a": [2, 7], "b": [1, 4], "ids": [16], "rank": 1, "defect": 0}, {"a": [1, 7], "b": [2, 6], "ids": [2], "rank": 1, "defect": 0}, {"a": [1, 7], "b": [0, 2], "ids": [5], "rank": 1, "defect": 0}, {"a": [1, 7], "b": [2, 5], "ids": [5], "rank": 1, "defect": 0}, {"a": [1, 7], "b": [0, 3], "ids": [8], "rank": 1, "defect": 0}, {"a": [2, 6], "b": [0, 2], "ids": [13], "rank": 1, "defect": 0}, {"a": [2, 6], "b": [0, 3], "ids": [6, 15], "rank": 2, "defect": 0}, {"a": [2, 6], "b": [1, 4], "ids": [13], "rank": 1, "defect": 0}, {"a": [0, 2], "b": [2, 5], "ids": [5], "rank": 1, "defect": 0}, {"a": [0, 2], "b": [1, 4], "ids": [13], "rank": 1, "defect": 0}, {"a": [2, 5], "b": [0, 3], "ids": [7, 14], "rank": 2, "defect": 0}, {"a": [2, 5], "b": [1, 4], "ids": [10], "rank": 1, "defect": 0}, {"a": [0, 3], "b": [1, 4], "ids": [16], "rank": 1, "defect": 0}]},
  "orbit0": {"Dtilde": 34, "etilde": 7, "formula_x": 1, "rankNfan": 15, "rankNtotal": 15, "additional_nonfan_right": 0, "local": [{"color": 0, "point": 2, "ids": [0, 1, 2], "d": 3, "k": 1, "k0": 1, "extra": 0, "kt": 2, "degree_slack": 1, "B1_def": 0}, {"color": 1, "point": 3, "ids": [0, 7, 8, 12, 13], "d": 5, "k": 2, "k0": 2, "extra": 0, "kt": 4, "degree_slack": 1, "B1_def": 0}, {"color": 2, "point": 1, "ids": [0, 9], "d": 2, "k": 1, "k0": 1, "extra": 0, "kt": 2, "degree_slack": 0, "B1_def": 0}, {"color": 1, "point": 6, "ids": [1, 3], "d": 2, "k": 1, "k0": 1, "extra": 0, "kt": 2, "degree_slack": 0, "B1_def": 0}, {"color": 2, "point": 4, "ids": [1, 4, 5, 6, 12, 13], "d": 6, "k": 2, "k0": 2, "extra": 0, "kt": 4, "degree_slack": 2, "B1_def": 0}, {"color": 1, "point": 7, "ids": [2, 4, 9], "d": 3, "k": 1, "k0": 1, "extra": 0, "kt": 2, "degree_slack": 1, "B1_def": 0}, {"color": 2, "point": 5, "ids": [2, 3, 7, 8, 10, 11], "d": 6, "k": 2, "k0": 2, "extra": 0, "kt": 4, "degree_slack": 2, "B1_def": 0}, {"color": 0, "point": 3, "ids": [3, 4], "d": 2, "k": 1, "k0": 1, "extra": 0, "kt": 2, "degree_slack": 0, "B1_def": 0}, {"color": 0, "point": 6, "ids": [5, 6, 7, 8, 9], "d": 5, "k": 2, "k0": 2, "extra": 0, "kt": 4, "degree_slack": 1, "B1_def": 0}, {"color": 1, "point": 2, "ids": [5, 6, 10, 11], "d": 4, "k": 2, "k0": 2, "extra": 0, "kt": 4, "degree_slack": 0, "B1_def": 0}, {"color": 0, "point": 7, "ids": [10, 11, 12, 13], "d": 4, "k": 2, "k0": 2, "extra": 0, "kt": 4, "degree_slack": 0, "B1_def": 0}], "pairs": [{"a": [0, 2], "b": [1, 3], "ids": [0], "rank": 1, "defect": 0}, {"a": [0, 2], "b": [2, 1], "ids": [0], "rank": 1, "defect": 0}, {"a": [0, 2], "b": [1, 6], "ids": [1], "rank": 1, "defect": 0}, {"a": [0, 2], "b": [2, 4], "ids": [1], "rank": 1, "defect": 0}, {"a": [0, 2], "b": [1, 7], "ids": [2], "rank": 1, "defect": 0}, {"a": [0, 2], "b": [2, 5], "ids": [2], "rank": 1, "defect": 0}, {"a": [1, 3], "b": [2, 1], "ids": [0], "rank": 1, "defect": 0}, {"a": [1, 3], "b": [2, 4], "ids": [12, 13], "rank": 2, "defect": 0}, {"a": [1, 3], "b": [2, 5], "ids": [7, 8], "rank": 2, "defect": 0}, {"a": [1, 3], "b": [0, 6], "ids": [7, 8], "rank": 2, "defect": 0}, {"a": [1, 3], "b": [0, 7], "ids": [12, 13], "rank": 2, "defect": 0}, {"a": [2, 1], "b": [1, 7], "ids": [9], "rank": 1, "defect": 0}, {"a": [2, 1], "b": [0, 6], "ids": [9], "rank": 1, "defect": 0}, {"a": [1, 6], "b": [2, 4], "ids": [1], "rank": 1, "defect": 0}, {"a": [1, 6], "b": [2, 5], "ids": [3], "rank": 1, "defect": 0}, {"a": [1, 6], "b": [0, 3], "ids": [3], "rank": 1, "defect": 0}, {"a": [2, 4], "b": [1, 7], "ids": [4], "rank": 1, "defect": 0}, {"a": [2, 4], "b": [0, 3], "ids": [4], "rank": 1, "defect": 0}, {"a": [2, 4], "b": [0, 6], "ids": [5, 6], "rank": 2, "defect": 0}, {"a": [2, 4], "b": [1, 2], "ids": [5, 6], "rank": 2, "defect": 0}, {"a": [2, 4], "b": [0, 7], "ids": [12, 13], "rank": 2, "defect": 0}, {"a": [1, 7], "b": [2, 5], "ids": [2], "rank": 1, "defect": 0}, {"a": [1, 7], "b": [0, 3], "ids": [4], "rank": 1, "defect": 0}, {"a": [1, 7], "b": [0, 6], "ids": [9], "rank": 1, "defect": 0}, {"a": [2, 5], "b": [0, 3], "ids": [3], "rank": 1, "defect": 0}, {"a": [2, 5], "b": [0, 6], "ids": [7, 8], "rank": 2, "defect": 0}, {"a": [2, 5], "b": [1, 2], "ids": [10, 11], "rank": 2, "defect": 0}, {"a": [2, 5], "b": [0, 7], "ids": [10, 11], "rank": 2, "defect": 0}, {"a": [0, 6], "b": [1, 2], "ids": [5, 6], "rank": 2, "defect": 0}, {"a": [1, 2], "b": [0, 7], "ids": [10, 11], "rank": 2, "defect": 0}]},
  "orbit1": {"Dtilde": 34, "etilde": 7, "formula_x": 1, "rankNfan": 15, "rankNtotal": 15, "additional_nonfan_right": 0, "local": [{"color": 0, "point": 2, "ids": [0, 1], "d": 2, "k": 1, "k0": 1, "extra": 0, "kt": 2, "degree_slack": 0, "B1_def": 0}, {"color": 1, "point": 3, "ids": [0, 6, 7, 11, 12], "d": 5, "k": 2, "k0": 2, "extra": 0, "kt": 4, "degree_slack": 1, "B1_def": 0}, {"color": 2, "point": 1, "ids": [0, 8, 13], "d": 3, "k": 1, "k0": 1, "extra": 0, "kt": 2, "degree_slack": 1, "B1_def": 0}, {"color": 1, "point": 7, "ids": [1, 3, 8], "d": 3, "k": 1, "k0": 1, "extra": 0, "kt": 2, "degree_slack": 1, "B1_def": 0}, {"color": 2, "point": 5, "ids": [1, 2, 6, 7, 9, 10], "d": 6, "k": 2, "k0": 2, "extra": 0, "kt": 4, "degree_slack": 2, "B1_def": 0}, {"color": 0, "point": 3, "ids": [2, 3], "d": 2, "k": 1, "k0": 1, "extra": 0, "kt": 2, "degree_slack": 0, "B1_def": 0}, {"color": 1, "point": 6, "ids": [2, 13], "d": 2, "k": 1, "k0": 1, "extra": 0, "kt": 2, "degree_slack": 0, "B1_def": 0}, {"color": 2, "point": 4, "ids": [3, 4, 5, 11, 12], "d": 5, "k": 2, "k0": 2, "extra": 0, "kt": 4, "degree_slack": 1, "B1_def": 0}, {"color": 0, "point": 6, "ids": [4, 5, 6, 7, 8], "d": 5, "k": 2, "k0": 2, "extra": 0, "kt": 4, "degree_slack": 1, "B1_def": 0}, {"color": 1, "point": 2, "ids": [4, 5, 9, 10], "d": 4, "k": 2, "k0": 2, "extra": 0, "kt": 4, "degree_slack": 0, "B1_def": 0}, {"color": 0, "point": 7, "ids": [9, 10, 11, 12, 13], "d": 5, "k": 2, "k0": 2, "extra": 0, "kt": 4, "degree_slack": 1, "B1_def": 0}], "pairs": [{"a": [0, 2], "b": [1, 3], "ids": [0], "rank": 1, "defect": 0}, {"a": [0, 2], "b": [2, 1], "ids": [0], "rank": 1, "defect": 0}, {"a": [0, 2], "b": [1, 7], "ids": [1], "rank": 1, "defect": 0}, {"a": [0, 2], "b": [2, 5], "ids": [1], "rank": 1, "defect": 0}, {"a": [1, 3], "b": [2, 1], "ids": [0], "rank": 1, "defect": 0}, {"a": [1, 3], "b": [2, 5], "ids": [6, 7], "rank": 2, "defect": 0}, {"a": [1, 3], "b": [2, 4], "ids": [11, 12], "rank": 2, "defect": 0}, {"a": [1, 3], "b": [0, 6], "ids": [6, 7], "rank": 2, "defect": 0}, {"a": [1, 3], "b": [0, 7], "ids": [11, 12], "rank": 2, "defect": 0}, {"a": [2, 1], "b": [1, 7], "ids": [8], "rank": 1, "defect": 0}, {"a": [2, 1], "b": [1, 6], "ids": [13], "rank": 1, "defect": 0}, {"a": [2, 1], "b": [0, 6], "ids": [8], "rank": 1, "defect": 0}, {"a": [2, 1], "b": [0, 7], "ids": [13], "rank": 1, "defect": 0}, {"a": [1, 7], "b": [2, 5], "ids": [1], "rank": 1, "defect": 0}, {"a": [1, 7], "b": [0, 3], "ids": [3], "rank": 1, "defect": 0}, {"a": [1, 7], "b": [2, 4], "ids": [3], "rank": 1, "defect": 0}, {"a": [1, 7], "b": [0, 6], "ids": [8], "rank": 1, "defect": 0}, {"a": [2, 5], "b": [0, 3], "ids": [2], "rank": 1, "defect": 0}, {"a": [2, 5], "b": [1, 6], "ids": [2], "rank": 1, "defect": 0}, {"a": [2, 5], "b": [0, 6], "ids": [6, 7], "rank": 2, "defect": 0}, {"a": [2, 5], "b": [1, 2], "ids": [9, 10], "rank": 2, "defect": 0}, {"a": [2, 5], "b": [0, 7], "ids": [9, 10], "rank": 2, "defect": 0}, {"a": [0, 3], "b": [1, 6], "ids": [2], "rank": 1, "defect": 0}, {"a": [0, 3], "b": [2, 4], "ids": [3], "rank": 1, "defect": 0}, {"a": [1, 6], "b": [0, 7], "ids": [13], "rank": 1, "defect": 0}, {"a": [2, 4], "b": [0, 6], "ids": [4, 5], "rank": 2, "defect": 0}, {"a": [2, 4], "b": [1, 2], "ids": [4, 5], "rank": 2, "defect": 0}, {"a": [2, 4], "b": [0, 7], "ids": [11, 12], "rank": 2, "defect": 0}, {"a": [0, 6], "b": [1, 2], "ids": [4, 5], "rank": 2, "defect": 0}, {"a": [1, 2], "b": [0, 7], "ids": [9, 10], "rank": 2, "defect": 0}]},
  "orbit2": {"Dtilde": 34, "etilde": 7, "formula_x": 1, "rankNfan": 15, "rankNtotal": 15, "additional_nonfan_right": 0, "local": [{"color": 0, "point": 2, "ids": [0, 1], "d": 2, "k": 1, "k0": 1, "extra": 0, "kt": 2, "degree_slack": 0, "B1_def": 0}, {"color": 1, "point": 3, "ids": [0, 6, 7, 11, 12], "d": 5, "k": 2, "k0": 2, "extra": 0, "kt": 4, "degree_slack": 1, "B1_def": 0}, {"color": 2, "point": 1, "ids": [0, 2, 8, 13], "d": 4, "k": 1, "k0": 1, "extra": 0, "kt": 2, "degree_slack": 2, "B1_def": 0}, {"color": 1, "point": 6, "ids": [1, 13], "d": 2, "k": 1, "k0": 1, "extra": 0, "kt": 2, "degree_slack": 0, "B1_def": 0}, {"color": 2, "point": 4, "ids": [1, 3, 4, 5, 11, 12], "d": 6, "k": 2, "k0": 2, "extra": 0, "kt": 4, "degree_slack": 2, "B1_def": 0}, {"color": 0, "point": 3, "ids": [2, 3], "d": 2, "k": 1, "k0": 1, "extra": 0, "kt": 2, "degree_slack": 0, "B1_def": 0}, {"color": 1, "point": 2, "ids": [2, 4, 5, 9, 10], "d": 5, "k": 2, "k0": 2, "extra": 0, "kt": 4, "degree_slack": 1, "B1_def": 0}, {"color": 1, "point": 7, "ids": [3, 8], "d": 2, "k": 1, "k0": 1, "extra": 0, "kt": 2, "degree_slack": 0, "B1_def": 0}, {"color": 0, "point": 6, "ids": [4, 5, 6, 7, 8], "d": 5, "k": 2, "k0": 2, "extra": 0, "kt": 4, "degree_slack": 1, "B1_def": 0}, {"color": 2, "point": 5, "ids": [6, 7, 9, 10], "d": 4, "k": 2, "k0": 2, "extra": 0, "kt": 4, "degree_slack": 0, "B1_def": 0}, {"color": 0, "point": 7, "ids": [9, 10, 11, 12, 13], "d": 5, "k": 2, "k0": 2, "extra": 0, "kt": 4, "degree_slack": 1, "B1_def": 0}], "pairs": [{"a": [0, 2], "b": [1, 3], "ids": [0], "rank": 1, "defect": 0}, {"a": [0, 2], "b": [2, 1], "ids": [0], "rank": 1, "defect": 0}, {"a": [0, 2], "b": [1, 6], "ids": [1], "rank": 1, "defect": 0}, {"a": [0, 2], "b": [2, 4], "ids": [1], "rank": 1, "defect": 0}, {"a": [1, 3], "b": [2, 1], "ids": [0], "rank": 1, "defect": 0}, {"a": [1, 3], "b": [2, 4], "ids": [11, 12], "rank": 2, "defect": 0}, {"a": [1, 3], "b": [0, 6], "ids": [6, 7], "rank": 2, "defect": 0}, {"a": [1, 3], "b": [2, 5], "ids": [6, 7], "rank": 2, "defect": 0}, {"a": [1, 3], "b": [0, 7], "ids": [11, 12], "rank": 2, "defect": 0}, {"a": [2, 1], "b": [1, 6], "ids": [13], "rank": 1, "defect": 0}, {"a": [2, 1], "b": [0, 3], "ids": [2], "rank": 1, "defect": 0}, {"a": [2, 1], "b": [1, 2], "ids": [2], "rank": 1, "defect": 0}, {"a": [2, 1], "b": [1, 7], "ids": [8], "rank": 1, "defect": 0}, {"a": [2, 1], "b": [0, 6], "ids": [8], "rank": 1, "defect": 0}, {"a": [2, 1], "b": [0, 7], "ids": [13], "rank": 1, "defect": 0}, {"a": [1, 6], "b": [2, 4], "ids": [1], "rank": 1, "defect": 0}, {"a": [1, 6], "b": [0, 7], "ids": [13], "rank": 1, "defect": 0}, {"a": [2, 4], "b": [0, 3], "ids": [3], "rank": 1, "defect": 0}, {"a": [2, 4], "b": [1, 2], "ids": [4, 5], "rank": 2, "defect": 0}, {"a": [2, 4], "b": [1, 7], "ids": [3], "rank": 1, "defect": 0}, {"a": [2, 4], "b": [0, 6], "ids": [4, 5], "rank": 2, "defect": 0}, {"a": [2, 4], "b": [0, 7], "ids": [11, 12], "rank": 2, "defect": 0}, {"a": [0, 3], "b": [1, 2], "ids": [2], "rank": 1, "defect": 0}, {"a": [0, 3], "b": [1, 7], "ids": [3], "rank": 1, "defect": 0}, {"a": [1, 2], "b": [0, 6], "ids": [4, 5], "rank": 2, "defect": 0}, {"a": [1, 2], "b": [2, 5], "ids": [9, 10], "rank": 2, "defect": 0}, {"a": [1, 2], "b": [0, 7], "ids": [9, 10], "rank": 2, "defect": 0}, {"a": [1, 7], "b": [0, 6], "ids": [8], "rank": 1, "defect": 0}, {"a": [0, 6], "b": [2, 5], "ids": [6, 7], "rank": 2, "defect": 0}, {"a": [2, 5], "b": [0, 7], "ids": [9, 10], "rank": 2, "defect": 0}]},
  "A": {"Dtilde": 33, "etilde": 4, "formula_x": 1, "rankNfan": 16, "rankNtotal": 16, "additional_nonfan_right": 0, "local": [{"color": 0, "point": 1, "ids": [0, 1, 7, 8], "d": 4, "k": 2, "k0": 2, "extra": 0, "kt": 3, "degree_slack": 0, "B1_def": 1}, {"color": 1, "point": 5, "ids": [0, 2, 4, 7, 10, 13], "d": 6, "k": 3, "k0": 2, "extra": 1, "kt": 5, "degree_slack": 0, "B1_def": 1}, {"color": 2, "point": 4, "ids": [0, 3, 6, 7, 9], "d": 5, "k": 3, "k0": 2, "extra": 1, "kt": 5, "degree_slack": -1, "B1_def": 1}, {"color": 1, "point": 6, "ids": [1, 3, 5, 9, 12], "d": 5, "k": 2, "k0": 1, "extra": 1, "kt": 4, "degree_slack": 1, "B1_def": 0}, {"color": 2, "point": 7, "ids": [1, 2, 10, 14], "d": 4, "k": 2, "k0": 1, "extra": 1, "kt": 4, "degree_slack": 0, "B1_def": 0}, {"color": 0, "point": 2, "ids": [2, 3, 9, 10, 11], "d": 5, "k": 1, "k0": 1, "extra": 0, "kt": 2, "degree_slack": 3, "B1_def": 0}, {"color": 0, "point": 3, "ids": [4, 5, 6, 12, 13, 14], "d": 6, "k": 2, "k0": 1, "extra": 1, "kt": 4, "degree_slack": 2, "B1_def": 0}, {"color": 2, "point": 6, "ids": [4, 11, 13], "d": 3, "k": 1, "k0": 1, "extra": 0, "kt": 2, "degree_slack": 1, "B1_def": 0}, {"color": 2, "point": 5, "ids": [5, 8, 12], "d": 3, "k": 1, "k0": 1, "extra": 0, "kt": 2, "degree_slack": 1, "B1_def": 0}, {"color": 1, "point": 7, "ids": [6], "d": 1, "k": 0, "k0": 0, "extra": 0, "kt": 0, "degree_slack": 1, "B1_def": 0}, {"color": 1, "point": 4, "ids": [8, 11, 14], "d": 3, "k": 1, "k0": 1, "extra": 0, "kt": 2, "degree_slack": 1, "B1_def": 0}], "pairs": [{"a": [0, 1], "b": [1, 5], "ids": [0, 7], "rank": 2, "defect": 0}, {"a": [0, 1], "b": [2, 4], "ids": [0, 7], "rank": 2, "defect": 0}, {"a": [0, 1], "b": [1, 6], "ids": [1], "rank": 1, "defect": 0}, {"a": [0, 1], "b": [2, 7], "ids": [1], "rank": 1, "defect": 0}, {"a": [0, 1], "b": [2, 5], "ids": [8], "rank": 1, "defect": 0}, {"a": [0, 1], "b": [1, 4], "ids": [8], "rank": 1, "defect": 0}, {"a": [1, 5], "b": [2, 4], "ids": [0, 7], "rank": 2, "defect": 0}, {"a": [1, 5], "b": [2, 7], "ids": [2, 10], "rank": 2, "defect": 0}, {"a": [1, 5], "b": [0, 2], "ids": [2, 10], "rank": 2, "defect": 0}, {"a": [1, 5], "b": [0, 3], "ids": [4, 13], "rank": 2, "defect": 0}, {"a": [1, 5], "b": [2, 6], "ids": [4, 13], "rank": 2, "defect": 0}, {"a": [2, 4], "b": [1, 6], "ids": [3, 9], "rank": 2, "defect": 0}, {"a": [2, 4], "b": [0, 2], "ids": [3, 9], "rank": 2, "defect": 0}, {"a": [2, 4], "b": [0, 3], "ids": [6], "rank": 1, "defect": 0}, {"a": [2, 4], "b": [1, 7], "ids": [6], "rank": 1, "defect": 0}, {"a": [1, 6], "b": [2, 7], "ids": [1], "rank": 1, "defect": 0}, {"a": [1, 6], "b": [0, 2], "ids": [3, 9], "rank": 2, "defect": 0}, {"a": [1, 6], "b": [0, 3], "ids": [5, 12], "rank": 2, "defect": 0}, {"a": [1, 6], "b": [2, 5], "ids": [5, 12], "rank": 2, "defect": 0}, {"a": [2, 7], "b": [0, 2], "ids": [2, 10], "rank": 2, "defect": 0}, {"a": [2, 7], "b": [0, 3], "ids": [14], "rank": 1, "defect": 0}, {"a": [2, 7], "b": [1, 4], "ids": [14], "rank": 1, "defect": 0}, {"a": [0, 2], "b": [2, 6], "ids": [11], "rank": 1, "defect": 0}, {"a": [0, 2], "b": [1, 4], "ids": [11], "rank": 1, "defect": 0}, {"a": [0, 3], "b": [2, 6], "ids": [4, 13], "rank": 2, "defect": 0}, {"a": [0, 3], "b": [2, 5], "ids": [5, 12], "rank": 2, "defect": 0}, {"a": [0, 3], "b": [1, 7], "ids": [6], "rank": 1, "defect": 0}, {"a": [0, 3], "b": [1, 4], "ids": [14], "rank": 1, "defect": 0}, {"a": [2, 6], "b": [1, 4], "ids": [11], "rank": 1, "defect": 0}, {"a": [2, 5], "b": [1, 4], "ids": [8], "rank": 1, "defect": 0}]},
  "B": {"Dtilde": 34, "etilde": 4, "formula_x": 1, "rankNfan": 16, "rankNtotal": 16, "additional_nonfan_right": 0, "local": [{"color": 0, "point": 1, "ids": [0, 7, 8], "d": 3, "k": 1, "k0": 1, "extra": 0, "kt": 2, "degree_slack": 1, "B1_def": 0}, {"color": 1, "point": 7, "ids": [0, 3, 6], "d": 3, "k": 1, "k0": 1, "extra": 0, "kt": 2, "degree_slack": 1, "B1_def": 0}, {"color": 2, "point": 6, "ids": [0, 4, 11, 13], "d": 4, "k": 2, "k0": 1, "extra": 1, "kt": 4, "degree_slack": 0, "B1_def": 0}, {"color": 0, "point": 2, "ids": [1, 2, 3, 9, 10, 11], "d": 6, "k": 2, "k0": 1, "extra": 1, "kt": 4, "degree_slack": 2, "B1_def": 0}, {"color": 1, "point": 5, "ids": [1, 4, 7, 10, 13], "d": 5, "k": 2, "k0": 1, "extra": 1, "kt": 4, "degree_slack": 1, "B1_def": 0}, {"color": 2, "point": 7, "ids": [1, 10, 14], "d": 3, "k": 1, "k0": 1, "extra": 0, "kt": 2, "degree_slack": 1, "B1_def": 0}, {"color": 1, "point": 6, "ids": [2, 5, 9, 12], "d": 4, "k": 1, "k0": 1, "extra": 0, "kt": 2, "degree_slack": 2, "B1_def": 0}, {"color": 2, "point": 4, "ids": [2, 6, 7, 9], "d": 4, "k": 2, "k0": 1, "extra": 1, "kt": 4, "degree_slack": 0, "B1_def": 0}, {"color": 2, "point": 5, "ids": [3, 5, 8, 12], "d": 4, "k": 2, "k0": 1, "extra": 1, "kt": 4, "degree_slack": 0, "B1_def": 0}, {"color": 0, "point": 3, "ids": [4, 5, 6, 12, 13, 14], "d": 6, "k": 2, "k0": 1, "extra": 1, "kt": 4, "degree_slack": 2, "B1_def": 0}, {"color": 1, "point": 4, "ids": [8, 11, 14], "d": 3, "k": 1, "k0": 1, "extra": 0, "kt": 2, "degree_slack": 1, "B1_def": 0}], "pairs": [{"a": [0, 1], "b": [1, 7], "ids": [0], "rank": 1, "defect": 0}, {"a": [0, 1], "b": [2, 6], "ids": [0], "rank": 1, "defect": 0}, {"a": [0, 1], "b": [1, 5], "ids": [7], "rank": 1, "defect": 0}, {"a": [0, 1], "b": [2, 4], "ids": [7], "rank": 1, "defect": 0}, {"a": [0, 1], "b": [2, 5], "ids": [8], "rank": 1, "defect": 0}, {"a": [0, 1], "b": [1, 4], "ids": [8], "rank": 1, "defect": 0}, {"a": [1, 7], "b": [2, 6], "ids": [0], "rank": 1, "defect": 0}, {"a": [1, 7], "b": [0, 2], "ids": [3], "rank": 1, "defect": 0}, {"a": [1, 7], "b": [2, 4], "ids": [6], "rank": 1, "defect": 0}, {"a": [1, 7], "b": [2, 5], "ids": [3], "rank": 1, "defect": 0}, {"a": [1, 7], "b": [0, 3], "ids": [6], "rank": 1, "defect": 0}, {"a": [2, 6], "b": [0, 2], "ids": [11], "rank": 1, "defect": 0}, {"a": [2, 6], "b": [1, 5], "ids": [4, 13], "rank": 2, "defect": 0}, {"a": [2, 6], "b": [0, 3], "ids": [4, 13], "rank": 2, "defect": 0}, {"a": [2, 6], "b": [1, 4], "ids": [11], "rank": 1, "defect": 0}, {"a": [0, 2], "b": [1, 5], "ids": [1, 10], "rank": 2, "defect": 0}, {"a": [0, 2], "b": [2, 7], "ids": [1, 10], "rank": 2, "defect": 0}, {"a": [0, 2], "b": [1, 6], "ids": [2, 9], "rank": 2, "defect": 0}, {"a": [0, 2], "b": [2, 4], "ids": [2, 9], "rank": 2, "defect": 0}, {"a": [0, 2], "b": [2, 5], "ids": [3], "rank": 1, "defect": 0}, {"a": [0, 2], "b": [1, 4], "ids": [11], "rank": 1, "defect": 0}, {"a": [1, 5], "b": [2, 7], "ids": [1, 10], "rank": 2, "defect": 0}, {"a": [1, 5], "b": [2, 4], "ids": [7], "rank": 1, "defect": 0}, {"a": [1, 5], "b": [0, 3], "ids": [4, 13], "rank": 2, "defect": 0}, {"a": [2, 7], "b": [0, 3], "ids": [14], "rank": 1, "defect": 0}, {"a": [2, 7], "b": [1, 4], "ids": [14], "rank": 1, "defect": 0}, {"a": [1, 6], "b": [2, 4], "ids": [2, 9], "rank": 2, "defect": 0}, {"a": [1, 6], "b": [2, 5], "ids": [5, 12], "rank": 2, "defect": 0}, {"a": [1, 6], "b": [0, 3], "ids": [5, 12], "rank": 2, "defect": 0}, {"a": [2, 4], "b": [0, 3], "ids": [6], "rank": 1, "defect": 0}, {"a": [2, 5], "b": [0, 3], "ids": [5, 12], "rank": 2, "defect": 0}, {"a": [2, 5], "b": [1, 4], "ids": [8], "rank": 1, "defect": 0}, {"a": [0, 3], "b": [1, 4], "ids": [14], "rank": 1, "defect": 0}]},
  "C": {"Dtilde": 31, "etilde": 4, "formula_x": 1, "rankNfan": 15, "rankNtotal": 16, "additional_nonfan_right": 1, "local": [{"color": 0, "point": 1, "ids": [0, 1, 7, 8], "d": 4, "k": 2, "k0": 2, "extra": 0, "kt": 3, "degree_slack": 0, "B1_def": 1}, {"color": 1, "point": 5, "ids": [0, 2, 4, 7, 10, 13], "d": 6, "k": 3, "k0": 2, "extra": 1, "kt": 5, "degree_slack": 0, "B1_def": 1}, {"color": 2, "point": 4, "ids": [0, 6, 7, 9], "d": 4, "k": 2, "k0": 2, "extra": 0, "kt": 3, "degree_slack": 0, "B1_def": 1}, {"color": 1, "point": 6, "ids": [1, 5, 9, 12], "d": 4, "k": 1, "k0": 1, "extra": 0, "kt": 2, "degree_slack": 2, "B1_def": 0}, {"color": 2, "point": 7, "ids": [1, 2, 10, 14], "d": 4, "k": 2, "k0": 1, "extra": 1, "kt": 4, "degree_slack": 0, "B1_def": 0}, {"color": 0, "point": 2, "ids": [2, 3, 9, 10, 11], "d": 5, "k": 1, "k0": 1, "extra": 0, "kt": 2, "degree_slack": 3, "B1_def": 0}, {"color": 1, "point": 7, "ids": [3, 6], "d": 2, "k": 0, "k0": 0, "extra": 0, "kt": 0, "degree_slack": 2, "B1_def": 0}, {"color": 2, "point": 5, "ids": [3, 5, 8, 12], "d": 4, "k": 2, "k0": 1, "extra": 1, "kt": 4, "degree_slack": 0, "B1_def": 0}, {"color": 0, "point": 3, "ids": [4, 5, 6, 12, 13, 14], "d": 6, "k": 2, "k0": 1, "extra": 1, "kt": 4, "degree_slack": 2, "B1_def": 0}, {"color": 2, "point": 6, "ids": [4, 11, 13], "d": 3, "k": 1, "k0": 1, "extra": 0, "kt": 2, "degree_slack": 1, "B1_def": 0}, {"color": 1, "point": 4, "ids": [8, 11, 14], "d": 3, "k": 1, "k0": 1, "extra": 0, "kt": 2, "degree_slack": 1, "B1_def": 0}], "pairs": [{"a": [0, 1], "b": [1, 5], "ids": [0, 7], "rank": 2, "defect": 0}, {"a": [0, 1], "b": [2, 4], "ids": [0, 7], "rank": 2, "defect": 0}, {"a": [0, 1], "b": [1, 6], "ids": [1], "rank": 1, "defect": 0}, {"a": [0, 1], "b": [2, 7], "ids": [1], "rank": 1, "defect": 0}, {"a": [0, 1], "b": [2, 5], "ids": [8], "rank": 1, "defect": 0}, {"a": [0, 1], "b": [1, 4], "ids": [8], "rank": 1, "defect": 0}, {"a": [1, 5], "b": [2, 4], "ids": [0, 7], "rank": 2, "defect": 0}, {"a": [1, 5], "b": [2, 7], "ids": [2, 10], "rank": 2, "defect": 0}, {"a": [1, 5], "b": [0, 2], "ids": [2, 10], "rank": 2, "defect": 0}, {"a": [1, 5], "b": [0, 3], "ids": [4, 13], "rank": 2, "defect": 0}, {"a": [1, 5], "b": [2, 6], "ids": [4, 13], "rank": 2, "defect": 0}, {"a": [2, 4], "b": [1, 6], "ids": [9], "rank": 1, "defect": 0}, {"a": [2, 4], "b": [0, 2], "ids": [9], "rank": 1, "defect": 0}, {"a": [2, 4], "b": [1, 7], "ids": [6], "rank": 0, "defect": 1}, {"a": [2, 4], "b": [0, 3], "ids": [6], "rank": 1, "defect": 0}, {"a": [1, 6], "b": [2, 7], "ids": [1], "rank": 1, "defect": 0}, {"a": [1, 6], "b": [0, 2], "ids": [9], "rank": 1, "defect": 0}, {"a": [1, 6], "b": [2, 5], "ids": [5, 12], "rank": 2, "defect": 0}, {"a": [1, 6], "b": [0, 3], "ids": [5, 12], "rank": 2, "defect": 0}, {"a": [2, 7], "b": [0, 2], "ids": [2, 10], "rank": 2, "defect": 0}, {"a": [2, 7], "b": [0, 3], "ids": [14], "rank": 1, "defect": 0}, {"a": [2, 7], "b": [1, 4], "ids": [14], "rank": 1, "defect": 0}, {"a": [0, 2], "b": [1, 7], "ids": [3], "rank": 0, "defect": 1}, {"a": [0, 2], "b": [2, 5], "ids": [3], "rank": 1, "defect": 0}, {"a": [0, 2], "b": [2, 6], "ids": [11], "rank": 1, "defect": 0}, {"a": [0, 2], "b": [1, 4], "ids": [11], "rank": 1, "defect": 0}, {"a": [1, 7], "b": [2, 5], "ids": [3], "rank": 1, "defect": 0}, {"a": [1, 7], "b": [0, 3], "ids": [6], "rank": 1, "defect": 0}, {"a": [2, 5], "b": [0, 3], "ids": [5, 12], "rank": 2, "defect": 0}, {"a": [2, 5], "b": [1, 4], "ids": [8], "rank": 1, "defect": 0}, {"a": [0, 3], "b": [2, 6], "ids": [4, 13], "rank": 2, "defect": 0}, {"a": [0, 3], "b": [1, 4], "ids": [14], "rank": 1, "defect": 0}, {"a": [2, 6], "b": [1, 4], "ids": [11], "rank": 1, "defect": 0}]},
  "D": {"Dtilde": 31, "etilde": 1, "formula_x": 2, "rankNfan": 16, "rankNtotal": 16, "additional_nonfan_right": 0, "local": [{"color": 0, "point": 1, "ids": [0, 1, 8], "d": 3, "k": 0, "k0": 0, "extra": 0, "kt": 0, "degree_slack": 3, "B1_def": 0}, {"color": 1, "point": 6, "ids": [0, 3, 6, 9, 12], "d": 5, "k": 2, "k0": 0, "extra": 2, "kt": 4, "degree_slack": 1, "B1_def": 0}, {"color": 2, "point": 7, "ids": [0, 2, 10, 14], "d": 4, "k": 2, "k0": 0, "extra": 2, "kt": 4, "degree_slack": 0, "B1_def": 0}, {"color": 1, "point": 7, "ids": [1, 4, 7], "d": 3, "k": 1, "k0": 0, "extra": 1, "kt": 2, "degree_slack": 1, "B1_def": 0}, {"color": 2, "point": 6, "ids": [1, 5, 11, 13], "d": 4, "k": 2, "k0": 0, "extra": 2, "kt": 4, "degree_slack": 0, "B1_def": 0}, {"color": 0, "point": 2, "ids": [2, 3, 4, 9, 10, 11], "d": 6, "k": 2, "k0": 0, "extra": 2, "kt": 4, "degree_slack": 2, "B1_def": 0}, {"color": 1, "point": 5, "ids": [2, 5, 8, 10, 13], "d": 5, "k": 1, "k0": 0, "extra": 1, "kt": 2, "degree_slack": 3, "B1_def": 0}, {"color": 2, "point": 4, "ids": [3, 7, 8, 9], "d": 4, "k": 2, "k0": 0, "extra": 2, "kt": 4, "degree_slack": 0, "B1_def": 0}, {"color": 2, "point": 5, "ids": [4, 6, 12], "d": 3, "k": 1, "k0": 0, "extra": 1, "kt": 2, "degree_slack": 1, "B1_def": 0}, {"color": 0, "point": 3, "ids": [5, 6, 7, 12, 13, 14], "d": 6, "k": 3, "k0": 0, "extra": 3, "kt": 5, "degree_slack": 0, "B1_def": 1}, {"color": 1, "point": 4, "ids": [11, 14], "d": 2, "k": 0, "k0": 0, "extra": 0, "kt": 0, "degree_slack": 2, "B1_def": 0}], "pairs": [{"a": [0, 1], "b": [1, 6], "ids": [0], "rank": 1, "defect": 0}, {"a": [0, 1], "b": [2, 7], "ids": [0], "rank": 1, "defect": 0}, {"a": [0, 1], "b": [1, 7], "ids": [1], "rank": 1, "defect": 0}, {"a": [0, 1], "b": [2, 6], "ids": [1], "rank": 1, "defect": 0}, {"a": [0, 1], "b": [1, 5], "ids": [8], "rank": 1, "defect": 0}, {"a": [0, 1], "b": [2, 4], "ids": [8], "rank": 1, "defect": 0}, {"a": [1, 6], "b": [2, 7], "ids": [0], "rank": 1, "defect": 0}, {"a": [1, 6], "b": [0, 2], "ids": [3, 9], "rank": 2, "defect": 0}, {"a": [1, 6], "b": [2, 4], "ids": [3, 9], "rank": 2, "defect": 0}, {"a": [1, 6], "b": [2, 5], "ids": [6, 12], "rank": 2, "defect": 0}, {"a": [1, 6], "b": [0, 3], "ids": [6, 12], "rank": 2, "defect": 0}, {"a": [2, 7], "b": [0, 2], "ids": [2, 10], "rank": 2, "defect": 0}, {"a": [2, 7], "b": [1, 5], "ids": [2, 10], "rank": 2, "defect": 0}, {"a": [2, 7], "b": [0, 3], "ids": [14], "rank": 1, "defect": 0}, {"a": [2, 7], "b": [1, 4], "ids": [14], "rank": 1, "defect": 0}, {"a": [1, 7], "b": [2, 6], "ids": [1], "rank": 1, "defect": 0}, {"a": [1, 7], "b": [0, 2], "ids": [4], "rank": 1, "defect": 0}, {"a": [1, 7], "b": [2, 4], "ids": [7], "rank": 1, "defect": 0}, {"a": [1, 7], "b": [2, 5], "ids": [4], "rank": 1, "defect": 0}, {"a": [1, 7], "b": [0, 3], "ids": [7], "rank": 1, "defect": 0}, {"a": [2, 6], "b": [0, 2], "ids": [11], "rank": 1, "defect": 0}, {"a": [2, 6], "b": [1, 5], "ids": [5, 13], "rank": 2, "defect": 0}, {"a": [2, 6], "b": [0, 3], "ids": [5, 13], "rank": 2, "defect": 0}, {"a": [2, 6], "b": [1, 4], "ids": [11], "rank": 1, "defect": 0}, {"a": [0, 2], "b": [1, 5], "ids": [2, 10], "rank": 2, "defect": 0}, {"a": [0, 2], "b": [2, 4], "ids": [3, 9], "rank": 2, "defect": 0}, {"a": [0, 2], "b": [2, 5], "ids": [4], "rank": 1, "defect": 0}, {"a": [0, 2], "b": [1, 4], "ids": [11], "rank": 1, "defect": 0}, {"a": [1, 5], "b": [2, 4], "ids": [8], "rank": 1, "defect": 0}, {"a": [1, 5], "b": [0, 3], "ids": [5, 13], "rank": 2, "defect": 0}, {"a": [2, 4], "b": [0, 3], "ids": [7], "rank": 1, "defect": 0}, {"a": [2, 5], "b": [0, 3], "ids": [6, 12], "rank": 2, "defect": 0}, {"a": [0, 3], "b": [1, 4], "ids": [14], "rank": 1, "defect": 0}]},
  "E": {"Dtilde": 34, "etilde": 5, "formula_x": 2, "rankNfan": 16, "rankNtotal": 16, "additional_nonfan_right": 0, "local": [{"color": 0, "point": 1, "ids": [0, 1, 7, 8], "d": 4, "k": 1, "k0": 1, "extra": 0, "kt": 2, "degree_slack": 2, "B1_def": 0}, {"color": 1, "point": 6, "ids": [0, 3, 5, 9, 12], "d": 5, "k": 2, "k0": 1, "extra": 1, "kt": 4, "degree_slack": 1, "B1_def": 0}, {"color": 2, "point": 7, "ids": [0, 2, 10, 14], "d": 4, "k": 2, "k0": 1, "extra": 1, "kt": 4, "degree_slack": 0, "B1_def": 0}, {"color": 1, "point": 7, "ids": [1, 4, 6], "d": 3, "k": 1, "k0": 0, "extra": 1, "kt": 2, "degree_slack": 1, "B1_def": 0}, {"color": 2, "point": 6, "ids": [1, 11, 13], "d": 3, "k": 1, "k0": 1, "extra": 0, "kt": 2, "degree_slack": 1, "B1_def": 0}, {"color": 0, "point": 2, "ids": [2, 3, 4, 9, 10, 11], "d": 6, "k": 2, "k0": 1, "extra": 1, "kt": 4, "degree_slack": 2, "B1_def": 0}, {"color": 1, "point": 5, "ids": [2, 7, 10, 13], "d": 4, "k": 1, "k0": 1, "extra": 0, "kt": 2, "degree_slack": 2, "B1_def": 0}, {"color": 2, "point": 4, "ids": [3, 6, 7, 9], "d": 4, "k": 2, "k0": 1, "extra": 1, "kt": 4, "degree_slack": 0, "B1_def": 0}, {"color": 2, "point": 5, "ids": [4, 5, 8, 12], "d": 4, "k": 2, "k0": 1, "extra": 1, "kt": 4, "degree_slack": 0, "B1_def": 0}, {"color": 0, "point": 3, "ids": [5, 6, 12, 13, 14], "d": 5, "k": 2, "k0": 1, "extra": 1, "kt": 4, "degree_slack": 1, "B1_def": 0}, {"color": 1, "point": 4, "ids": [8, 11, 14], "d": 3, "k": 1, "k0": 1, "extra": 0, "kt": 2, "degree_slack": 1, "B1_def": 0}], "pairs": [{"a": [0, 1], "b": [1, 6], "ids": [0], "rank": 1, "defect": 0}, {"a": [0, 1], "b": [2, 7], "ids": [0], "rank": 1, "defect": 0}, {"a": [0, 1], "b": [1, 7], "ids": [1], "rank": 1, "defect": 0}, {"a": [0, 1], "b": [2, 6], "ids": [1], "rank": 0, "defect": 1}, {"a": [0, 1], "b": [1, 5], "ids": [7], "rank": 1, "defect": 0}, {"a": [0, 1], "b": [2, 4], "ids": [7], "rank": 1, "defect": 0}, {"a": [0, 1], "b": [2, 5], "ids": [8], "rank": 1, "defect": 0}, {"a": [0, 1], "b": [1, 4], "ids": [8], "rank": 1, "defect": 0}, {"a": [1, 6], "b": [2, 7], "ids": [0], "rank": 1, "defect": 0}, {"a": [1, 6], "b": [0, 2], "ids": [3, 9], "rank": 2, "defect": 0}, {"a": [1, 6], "b": [2, 4], "ids": [3, 9], "rank": 2, "defect": 0}, {"a": [1, 6], "b": [2, 5], "ids": [5, 12], "rank": 2, "defect": 0}, {"a": [1, 6], "b": [0, 3], "ids": [5, 12], "rank": 2, "defect": 0}, {"a": [2, 7], "b": [0, 2], "ids": [2, 10], "rank": 2, "defect": 0}, {"a": [2, 7], "b": [1, 5], "ids": [2, 10], "rank": 2, "defect": 0}, {"a": [2, 7], "b": [0, 3], "ids": [14], "rank": 1, "defect": 0}, {"a": [2, 7], "b": [1, 4], "ids": [14], "rank": 1, "defect": 0}, {"a": [1, 7], "b": [2, 6], "ids": [1], "rank": 1, "defect": 0}, {"a": [1, 7], "b": [0, 2], "ids": [4], "rank": 1, "defect": 0}, {"a": [1, 7], "b": [2, 4], "ids": [6], "rank": 1, "defect": 0}, {"a": [1, 7], "b": [2, 5], "ids": [4], "rank": 1, "defect": 0}, {"a": [1, 7], "b": [0, 3], "ids": [6], "rank": 1, "defect": 0}, {"a": [2, 6], "b": [0, 2], "ids": [11], "rank": 1, "defect": 0}, {"a": [2, 6], "b": [1, 5], "ids": [13], "rank": 1, "defect": 0}, {"a": [2, 6], "b": [0, 3], "ids": [13], "rank": 1, "defect": 0}, {"a": [2, 6], "b": [1, 4], "ids": [11], "rank": 1, "defect": 0}, {"a": [0, 2], "b": [1, 5], "ids": [2, 10], "rank": 2, "defect": 0}, {"a": [0, 2], "b": [2, 4], "ids": [3, 9], "rank": 2, "defect": 0}, {"a": [0, 2], "b": [2, 5], "ids": [4], "rank": 1, "defect": 0}, {"a": [0, 2], "b": [1, 4], "ids": [11], "rank": 1, "defect": 0}, {"a": [1, 5], "b": [2, 4], "ids": [7], "rank": 1, "defect": 0}, {"a": [1, 5], "b": [0, 3], "ids": [13], "rank": 1, "defect": 0}, {"a": [2, 4], "b": [0, 3], "ids": [6], "rank": 1, "defect": 0}, {"a": [2, 5], "b": [0, 3], "ids": [5, 12], "rank": 2, "defect": 0}, {"a": [2, 5], "b": [1, 4], "ids": [8], "rank": 1, "defect": 0}, {"a": [0, 3], "b": [1, 4], "ids": [14], "rank": 1, "defect": 0}]}
}
```

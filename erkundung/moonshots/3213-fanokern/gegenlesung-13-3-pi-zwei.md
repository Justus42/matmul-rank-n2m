Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung: der Ausschluss von π′ = 2 im Profil 13.3

**Autor:** Claude Code. **Auftrag:** `erkundung/moonshots/3213-fanokern/auftrag-gegenlesung-13-3-pi-zwei.md` (Auftragsnummer `gegenlesung-13-3-pi-zwei`).

**Lesestand:** Der Auftrag kam mit `55ccce9` in den Zweig. Der erste Commit auf der ersten Elternlinie von `main`, der ihn enthält, ist `146585766525b534e9b14cac7275f9916e72bd65` (Merge von Pull Request #1893). An ihm habe ich gearbeitet.

**Kürzel.** B1 = `chatgpt-13-3-pi-zwei.md`, B2 = `chatgpt-13-3-pi-zwei-rest.md`, B3 = `chatgpt-13-3-pi-zwei-schluss.md`, K§6 = §6 von `chatgpt-13-3-kappa-zehn.md`. Programme liegen in den gleichnamigen Ordnern. Meine eigenen Programme liegen unter `gegenlesung-13-3-pi-zwei/`.

**Belegarten.** *Hergeleitet:* von mir Schritt für Schritt nachvollzogen. *Nachgerechnet:* mit Lauf eines Programms belegt (fremdes oder eigenes). *Gelesen:* Text oder Code gelesen und für schlüssig befunden, aber nicht unabhängig nachgerechnet. *Übernommen:* Eingang, den der Auftrag ausnimmt; ich habe nur den Anschluss beurteilt.

## Kurzantwort

1. **Gesamturteil:** π′ = 2 fällt nach meiner Gegenlesung unter den übernommenen Eingängen. Ich habe keinen falschen Schritt und keine Lücke gefunden, die das Ergebnis ändert.
2. **Auswertungsfilter bei u = 2** (B1 §5): trägt. Er schließt e > 0 nicht aus, sondern erzwingt bei e > 0 den Fall u = 2 und damit „kein aktives Y“. Diese Folgerung braucht nur die Stellenzahl der Y und u ≤ d_Ω + q_Ω, nicht die β-Ungleichung. Sie ist tragend: Zwei Zeilen mit e > 0 (κ₀ = 9 und 10) fielen mit drei erlaubten Y nicht (eigene Stichprobe, §2.3).
3. **Reiner Kernausschnitt** (B3 §3): trägt mit Präzisierung (P4). Der Schluss von n̄ ≥ 4 auf k̄_H = 3n̄ ist richtig angeschlossen. In beiden Anwendungen gilt zusätzlich f(K) ≥ 2, sodass auch der zweite Weg über 6n̄ ≤ dim S̄ ≤ 23 offensteht.
4. **Präzisierungen** (keine ändert ein Ergebnis): P1 Folgerungskette u = 2 ⇒ kein Y; P2 die Zeilen κ₀ = 10, b = 1, j = 11; P3 die fest einprogrammierte Streichung von (6,7,10)/(6,7,9) auch bei κ₀ = 9; P4 Anschluss des Kernausschnitts; P5 die Teilsummen im Fall ((5,9,9),(5,8,8)) bei κ₀ = 10; P6 das Restregister in `prove.py` ist nicht gerechnet, sondern leer gesetzt. Dazu R1: `chatgpt-13-3-pi-zwei-schluss/run.sh` endet in der gelieferten Form mit Fehlercode 1, nur wegen einer überzähligen Logdatei.
5. **Grenze dieser Gegenlesung:** Die großen Aufzählungsprogramme (`quot4.cpp`, `cuts3.cpp`, `marked10.cpp`, `gap2.cpp`, `six.py`, `six-edge.py`, `test66.py`, `test689*.py`, `edge788*.py`) habe ich laufen lassen und teilweise gelesen, aber nicht unabhängig neu geschrieben. Unabhängig nachgerechnet habe ich die Budgetarithmetik von B1 §4, das Einrelationsmodell (`gap1.py`), die Lastträgerschaft des u = 2-Filters und die Streichungen in `count.py`.

## Teil 1: Urteile

### 1. Die Läufe

**Nachgerechnet** (alle mit `PYTHONPATH=.`, Protokoll in `gegenlesung-13-3-pi-zwei/lauf-protokoll.txt`):

| run.sh | Ergebnis | Dauer |
|---|---|---|
| `chatgpt-13-3-pi-zwei/run.sh` | alle Ausgaben gleich `referenz/` | 129 s |
| `chatgpt-13-3-pi-zwei-rest/run.sh` | alle Ausgaben gleich `referenz/` | 4 s |
| `chatgpt-13-3-pi-zwei-schluss/run.sh` | **Fehlercode 1**: `Only in output: rahmenprobe.log` | 30 s |
| derselbe, nur `diff -x rahmenprobe.log` | alle Ausgaben gleich `referenz/` | 31 s |
| `chatgpt-13-3-kappa-zehn/run.sh` mit `FIRST=55 LAST=55 JOBS=1` | gleich `referenz/`, samt `pi2.py` (K§6) | 5 s |

**R1.** `run.sh` in B3 leitet die Standardfehlerausgabe von `direct` nach `output/rahmenprobe.log` um, `referenz/` enthält diese Datei nicht, und `diff -ru` meldet sie. Inhalt der Datei: `START 1  2212102`. Alle inhaltlichen Ausgaben stimmen. Die Probe `direct.cpp` trägt keinen Schritt (B3 §6 sagt das selbst). Der volle Lauf von `kappa-zehn` (Bahnen 1 bis 96) steht schon in `gegenlesung-13-3-pi-eins/lauf-protokoll.txt`; für K§6 braucht es davon nur `pi2.py`.

**Nachgerechnet (Übergaben).** Die 123 Zeilen in `chatgpt-13-3-pi-zwei/referenz/rest.jsonl` sind inhaltlich gleich `chatgpt-13-3-pi-zwei-rest/input.jsonl` (SHA-256 d99f…dd36 wie in B2 §6 angegeben). Die 41 Zeilen in `chatgpt-13-3-pi-zwei-rest/referenz/rest.jsonl` und `chatgpt-13-3-pi-zwei-schluss/input.jsonl` sind byte-gleich (c25a…509e). Die drei Berichte schließen also ohne Lücke aneinander an.

### 2. B1 (`chatgpt-13-3-pi-zwei.md`) und K§6

#### 2.1 Eingänge, gesättigter Schnitt, gemeinsamer Dreiklassentest

| Ort | Urteil | Begründung |
|---|---|---|
| B1 §1 Übernommenes | trägt (Anschluss) | Produktspann als Urbild von V, dim V = 25, β = 23, κ₀ ≤ 11, Profilbudgets, Lemma S mit f₁₁ = 20, f₁₂ = 22, Punktkapazitäten 2/3/7: so in den genannten Quellen und so benutzt. |
| B1 §1 gesättigter Schnitt | trägt | **Hergeleitet.** f(S) ≤ f_j und f_j unabhängige reine Pfade in V ∩ (A⊗S)³ ⇒ dieser Schnitt ist rein, liegt also in B. Der Kern der Projektion auf V ist dieser Schnitt, daher ist V/B → V̄/B̄ injektiv, keine Klasse wird identifiziert. Gleiche Paare (Matrix, Klasse) wären oben schon gleich modulo dem inaktiven Spann: Ihre Summe ist ein Rang-eins-Tensor mit Pfad in B. |
| B1 §1 Rangzahl 3(13 − j) + 25 − f_j | trägt | **Hergeleitet.** Das projizierte Produktbild enthält τ(A⊗X̄) der Dimension 3(13 − j) und ist dessen Urbild über V̄ der Dimension 25 − f_j. Weniger als zwei durch Produkte verfügbare Klassen erzeugen die Ebene nicht; über Paare verfügbarer Klassen zu laufen ist vollständig, die dritte ist ihre Summe. |
| K§6 vier Zwölferzeilen | trägt | **Hergeleitet:** Einerquotient mit Produktspannrang 3 + 25 − 22 = 6, sieben verschiedene aktive Paare, höchstens drei Y, mindestens vier Ω (15 Ω-Stellen, elf inaktive). Die Zweifarbigkeit und die Linkszerlegung habe ich nachvollzogen. **Nachgerechnet:** `pi2.py` (57 rang-eins-erzeugte Zweiebenen, höchstens sechs aktive Paare) im Einzelbahnlauf. |
| K§6 vier Dreizehnerzeilen | nicht entschieden, richtig weitergereicht | K§6 lässt sie offen; B1 §§2–3 übernimmt genau diese vier Zeilen. |

#### 2.2 Die vier Elferzeilen (κ₀ = 11, j = 13)

| Ort | Urteil | Begründung |
|---|---|---|
| §2 T ≠ 0, T ∈ A⊗(W₁ ∩ W₂) | trägt | **Hergeleitet.** Aus Σ_P P⊗v_P = 0, v_P als γ-Summe der Endpunktrechte, und ρ₃ = ρ₁ + ρ₂ folgt T in beiden Farbspannen; modulo B^E ist T die nichttriviale γ-Summe unabhängiger Kreuze. Mindestens sechs v_P ≠ 0 nach Lemma H (übernommen), also γ ≠ 0. |
| §2 (6,7,10) | trägt | **Hergeleitet.** w_i ≤ r_i, W₁ + W₂ = X′ von Breite 13 = 6 + 7 ⇒ w_i = r_i, komplementär, T = 0. |
| §2 Rechteckregel, (6,8,9) und (7,7,9) | trägt | **Hergeleitet:** Summe der gewöhnlichen Ränge 14 ⇒ dim(W₁ ∩ W₂) ≤ 1; bei Gleichheit w_i = r_i und Punktdirektheit in beiden Farben, also Links-Richtung P₀ in jeder Punktkomponente. Mindestens fünf Ausnahmefarben ≠ P₀, je Rechteck höchstens zwei, also drei Rechtecke, zwölf markierte Stellen > 11. **Gelesen:** die Fano-Kopplung 4↔5, 6↔7 bei a = 2. **Nachgerechnet:** `marks.py` im Lauf. |
| §3 ((7,8,8),0,1) | trägt | **Gelesen:** Reduktion auf den Viererquotienten mit sechs reinen Pfaden aus den zwei unmarkierten Rahmen (Σr = 23 = β, also keine weiteren reinen Erzeuger), Normierung (1,2),(4,8) und (1,2,3). **Nachgerechnet:** `quot4.cpp` (kein Rang 20, höchstens 17) und der kürzere Zweierblocktest `blocks.py`. Beide im Lauf; ihre Zahlen stimmen mit dem Text überein. |

#### 2.3 κ₀ ≤ 10: Schnitte, b ≤ 1, Auswertungsfilter, Kapazität

| Ort | Urteil | Begründung |
|---|---|---|
| §4 gesättigte Schnitte j = 10, 11, 12 | trägt | **Gelesen:** Beginn mit reinen Erzeugern (deren Projektion rein oder null ist), Vorfilter der Linien mit Pfad-Schnitt > 2 bzw. > 1 (Abtrennen lässt Rang 6 bzw. 11 übrig). **Nachgerechnet:** `cuts1.py`, `cuts2.py`, `cuts3.cpp` im Lauf. |
| §4 b ≤ 1 und e = 0 bei b = 1 | trägt | **Nachgerechnet** (`budget_b.py`, unabhängige Aufzählung aller r, e, b, j bei κ₀ ≤ 10): keine Zeile mit b ≥ 2; b = 1 nur bei (κ₀, j, Σr) ∈ {(8,8,15), (9,9,17), (9,10,18), (10,10,19), (10,11,20), (10,12,21)}, jeweils mit e = 0 nach Lemma P. |
| §4 Zuordnung der b = 1-Zeilen | trägt mit Präzisierung (P2) | **Hergeleitet.** κ₀ = 8 fällt an N ≥ 9 markierten Stellen. κ₀ = 9: N = 9 ⇒ j = 9, Σr = 17. κ₀ = 10, j = 12 fällt an „N = 9 plus ein Rahmen“. Der Text sagt dann „alle verbleibenden κ₀ = 10, b = 1-Zeilen haben j = 10“. Das stimmt für die Liste, aber j = 11, Σr = 20 fällt nicht durch das Rahmenargument, sondern weil Σr = 20 = f₁₁ den Zweierschnitt sättigt. `budgets.py` kürzt beides mit `j > k` ab. Ergebnis unverändert. |
| §5 Auswertungsfilter bei u ≤ 1 ⇒ e = 0 | trägt | **Hergeleitet**, wie P1 der π′ = 1-Gegenlesung: k_H ≥ 12 − u ≥ 11 (Lemma D, übernommen), Kern ≤ 2, α ≠ 0, alle sieben Punktgruppen besetzt. Bei κ₀ ≤ 10 Endpunkten in der Ausnahmefarbe sind mindestens vier Gruppen einelementig; drei davon geben vier weitere Dimensionen über U_α (dim ≤ 5), 6 + 4 > f₅ = 9. |
| §5 e > 0 ⇒ u = 2 ⇒ kein aktives Y | **trägt mit Präzisierung (P1)** | Siehe unten. **Tragend** nach eigener Stichprobe. |
| §5 Querpreis y_c ≥ 16 + β_c − 3w_c^B − 3t_c | trägt | **Hergeleitet:** π′ = 1-Rechnung mit β = 23 statt 24: dim(A⊗X/W_c) − (23 − β_c) = 16 + β_c − 3w_c. Transverse Beiträge liegen über höchstens t_c rechten Richtungen, also Rang ≤ 3t_c. |
| §5 `capacity.py`, 123 Zeilen | trägt | **Gelesen:** Masken 0/3/5/6/7, Kapazität 1 bei Transversalität, sonst 2/3/7 nach Lücke; Ω-Obergrenze als Produkt der zwei kleinsten Kapazitäten; mindestens zwei benutzte Klassen; e > 0 ⇒ `ymx = 0`. Alles Relaxierungen bis auf `ymx = 0`, die P1 deckt. **Nachgerechnet:** Lauf. |

**Hergeleitet (P1, Auswertungsfilter bei u = 2).** Der Text verweist auf „die übernommenen Profilformeln“. Ausgeschrieben: y = |Y| = 50 − u − d_Ω − q_Ω (straffe Kette §2.1), die 23 Paare belegen 46 Y-Stellen, also u + d_Ω + q_Ω ≤ 4. Mit u ≤ d_Ω + q_Ω und d_Ω, q_Ω ≤ 1 (übernommen) gibt u = 2 genau d_Ω = q_Ω = 1, y = 46, |Ω| = 18. Damit sind alle 18 − κ₀ aktiven Stellen Ω. Die β-Ungleichung β ≥ 22 + u + d_Ω − 2q_Ω (in der π′ = 1-Gegenlesung nur gelesen) wird hierfür nicht gebraucht. Ein zweiter, unabhängiger Weg ist B2 §1: u = 2 − dim D_Y, also ist jedes aktive Y mit u = 2 unvereinbar. Der Filter schließt e > 0 also nicht selbst aus. Er übergibt diese Zeilen mit dem Verbot aktiver Y an `capacity.py`, und dort fallen alle vier e > 0-Zeilen von `zwischen.tsv`.

**Nachgerechnet (Lastträger).** `e_positiv_ymx.py` rechnet diese vier Zeilen mit `poss` aus `capacity.py` einmal mit `ymx = 0` und einmal mit `ymx = 3`. Mit `ymx = 0` überlebt keine. Mit `ymx = 3` überleben (κ₀, j, r, e) = (9, 13, (7,8,8), (0,0,1)) mit einer und (10, 13, (7,8,8), (0,0,1)) mit zwei Breiten. Der Filter bei u = 2 ist also für genau diese zwei Zeilen tragend. Der Engpass, den Teil 2 der π′ = 1-Gegenlesung nannte, ist damit geschlossen. Er wurde nicht durch einen schärferen Auswertungsrang geschlossen, sondern durch die Stellenbilanz der Y.

### 3. B2 (`chatgpt-13-3-pi-zwei-rest.md`)

| Ort | Urteil | Begründung |
|---|---|---|
| §1 u = 2 − dim D_Y, dim ker ℰ ≤ 1 + u | trägt (Anschluss) | **Gelesen:** S|_Y hat Rang 23 + dim D_Y (g = 0, die paarweisen Y tragen B), u = 25 − Rang. ker ℰ ≤ 13 − (12 − u). Alle späteren u-Werte werden aus geforderten Y abgelesen; zwei Y in verschiedenen Klassen ⇒ u = 0. Das habe ich an jeder Stelle in B2 und B3 nachgesehen. |
| §2 komprimiertes Modell, Lücke zwei | trägt | **Hergeleitet:** Eine Klasse mit nichtnullem Rest nach Blockquotient hat höchstens zwei Punkte (gleicher Nichtnullkoset modulo T); fünf Typen je Punkt; A⊗K schneidet die reine Basis nicht; Relationen auf ≤ 2 Punkten verbietet f₁ = 1. **Nachgerechnet:** `gap2.cpp` im Lauf (226 Bahnen, 151 zulässig, höchstens vier Punkte, gemeinsam höchstens zehn). Nicht unabhängig neu geschrieben. |
| §2 Lücke eins (`gap1.py`) | trägt | **Nachgerechnet, unabhängig** (`einrelation_unabhaengig.py`, eigenes Modell R = F₂^S/⟨Σe_P⟩, alle Träger S mit drei bis sieben Punkten): höchstens drei Punkte je Klasse; Klassen mit drei Punkten nur bei |S| = 3; zwei Dreipunktklassen ⇒ ihre Summe hat genau zwei Punkte; kollinearer Träger ⇒ genau eine Dreipunktklasse, nichtkollinearer ⇒ drei. Das deckt die Aussagen, die B2 §§2, 4, 5 und B3 §4 benutzen. |
| §2 Transversalkapazität, ⌈a_d/p⌉ | trägt | **Hergeleitet:** zwei Farbwerte bestimmen die linke Matrix. |
| §2 affine Querbilanz | trägt | **Hergeleitet:** Σ c_i d_i = 0 in V/B ⇔ die drei Klassensummen haben dieselbe Parität. Gerade Summen in einer Klasse mit festem Rechtsfaktor geben höchstens min(3, a_d − 1) Dimensionen, der gemeinsame ungerade Fall höchstens eine weitere. |
| §2 gleicher rechter Faktor; K6 | trägt | **Hergeleitet:** M⊗ρ − M⊗ρ′ und (M₁ + M₂)⊗ρ sind Rang-eins-Tensoren mit Pfad in B, also im inaktiven Spann; ebenso die Summe der drei Produkte bei gleicher Matrix. Eine Basis kann sie nicht zugleich enthalten. |
| §2 `count.py`, `edge.py`: κ₀ ≥ 6 und die Ränder | trägt mit Präzisierung (P3) | **Nachgerechnet** (`count_ohne_streichungen.py`): Ohne die fest einprogrammierten Streichungen in `run()` überleben genau (7,8,8)/(7,8,8) bei n_A = 12, dazu (6,8,9)/(6,8,8) bei 11, die fünf Signaturen aus `edge.py` bei 10, nichts bei n_A ≥ 13. Das sind genau die Signaturen, die §§3–5 von Hand behandeln. **P3:** Die Streichung von (6,7,10)/(6,7,9) gilt im Code für n_A ≥ 8, also auch bei κ₀ = 9 (n_A = 9). Text und `edge.py` behandeln nur n_A = 8. Bei n_A = 9 bleibt numerisch genau der Modus Masken (7,0,0)/(7,0,7) mit Besetzung (3,3,3), also drei Dreipunktklassen in der Zehnerfarbe bei Lücke eins. Das ist nach `gap1.py` (und meiner Nachrechnung) unmöglich; der Satz fehlt im Text. |
| §3 direkte Farben (7,8,8) | trägt | **Hergeleitet:** die drei Formen (Mittelpunkt, Kosets, Schnitt der Punktpaare); m + 2 ≤ 2 dim W − 1 und dim W ≤ m − r + 1 + u; die Spezialisierung nach F₁₂₈ ist exakt (Minoren vom Grad ≤ 6). **Nachgerechnet:** `six.py` im Lauf. |
| §4 (6,8,9)/(6,8,8), κ₀ ≥ 8 | trägt | **Hergeleitet:** Dreipunktklasse in der Neunerfarbe nötig (2 · 2 < 5); nichtkollinearer Träger ⇒ ℰ(K) = 0 mit dim K = 2 > 1 + u = 1; also Gerade L; die Y erzwingen T ∈ L und P ∈ L; ein zweites Y der dritten Klasse kollidiert am gemeinsamen K-Vertreter. **Gelesen:** die Übergabe der vier n_A = 10-Muster. |
| §5 (6,7,10), (5,7,11), Achterrand | trägt | **Hergeleitet:** gemeinsamer Punkt P der transversen Werte (sonst ≤ 3 Querdimensionen), P in allen drei Punktmengen (linearer Raum der darstellbaren Klassen) ⇒ gegen K6; zwei Y in einer Klasse ⇒ dim ker ℰ ≥ 3. **Gelesen:** die beiden Fälle von ((7,8,8),(7,7,8)). |

### 4. B3 (`chatgpt-13-3-pi-zwei-schluss.md`)

#### 4.1 §§1–3: u-Abgleich, Achterrand, Verfahren, reiner Kernausschnitt

| Ort | Urteil | Begründung |
|---|---|---|
| §1 u-Abgleich | trägt | **Hergeleitet.** Der Abgleich gegen B1 §§2–5 und B2 §§3–5 stimmt mit meiner Lesung oben überein. Die 41 Zeilen haben e = 0 (nachgesehen). |
| §2 Achterrand, 22 Zeilen | trägt | **Hergeleitet:** μ = 16 + 6 − 18 = 4. Beide transversen Klassen haben Maske 3 im Rang-eins-Kanal, also gleichen Querwert x; alle Linkswerte liegen auf L (B2 §4); Beitrag in L⊗⟨x⟩ von Dimension ≤ 2, plus höchstens ein Y. 3 < 4, unabhängig von j. |
| §3 gemeinsamer Querrang | trägt | **Hergeleitet:** Die Summe zweier einfacher Tensoren ist genau dann einfach, wenn sie einen Faktor teilen. |
| §3 Auswertungsrechnung | trägt | **Gelesen:** Normalenfunktional tötet die lokalen Änderungen, Gewichte (1,z), (1+z,z), (1+z,1); eine reine Ω-Farbe setzt alle drei f-Auswertungen null, bei Y wird das nicht benutzt. F₁₂₈ exakt wie oben. |
| §3 reiner Kernausschnitt | **trägt mit Präzisierung (P4)** | Siehe unten. |

**Hergeleitet (P4, reiner Kernausschnitt).** Ich gehe die Schritte einzeln durch.
1. *Bild des Produktspanns.* Die Rechtsprojektion X → X/K bildet τ(A⊗X) auf τ(A⊗X̄) ab und vertauscht mit Π. Das Bild von Π⁻¹(V) ist daher Π̄⁻¹(V̄) mit V̄ dem Bild von V. Es wird von den Bildern der Produkte erzeugt (Nullprodukte fallen weg) und enthält den Ausgabekern der Multiplikation mit m̄ = 13 − dim K. Das ist ein binäres Verfahren für m̄ derselben oder kleineren Länge. Trägt.
2. *n̄ ≥ 4.* ℰ(x) = 0 heißt per Definition φ(x) = 0 für alle φ ∈ H_v (normierungsfreie Form, Opus Teil 1 §1, übernommen). Jedes φ ∈ H_v faktorisiert also durch X̄ = X/K. Die Minorbedingungen auf dem Pfadbild gehen über, weil die Linksfaktoren und damit die Rahmenskalierung unverändert bleiben. Zurückziehen am surjektiven Quotienten ist injektiv. Trägt.
3. *k̄_H = 3n̄.* V̄ ist rein erzeugt, also hat er nach H4 mit Opus' Präzisierung (übernommen) eine Paarbasis mit d̄ = 0, auch wenn ḡ ≠ 0. Die Rahmengleichung (6) aus `chatgpt-restprofile-9-11.md` §2 gibt bei d = 0 k_H = 3n. Ich habe §0 dort gelesen: Der Rahmen setzt eine beliebige Länge r und ein beliebiges m voraus, g ist ein freier Parameter. (6) ist also auf das projizierte Verfahren anwendbar. Trägt, Eingang übernommen.
4. *Widerspruch.* k̄_H ist der Rang von ℰ̄ auf X̄_F, also ≤ 13 − dim K ≤ 11 < 12 ≤ 3n̄. Trägt.

Präzisierung P4: Der Text sollte die Schritte 1 und 3 so ausschreiben. Er sollte also sagen, dass das projizierte Objekt ein binäres Verfahren für m̄ ist (Nullprodukte gestrichen) und dass (6) und H4 weder eine Länge noch g voraussetzen. Außerdem sollte er die Identifikation von Opus' H_v mit dem H des Rahmens nennen. In beiden Anwendungen (§5.2: K = ⟨v, k⟩ trägt zwei reine Pfade; §5.3: Abbruch erst bei f_loc ≥ 2) gilt f(K) ≥ 2. Damit steht dort auch der zweite Weg offen: dim S̄ ≤ dim V̄ = 25 − f(K) ≤ 23 < 24 ≤ 6n̄. Eine Lücke sehe ich nicht. Der Kernausschnitt braucht keine Schranke an u und keinen Rahmenvolltest.

#### 4.2 §4 Neunerrand (κ₀ = 9)

| Ort | Urteil | Begründung |
|---|---|---|
| Zehn Signaturen | trägt | **Nachgerechnet:** `prove.py` bestätigt per `assert`, dass die Moden aller 14 Zeilen genau die zehn Signaturen der Tabelle haben und in jeder die im Text benutzte Gestalt. Das ist die Vollständigkeitsprüfung der Fallunterscheidung. |
| Breite fünf, (5,7,11), (5,8,10) | trägt | **Hergeleitet:** μ = 6, kein Y mit Nullfarbe der Fünferfarbe (die Klasse ist dort transvers), gemeinsamer Punkt P. **Nachgerechnet:** 432 Wahlen, Maximalrang 5; (3,3,3) bei Lücke eins unmöglich (`gap1`, meine Nachrechnung). |
| (5,9,9) | trägt | **Hergeleitet:** zwei Dreipunktmasken in derselben Farbe; kollinear nur eine Dreipunktklasse (nachgerechnet), nichtkollinear ℰ(K) = 0 gegen u = 0. |
| (6,6,11) | trägt | **Gelesen:** gleiche Vierpunktklassen sind in `gap2.cpp` mit ausgegeben; Querrang ≥ 3 je Seite. **Nachgerechnet:** `test66.py`, 224 Normdaten, obere Auswertungsdimension null bei Breite ≥ 2 > 1 + u. |
| (6,8,9), (7,7,9), (7,8,8) mit Lücke eins | trägt | **Gelesen**, schlüssig: Geradenfixierung und Achterrand-Querrang; gleiche innere Differenz ⇒ Querrang ≤ 2; B2 §5 für zwei Y in einer Dreipunktklasse. |
| (7,8,8) direkt | trägt | **Gelesen:** auch der gemischte Fall 4+4+1 in beiden Farben ist erzeugt. **Nachgerechnet:** `six-edge.py`, 27.234 Modelle an der Breitenrechnung, 5.808 an der Kollision. |

#### 4.3 §5 Zehnerrand (κ₀ = 10)

| Ort | Urteil | Begründung |
|---|---|---|
| Vollständigkeit | trägt mit Präzisierung (P6) | **Nachgerechnet:** `moden.txt` listet bei n_A = 8 genau acht Signaturen. Das sind die fünf Rangtripel mit den neun Breitentripeln aus B2 §5, und jede wird in §5 behandelt. Anders als bei n_A = 9 prüft `prove.py` diese Liste nicht per `assert`. **P6:** `rows()` in `prove.py` legt `out = []` an und füllt die Liste nie. Die Zeile „Verbleibend nach allen Beweisen und Teilpruefern 0“ ist damit gesetzt, nicht gerechnet. Die Programme prüfen Fallgestalten und Teilmodelle; den Ausschluss der Zeilen ziehen die Textargumente. Das ist zulässig, sollte aber so im Bericht stehen statt „prüft … das leere Restregister“. |
| (5,8,10) | trägt | **Nachgerechnet:** 252 Wahlen, Querrang ≤ 4 < 6. |
| ((5,9,9),(5,8,8)) | trägt mit Präzisierung (P5) | **Hergeleitet.** Komplementarität von W₀, W₁ (5 + 8 = 13, gemeinsam X) und die Teilsummen S_P⁰ = 0 aus der Direktheit von W₀ sind richtig. Der Satz „Weil Q fest war, ist auch der Kanal-1-Punkt fest, und die Teilsumme verschwindet dort ebenfalls“ braucht einen weiteren Grund. Fester Punkt Q ⇒ verschiedene P geben verschiedene Kanal-1-Punkte P + Q. Wegen Σ_P S_P¹ = 0 (aus der Komplementarität) und e₁ = 0 sind die inaktiven Punktblöcke der Farbe 1 direkt, also S_P¹ = 0 für jedes P. Dann ist S_P² = S_P⁰ + S_P¹ = 0, die Teilsumme ist eine gemeinsame lokale Relation, gegen b = 0. Ergebnis unverändert. |
| (7,7,9) beide Breiten, direkte Regel | trägt | **Hergeleitet:** P in der nichttransversen c-Maske (Summe zweier Vertreter mit Punkt P); identische e-Masken ⇒ Y bei P in allen drei Klassen (K6); verschiedene ⇒ ℰ(v) = ℰ(k) = 0 mit v, k unabhängig nach f₁ = 1, gegen u = 0. |
| §5.2 (6,8,9) | trägt | **Gelesen:** Einrelationskern plus höchstens eine externe Richtung (Blockargument wie in B2 §2). **Nachgerechnet:** `test689.py` 10.080, `test689-all.py` 5.040, alle scheitern. Rechte Breite neun: `test689-direct-local.py`, 120 Wahlen, überall ℰ(v) = ℰ(k) = 0, 72 mit u = 0 (Kernbudget), 48 mit u = 1. **Hergeleitet:** Bei diesen 48 sind die Achter- und Neunerkomponenten der Defektklassen Rang-eins-Tensoren mit Rechtsfaktor v bzw. k; modulo K = ⟨v, k⟩ bleibt jeweils der reine Sechserpfad bei P. Der projizierte Pfadraum ist rein, P4 greift. |
| §5.3 (7,8,8), Lücke eins | trägt | **Hergeleitet:** derselbe Querrang ≤ 2; bei transverser Siebenerfarbe Y bei P in allen drei Klassen, gegen K6. |
| §5.3 direkt, ohne Transversalität | trägt | **Gelesen:** Blocknormalform mit Sonderblock T, γ₁ + γ₂ = r, höchstens ein gemeinsamer Wert je weiterem Block. **Nachgerechnet:** `edge788direct.py`, 10.900 Wahlen am Breitenbudget. |
| §5.3 direkt, transverse Siebenerfarbe; `purecut.py` | trägt | **Gelesen** (`purecut.py` ganz): `forced` bestimmt Z als die binären Formen, deren drei Auswertungskomponenten für *jede* Lösung der Normalengleichungen null sind (Zeilenraum-Mitgliedschaft, exakt über F₅₁₂, alle Inversen per assert kontrolliert). Da das wirkliche ℰ eine Lösung ist, liegt das Bild von Z in ker ℰ. f_loc > 2·dim Z − 1 ist ein Widerspruch zu Lemma S. Bei f_loc ≥ 2 hat das Bild von Z Dimension ≥ 2 (f₁ = 1). Die Reinheit des Quotienten wird über alle reinen Tensoren in Normalform modulo Z getestet, und V = L_loc + B überträgt sie auf den wirklichen Quotienten. **Nachgerechnet:** 10 + 10 + 54 Wahlen, keine bleibt. |

### 5. Vollständigkeit, notwendige Bedingungen, Programme (Sammelliste)

1. **Fallunterscheidungen.** Die Übergänge 123 → 41 → 0 sind lückenlos: B1 liefert alle numerischen Zeilen, und B2 streicht nur Signaturen, die numerisch nicht überleben oder von Hand behandelt sind (nachgerechnet, mit P3). B3 deckt bei κ₀ = 9 per `assert` und bei κ₀ = 10 per Liste (P6) alle Signaturen.
2. **Notwendige Bedingungen gegen Ausschlüsse.** Alle Zählprogramme (`capacity.py`, `count.py`) sind Relaxierungen: Sie erlauben zu viele Konfigurationen. Die einzige echte Einschränkung, `ymx = 0` bei e > 0, ist durch P1 gedeckt. Die Teilprüfer in B3 rechnen Normalengleichungen, die jede wirkliche Lösung erfüllt, und schließen nur aus, was für *alle* Lösungen gilt. Nirgends zieht der Text aus einem Programm, das nur notwendige Bedingungen prüft, mehr als „keine Konfiguration erfüllt sie“.
3. **Fest kodierte Ausschlüsse.** `count.run()` streicht Signaturen von Hand, und `prove.rows()` setzt den Rest leer. Beides ist durch Text gedeckt (mit P3, P6). Programme, die den Rest selbst errechnen, wären für spätere Zweige robuster.
4. **Nicht unabhängig nachgerechnet:** `quot4.cpp`, `cuts3.cpp`, `marked10.*`, `gap2.cpp`, `six.py`, `six-edge.py`, `test66.py`, `test689*.py`, `edge788*.py`. Ihre Ausgaben stimmen mit den Referenzen, und die Zahlen stimmen mit dem Text. Für diese Schritte hängt mein Urteil an der Lesung des Codes, nicht an einer zweiten Implementierung.

### 6. Gesamturteil: Fällt π′ = 2?

**Ja, nach meiner Gegenlesung unter den übernommenen Eingängen.** Die tragenden Schritte sind:
- die vier Elferzeilen (B1 §§2–3, K§6);
- die Schnitte und b ≤ 1 bei κ₀ ≤ 10 (B1 §4);
- der Auswertungsfilter mit der Folgerung u = 2 ⇒ kein Y (B1 §5, P1);
- die gemeinsame Kapazität bis κ₀ ≥ 8 (B2);
- der Achterrand, der Neunerrand und der Zehnerrand (B3), dort zuletzt der reine Kernausschnitt (P4).

Sie tragen jeweils oder tragen mit Präzisierung. Ich habe kein Gegenbeispiel und keine Lücke gefunden. Offen bleibt nur, was der Auftrag ausnimmt, also die übernommenen Eingänge: Fables Architektur, Lemma S, D, H, P, Satz 2 und R3, Opus' Satz I und H4, die Rahmengleichung (6) und die Rahmenidentitäten der straffen Kette. Dazu kommt Punkt 4 von §5. Das entscheidet den binären Rang bei m = 13 nicht, weil π′ ≥ 3 offen ist.

## Teil 2: Was sich ergibt (vermutet)

1. **Vermutet: Bei π′ ≥ 3 entfällt der Fall u = 2.** Mit den Eingängen y = 50 − u − d_Ω − q_Ω, 2β = 50 − 2π′ Y-Stellen in Paaren, u ≤ d_Ω + q_Ω und der β-Ungleichung β ≥ 22 + u + d_Ω − 2q_Ω folgt: bei π′ = 3 ist u ≤ 1 (u = 2 verlangte q_Ω = 1, d_Ω = 0, gegen u ≤ d_Ω + q_Ω); bei π′ = 4 gilt q_Ω = 1 und u + d_Ω ≤ 1; bei π′ = 5 gilt q_Ω = 1 und u = d_Ω = 0. Dann ist k_H ≥ 11 überall, und der Auswertungsfilter vom Typ π′ = 1 (e = 0 bei κ₀ ≤ 10) sollte sich übertragen. Anders als bei π′ = 2 wird hier aber die β-Ungleichung tragend. Ihre Schritte 1 bis 3 (straffe Kette §2.1) sind bisher nur gelesen, nicht gegengelesen. Ich würde sie vor π′ = 3 gegenlesen lassen.
2. **Vermutet: Erzwungene Y wachsen mit π′.** Überträgt sich B2 §1 zu u = π′ − dim D_Y, dann gilt dim D_Y ≥ π′ − 1 bei π′ = 3, ≥ 3 bei π′ = 4 und = 5 bei π′ = 5. Dort gibt es genau 50 − 1 − 40 = 9 aktive Y, die den ganzen fünfdimensionalen V/B aufspannen müssen. Gleichzeitig steigt der Querpreis auf μ_c = 14 + π′ + β_c − 3w_c. Ich erwarte, dass π′ = 5 und π′ = 4 an der Verbindung von Kern ≤ 1 + u ≤ 2, K6 und der Kollision gleicher rechter Faktoren schnell fallen. Der eigentliche Aufwand liegt dann bei π′ = 3, mit sieben Defektklassen auf einer Fano-Ebene statt drei.
3. **Vermutet: Die Werkzeuge verallgemeinern sich unterschiedlich gut.** Der reine Kernausschnitt hängt nicht von π′ ab. Bei π′ = 3 muss K aber alle drei Defektrichtungen zugleich rein machen. Eine Variante „Kernausschnitt mit Restdefekt“ über (6) bei d̄ = 1 könnte π′ schrittweise senken. Die Masken- und Kapazitätsmodelle (drei Klassen, Masken 0/3/5/6/7) müssen auf Unterräume des Klassenraums F₂^{π′} umgestellt werden; `gap1` und `gap2` gelten unverändert je Klassenebene. Ich empfehle, den Rest bei π′ = 3 von Anfang an vom Programm ausrechnen zu lassen statt ihn von Hand zu streichen (vgl. P3, P6).

## Läufe, Gelesenes, Offenlegung, Verbrauch

**Rechenblöcke.** Drei von höchstens acht, jeder unter 30 Minuten (2026-12-21, UTC):
- Block 1: die vier `run.sh` nebeneinander ab 21:03:50 und der Schluss-Lauf noch einmal mit `diff -x rahmenprobe.log`; zusammen unter fünf Minuten.
- Block 2: Hash-Abgleich der Übergaben, `e_positiv_ymx.py`, `count_ohne_streichungen.py`.
- Block 3: `budget_b.py`, `einrelation_unabhaengig.py` und der Sammellauf `gegenlesung-13-3-pi-zwei/run.sh` (30 s), Ausgabe in `stichproben.txt`.

**Eigene Dateien.** `gegenlesung-13-3-pi-zwei/`: `run.sh`, `e_positiv_ymx.py`, `count_ohne_streichungen.py`, `budget_b.py`, `einrelation_unabhaengig.py`, `stichproben.txt`, `lauf-protokoll.txt`.

**Gelesen.**
- Regeln und Auftrag: `CLAUDE.md`; `PROTOKOLL.md` §§5 und 11.1 und die Gliederung; der Auftrag.
- Die Berichte: B1, B2 und B3 ganz; K§6.
- Eingänge: meine `gegenlesung-13-3-pi-eins.md` (Gliederung, §2, Teil 2); `chatgpt-straffe-kette-13-3.md` §§2.1–2.2; `char2-allgemein/chatgpt-restprofile-9-11.md` §§0 und 2 (Anfang).
- Programme ganz: alle vier `run.sh`, `capacity.py`, `budgets.py`, `count.py`, `edge.py`, `prove.py`, `purecut.py`.
- Programme in Teilen: die Ausgaben aller übrigen Programme in `referenz/`.

`STATUS.md`, `LOG.md`, `pruefvermerke/` und `archiv/` habe ich nicht gelesen, um unbeeinflusst zu bleiben. `versuche/` habe ich nicht durchsucht, weil ich keinen eigenen Ansatz begonnen habe.

**Offenlegung.** Die Begleitchat-Läufe zu den drei Berichten liegen im Ordner; ich habe sie nicht geöffnet. Die Berichte selbst enthalten Gegenlese-Bezüge auf meine π′ = 1-Gegenlesung (B3 §1, „Quellenabgleich“); die habe ich gesehen. Aus dem Projektgedächtnis wurde mir nichts eingeblendet.

**Verbrauch.** Ein Agent (ich), keine Subagenten, keine Fremdmodell-Anfragen.

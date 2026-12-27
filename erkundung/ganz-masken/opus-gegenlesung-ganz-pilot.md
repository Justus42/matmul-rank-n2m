Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung von Dots Ganz-Pilot

Auftrag `opus-gegenlesung-ganz-pilot`, 27.12.2026, Claude Code (Opus 5.5, Effort medium). Gegenstand: `erkundung/ganz-masken/chatgpt-ganz-masken-pilot.md` (im Folgenden „Bericht“) und der Ordner daneben. Quelle: D. Ganz, „The rank of masked matrix multiplication tensors …“, hexagon:2612.07615v1. Das PDF habe ich selbst geladen und die Abschnitte 2.1–4.2, 6.3, 7.6, 8, 9.1 und 15 gelesen. Keine Fremdmodelle, kein Kontakt, keine Veröffentlichung.

Kennzeichnung: **[hergeleitet]** = von mir selbst nachvollzogen oder hergeleitet; **[nachgerechnet]** = mit eigenem Programm geprüft; **[übernommen]** = aus Ganz, dem Bericht oder dem Repo übernommen, nicht selbst geprüft.

Eigene Programme (im Scratchpad, nicht im Repo): `check14.py` (Maske nach Ganz, Tafel aus dem Markdown, Q7-Freiheit, Kerntest, Abflachungsränge), `resid.py` (Rang-vier-Rest aus §3.2), `f2search.py` (eigene F₂-Suche ohne Dots Symmetriebrechung und ohne Vorfilter). Sie benutzen keine Datei aus Dots Ordner als Code. `factors.json` lese ich nur zum Vergleich ein.

## Teil 1: Urteil

| Punkt | Gegenstand | Urteil |
|---|---|---|
| (a) | Maskendefinition, Instanz von Frage 15.3 | trägt mit Präzisierung (Bezeichnung der Typen) |
| (b) | 14er-Zerlegung | trägt |
| (c) | R(S) = 2n + min R(D) | trägt |
| (d) | Rang 3n bei fehlendem Typ; R ≥ 3n − a | trägt |
| (e) | R ≤ 3n − min(a, ⌊n/5⌋) | trägt |
| (f) | R(T_{f,s;m}) = sm + R(⟨f,2,m⟩); Folgerung für ⟨3,2,m⟩ | Formel trägt; Folgerung trägt mit Präzisierung (Körper) |
| (g) | Vollständigkeit der binären Suche, n = 8 | trägt (Programm gelesen, Lauf wiederholt, Stichprobe mit eigenem Programm) |

Gesamtbild: Ich habe keine Lücke gefunden. Ist die Rechnung richtig, ist Frage 15.3 negativ beantwortet: Die Maske mit fünf dreipunktigen Schichten hat Rang 14 statt 15 über jedem Körper und nach Ganz Lemma 2.1 über jedem kommutativen Ring ≠ 0. Den Status setzt Justus.

### (a) Definition und Instanz

**[übernommen, Ganz §2.2]** Ein Punkt (i,j,k) trägt x_ij·y_jk·z_ki. In [2]×[2]×[n] ist die Schicht k die Menge der Zellen (i,j). Die Linie y_jk ist die Spalte j der Schicht k, z_ki die Zeile i, und x_ij läuft durch alle Schichten (Ganz Beweis von Prop. 9.1).

**[übernommen, Ganz §6.3, §8, Problem 15.3]** Eine „all-deficient layer mask“ hat n nichtleere Schichten mit je drei Punkten (Theorem 6.10 mit f = 0). Der „Typ“ einer Schicht ist bei Ganz die **fehlende Zelle** (§9.1). Problem 15.3 fragt, ob s(S) = 0 für **jede** solche Maske gilt. Wiederholte Typen sind ausdrücklich eingeschlossen. Am Ende von §8.2 schreibt Ganz: „For an all-deficient mask with n > 4 layers … Layers of equal type are then coupled …, and the case analysis of Step 1 no longer closes“. Eine weitere Bedingung stellt die Frage nicht.

**[hergeleitet]** Dots Kodierung: x-Index 2i+j, y-Index 2k+j, z-Index 2k+i, alles ab 0. Das stimmt mit Ganz' Variablen x_ij, y_jk, z_ki überein (`certificate.py`, Funktion `target`; `factors.json`, Feld `coordinate_order`).

**Präzisierung zur Bezeichnung der Typen.** Der Vektor t = (0,0,1,2,3) in §2 des Berichts enthält die **Zentraltypen**, also die Zelle gegenüber der fehlenden. Die Fehltypen im Sinne von Ganz sind t xor 3 = (3,3,2,1,0). So steht es auch in der Urteilstafel des Berichts. In Ganz' 1-basierter Schreibweise fehlen die Zellen (2,2), (2,2), (2,1), (1,2), (1,1). Der Auftrag nennt „Fehltypen (0,0,1,2,3)“. Das verwechselt die beiden Bezeichnungen. Inhaltlich ist es gleichgültig: Die Klein-Gruppe der Zeilen- und Spaltentausche wirkt regulär auf die vier Typen, und jede Fünfermaske mit allen vier Typen und einem doppelten ist zu dieser isomorph.

**[nachgerechnet, `check14.py`]** Die Maske, gebaut aus den fehlenden Zellen nach Ganz:
- hat 15 Punkte;
- ist Q7-frei, denn jeder Würfel (zwei Schichten) enthält höchstens 6 Punkte;
- hat keine bewegliche Linie nach Def. 3.1, ist also ein nichtleerer Kern (stimmt mit Ganz Prop. 9.1 überein);
- hat die Abflachungsränge 4, 10, 10.

Damit ist sie eine echte Instanz von Problem 15.3, und ihre Ersparnis ist die eines Kerns (Ganz Thm. 3.5).

**[hergeleitet]** Kein Widerspruch zu Ganz:
- Theorem 6.10 gibt für f = 0 nur 0 ≤ s ≤ 4n − R(⟨2,2,n⟩), bei n = 5 also s ≤ 2.
- Theorem 8.1 betrifft n = 4.
- Die Rechnungen in §9.1 für n ≤ 7 zählen Kerne, keine Ränge.

Eine Bemerkung bei Ganz wird durch das Beispiel allerdings relativiert, und zwar die Lesart nach Theorem 6.10 („In this family the saving is a matching number … two three-point layers cannot pair with each other“). Paare aus dreipunktigen Schichten haben zwar Ersparnis 0, fünf solcher Schichten zusammen aber Ersparnis 1. Die Bemerkung ist für f ≥ d formuliert, deshalb ist das kein Widerspruch.

Kleinigkeiten:
- Der Bericht zitiert „§6.5“. Gemeint ist Theorem 6.5 (Single-line inertness); §6 hat nur die Unterabschnitte 6.1–6.3.
- In §3.4 bezeichnet t_i plötzlich Anzahlen statt Typen. Der Bericht sagt das ausdrücklich.

### (b) Die 14er-Zerlegung

**[nachgerechnet, eigene Kodierung]** `check14.py` liest die 14 Zeilen direkt aus der Markdown-Tafel in §2 des Berichts, mit `−` als −1. Es baut die Maske aus Ganz' Definition, mit benannten Variablen (i,j), (j,k), (k,i) statt Positionsindizes, und expandiert über ℤ.

Ergebnis:
- 400 Koeffizienten, 0 Abweichungen, 15 Einsen;
- die Tafel stimmt eintragsweise mit `factors.json` überein;
- alle Einträge liegen in {0, ±1}.

Damit gilt R ≤ 14 über jedem kommutativen Ring (Ganz Lemma 2.1).

**[nachgerechnet, `resid.py`]** Auch der ganzzahlige Rang-vier-Rest aus §3.2 erfüllt alle 56 festen Bedingungen der Restform. Die übrigen 44 der 100 Positionen sind frei; meine eigene Herleitung der freien Positionen steht unter (c). Die 14 Terme sind genau 4 Restterme plus 10 zurückgesetzte private Schnitte. Das passt zur Struktur von (c).

### (c) Ranggleichung R(S) = 2n + min R(D)

**[hergeleitet]** Schicht k mit Zentralzelle c_k = (i₀, j₀) hat drei Punkte:
- den Zentralpunkt (i₀, j₀, k);
- den Punkt (i₀, 1−j₀, k) mit privater y-Linie y_{1−j₀,k};
- den Punkt (1−i₀, j₀, k) mit privater z-Linie z_{k,1−i₀}.

Ablauf:
1. Erster Stapel: alle privaten z-Linien. Ihre Schnitte x_{1−i₀,j₀} ⊗ y_{j₀k} sind verschiedene Matrixeinheiten, also unabhängig und vom Rang eins. Ganz Lemma 2.3 gilt dann mit Gleichheit. Der Ausschuss hat die Form x_{ρ(c_k)} ⊗ y_k ⊗ ζ_k, mit y_k := y_{j₀k} nicht privat.
2. Zweiter Stapel: alle privaten y-Linien. Ihre Schnitte z_{k i₀} ⊗ x_{i₀,1−j₀} enthalten keinen y-Faktor des ersten Ausschusses, bleiben also unverändert. Wieder gilt Gleichheit. Der Ausschuss hat die Form x_{σ(c_l)} ⊗ η_l ⊗ z_l.

Übrig bleibt D_kl = 1_{k=l} e_{c_k} + w_kl e_{ρ(c_k)} + u_kl e_{σ(c_l)}. Dabei ist ρ der Zeilentausch (t xor 2) und σ der Spaltentausch (t xor 1). Das ist genau Dots Formel und Ganz' Reduktion in §8.1. Ganz behauptet sie am Ende von §8.2 selbst für n > 4.

Die Gleichung braucht nur, dass **jede** Schicht drei Punkte hat. Ob alle Typen vorkommen, spielt keine Rolle: private x-Linien werden nicht freigesetzt. Deshalb darf §3.4 sie auch auf Teilmasken mit fehlendem Typ anwenden. Dots Hinweis auf die Stapelreihenfolge entspricht Ganz Bem. 3.3 und ist berechtigt.

### (d) Rang 3n bei fehlendem Typ, untere Schranke R ≥ 3n − a

**[hergeleitet] §3.3.** Dots direkte Abschälung stimmt:
- x_c hat nur periphere Punkte, und jeder davon hat eine private y- oder z-Linie. Also ist x_c beweglich.
- Danach haben die berührten Schichten zwei Punkte auf einer gemeinsamen Zeile oder Spalte. Die gemeinsame Linie ist beweglich, weil y- und z-Linien schichtlokal sind.
- Die unberührten Schichten haben alle den Zentraltyp c xor 3. In ihnen ist x_{c xor 1} peripher, also beweglich, und danach geht es weiter wie oben.

Die Fallunterscheidung „diagonal“ im Bericht tritt dabei gar nicht auf; sie schadet nicht. Unabhängig davon folgt die Aussage aus Ganz:
- κ(S) ist ein Q7-freier Kern in [2]×[2]×[n].
- Nach Prop. 9.1 (Richtung „⇒“, von Hand bewiesen) müsste κ(S) alle vier Typen enthalten, wenn es nicht leer wäre.
- Seine dreipunktigen Schichten sind Schichten von S. Also ist κ(S) = ∅, und mit Thm. 3.5 folgt R = 3n.

**[hergeleitet] §3.4, Schritt „Einschränken auf die n − a Schichten“.** Sei L* die Menge der Schichten eines seltensten Zentraltyps, mit |L*| = a. Man projiziert den y- und den z-Faktor auf die Koordinaten k ∉ L*; nach (R1) fällt der Rang dabei nicht. Das Bild von D ist D′_kl = 1_{k=l} e_{c_k} + w_kl e_{ρ(c_k)} + u_kl e_{σ(c_l)} für k, l ∉ L*. Das ist ein Element genau der Restfamilie der Teilmaske S′ aus den n − a übrigen Schichten, mit eingeschränkten w und u.

Die Ranggleichung (c) für S′ und die Aussage §3.3 für S′ (dort fehlt ein Typ) geben min R(D′) = 3(n−a) − 2(n−a) = n − a. Daraus folgt R(D) ≥ n − a für jedes D und damit R(S) ≥ 3n − a, über jedem Körper.

Der Schritt ist korrekt. Entscheidend ist, dass die Einschränkung die Gestalt der Restform erhält: Die freien Positionen von (k,l) hängen nur von c_k und c_l ab.

### (e) Obere Schranke R ≤ 3n − min(a, ⌊n/5⌋)

**[hergeleitet]** Die Konstruktion:
1. Setze g = min(a, ⌊n/5⌋). Wähle je g Schichten jedes Typs.
2. Es bleiben n − 4g ≥ g Schichten übrig. Jede Vierergruppe bekommt eine davon dazu.
3. Jede Fünfergruppe enthält alle vier Typen, einen davon doppelt. Durch Zeilen- und Spaltentausch (die Klein-Gruppe wirkt regulär) und Umordnen der Schichten wird sie isomorph zur Maske aus §2, hat also Rang ≤ 14.
4. Die Gruppen und die Einzelschichten sind punktdisjunkt, und T_S ist ihre Summe. (R2) gibt R ≤ 14g + 3(n − 5g) = 3n − g.

Dass sich die Gruppen x-Variablen teilen, schadet nicht, weil hier nur obere Schranken addiert werden. Zusammen mit (d) folgt R = 3n − a für a ≤ ⌊n/5⌋, insbesondere R = 14s bei den Typzahlen (2s,s,s,s). **[nachgerechnet, mit Dots `certificate.py` im Lauf des Begleitchats]** Die kombinatorische Packungsprüfung habe ich nicht eigens wiederholt. Sie ist auch durch die Herleitung gedeckt.

### (f) R(T_{f,s;m}) = sm + R(⟨f,2,m⟩) und die Folgerung für ⟨3,2,m⟩

**[hergeleitet] Formel.** T_{f,s;m} ist die Maske von ⟨n,2,m⟩ mit f vollen und s halben Zeilen des linken Faktors. Eine halbe Zeile a mit Koordinate b(a) liefert die Punkte (a, b(a), c) für c ∈ [m]. Ihre z-Linien z_{c a} haben Grad 1, die Schnitte x_{a,b(a)} ⊗ y_{b(a),c} sind also verschiedene Matrixeinheiten.

Nimm in Ganz Lemma 4.1 (SR) für P diese sm z-Linien und für K die s Linien x_{a,b(a)}. Jeder Punkt einer P-Linie liegt auf einer K-Linie. Das gibt R ≥ sm + R(⟨f,2,m⟩). Die Gegenrichtung folgt aus (R2). Die Formel gilt über jedem Körper.

Den Basiswechsel habe ich ebenfalls nachvollzogen: Ein linker Funktional vom Rang eins, φ(X) = uᵀXv, wird durch die Sandwich-Symmetrie X ↦ PXQ zu x₁₁. Die Restriktion auf ker φ ist dann T_{2,1;m}. Analog gibt eine rechte Rang-eins-Hyperfläche 3 + R(⟨3,2,m−1⟩). Auch das ist SR, mit P = {z_{1a}} und K = {y_{21}}.

**[hergeleitet] Folgerung.** Hat eine Zerlegung von ⟨3,2,m⟩ der Länge L genau q Terme, deren linker Faktor proportional zu φ ist, so tötet die Restriktion auf ker φ genau diese Terme. Dann gilt q ≤ L − m − R(⟨2,2,m⟩). Mit L = 5m − 1 und R(⟨2,2,m⟩) = ⌈7m/2⌉ folgt q ≤ ⌊m/2⌋ − 1, also 5, 6, 6 für m = 13, 14, 15. Die Arithmetik stimmt.

**Präzisierung (Körper).** Die Zahl ⌊m/2⌋ − 1 braucht die **untere** Schranke R(⟨2,2,m⟩) ≥ ⌈7m/2⌉ über dem jeweiligen Körper. Die Quellen widersprechen sich hier:
- **[übernommen]** Ganz schreibt in Theorem 6.10, die Hypothese R(⟨2,2,n⟩) = ⌈7n/2⌉ gelte „over F₂ for all n [HK71], and over every field for n ≤ 4“. Problem 15.9 fragt ausdrücklich nach R(⟨2,2,n⟩) über anderen Körpern für n ≥ 5. Nach Ganz ist über anderen Körpern nur 3n + 2 (Alekseev) bekannt.
- **[übernommen]** `erkundung/lage-n2m.md` führt dagegen „⌈7m/2⌉ über jedem Körper, körperunabhängig [Lit: Shitov]“. Dot zitiert zusätzlich MMRank `length_22n_ge_ceil`. Beides habe ich nicht geprüft.

Über F₂ trägt die Folgerung in jedem Fall. Über anderen Körpern hängt sie an dieser Literaturfrage. Ohne sie bliebe nur q ≤ m − 3. Ich empfehle, das vor jeder Verwendung außerhalb von F₂ zu klären.

### (g) Vollständigkeit der binären Suche bei n = 8

**[hergeleitet, Programm gelesen]** `deficient.cpp` sucht über F₂ nach A (r linke Vektoren ≠ 0, als aufsteigende Multimenge), den Zeilen b_k (mit b_k ≠ 0, wegen des Diagonaleintrags) und den Domänen der c_l. Die Bedingung `ck` prüft genau die festen Positionen p ∉ {ρ(t_k), σ(t_l)} mit dem Ziel [k = l ∧ p = t_k]. Das stimmt mit (c) überein.

Die Suche ist vollständig, aus drei Gründen:
1. Jede Bedingung hängt nur von einem Paar (b_k, c_l) ab. Sind nach Wahl aller b_k alle c-Domänen nichtleer, ist jede Auswahl eine Lösung.
2. Die Symmetriebrechungen sind verträglich. A wird durch Vertauschen der Terme sortiert, b innerhalb einer Typgruppe durch Vertauschen gleichartiger Schichten. Der zweite Tausch lässt A unverändert. Die gleichen Typen liegen in `t` hintereinander.
3. Der Vorfilter popcount(z[a]) ≥ Anzahl(a) ist gültig. Der Schnitt von D bei x = e_a, eingeschränkt auf die Schichten vom Typ a, ist eine fest vorgegebene Einheitsmatrix, denn (a,k,l) ist für t_k = t_l = a nie frei.

Nullterme werden durch Spalten von b dargestellt, die überall 0 sind. Damit sind auch kürzere Zerlegungen erfasst. `compat` hat für K = 64 die richtige Maske (`~U(1)`).

**[nachgerechnet]** Dots Programm habe ich selbst übersetzt und `6 2 2 2 2` ausgeführt: `A-multisets=38760 nodes=249636110 SAT=0`, 249 s, also dieselbe Ausgabe wie in `ref/eight.txt` und im Lauf des Begleitchats.

**[nachgerechnet, eigenes Programm `f2search.py`]** Mein Programm hat eigene Zellkodierung, keine Symmetriebrechung auf b und keinen Vorfilter. Es ergibt:
- (1,1,1,1), r = 3: vollständig, kein Rest. Das bestätigt unabhängig Ganz Prop. 8.3.
- (2,1,1,1), r = 3: vollständig, kein Rest (R_F₂ ≥ 14, im Einklang mit §3.4).
- (2,1,1,1), r = 4: findet einen Rest, dieselbe A-Multimenge {3, 5, 7, 15} und dieselben b-Zeilen wie Dot.
- (2,2,1,1), r = 4: vollständig, kein Rest.
- **Stichprobe n = 8, (2,2,2,2), r = 6: 200 zufällig gezogene A-Multimengen von 38 760, in vier Läufen mit den Startwerten 1, 11, 12 und 13 (Wiederholungen zwischen den Läufen nicht ausgeschlossen). Keine davon hat einen Rest. Gezogen wird ohne Vorfilter, also auch aus Multimengen, die Dots Vorfilter verwirft.**
- **Stichprobe n = 7, (2,2,2,1), r = 5: 100 zufällig gezogene A-Multimengen von 11 628, kein Rest.**

Daraus folgt R_F₂ = 23 bei n = 8 mit den Typzahlen (2,2,2,2): die obere Schranke aus (e), die untere aus (c) und der vollständigen Suche. Über anderen Körpern bleibt 22 ≤ R ≤ 23, wie im Bericht.

Bei n = 6, 7 deckt Dots Auswahl der Typzahlen alle Fälle ab. Bei den Paaren repräsentieren (2,2,1,1) und (2,1,1,2) beide Bahnen unter der Klein-Gruppe zusammen mit der Achsenvertauschung i ↔ j, und diese Vertauschung verbindet {0,1} mit {0,2}. Für die Gleichheitsaussagen bei n ≤ 7 braucht man die Suche ohnehin nicht, sie folgen aus (d) und (e).

## Teil 2: Was sich ergibt (vermutet)

1. **Erste offene Fälle und eine Arbeitsvermutung über F₂.** Gleichheit fehlt genau dort, wo a > ⌊n/5⌋ gilt, also bei n = 8 (2,2,2,2), n = 9 (3,2,2,2), n = 12 (3,3,3,3) und so weiter. Über F₂ stimmt bei n = 8 die obere Schranke. Arbeitsvermutung über F₂: s(S) = min(a, ⌊n/5⌋), das heißt, nur Fünfergruppen sparen. Der nächste Test ist n = 9, (3,2,2,2), Restbudget r = 7. Dots Modell reicht dafür, braucht aber 128-Bit-Domänen und C(21,7) = 116 280 A-Multimengen. Gäbe es einen Neunerblock mit Ersparnis 2 (Rate 2/9 > 1/5), fiele die Vermutung, und die Asymptotik zwischen n/5 und n/4 würde interessant. Außerhalb von F₂ ist die Frage bei n = 8 offen (22 oder 23). Eine Rang-6-Suche für D über F₃ oder numerisch über ℝ wäre der Test auf Körperabhängigkeit, ähnlich wie bei Bini. Eine Fehlanzeige wäre dort kein Beweis.

2. **Folgerung für Ganz' Theorem 6.10 bei f < d.** Durch Superadditivität (Ganz Lemma 2.10(c)) und punktdisjunkte Schichtgruppen verbessert sich die untere Schranke für gemischte 2×2×n-Schichtmasken. Man paart f volle mit f dreipunktigen Schichten. Unter den übrigen d − f dreipunktigen Schichten zählt man zusätzlich bis zu min(a′, ⌊(d−f)/5⌋) Fünfergruppen, wobei a′ die kleinste Typzahl der ungepaarten Schichten ist. Die Paarung wählt man so, dass dieser Wert möglichst groß wird. Das ist eine unmittelbare Folgerung, aber keine Aussage, die Ganz trifft. Ob sie scharf ist, hängt an Punkt 1.

3. **Für ⟨3,2,m⟩ eher Methode als Rang.** Die 14er-Maske hat 15 Punkte und spart 1. Volle ⟨2,2,m⟩-Blöcke sparen etwa 1 pro 8 Punkte. Als Baustein für obere Schranken an ⟨3,2,m⟩ ist das Beispiel also zu schwach; der Bericht sagt in §5.2 dasselbe. Übertragbar ist zweierlei:
   - die exakte SR-Rangformel aus (f) für Koordinatenschnitte, nützlich für Kapazitätsschranken wie Lemma S;
   - die Lehre aus §5.3: Platzhalter verschiedener Schichten **gleichen** Typs müssen gemeinsam behandelt werden. Eine Prüfung Farbe für Farbe würde den Gewinn übersehen.

   Ein konkreter Prüfstein wäre, in einem rekonstruierten N2M-Restquotienten nach einer Platzhalterfamilie mit zwei gekoppelten Kanälen wie in D zu suchen. Vorher müsste geklärt sein, ob R(⟨2,2,m⟩) = ⌈7m/2⌉ über dem verwendeten Körper gilt (siehe (f)).

## Offenlegung

Projektgedächtnis oder Prüfurteile wurden mir nicht eingeblendet. Gelesen habe ich `CLAUDE.md`, den Auftrag, den Bericht, den Ordner `chatgpt-ganz-masken-pilot/`, `begleitchat-lauf-ganz-pilot.txt` und zum Abgleich von (f) Stellen in `erkundung/lage-n2m.md` und `erkundung/a10-a12/fable-beweisarchitektur.md` (Lemma S). `PROTOKOLL.md` habe ich nur nach Regeln für Arbeiten außerhalb der Stufen durchsucht, `STATUS.md` und `LOG.md` nicht gelesen. Für diesen Auftrag außerhalb der Stufen gab es keinen Anlass dazu.

Außerhalb der Stufen, ungeprüft, kein Status.

# H6 bei 14.3, u = 0, ρ′ = 1: Abgleich des Restregisters mit dem x.3-Satz, dann Brent-Test vollständig

Auftrag: `erkundung/char2-allgemein/auftrag-opus-14-3-h6-abgleich-x-drei.md` (Auftragsnummer `opus-14-3-h6-abgleich-x-drei`). Programme und Referenzen: `erkundung/char2-allgemein/opus-14-3-h6-abgleich-x-drei/`. Gescheiterter Ansatz: `versuche/V-OH6AX-h6-abgleich-x-drei.md`.

Kennzeichnung: **[H]** hergeleitet, **[N]** nachgerechnet (mit Programm), **[Ü]** übernommen (mit Quelle), **[V]** vermutet. Eingänge sind (IH₁₄) und die Berichte zu 14.3. R₂(14) ist kein Eingang.

Kurznamen (alle unter `erkundung/char2-allgemein/`):

- OFZ = `opus-14-3-h6-fall-zwei.md` (Restregister mit 82 offenen Zeilen, Lemma P, Brent-Stichprobe §4)
- OGL = `opus-14-3-h6-gleichheit.md`, OST = `opus-14-3-h6-saettigt.md`, ORR = `opus-14-3-h6-rho-eins-rest.md`
- ONB = `opus-14-3-h6-nichtbinaer.md` (Rahmen des nichtbinären H6 bei θ ≥ 2, Labeltypen)
- OTZ = `opus-14-3-h6-theta-zwei.md`, OT2 = `opus-14-3-theta-zwei.md` (Theta-Karte, E5)
- H6 = `chatgpt-14-3-h6.md` (Dot; Rahmen, Ausschluss von π′ = 2 bei θ = 1)
- X3-I = `chatgpt-f2-x-drei-satz.md`, X3-II = `chatgpt-f2-x-drei-zwei.md`, X3-III = `chatgpt-f2-x-drei-drei.md` (Dots x.3-Satz)

## 1. Ergebnistafel

| Teil | Ergebnis | Art | hängt an |
|---|---|---|---|
| **Wörterbuch** (§3.2) | Für jede der 82 offenen Zeilen gilt: θ = 2, (u, d_Ω, q) = (0, 1, 1), π′ = 2. Die Zeilengrößen (κ₀, k, r, Fall, j) gehen nicht ein: Alle Zeilen liegen im selben Rahmen. Die Lage der Kollisionen legt keine Zeile fest. | [H], [N] | ONB §2, §3.1; OT2 E5 (T2); OGL §2; OST §2; H6 §1 |
| **Klasse** (§3.3) | **Alle 82 Zeilen: (iii), θ ≥ 2.** Keine Zeile in Rest 1 (i), keine in Rest 2 (ii), keine nicht zuordenbar (iv). | [H], [N] | wie oben |
| Folge für Rest 1 | X3-III §7 (Rest 1 leer) schließt **keine** Zeile. Die Zuordnung hängt nicht an Teil II oder III, nur an den Definitionen von Rest 1 und Rest 2. | [H] | – |
| Register und Programm | `ref/register_x3.txt`, erzeugt aus `../opus-14-3-h6-fall-zwei/ref/register.txt` durch `src/abgleich.py` | [N] | – |
| **Lemma Fl** (§4.2) | Aus K4 folgt: Die Fahnen n_i⊗p_i (i ∈ S = ∪ S_P) haben Rang ≥ 8 − dim L₀ in End(A). Damit wird die Aufzählung schnell genug. | [H] | K4, Lemma K (1), Hilfssatz 2 |
| **(9, 0, 3, I, 13): vollständige Aufzählung** (§4.4) | 949 512 Geradenmengen bis auf GL₃ (nach Vorfiltern), 947 282 davon mit Modell, **128 037 857 Inaktivmodelle**. | [N] | Inaktivmodell wie OFZ §3.3 |
| Brent-Test (9, 0, 3, I, 13) (§4.5) | Auf einer über die ganze Liste verteilten Auswahl von 289 Modellen (467 313 Instanzen) besteht **keine** Instanz. Für alle Modelle braucht der Test etwa **40 600 Kernstunden**. **Kein Ausschluss.** | [N] Auswahl, [V] alle | OST Satz 1, OFZ §4 |
| **(10, 0, 2, I, 13)** (§4.6) | 25 204 969 Geradenmengen bis auf GL₃ (nach Vorfiltern). Die Modellzahl habe ich nicht: Die Aufzählung braucht etwa **860 Kernstunden**. In einer Auswahl von 1 009 Geradenmengen gibt es kein Modell. **Kein Ausschluss.** | [N] Zählung, Schätzung | wie oben |
| Nebenbefund (§4.7) | Volle Aufzählung bestätigt die Lemma-P-Ausschlüsse (6, 0, 3, I, 9) und (7, 0, 3, I, 11) (kein Modell). (8, 0, 3, I, 13) hat genau 48 334 Inaktivmodelle. | [N] | – |
| Abbruch | Teil B nach der Regel des Auftrags beendet: Rechenblöcke reichen nicht. Genaue Zahl und Schätzung in §4.8. | – | – |

## 2. Eingänge

- (E1) Rahmen des Strangs [Ü]: u = 0, ρ′ = 1, m = 14, r = 69, A = F₂³, X = F₂¹⁴, β = 25, dim V = 27, D = V/B ≅ F₂², zwei aktive Y, |Ω| = 17 (OGL §2, OST §2: „Tupel u = 0: (u, dΩ, qΩ) = (0,1,1), |Ω| = 17“).
- (E2) Der Strang ist der Teil u = 0 des nichtbinären H6 bei θ ≥ 2 [Ü]: ONB §2 („Tupel (0,1,1), (1,1,1), (2,1,1)“), ONB §3.1 (Labeltypen K = (K₀, K₁, K₂), δ_c = 2 − dim K_c, θ = Σδ_c − 2 ≥ 2; bei u = 0 nur θ = 2, neun Typen). Die Kette ONB → OBU → AGU → OUNa/OUNb → OPR → ORR → OSL → OGL → ORA → OFZ arbeitet in diesem Rahmen.
- (E3) Theta-Karte T2 [Ü]: θ ≤ u + d_Ω + q (OT2, E5).
- (E4) Paarbasis-Identitäten [Ü]: |Ω| = 15 + u + d_Ω + q_Ω, a_Y = 2π′ − u − d_Ω − q_Ω, β = 27 − π′ (H6 §1). d_Ω, q ∈ {0, 1}.
- (E5) Dots Einteilung [Ü]: Rest 1 = θ = 1 und (u, d_Ω, q) = (0, 0, 1) in einer Paarbasis (X3-I §8 Punkt 1, X3-III §7). Rest 2 = θ = 1, (u, d_Ω, q) ≠ (0, 0, 1) (X3-I §8 Punkt 2, wie im Auftrag). θ ≥ 2 ist X3-I §8 Punkt 3.
- (E6) Für Teil B: das Inaktivmodell und die Prüfungen von OFZ §3.3 (`kzero.py`, `ralpha.evaluate`), Lemma K (1) (OGL §7, nicht gegengelesen), Hilfssatz 2 (AGU), der Brent-Test `brent_n` mit Slot (OFZ §4, OST Satz 1).

**Teil III.** Kein Schluss in diesem Bericht hängt an X3-III. Gebraucht werden nur die Definitionen von Rest 1 und Rest 2. Ob Rest 1 leer ist, spielt keine Rolle, weil keine Zeile in Rest 1 liegt.

## 3. Teil A: Zuordnung

### 3.1 Die Größen auf beiden Seiten

**Meine Zeilen** (OFZ §6): (κ₀, k, r, Fall, j) mit Tot und slackS. Es sind Größen des Inaktivteils: κ₀ Inaktive, k = dim ker T, r = dim der Klassen [R_α], Fall I/II nach w ∈ G′_in, j = dim X_in. Keine davon ist eine Größe des x.3-Rahmens.

**Dots Größen** (X3-I §1): θ = Σ_c δ_c − π′ mit δ_c = dim D_c/B_c, π′ = 2m − 1 − β; dazu das Nebentupel (u, d_Ω, q) der Paarbasis und, bei θ = 1, die Kollisionen (zwei gleiche Nichtnullklassen in D_c/B_c an verschiedenen Punkten).

### 3.2 Das Wörterbuch

**[H] Satz W.** Für jede Lage im Strang u = 0, ρ′ = 1 (also für jede Zeile des Registers) gilt

  π′ = 2,  (u, d_Ω, q) = (0, 1, 1),  θ = 2.

*Beweis.*
1. **π′.** Nach (E1) ist β = 25 und dim V = 2m − 1 = 27, also π′ = 27 − 25 = 2. Das ist auch dim D (E1).
2. **Tupel.** In der Paarbasis des Strangs ist r = 2β + |Ω| + a_Y, also a_Y = 69 − 50 − 17 = 2 (die zwei aktiven Y aus (E1)). Mit (E4): 17 = 15 + 0 + d_Ω + q, also d_Ω + q = 2. Wegen d_Ω, q ∈ {0, 1} ist (d_Ω, q) = (1, 1). Probe: a_Y = 2·2 − 0 − 1 − 1 = 2.
3. **θ.** T2 gibt θ ≤ u + d_Ω + q = 2 (E3). Der Strang liegt nach (E2) im Zweig θ ≥ 2. Also θ = 2.
4. **Unabhängigkeit von der Zeile.** Schritte 1 bis 3 benutzen nur den Rahmen (E1), (E2). Die Zeilengrößen κ₀, k, r, Fall, j entstehen erst innerhalb dieses Rahmens (ORR §2, Lemma G). Sie ändern weder β noch |Ω| noch die Labeltypen. ∎

**[H] Zur Basisfrage.** Das Tupel (u, d_Ω, q) ist in einer Paarbasis abgelesen (X3-III §1 nennt dazu eine Basispräzisierung). θ hängt dagegen nur an V und B, nicht an einer Basis. Die Klasse (iii) folgt schon aus θ = 2. Sie hängt also nicht an der Wahl der Paarbasis.

**[H] Was wäre bei θ = 1?** Ein Verfahren mit π′ = 2, (0, 1, 1) und θ = 1 läge in Rest 2. Diese Lage hat Dot in H6 schon ausgeschlossen (H6 Tafel: „π′=2, (0,1,1), (1,1,1), (2,1,1), jeweils θ=1: vollständig ausgeschlossen“; gegengelesen für θ = 1 laut OTZ). Sie gehört nicht zum Strang.

**[H] Lage der Kollisionen.** X3-I §1 erklärt die Kollisionsstruktur bei θ = 1, mit einer Paritätsfunktion je Farbe. Bei θ = 2 gibt es nach ONB §3.1 zwei Labeltypen bis auf Farben:
- δ = (0, 2, 2): beide Y haben dieselbe Nullfarbe;
- δ = (1, 1, 2): die Y haben verschiedene Nullfarben.

Dazu liegen die beiden Y am selben Punkt oder an zwei Punkten. **Keine Zeile legt Labeltyp oder Y-Lage fest.** Der Brent-Test in OFZ §4 und hier rechnet deshalb alle Y-Lagen und alle Nullfarben. Die Relationsfarbe c der Punktrelation (ρ′ = 1) ist eine Relation zwischen reinen Gruppen. Sie ist keine Kollision im Sinn von X3.

**[N] Labeltypen nachgezählt** (`src/abgleich.py`, Kopfzeile der Ausgabe): Bei u = 0 (zwei Y-Labels mit genau zwei Farben im Träger, jedes Label mit mindestens zwei Farben) gibt es bei geordneten Farben 6 Typen mit θ = 1 und 9 mit θ = 2, keinen mit θ ≥ 3. Die 9 stimmen mit ONB §3.1 überein.

### 3.3 Register

**[N]** `src/abgleich.py` liest `../opus-14-3-h6-fall-zwei/ref/register.txt`. Es berechnet π′, a_Y, das Tupel und die zulässigen θ aus den Rahmenzahlen, wie in Satz W. Dann schreibt es für jede offene Zeile θ, u, d_Ω, q, π′, die Kollisionslage und die Klasse. Ausgabe: `ref/register_x3.txt`.

| Klasse | Zeilen |
|---|---:|
| (i) Rest 1 | 0 |
| (ii) Rest 2 | 0 |
| **(iii) θ ≥ 2** | **82** |
| (iv) nicht zuordenbar | 0 |

Aufgeteilt wie in OFZ §6: k = 0 Fall I 4, k = 0 Fall II 50, k = 1 Fall II 28. Alle in Klasse (iii).

**[N] Gegenproben** (`run.sh`, Schritt 2):
1. **Verfälschter Rahmen:** |Ω| = 16, q = 1 und ohne die Strangbedingung θ ≥ 2 (`OMEGA=16 Q=1 NOSTRAND=1`). Dann ergibt sich (0, 0, 1), T2 lässt nur θ = 1 zu, und alle 82 Zeilen fallen in (i). Das Programm erkennt den falschen Rahmen also.
2. **Ohne Strangbedingung** (`NOSTRAND=1`): Dann ist θ ∈ {1, 2}, und alle Zeilen fallen in (iv). Die Klasse (iii) kommt also aus (E2), nicht aus T2 allein.

**[H] Folgerung.** X3-I bis III schließen keine Zeile des Registers. Alle 82 Zeilen liegen in X3-I §8 Punkt 3 (θ ≥ 2), den Dot ausdrücklich offen lässt. Für Teil B bleiben die vier Zeilen mit k = 0 in Fall I offen.

## 4. Teil B: Brent-Test bei (9, 0, 3, I, 13) und (10, 0, 2, I, 13)

### 4.1 Das Inaktivmodell

**[Ü]** (OFZ §3.3.) Ein Inaktivmodell besteht aus:
- κ₀ orientierten Geraden (p_i, q_i), also Typen unter 42;
- lokalen Codes L_{c,P} ohne Gewicht-1-Wort, 2 dim L_{c,P} ≤ |(c, P)| (ORR Lemma G (4)), Σ dim L_c = Tot = 2κ₀ − j − r, dim L₀ ≤ 16 − j − r;
- Mengen S_P in den Farbe-0-Gruppen (modulo L_{0,P}).

K = K_loc ⊕ ⟨(r_α, 0)⟩ mit r_α = Σ_P α(P) 1_{S_P}. Geprüft wird in dieser Reihenfolge: dim K_loc = Tot (k = 0), dim K/K_loc = r, dim X_in = j, w_P ≠ 0 an ≥ 6 Punkten, kein Nullwert, keine zusätzliche lokale Relation, genau eine Punktrelation (in Farbe 0), Direktheit, K4, f₁.

Für (9, 0, 3, I, 13) ist Tot = 2 und L₀ = 0. Für (10, 0, 2, I, 13) ist Tot = 5 und dim L₀ ≤ 1.

### 4.2 Lemma Fl

**[H] Lemma Fl.** Ein Inaktivmodell mit Relationsfarbe 0 bestehe die Prüfungen bis K4. Sei S = ∪_P S_P, und für jedes Inaktive i sei n_i ∈ A* die Form mit Kern ℓ_i = ⟨p_i, q_i⟩. Dann haben die Tensoren n_i⊗p_i ∈ A*⊗A, i ∈ S, mindestens den Rang 8 − dim L₀.

*Beweis.*
1. Sei ā_i ∈ X_in das Bild des Farbe-0-Koordinatenvektors von i. Betrachte Φ: ⊕_i ℓ_i → A⊗X_in, (u_i) ↦ Σ_i u_i⊗ā_i. Der Definitionsbereich hat die Dimension 2κ₀.
2. Das Bild enthält den Farbe-0-Teil B₀ = ⟨p_i⊗ā_i⟩. Wegen der lokalen Relationen hat jede Gruppe (0, P) den Rang |(0, P)| − dim L_{0,P}, und es gibt genau eine Punktrelation in Farbe 0. Also ist dim B₀ = κ₀ − dim L₀ − 1. K4 verlangt, dass die κ₀ Kreuzklassen q_i⊗ā_i modulo B_in^E ⊃ B₀ unabhängig sind. Also ist dim Bild Φ ≥ 2κ₀ − dim L₀ − 1 und dim ker Φ ≤ dim L₀ + 1.
3. Nach Lemma K (1) ist (r_α, 0) ∈ K für jedes α ∈ A*. Im Modell gilt das, weil K die drei r_α einer Basis enthält. Sei M = Σ_k a_k⊗α_k ∈ End(A). Dann ist Σ_k a_k⊗(r_{α_k}, 0) ∈ A⊗K. Seine Farbe-0-Komponente an i ist M p_i für i ∈ S und 0 sonst. Gilt n_i(M p_i) = 0 für alle i ∈ S, so liegt (u_i) mit u_i = M p_i (i ∈ S), u_i = 0 (i ∉ S) in ker Φ.
4. Die Zuordnung M ↦ (u_i) ist injektiv, weil die Punkte von S die Ebene A aufspannen: w_P ≠ 0 an ≥ 6 Punkten, und w_P ≠ 0 verlangt S_P ≠ ∅.
5. Also ist 9 − rank{n_i⊗p_i : i ∈ S} ≤ dim ker Φ ≤ dim L₀ + 1. ∎

**[H] Bemerkungen.**
- Alle n_i⊗p_i liegen in der Spurnull-Ebene (n_i(p_i) = 0), der Rang ist also höchstens 8. Bei L₀ = 0 heißt das: Die Fahnen von S spannen sl(A). Bei (8, 0, 3, I, 13) ist das die Bedingung aus OFZ §3.3.
- Es folgt |S| ≥ 8 − dim L₀. Bei (9, 0, 3, I, 13) liegen also mindestens acht der neun Inaktiven in S.
- Lemma Fl ist eine Folge von K4. Im Programm dient es nur zum Beschneiden. Ohne K4 (verfälschte Bedingung) wird es abgeschaltet.

### 4.3 Das Programm

**[N]** `src/enum_models.cpp` zählt alle Inaktivmodelle einer Zeile auf:
- **Geradenmengen:** Multimengen von κ₀ Typen, je ein Vertreter je GL₃(F₂)-Bahn. Vertreter ist das lexikographisch kleinste sortierte Bild. **[H]** Ein Präfix eines Vertreters ist selbst Vertreter: Ist g(P) kleiner als das Präfix P, so beginnt das sortierte Bild g(M) unter dem Präfix. Daher darf die Suche nicht kanonische Präfixe abschneiden.
- **Vorfilter auf Präfixen:** Die Farbe-0-Punkte können noch ≥ 6 Punkte erreichen; der Fahnenrang kann noch 8 − CAP erreichen (Lemma Fl mit S ⊆ alle Inaktiven, dim L₀ ≤ CAP).
- **Codes:** alle Teilräume in Zeilenstufenform je Gruppe, ohne Gewicht-1-Wort, mit Kapazität.
- **Mengen S_P:** ein Vertreter je Nebenklasse modulo L_{0,P}, die leere Menge eingeschlossen. Tiefensuche mit Schnitten nach „≥ 6 nichtleere S_P“ und Lemma Fl.
- **Prüfungen:** wie `kzero.py` und `ralpha.evaluate`, in derselben Reihenfolge.

Gezählt wird jedes Tripel (Vertreter, Codes, S) einmal. Modelle eines Vertreters mit nichttrivialem Stabilisator können zueinander äquivalent sein. Die Zahl ist also die einer festen, genau beschriebenen Menge, nicht die Zahl der Bahnen.

**[N] Gegenproben** (`run.sh`, Schritte 3 und 4):
1. **Bahnsummen:** Ohne Fahnenschnitt ist Σ 168/|Stab| über die Vertreter gleich der Zahl aller Multimengen mit ≥ 6 Farbe-0-Punkten, nach Inklusion–Exklusion: 326 592, 7 138 368, 85 158 864 für κ₀ = 6, 7, 8. Das prüft die Vollständigkeit der Bahnaufzählung.
2. **Verfälschte Bedingung (ohne K4):** Bei (6, 0, 3, I, 9) und (7, 0, 3, I, 11) gibt es dann 2 013 bzw. 136 914 Modelle, mit K4 keines.
3. **Fahnenschnitt ein/aus:** (8, 0, 3, I, 13) hat in beiden Fällen 48 334 Modelle.
4. **Zweite Umsetzung:** `src/exhaust_py.py` (Python, mit `ralpha.evaluate`, ohne Fahnenschnitt) zählt die Modelle jeder der 231 Geradenmengen aus der Stichprobe von OFZ (`models_9_0_3.txt`). `enum_models` gibt für alle 231 dieselbe Zahl (zusammen 37 504). Jede dieser Geradenmengen hat mindestens ein Modell, wie die Stichprobe sagt. Für zwei Geradenmengen von (10, 0, 2, I, 13) stimmen die Zahlen ebenfalls (1 und 3; nicht in `run.sh`).

### 4.4 (9, 0, 3, I, 13): vollständige Zahl

**[N]** 64 Teile, je unter 2 Minuten, vier Prozesse, etwa 11 Minuten Wandzeit (`ref/enum_9_0_3_parts.err`, Aufruf in `README.md`):

| Größe | Zahl |
|---|---:|
| Vertreter (nach den Vorfiltern) | 949 512 |
| Vertreter mit mindestens einem Modell | 947 282 |
| geprüfte Wahlen (Codes, S) bis evaluate | 228 301 283 |
| davon an K4 gescheitert | 99 210 030 |
| an „lokale Relation“, Direktheit, f₁ gescheitert | 996 096, 23 040, 34 260 |
| **Inaktivmodelle** | **128 037 857** |

Im Mittel hat eine Geradenmenge etwa 135 Modelle. Sie unterscheiden sich in den Codes L₁, L₂ (Tot = 2) und in den Mengen S_P.

### 4.5 (9, 0, 3, I, 13): Brent-Test auf einer Auswahl

**[N]** Auswahl: jeder 3000. Vertreter (317 Vertreter, 43 212 Modelle), davon jedes 150. Modell. Das sind 289 Modelle aus 289 verschiedenen Geradenmengen über die ganze Liste. Der Test ist `brent_n` aus OFZ mit dem Slot in Farbe 0 (Hilfssatz 1) an jedem der sieben Punkte, beiden Y-Lagen und allen Nullfarben:

| Modelle | Zeilen (Modell, Slot) | Instanzen | `sup` | `excl` | bestanden |
|---:|---:|---:|---:|---:|---:|
| 289 | 2 023 | 467 313 | 379 293 | 88 020 | **0** |

**[N] Verfälschte Bedingung:** Mit Ziel 3 statt 8 (jede zwanzigste Zeile, ein Y-Punkt) bestehen 134 Instanzen (`ref/brent_9_0_3_target3.txt`).

**[N] Laufzeit:** 165 s Wandzeit auf zwei Prozessen für 289 Modelle, also etwa 1,1 Kernsekunden je Modell. Für alle 128 037 857 Modelle sind das etwa 1,5·10⁸ Kernsekunden, rund **40 600 Kernstunden**. In Blöcken von 30 Minuten auf zwei Kernen wären das etwa 40 000 Blöcke.

**[V]** Ich vermute weiter, dass kein Modell den Test besteht. Zusammen mit OFZ §4 haben jetzt 520 Modelle aus zwei verschiedenen Ziehungen keine bestehende Instanz. Daraus folgt kein Ausschluss.

### 4.6 (10, 0, 2, I, 13)

**[N]** Vertreter nach den Vorfiltern (≥ 6 Farbe-0-Punkte, Fahnenrang der Präfixe ≥ 7): **25 204 969**. Die Zählung der Vertreter allein braucht etwa 160 s.

**[N]** Auswahl jedes 25 000. Vertreters (`ref/enum_10_0_2_sample.err`): 1 009 Vertreter, 31 394 965 Codewahlen, 189 835 653 Wahlen der S_P. **Kein Modell.** Fast alle Wahlen scheitern an dim K/K_loc = 2 (`rdim`). Die Bearbeitung kostete etwa 124 s, also etwa 0,12 Kernsekunden je Vertreter.

**[N] Schätzung:** Die vollständige Aufzählung braucht etwa 25,2·10⁶ · 0,12 s ≈ 3,1·10⁶ Kernsekunden, rund **860 Kernstunden**. Den Hauptteil macht die Aufzählung der Codes mit Tot = 5 aus, im Mittel etwa 31 000 je Vertreter.

**[N] Ein Versuch zur Beschleunigung** (`ALPHA0=1`): dim K/K_loc = 2 verlangt ein α₀ ≠ 0 mit r_{α₀} ∈ K_loc. Das Programm prüft das nach den vier Gruppen mit α₀(P) = 1. Das ist exakt (dieselben Zahlen auf sechs Geradenmengen), in dieser Form aber langsamer (418 s statt 283 s für dieselbe Auswahl), weil es sieben Läufe über die ersten Gruppen braucht. Die Codes bleiben der Engpass.

**[V]** Modelle sind hier selten: kein Modell in 1 009 zufällig verteilten Vertretern, und `kzero.py` brauchte gezielte Ziehungen (OFZ §3.3). Die Zahl der Vertreter mit Modell schätze ich auf höchstens einige 10⁴. Für den Brent-Test brauchte OFZ etwa 3 Kernsekunden je Modell (21 Slotlagen bei dim L₀ = 0).

### 4.7 Nebenbefund

**[N]** Die volle Aufzählung gibt bei (6, 0, 3, I, 9) und (7, 0, 3, I, 11) kein Modell. Das bestätigt rechnerisch die Ausschlüsse durch Lemma P (OFZ §3.2) im Inaktivmodell. (8, 0, 3, I, 13) hat genau 48 334 Modelle, eines je Vertreter (S_P ist dort die ganze Gruppe, wie OFZ §3.3 von Hand sagt).

### 4.8 Abbruch nach der Regel des Auftrags

- **(9, 0, 3, I, 13):** Es bleiben **128 037 857 Inaktivmodelle**. Davon sind 289 mit dem Brent-Test geprüft, keines besteht. Für den Rest: etwa 40 600 Kernstunden.
- **(10, 0, 2, I, 13):** Es bleiben **25 204 969 Vertreter**, deren Modelle noch aufzuzählen sind. Die genaue Modellzahl habe ich nicht. Aufzählung etwa 860 Kernstunden, danach der Brent-Test auf den gefundenen Modellen.

Das passt nicht in Rechenblöcke von 30 Minuten. Ich höre hier auf.

## 5. Genaue Stellen

- **Teil A:** Kein offener Punkt. Das Wörterbuch trägt im ersten Ansatz. Die Lücke zum x.3-Satz liegt ganz in X3-I §8 Punkt 3 (θ ≥ 2): Dort fehlt die Darstellung mit einem gemeinsamen Keil. Für H6 ist θ = 2 der nichtbinäre Zweig von ONB.
- **Teil B:** Die Hängestelle ist die Zahl der Modelle, nicht ein einzelnes Modell. Gebraucht würde:
  - eine Reduktion des Brent-Tests auf weniger Daten. Etwa hängt der Test nur über X_in, die Gruppenräume und die Werte x_i, y_i von den Codes ab, und viele der 135 Modelle je Geradenmenge könnten dieselben Räume geben. Das habe ich nicht untersucht;
  - oder ein Handargument. Lemma P hat bei (9, 0, 3, I, 13) Schlupf 1, und Lemma Fl verlangt |S| ≥ 8. Beides lässt wenig Spiel.
- **[H]** Für (10, 0, 2, I, 13) gilt: Jedes Modell hat L₁ ∩ L₂ ≠ 0.
  - Mit dim K/K_loc = 2 gibt es α₀ ≠ 0 mit (r_{α₀}, 0) ∈ K_loc. Das heißt r_{α₀} ∈ L₀ + (L₁ ∩ L₂).
  - Ist L₁ ∩ L₂ = 0, so liegt r_{α₀} in L₀, also in einer einzigen Farbe-0-Gruppe. An den anderen Punkten P mit α₀(P) = 1 ist dann S_P ∈ L_{0,P} und w_P = 0. Es bleiben höchstens 1 + 3 = 4 Punkte mit w_P ≠ 0, gegen Hilfssatz 2.
  - **[V]** Eine Aufzählung, die zuerst einen Vektor in L₁ ∩ L₂ wählt, wäre viel schneller. Programmiert habe ich sie nicht.

## 6. Grenzen

- **Teil A** ist eine Zuordnung über den gemeinsamen Rahmen. Sie hängt an (E1) bis (E5), insbesondere daran, dass der ganze Strang u = 0, ρ′ = 1 im Zweig θ ≥ 2 von ONB liegt.
- **Lemma Fl** ist ein Handbeweis. Er hängt an Lemma K (1) (OGL §7, nicht gegengelesen) und an Hilfssatz 2. Auf (8, 0, 3, I, 13) und den 231 Geradenmengen der Stichprobe ändert der Schnitt nichts (Gegenproben 3 und 4).
- **Die Zahlen** in §4.4 hängen an der Bahnaufzählung (Gegenprobe 1, nur bis κ₀ = 8 gegen eine geschlossene Formel) und an der Umsetzung der Prüfungen (Gegenprobe 4).
- **Stichproben** schließen nichts aus.

## 7. Reproduktion

**[N]** `sh run.sh` im Programmordner. Benötigt g++, python3 (nur Standardbibliothek, Aufruf mit `-I -B`), cmp, awk, sed, sort, uniq und sha256sum. Höchstens zwei Prozesse laufen gleichzeitig. Geschrieben wird nur in ein Verzeichnis von `mktemp -d`. Gelesen werden:
- aus `../opus-14-3-h6-fall-zwei/` das Register, die Stichprobe `ref/models_9_0_3.txt`, `src/tobrent.py` und `src/brent_n.cpp`;
- aus `../opus-14-3-h6-r-alpha/src/` `ralpha.py` und `common.py`.

Ablauf:
1. `SHA256SUMS`.
2. Teil A mit zwei Gegenproben.
3. Kleine Zeilen, Bahnsummen, ohne K4, Fahnenschnitt ein/aus.
4. Zweite Umsetzung auf den 231 Geradenmengen.
5. (9, 0, 3, I, 13): Zahl der Vertreter, zwei der 64 Teile, Summe der Referenzteile.
6. Brent-Test auf der Auswahl, verfälschtes Ziel.
7. (10, 0, 2, I, 13): Vertreter und Auswahl.

Die vollständige Zählung von (9, 0, 3, I, 13) ist nicht in `run.sh` (etwa 40 Kernminuten). Der Aufruf steht in `README.md`.

**[N]** Probelauf unter `sh` (dash): Rückgabecode 0, alle 21 Prüfungen bestanden, 640 s Wandzeit auf vier Kernen, höchstens zwei Prozesse von `run.sh` gleichzeitig.

## 8. Offenlegung und Verbrauch

- **Gelesen:**
  - `CLAUDE.md`, der Auftrag, `PROTOKOLL.md` (Anfang), `STATUS.md` und `LOG.md` (Ende);
  - OFZ ganz mit `kzero.py`, `tobrent.py`, `brent_n.cpp`, `run.sh`, `README.md`; aus ORA `ralpha.py` und `common.py`;
  - X3-I ganz, X3-II §1 und Teile von §2, X3-III Tafel, §1 (Anfang) und §7;
  - aus ONB §§1–3 und `sol.py`, aus OTZ, OT2, H6, OST, OGL die Rahmenstellen in (E1) bis (E4);
  - `versuche/README.md`, `versuche/V-OH6FZ-h6-fall-zwei.md`.
- **Projektgedächtnis:** nichts geschrieben. Eingeblendet wurde nichts.
- **Verbrauch:** keine Subagenten, keine Fremdmodelle.
- **Rechenzeit:** etwa 3 Kernstunden. Die vollständige Zählung (9, 0, 3, I, 13) etwa 40 Kernminuten in 64 Teilen. Ein erster Lauf mit ungleicher Aufteilung wurde abgebrochen und verworfen (etwa 1,3 Kernstunden). Dazu Brent-Auswahl (etwa 6 Kernminuten), Auswahlen zu (10, 0, 2, I, 13) (etwa 12 Kernminuten), Gegenproben und Probeläufe. Jeder Rechenblock lag unter 30 Minuten.

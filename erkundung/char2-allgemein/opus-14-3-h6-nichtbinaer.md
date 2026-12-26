Außerhalb der Stufen, ungeprüft, kein Status.

# H6 bei θ ≥ 2 im Profil 14.3: nichtbinärer Teil

Auftrag: `erkundung/char2-allgemein/auftrag-opus-14-3-h6-nichtbinaer.md`. Programme: Ordner `erkundung/char2-allgemein/opus-14-3-h6-nichtbinaer/`. Gescheiterte Ansätze: `versuche/V-OH6NB-h6-nichtbinaer.md`.

Kennzeichnung: **[H]** hergeleitet, **[Ü]** übernommen (mit Quelle), **[N]** nachgerechnet (mit Programm), **[V]** vermutet. Eingänge sind (IH₁₄) und die Berichte zu 14.3. R₂(14) ist kein Eingang.

Kurznamen der Quellen (alle unter `erkundung/char2-allgemein/`, außer FTZ):

- H6 = `chatgpt-14-3-h6.md` (Rahmen, Keilmodelle §7, gemeinsame binäre Normale)
- H5 = `chatgpt-14-3-h5.md` (Satz D, Neunerpreis, Register)
- A = `chatgpt-14-3-h5-nichtbinaer.md` (Punktdirektheit, C = D + z′D, Beziehungstypen J, Wachstumslemma, KMC, UC1, Kurztest)
- OGH5 = `opus-gegenlesung-h5-kette.md` (Gegenlesung von A bis D, P1 bis P8)
- OTZ = `opus-14-3-h6-theta-zwei.md` (Zeilengenerator `gen.py`, Varianten ρ = 0, 1, 2)
- OHR = `opus-14-3-h6-rest.md` (Lemma R, skalarer Filter, Hängestelle §4.4)
- FTZ = `erkundung/moonshots/claude/fable-theta-zwei.md` (Satz M)

## 1. Ergebnis

| Teil | Ergebnis | Art |
|---|---|---|
| Register (§3) | Für alle drei Tupel und alle Labeltypen gebaut: Labelmasken K, Referenzlagen, Raum der skalaren Keilmodelle, Masken S mit Koeffizientendimension n = dim S, erlaubte Schlüssel (p, q; d), Normalen N_b, Kapazität, Beziehungstypen J mit d und r_max, Bereich für k und h. Die Breiten β_c und w_c gehen nur über N_act und die Kapazität ein. Mit den Budgetzeilen ist das Register nicht verknüpft. | [H], [N] |
| P1 und P2 (§4) | **P1 gilt farbweise bei β_c − w_c ≤ 1, jetzt auch bei k = 4.** Ersetzt man die Gruppen durch die gesättigten Gruppen W′_{c,p} = {x : p⊗x ∈ B_c}, so gilt die Ausrichtung P2 von selbst. Dann bleibt nur die Zahl ρ′ der Punktrelationen. Jede Relation kostet Lücke ≥ 2, sofern die Keilausrichtung auch für die gesättigten Gruppen gilt. Daraus folgt κ₀ ≤ 12, 14, 15 für ρ′ = 0, 1, 2. | [H], [N]; [V] für die Ausrichtung der gesättigten Gruppen und für mehrere Relationen in einer Farbe |
| Werkzeuge (§5) | KMC-Kurztest für alle n, UC1 für n = 1. Beide Tests werden mit allen erlaubten Schlüsseln geführt. Das ist zugleich die stärkste Form, die eine Schlüsselauswahl liefern kann (§5.3). | [Ü], [H], [N] |
| u = 0 | **Alle Masken mit n ≥ 3 fallen**, auch ohne Kapazitätsfilter, dazu 39 (ohne Filter 129) mit n = 2. **126 Masken mit n = 1 und 465 mit n = 2 bleiben.** | [N] |
| u = 1, u = 2 | Masken mit großem n fallen zum Teil. n = 1 fällt bei θ ≥ 3 zum Teil unter UC1. In jedem Labeltyp bleiben Masken. | [N] |
| Gesamturteil | **Kein Tupel und kein Labeltyp ist ausgeschlossen.** Das Restregister steht in §6, die genaue Stelle in §6.2, die Hängestelle in §7. | [H], [N] |

Der nichtbinäre Teil von H6 bei θ ≥ 2 bleibt offen. Neu ist ein Register auf Maskenebene. Darin sind die Lagen mit u = 0 und n ≥ 3 ausgeschlossen. Außerdem zeige ich, warum KMC und UC1 bei n = 1 nichts mehr leisten: Bei jeder überlebenden Maske hat Δ volle Dimension sechs, oder ein kleines U_C erfüllt UC1 (§6.2).

## 2. Rahmen und Eingänge

**[Ü]** (H6 §1.) r = 69, A = F₂³, X = F₂¹⁴, β = 25, dim V = 27, D = V/B ≅ F₂², π′ = 2, labels 1, 2, 3 = 1 + 2. Tupel (u, dΩ, qΩ) = (0,1,1), (1,1,1), (2,1,1) mit |Ω| = 17, 18, 19. Es gibt 2 − u Y-Referenzen und u Ω-Referenzen. ℰ: X → A_F ⊗ M mit F = F₂(z), dim_F M = 4 und k_H ≥ 12 − u. Daraus folgt k = dim ker ℰ ≤ 2 + u.

**[Ü]** (H6 §7, OHR §4.) Das skalare Keilmodell hat Werte w_c(d) ∈ A* ≅ Λ²A für d = 1, 2, linear in d. Es gilt w_c(d) = 0 für d ∈ K_c und Σ_c w_c(d) = 0. Ein Y-Keil verschwindet an seinem Punkt in jeder sichtbaren Farbe. Ein Ω-Keil hat die Form ℓ_c ∧ N_b und verschwindet daher an ℓ_c, mit ℓ = (p, q, p + q). Ist die gemeinsame binäre Normale vorhanden (alle Nichtnullwerte gleich), so ist ℰ binär. Diesen Fall schließt der binäre Teil aus (OHR §3, Lemma R).

**[Ü]** (A §3, §4, gegengelesen in OGH5 (a).) C = D + z′D mit z′ = ε₁/ε₀ transzendent (P3), n = dim₂ D. Die Beziehungstypen J ⊂ F₂^{2n} haben die Anzahlen 1, 7, 225 für n = 1, 2, 3. Es gilt d = 2n − dim J und r_max = n − dim J. Dazu kommen KMC mit v ≥ 4 − r_max und dim U_C = 14 − k − 3v, der Kurztest 3 dim V_vis − 14 + k + 3(4 − r_max) ≤ dim Δ und UC1: A ⊗ f(U_C) ⊂ U_C + Δ_f für jedes f ∈ A* ∖ 0. Keine dieser Aussagen benutzt β = 24. Sie gelten daher wörtlich in H6. **[H]** Der Grund: Sie stützen sich nur auf KM, die Keilformeln und die Zerlegung ℰ(x) = p⊗ν_b + ε₀N_b.

## 3. Register

### 3.1 Labeltypen

**[Ü]** (OTZ, `gen.py`.) Ein Labeltyp ist ein Tripel K = (K₀, K₁, K₂) von Teilräumen von D mit K₀ ∩ K₁ ∩ K₂ = 0. Es gilt δ_c = 2 − dim K_c und θ = Σδ_c − 2 ≥ 2. Jedes Label a hat einen Träger {c : a ∉ K_c} mit mindestens zwei Farben. Ein Y-Label (a = 1, …, 2 − u) hat genau zwei Farben im Träger; die dritte ist seine Nullfarbe.

**[N]** (`src/sol.py`.) Anzahl der Typen bei geordneten Farben:

| u | θ = 2 | θ = 3 | θ = 4 |
|---|---|---|---|
| 0 | 9 | – | – |
| 1 | 18 | 3 | – |
| 2 | 21 | 9 | 1 |

### 3.2 Referenzen und Normierung

**[H]** GL₃(F₂) wirkt transitiv auf Punkte und auf geordnete Paare verschiedener Punkte. Daher genügen folgende Lagen:

- u = 0: Y mit Label 1 am Punkt 1, Y mit Label 2 am Punkt 1 oder 2 (gleicher oder verschiedener Punkt).
- u = 1: Y mit Label 1 am Punkt 1, Ω-Referenz mit Label 2 an allen 42 geordneten Paaren (q₀, q₁).
- u = 2: Ω-Referenz mit Label 1 an (1, 2), Ω-Referenz mit Label 2 an allen 42 Paaren (r₀, r₁).

Die Normierung ist nicht vollständig. Die Zählungen unten zählen deshalb Lagen, nicht Bahnen.

### 3.3 Skalare Keilmodelle und Masken

**[H]** Schreibe den gewichteten Keil nach der gemeinsamen Skalierung als W_c(d) = ε_c Σ_k w^{(k)}_c(d) ⊗ γ_k, mit einer binären Basis γ₁, …, γ_n von D_coef. Jedes w^{(k)} erfüllt die linearen Bedingungen aus §2. Es liegt also im Lösungsraum Sol (18 Bits: w_c(d) ∈ A* für c = 0, 1, 2 und d = 1, 2). Die w^{(k)} sind linear unabhängig, weil die γ_k es sind und W den Koeffizientenraum D erzeugt. Ihr Spann S ⊂ Sol hat also die Dimension n. Eine **Maske** ist ein solches S ≠ 0, dessen Nichtnullwerte nicht alle dieselbe Normale haben.

**[N]** dim Sol je Lage: u = 0: 4. u = 1: 2 oder 3 bei θ = 2, 5 bei θ = 3. u = 2: 1 oder 2 bei θ = 2, 3 oder 4 bei θ = 3, 6 bei θ = 4.

### 3.4 Schlüssel, Normalen, Kapazität

**[H]** Ein Schlüssel (p, q; d) mit p ≠ q ist für S erlaubt, wenn w_c(d)·ℓ_c = 0 für alle w ∈ S und alle c gilt. Dann ist w_c(d) = ℓ_c × N_b mit eindeutigem N_b ∈ A, denn das Kreuzprodukt mit zwei verschiedenen Punkten p, q bestimmt N_b. Die erlaubten Labels an einer linken Matrix (p, q) bilden einen Teilraum von D. Höchstens zwei davon sind unabhängig.

**[H]** Kapazität: cap(S) = Σ_{(p,q)} min(2, dim der erlaubten Labels an (p, q)). Die tatsächlichen aktiven Ω-Schlüssel sind höchstens zwei je linke Matrix und haben unabhängige Defektbits. Also gilt cap(S) ≥ N_act.

**[H]** (Aus §4.) N_act ≥ |Ω| − 15, falls ρ′ ≤ 2. Das Programm filtert mit cap(S) ≥ |Ω| − 15. Zur Kontrolle läuft es auch ganz ohne Filter (`ref/kmc.free.txt`).

### 3.5 Koeffiziententypen, h und k

**[Ü]** (A §3.) Zu n gehören die Typen J mit d = 2n − dim J und r_max = n − dim J. **[N]** Anzahlen 1, 7, 225 für n = 1, 2, 3 (`src/jcount.py`).

**[H]** k ∈ {0, …, 2 + u}. Es gilt h = dim N = dim C₀ + v mit v = dim(N/C₀) ≥ 4 − r_max (A §4). Bei n = 1 ist C₀ = C mit d = 2, also h = 2 + v. In den überlebenden Fällen ist v = 3 oder 4, also h = 5 oder 6 (§6.2).

### 3.6 Breiten β und w

**[H]** KMC und UC1 sehen β_c und w_c nicht. Die Breiten gehen nur über N_act ein, also über κ₀ und ρ′. Außerdem bestimmen sie, ob P1 in einer Farbe gilt (§4). Ich habe das Maskenregister **nicht** mit den Budgetzeilen von `gen.py` (β_c, w_c, t_c, Lücken) verknüpft. Für die hier angewandten Werkzeuge hätte das nur den Kapazitätsfilter verschärft. Bei u = 0 hängt das Ergebnis nicht von ihm ab (§6.1).

### 3.7 Größe des Registers

**[N]** (`src/kmcrun.py`, Filter |Ω| − 15.) Masken nach Tupel, θ und n:

| u | θ | n = 1 | n = 2 | n = 3 | n = 4 | n = 5 |
|---|---|---|---|---|---|---|
| 0 | 2 | 126 | 504 | 117 | – | – |
| 1 | 2 | 1404 | 2772 | 378 | – | – |
| 1 | 3 | 2988 | 14832 | 7380 | 504 | – |
| 2 | 2 | 612 | 468 | – | – | – |
| 2 | 3 | 3348 | 9360 | 3864 | 255 | – |
| 2 | 4 | 2340 | 18564 | 16880 | 2926 | 85 |

## 4. P1 und P2

### 4.1 Punktdirektheit bei k ≤ 4

**[Ü]** (A §2, OGH5 (a).) Sei Σ_p p⊗w_p = 0 eine reine Punktrelation in Farbe c, mit w_p in der Gruppe am Punkt p. Je Rechtskoordinate ist das eine affine Karte p ↦ d + Jp. Bei Ausrichtung gilt ℰ(w_p) = p⊗α, mit demselben α für alle sieben Punkte.

- α ≠ 0: Sechs der sieben Tensoren sind unabhängig, ihre Rechten spannen höchstens vier Dimensionen. Also β_c − w_c ≥ 2.
- α = 0, k ≤ 3: Alle w_p liegen in K. Nach f₁ ≤ 1 sind die Nichtnullwerte paarweise verschieden. Es folgt β_c − w_c ≥ 2.

**[H] und [N]** (`src/p1k4.py`.) **Der Fall α = 0 gilt auch bei k = 4**, das in H6 bei u = 2 vorkommt. Eine affine Karte mit paarweise verschiedenen Nichtnullwerten hat Rang J = 3 (Rang ≤ 2 wiederholt Werte). Ihre Punkttensoren p⊗(Jp + d) haben eine einzige Relation, die Gesamtsumme: Σ_p p⊗p = 0 und Σ_p p = 0. Es gibt zwei Fälle:

- d ∉ J(A): sechs unabhängige Tensoren, Rechte vom Rang 4.
- d ∈ J(A): Rang 5, Rechte vom Rang 3.

Das Programm durchläuft alle 40 320 solchen Karten nach F₂⁴ (J und d frei). Der kleinste Überschuss Tensorrang minus Rechtsrang ist 2.

**[H]** Folgerung: In jeder Farbe mit β_c − w_c ≤ 1 sind die Punktgruppen direkt, für alle k ≤ 2 + u.

### 4.2 Gesättigte Gruppen statt Ausrichtung

**[H]** Setze W′_{c,p} = {x ∈ X : p⊗x ∈ B_c}. Dann gilt P2 in der Form „p⊗x ∈ B_c ⇒ x ∈ W′_{c,p}“ nach Definition. Ihr Rechtsspann ist W_c. Denn jedes x mit p⊗x ∈ B_c liegt im Rechtsspann von B_c, und die alten Gruppen liegen in den neuen. Setze ρ′_c = Σ_p dim W′_{c,p} − β_c, die Zahl der unabhängigen Punktrelationen der gesättigten Gruppen.

**[V]** Die Rechnung in §4.1 braucht ℰ(x) = p⊗α_x für x in der Gruppe am Punkt p. Ich nehme an, dass das für jedes x mit p⊗x ∈ B_c gilt, also auch für die gesättigten Gruppen. Die Herleitung in A habe ich daraufhin nicht nachgeprüft.

**[H]** Unter dieser Annahme gilt mit §4.1: ρ′_c > 0 erzwingt β_c − w_c ≥ 2. In einer Farbe mit Lücke ≤ 1 ist also ρ′_c = 0. Dort sind gesättigte und gewählte Gruppen gleich, und P1 und P2 gelten beide, auch bei k = 3, 4.

**[V]** Mehrere Relationen in einer Farbe kosten β_c − w_c ≥ 2ρ′_c. Für Relationen mit injektivem α-Teil folgt das aus 6ρ gegen 4ρ. Gemischte Relationen mit Kernanteil habe ich nicht zu Ende gerechnet. Mit Σ_c ⌊(β_c − w_c)/2⌋ ≤ 2 auf allen Zeilen (OTZ, [N] dort) gäbe das ρ′ ≤ 2.

### 4.3 Folge für die Länge

**[Ü]** (OTZ, H6 §2.) Satz D mit Griesmer, Mindestgewicht 9, Relationscode der Dimension ≥ κ₀ − (11 + ρ′).

**[H]** g(k, 9) = 9, 14, 17, 19 gibt κ₀ ≤ 12, 14, 15 für ρ′ = 0, 1, 2. Also gilt N_act ≥ |Ω| − 12, |Ω| − 14, |Ω| − 15.

**[H]** Lesart: P1 ist keine Registervoraussetzung mehr, sondern ein Zählparameter ρ′. Was die H5-Kette an P1 bindet (Sättigung S*, Slotcode, (D2), (D3), OGH5 P1/P2), lässt sich farbweise in Farben mit Lücke ≤ 1 übernehmen. In Farben mit Lücke ≥ 2 braucht es eine Fassung mit ρ′_c Relationen. Diese Fassung habe ich nicht hergeleitet.

## 5. Werkzeuge

### 5.1 KMC-Kurztest, alle n

**[Ü]** (A §5.) Eine Maske besteht, wenn es J, k ∈ [0, 2 + u] und v gibt mit 3 dim(V_vis/J) − 14 + k + 3(4 − r_max) ≤ dim(Δ/(A⊗J)).

**[H]** Ohne J gilt dim(V_vis/J) ≥ dim V_vis − dim J und dim(Δ/A⊗J) ≤ dim Δ. Für k ≥ 0 wird die linke Seite also mindestens 3 dim V_vis − 3n − 2. Ist diese Zahl größer als dim Δ, fällt die Maske ohne Aufzählung der J (Ausgabe `free`). Für n ≤ 3 werden sonst alle J aufgezählt. Für n ≥ 4 gilt eine Maske, die diese Schranke besteht, als überlebend (`free-pass`, keine Aufzählung).

**[H]** V_vis enthält hier nur die Y-Keilscheiben und die gemischten Terme f(ε₀N_b) + g(ε₁N_b) mit f(p) = g(q) der u Ω-Referenzen. Das ist ein Teil des V_vis von A. Der Test wird dadurch schwächer, bleibt aber gültig.

### 5.2 UC1 bei n = 1

**[Ü]** (A §4.1.) C₀ ⊇ V_vis, U_C ⊂ A⊗C₀ mit dim U_C = 14 − k − 3v, dazu U_C + (Δ ∩ A⊗C₀) = A⊗C₀ und UC1 für alle sieben f.

**[N]** (`src/uc1.py`.) Aufgezählt werden alle C₀, k ∈ [0, 2 + u], v ∈ {3, 4, 5} und alle Teilräume U_C. Die F-Rang-Bedingung bei v = 3 trägt keinen Ausschluss (`run.sh` vergleicht mit `--no-frank`).

### 5.3 Warum eine Schlüsselauswahl nicht mehr gibt

**[H]** Δ und jedes Δ_f wachsen mit der Menge der aktiven Schlüssel. Jede tatsächliche Auswahl ist eine Teilmenge der erlaubten Schlüssel. An einer linken Matrix bilden die erlaubten Labels einen Teilraum, und N_b ist linear in d. Zwei unabhängige erlaubte Labels erzeugen also schon dasselbe Δ wie alle. Bei n = 1 ist V_vis = C schon aus den Referenzen, in allen 10 818 Masken mit n = 1 (A §4; [N] einmalig mit `src/kmc.py`, nicht Teil von `run.sh`). Daher ist der Test mit allen erlaubten Schlüsseln bei n = 1 genau so stark wie der stärkste Auswahltest.

**[H]** Bei n ≥ 2 kann eine Auswahl mehr leisten, weil V_vis um die gemischten Terme der aktiven Schlüssel wächst. Diese Verschärfung habe ich nicht gerechnet (§7).

## 6. Ergebnis je Lage

### 6.1 Zählung

**[N]** (`ref/kmc.txt`, `ref/uc1.txt`.) Ü = übrig, A = ausgeschlossen. Spalte n = 1: übrig nach KMC, danach übrig nach UC1.

| u | θ | n = 1 (KMC → UC1) | n = 2 | n = 3 | n = 4 | n = 5 |
|---|---|---|---|---|---|---|
| 0 | 2 | 126 → 126 | Ü 465, A 39 | A 117 | – | – |
| 1 | 2 | 1404 → 1404 | Ü 2394, A 378 | A 378 | – | – |
| 1 | 3 | 2988 → 2484 | Ü 13086, A 1746 | Ü 1836, A 5544 | Ü 126, A 378 | – |
| 2 | 2 | 612 → 612 | Ü 468 | – | – | – |
| 2 | 3 | 3348 → 2292 | Ü 7830, A 1530 | Ü 549, A 3315 | A 255 | – |
| 2 | 4 | 2340 → 1988 | Ü 18054, A 510 | Ü 9655, A 7225 | Ü 2331, A 595 | Ü 85 |

**[N]** Ohne Kapazitätsfilter (`ref/kmc.free.txt`) bleiben bei u = 0 dieselben 126 und 465 Masken übrig. Alle Masken mit n ≥ 3 fallen weiterhin (270 mit n = 3, 18 mit n = 4). **Der Ausschluss von u = 0, n ≥ 3 hängt also nicht an ρ′ und nicht an der Vermutung aus §4.2.** Bei u = 1, 2 bleiben ohne Filter mehr Masken übrig, etwa 14 382 statt 13 086 bei u = 1, θ = 3, n = 2. Dort ist die Zählung mit Filter bedingt durch die [V] aus §4.2.

**[N]** Je Labeltyp (Spalte delta in `ref/kmc.txt`) bleibt in jeder Zeile der Tabelle mindestens eine Maske mit n = 1. **Kein Labeltyp und kein Tupel fällt.**

### 6.2 Genaue Stelle

**[N]** (`ref/uc1.txt`, Zeilen `pattern`.) Alle überlebenden Masken mit n = 1 bestehen mit C₀ = C, d = 2, also A⊗C = F₂⁶. Die bestehenden Muster (k, v, dim U_C) sind:

- u = 0: (0,3,5), (0,4,2), (1,3,4), (1,4,1), (2,3,3), (2,4,0), jedes bei allen 126 Masken.
- u = 1: dazu (3,3,2).
- u = 2: dazu (3,3,2) und (4,3,1).

**[H]** Das Muster (2, 4, 0) hat U_C = 0. Dann ist UC1 leer, und die Summenbedingung verlangt nur dim Δ = 6. Bei u = 0 ist das die Lage k = 2 = 2 + u, h = 6, dim U = 12 = 3·4. Darin projiziert U isomorph auf A⊗(N/C). Bei jeder Maske mit dim Δ = 6 kann das Paar KMC und UC1 daher nichts ausschließen.

**[N]** Zeugen je Klasse (erste überlebende Maske in Aufzählungsreihenfolge, `witness`-Zeilen in `ref/kmc.txt`), zum Beispiel:

- u = 0, δ = (0,2,2), n = 1: K = (D, 0, 0), beide Y am Punkt 1, w = ((0,0), (4,2), (4,2)), 18 Schlüssel, cap 18, dim V_vis = 2, dim Δ = 6.
- u = 0, δ = (1,1,2), n = 2: K = (⟨1⟩, ⟨2⟩, 0), beide Y am Punkt 1, S = ⟨((0,0),(2,0),(2,0)), ((0,2),(4,0),(4,2))⟩, 6 Schlüssel, cap 6, dim V_vis = 4, dim Δ = 4.
- u = 2, θ = 4, n = 5: K = (0, 0, 0), Ω-Referenzen an (1,2) und (1,2), 8 Schlüssel, cap 7, dim V_vis = 8, dim Δ = 10.

Die Werte w_c(d) sind als Zahlen 0 bis 7 geschrieben, Bit j ist Koordinate j von A*.

## 7. Hängestelle und Abbruch

Drei Ansätze je Lage, nach der Abbruchregel:

1. **Maskenregister mit Kapazität und KMC-Kurztest** (§3, §5.1). Ergebnis: Bei u = 0 fallen alle n ≥ 3, sonst nur Teile.
2. **UC1 bei n = 1** (§5.2). Ergebnis: Teilausschlüsse bei θ ≥ 3, kein Ausschluss bei θ = 2.
3. **P1 und P2 klären und die Länge über ρ′ schärfen** (§4). Ergebnis: Die Schwelle |Ω| − 12 bei ρ′ = 0 schärft die Kapazität. Die Kapazität ist aber nirgends die bindende Bedingung für die n = 1-Masken: Sie haben cap ≥ 12.

**Hängestelle [H].** Bei n = 1 sind KMC und UC1 nach §5.3 ausgeschöpft. Die überlebenden Masken haben dim Δ = 6 oder lassen ein kleines U_C mit UC1 zu, bis hin zu U_C = 0 (§6.2). Ein Ausschluss braucht einen Eingang, der nicht monoton in den Schlüsseln ist. In H5 waren das Eichung (B), Sättigung S* (C) und Slotcode mit Farbpreis (D). Diese Schritte brauchen die Budgetzeilen β_c, w_c, t_c, P1/P2 je Farbe und |Ω|. Das passt zu Satz M (FTZ): Ein Ausschluss muss die Länge benutzen.

**Wiedereinstieg [V]:**

- Die überlebenden n = 1-Masken mit den Budgetzeilen von `gen.py` verknüpfen. Farben mit Lücke ≤ 1 tragen nach §4.2 P1 und P2. Dort lässt sich Sättigung S* mit β − m = 11 und κ₀ ≤ 12 + ρ′ ansetzen.
- Dots Einzelgruppenpreis (`chatgpt-14-3-h4-rest.md` §2, nicht gegengelesen) auf die Lage u = 0 mit gleichem Y-Punkt anwenden. Dort lässt der skalare Filter keine Einzelslots zu (OHR §4).
- Für n ≥ 2 V_vis aus den gemischten Termen der aktiven Schlüssel aufbauen (§5.3). Das ist ein nicht monotoner Auswahltest.
- Die Vermutung aus §4.2 (β_c − w_c ≥ 2ρ′_c) prüfen, mit einer Rechnung über die Relationenräume.

Dots Transporter-Bericht und Antigravitys Zweifarbenlemmas habe ich nicht angewandt. Sie setzen eine Lage nach Sättigung voraus, die hier fehlt.

## 8. Reproduktion

**[N]** `sh run.sh` im Ordner `opus-14-3-h6-nichtbinaer/` endete mit Rückgabewert 0 nach 247 s Wandzeit auf zwei Kernen (`taskset -c 0,1`). Es braucht nur Python 3 mit der Standardbibliothek. Kein pip-Aufruf, `PIP_TARGET` und `PYTHONPATH` sind gelöscht, Python läuft mit `-I`. Geprüft werden:

- Anzahlen der Beziehungstypen 1, 7, 225 und Punktdirektheit bei k = 4;
- `kmc.txt`, `kmc.free.txt`, `uc1.txt` byteweise gegen `ref/`;
- u = 0 unabhängig vom Kapazitätsfilter; F-Rang ohne Wirkung.

Absichtlich verfälschte Gegenproben, die `run.sh` erkennen muss:

- (a) „UC1 schließt mit Δ statt Δ_f dasselbe aus.“ Erkannt: 1912 gegen 0 Ausschlüsse.
- (b) „Masken mit gemeinsamer Normale fallen schon am KMC-Kurztest.“ Erkannt: 771 gegen 591 Überlebende bei u = 0.
- (c) Eine Referenz, in der alle Überlebenden als ausgeschlossen markiert sind. Erkannt: Sie weicht von der Rechnung ab.

Die SHA-256-Werte der Referenzen stehen in der README des Ordners. Der Prüfer vergleicht seine Ausgabe selbst mit `ref/`.

## 9. Offenlegung und Verbrauch

- Gelesen: `CLAUDE.md`, `PROTOKOLL.md` (Anfang), das Ende von `STATUS.md` und `LOG.md`, der Auftrag, `versuche/V-OH6R-h6-rest-nichtbinaer.md`, `versuche/V-OH6TZ-h6-theta-zwei.md`, `versuche/V-OH6UG-h6-ungesaettigt.md` sowie die Berichte H6, H5, A, OGH5, OTZ, OHR, `chatgpt-14-3-h5-saettigung.md` (Anfang), `chatgpt-14-3-h4-rest.md` (Anfang), FTZ (Anfang), `opus-theta-zwei-allgemein.md` (Anfang). Dazu die Programme `opus-14-3-h6-rest/src/gen.py`, `chatgpt-14-3-h6/keil_obstruction.py` und `chatgpt-14-3-h5/uone.py`. Den Transporter-Bericht, `antigravity-saettigungsstarre.md` und dessen Gegenlesung habe ich nicht gelesen.
- Kein Fremdmodell, keine Subagenten, nichts ins Projektgedächtnis.
- Die Programme sind neu geschrieben. Übernommen sind nur die Typlogik aus `gen.py` und die Formeln aus A.
- Rechenzeit: alle Läufe einzeln unter 30 Minuten, der längste etwa zwei Minuten.

Außerhalb der Stufen, ungeprüft, kein Status.

# Claude Code: Hesse-Prüfstein für quadratische Pakete

Auftrag: `erkundung/steigung-fuenf/auftrag-claudecode-hesse-pruefstein.md`. Programm: `erkundung/steigung-fuenf/claudecode-hesse-pruefstein.py` (Python 3, exakte Arithmetik über F_p, Laufzeit 27 s).

Gelesen: `CLAUDE.md`, der Auftrag und die Leseliste (FC §1, §4, §5; VQ §1, §2.1; Lift-Kernlemma §2.1, §2.2; Moonshot I §1; Kopf von `claudecode-paketmessung.py` für den Stil). Sonst habe ich nur die Dateinamen in `erkundung/steigung-fuenf/` und in `versuche/` aufgelistet, ohne Inhalte zu lesen, und die letzten drei Commit-Betreffe gesehen. Aus dem Projektgedächtnis wurde nichts eingeblendet.

**Ergebnis vorweg.** gerechnet (Programm): Auf der Hesse-Konfiguration gibt es über F₇, F₁₃ und F₄₃ lokale Blockdaten, die alle Gleichungen aus FC §5, Punkt 2, die Blocktreue (direkte Blocksumme), mindestens drei aktive Punkte je Gerade (sogar fünf) und die Unabhängigkeit der zwölf Klassen [c_ω⊗q_ω] modulo V_I erfüllen. Dafür muss dim W ≥ 14 sein. Für k = 2 bis 6 gibt es aus Dimensionsgründen keine solche Lösung. Die universelle Lösung (dim W_I = 20) hat b_I = 30, σ_a = 0, σ_c = 0 (im lokalen Modell, siehe §1.6), σ_b = 18, ε = 18. Die Gegenprobe über F₁₃ scheitert in allen sechs Fällen. Über F₇ besteht sie in drei von sechs Fällen, weil zwölf Zufallsgeraden in der Ebene über F₇ viele Drei- und Vierfachpunkte haben.

## 1. Modellierung

### 1.1 Körper und Geraden

**gerechnet (Programm)** — Körper F₇ (ω = 2) und F₁₃ (ω = 3), beide mit dritten Einheitswurzeln und Charakteristik ≠ 3. Zur Kartenkontrolle zusätzlich F₄₃ (siehe 1.6). F₁ = x³ + y³ + z³, F₂ = xyz. Die vier Dreiecke sind T₀ = F₂, also (α₀, β₀) = (0, 1), und T_j = F₁ − 3ω^j F₂, also (α_j, β_j) = (1, −3ω^j) für j = 1, 2, 3 (im Programm j − 1 als Exponent). Das Programm sucht die drei Geraden jedes T_k als die Geraden, auf denen T_k in allen F_p-Punkten verschwindet. Es kontrolliert, dass das Produkt der drei Linearformen T_k bis auf einen Skalar ist. Über F₇ sind die Normalen x, y, z; (1,1,1), (1,2,4), (1,4,2); (1,1,2), (1,2,1), (1,4,4); (1,1,4), (1,2,2), (1,4,1).

**gerechnet (Programm)** — Die 66 paarweisen Schnitte fallen in 21 Punkte zusammen: neun Punkte auf je vier Geraden (die Wendepunkte, je eine Gerade aus jedem Dreieck) und zwölf Punkte auf je zwei Geraden (die Ecken, beide Geraden aus demselben Dreieck). Jede Gerade trägt drei Wendepunkte und zwei Ecken, zusammen 60 Inzidenzen. Das gilt in allen drei Körpern.

### 1.2 Blockpunkte, a_ω und ν_{ω,P}

**gerechnet (Programm)** — Jeder Blockpunkt P bekommt einen festen Vertreter p ∈ F³ (erste von null verschiedene Koordinate 1). Dieser Vertreter gilt für alle Geraden durch P. Das ist nötig, weil die Blockgleichungen Vektoren verschiedener Geraden im selben Block X_P = P⊗W_P addieren. a_ω ist ein zufälliger Punkt auf L_ω, der kein Blockpunkt ist (generische Scherung wie in (P5)), mit zufälligem Skalar. ν_{ω,P} ist definiert durch p × a_ω = ν_{ω,P}·n_ω, mit n_ω dem Normalenvektor von L_ω. Das ist P∧a_ω = ν_{ω,P}·ℒ_ω aus FC (X3) mit dem Erzeuger ℒ_ω, der n_ω entspricht. Weil a_ω kein Blockpunkt ist, ist ν_{ω,P} ≠ 0 (im Programm geprüft).

**gerechnet (Programm)** — Ein anderer Vertreter p → t·p skaliert ν_{ω,P} mit t und ζ_{ω,P} mit 1/t. Die Gleichungen unten ändern sich dabei nicht. Ein anderer Skalar von a_ω oder von ℒ_ω skaliert ν_{ω,·} mit einer Konstanten je Gerade. Das wirkt wie eine Umskalierung von κ_ω.

### 1.3 Relationsraum

**gerechnet (Programm)** — (ρ¹_ω, ρ²_ω) = κ_ω·(α_k, β_k) für ω im Dreieck k. Zwei Wahlen: κ_ω zufällig aus F_p^× (Hauptfall) und κ_ω = 1 (Alternative, siehe 1.7).

### 1.4 Unbekannte und Gleichungen

**gerechnet (Programm)** — Unbekannte: ζ_{ω,P} ∈ W = F^k für jede der 60 Inzidenzen. (z_ω)_P = p⊗ζ_{ω,P}, z_ω = Σ_P p⊗ζ_{ω,P}. Gleichungen nach FC §5, Punkt 2:

- (E1) blockweise, für jeden der 21 Punkte P und j = 1, 2: Σ_{ω∋P} ρ^j_ω ν_{ω,P} ζ_{ω,P} = 0. Das ist Σ_ω ρ_ω λ°_ω = 0 im Block X_P, mit λ°_ω = Σ_P ν_{ω,P}·(z_ω)_P aus FC (X3).
- (E2) je Gerade: Σ_P ν_{ω,P} ζ_{ω,P} = 0. Das ist gleichwertig damit, dass z_ω = a_ω⊗q_ω reiner Tensor mit linkem Faktor a_ω ist. Das Programm bestimmt q_ω aus z_ω und prüft z_ω = a_ω⊗q_ω.

Alle Koeffizienten sind Skalare. Der Lösungsraum ist daher S⊗W, wobei S der Lösungsraum für k = 1 ist (60 Unbekannte, 54 Gleichungen). Eine Lösung mit dim W = k ist Z = Sᵀ·C mit einer Koeffizientenmatrix C der Größe dim S × k. C zufällig gibt die Zufallslösungen. C = Einheitsmatrix gibt die universelle Lösung mit k = dim S.

### 1.5 Geprüfte Bedingungen

**gerechnet (Programm)** — Für jede Lösung:

- aktive Punkte je Gerade (ζ_{ω,P} ≠ 0), Bedingung ≥ 3;
- d_P = dim span{ζ_{ω,P} : ω ∋ P}, b_I = Σ_P d_P (Spalte b_sum);
- Blocktreue: Die Blocksumme Σ_P p⊗D_P in A⊗W muss direkt sein, also dim = b_I (Spalte b_span, Kennzahl direct). Im echten Rahmen sind die Blöcke Eigenräume verschiedener Charaktere, also unabhängig. Darin lese ich die Blocktreue im lokalen Modell. Die Gleichungen (E1) sind schon blockweise gestellt;
- dim W_I = dim span aller ζ (Spalte w);
- exakte Quotientenbedingung nach FC §5, Punkt 3: Rang der zwölf Klassen [x_ω⊗q_ω] in (A⊗W)/V_I (Spalte theta, Bedingung 12). x_ω ist ein Blockpunkt auf L_ω. Modulo V_I ist x_ω⊗q_ω ein Vielfaches von b_ω⊗q_ω und von c_ω⊗q_ω, weil a_ω⊗q_ω = z_ω ∈ V_I ist. Die Wahl von x_ω spielt also keine Rolle;
- r_I: Dimension der Relationen der zwölf λ°_ω in A⊗W (r_span) und blockweise (r_blk). Verlangt ist r_I = 2, sonst wäre R_I größer als vorgegeben;
- ok = (≥ 3 aktive Punkte je Gerade) und (theta = 12) und (direkt) und (kein q_ω = 0).

### 1.6 Schlupfgrößen und Karte

**gerechnet (Programm)** — Die Größen σ_a, σ_c, σ_b aus FC §1 brauchen eine Karte g und V∞ = ker π_g. Lokal ist nur V_I bekannt. Ich setze daher V := V_I, also V∞ := V_I ∩ ker π_g und HW_I = ker g ⊗ W_I, und rechne

- σ_a = dim(V_I ∩ V∞) − (12 − r_I),
- σ_c = dim(V∞ ∩ HW_I) − dim(V_I ∩ V∞),
- σ_b = 2·dim W_I − dim(V∞ ∩ HW_I) − 12,
- ε = 2b_I − 48 + 3r_I und die Kontrolle (X1) ε = 3σ_a + σ_c + σ_b.

Dabei ist r_I das gemessene r_span und b_I das gemessene b_span. (V5) wird nach Auftrag mit s = 12 und r_I = 2 geprüft: 2b_I ≥ 42, mit b_I = b_sum.

**gerechnet (Programm)** — Über F₇ und F₁₃ gibt es in keinem Fall eine Linearform g, die an allen Blockpunkten und allen a_ω nicht verschwindet. Das Programm hat alle Linearformen durchsucht. Dort verwendet es die geschlossenen Formeln des lokalen Modells für ein solches g aus einem Erweiterungskörper: π_g V_I = W_I, dim(V_I ∩ V∞) = b_span − w, σ_c = 0, σ_b = 2w − (b_span − w) − 12. Über F₄₃ gibt es zulässige Karten. Dort rechnet das Programm σ_a, σ_c, σ_b direkt mit Unterraumschnitten. Es erhält in allen Zeilen dieselben Werte wie die Formeln über F₇ und F₁₃.

**offen** — σ_c = 0 folgt im lokalen Modell schon aus der Konstruktion, denn V_I ∩ ker π_g liegt in ker g ⊗ W_I. In FC ist σ_c mit dem globalen V∞ definiert. Dieses globale σ_c kann der lokale Prüfstein nicht sehen. Dasselbe gilt für die Quotientenbedingung modulo des globalen V statt modulo V_I.

### 1.7 Mehrdeutigkeiten und gewählte Konventionen

**gerechnet (Programm)** — (a) κ_ω und die Normierung von ν: Hauptfall κ_ω zufällig. Alternative: κ_ω = 1 mit ν aus p × a_ω = ν·n_ω, wobei n_ω genau der Linearfaktor aus der Zerlegung von T_k ist. Beide geben dieselben Zahlen (Tabellen unten, Rohausgabe „kappa=one“).

**gerechnet (Programm)** — (b) Dimension von W: Der Auftrag nennt k = 2 bis 6. Die Quotientenbedingung verlangt aber 12 ≤ 3·dim W_I − b_I. Mit b_I ≥ 21 aus (V5) ist dafür dim W ≥ 11 nötig. Ich rechne deshalb k = 2 bis 19 und die universelle Lösung (k = 20). Die Spalten für k ≤ 6 sind die verlangten, die weiteren eine Erweiterung.

**gerechnet (Programm)** — (c) λ° gegen λ: FC §5 stellt die Relationsgleichungen mit ν (λ°), die chartabhängigen Lifts λ_ω benutzen μ mit g-normierten Vertretern. Blockweise unterscheiden sich beide nur durch den Faktor g(p) je Block und eine Konstante je Gerade. Bei zufälligem κ_ω gibt das denselben Lösungsraum. Ich rechne nur mit λ°.

**offen** — (d) Blocktreue: Ich lese sie als blockweise Gleichungen plus direkte Blocksumme in A⊗W (1.5). Operatoren T und N kommen im lokalen Modell nicht vor. Ob eine andere Lesart gemeint ist, kann ich aus FC und VQ nicht entscheiden.

## 2. Ergebnisse Hesse

**gerechnet (Programm)** — In allen Fällen (beide Körper, fünf Wahlen je Körper, auch F₄₃) gilt: 54 Gleichungen vom Rang 40, skalarer Lösungsraum dim S = 20, also ist der Lösungsraum für dim W = k genau 20k-dimensional. Erwartet hätte ich Rang 42: 18 Gleichungen an den Wendepunkten, je eine unabhängige an den zwölf Ecken (beide Geraden haben dort dieselbe Relationsrichtung), zwölf Geradengleichungen. Es gibt also zwei weitere Abhängigkeiten. **offen**: woher sie kommen.

**gerechnet (Programm)** — Saaten: Für die Hesse-Fälle steuert `random.Random(seed)` mit seed = 1, 2, 3 (κ zufällig) und seed = 1, 2 (κ = 1) die Wahl von a_ω, κ_ω, Karte und C. Für die Gegenprobe ist es `random.Random(10000 + seed)` mit seed = 1, 2, 3. Je k gibt es 20 Zufallslösungen (über F₄₃ 5). Die Tabellen fassen je Körper die fünf Hesse-Fälle zusammen: Bereiche min..max, Zähler von 100 Versuchen (F₄₃: von 10).

Spalten: min_akt = kleinste Zahl aktiver Punkte auf einer Geraden; b_sum = Σ d_P; b_span = Dimension der Blocksumme in A⊗W; w = dim W_I; θ = Rang der zwölf Klassen modulo V_I; r = r_span; σ_a, σ_c, σ_b, ε wie in 1.6; dir = Zahl direkter Lösungen; ≥3 = Zahl der Lösungen mit mindestens drei aktiven Punkten je Gerade; θ12 = Zahl mit θ = 12; ok = alle Bedingungen.

### 2.1 Tabelle F₇

| k | min_akt | b_sum | b_span | w | θ | r | σ_a | σ_c | σ_b | ε | dir | ≥3 | θ12 | ok |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 2..5 | 25..30 | 6 | 2 | 0 | 6 | -2 | 0 | -12 | -18 | 0 | 99 | 0 | 0 |
| 3 | 4..5 | 29..30 | 9 | 3 | 0 | 3..4 | -3..-2 | 0 | -12 | -21..-18 | 0 | 100 | 0 | 0 |
| 4 | 4..5 | 29..30 | 12 | 4 | 0 | 2..3 | -2..-1 | 0 | -12 | -18..-15 | 0 | 100 | 0 | 0 |
| 5 | 5 | 30 | 15 | 5 | 0 | 2 | 0 | 0 | -12 | -12 | 0 | 100 | 0 | 0 |
| 6 | 5 | 30 | 18 | 6 | 0 | 2 | 2 | 0 | -12 | -6 | 0 | 100 | 0 | 0 |
| 7 | 5 | 30 | 21 | 7 | 0 | 2 | 4 | 0 | -12 | 0 | 0 | 100 | 0 | 0 |
| 8 | 5 | 30 | 24 | 8 | 0 | 2 | 6 | 0 | -12 | 6 | 0 | 100 | 0 | 0 |
| 9 | 5 | 30 | 27 | 9 | 0 | 2 | 8 | 0 | -12 | 12 | 0 | 100 | 0 | 0 |
| 10 | 5 | 30 | 29..30 | 10 | 0..1 | 2 | 9..10 | 0 | -12..-11 | 16..18 | 81 | 100 | 0 | 0 |
| 11 | 5 | 30 | 30 | 11 | 3 | 2 | 9 | 0 | -9 | 18 | 100 | 100 | 0 | 0 |
| 12 | 5 | 30 | 30 | 12 | 6 | 2 | 8 | 0 | -6 | 18 | 100 | 100 | 0 | 0 |
| 13 | 5 | 30 | 30 | 13 | 8..9 | 2 | 7 | 0 | -3 | 18 | 100 | 100 | 0 | 0 |
| 14 | 5 | 30 | 30 | 14 | 11..12 | 2 | 6 | 0 | 0 | 18 | 100 | 100 | 84 | 84 |
| 15 | 5 | 30 | 30 | 15 | 12 | 2 | 5 | 0 | 3 | 18 | 100 | 100 | 100 | 100 |
| 16 | 5 | 30 | 30 | 16 | 12 | 2 | 4 | 0 | 6 | 18 | 100 | 100 | 100 | 100 |
| 17 | 5 | 30 | 30 | 17 | 12 | 2 | 3 | 0 | 9 | 18 | 100 | 100 | 100 | 100 |
| 18 | 5 | 30 | 30 | 17..18 | 12 | 2 | 2..3 | 0 | 9..12 | 18 | 100 | 100 | 100 | 100 |
| 19 | 5 | 30 | 30 | 18..19 | 12 | 2 | 1..2 | 0 | 12..15 | 18 | 100 | 100 | 100 | 100 |

### 2.2 Tabelle F₁₃

| k | min_akt | b_sum | b_span | w | θ | r | σ_a | σ_c | σ_b | ε | dir | ≥3 | θ12 | ok |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 4..5 | 27..30 | 6 | 2 | 0 | 6 | -2 | 0 | -12 | -18 | 0 | 100 | 0 | 0 |
| 3 | 4..5 | 29..30 | 9 | 3 | 0 | 3 | -3 | 0 | -12 | -21 | 0 | 100 | 0 | 0 |
| 4 | 5 | 30 | 12 | 4 | 0 | 2 | -2 | 0 | -12 | -18 | 0 | 100 | 0 | 0 |
| 5 | 5 | 30 | 15 | 5 | 0 | 2 | 0 | 0 | -12 | -12 | 0 | 100 | 0 | 0 |
| 6 | 5 | 30 | 18 | 6 | 0 | 2 | 2 | 0 | -12 | -6 | 0 | 100 | 0 | 0 |
| 7 | 5 | 30 | 21 | 7 | 0 | 2 | 4 | 0 | -12 | 0 | 0 | 100 | 0 | 0 |
| 8 | 5 | 30 | 24 | 8 | 0 | 2 | 6 | 0 | -12 | 6 | 0 | 100 | 0 | 0 |
| 9 | 5 | 30 | 27 | 9 | 0 | 2 | 8 | 0 | -12 | 12 | 0 | 100 | 0 | 0 |
| 10 | 5 | 30 | 29..30 | 10 | 0..1 | 2 | 9..10 | 0 | -12..-11 | 16..18 | 95 | 100 | 0 | 0 |
| 11 | 5 | 30 | 30 | 11 | 3 | 2 | 9 | 0 | -9 | 18 | 100 | 100 | 0 | 0 |
| 12 | 5 | 30 | 30 | 12 | 6 | 2 | 8 | 0 | -6 | 18 | 100 | 100 | 0 | 0 |
| 13 | 5 | 30 | 30 | 13 | 9 | 2 | 7 | 0 | -3 | 18 | 100 | 100 | 0 | 0 |
| 14 | 5 | 30 | 30 | 14 | 11..12 | 2 | 6 | 0 | 0 | 18 | 100 | 100 | 92 | 92 |
| 15 | 5 | 30 | 30 | 15 | 12 | 2 | 5 | 0 | 3 | 18 | 100 | 100 | 100 | 100 |
| 16 | 5 | 30 | 30 | 16 | 12 | 2 | 4 | 0 | 6 | 18 | 100 | 100 | 100 | 100 |
| 17 | 5 | 30 | 30 | 17 | 12 | 2 | 3 | 0 | 9 | 18 | 100 | 100 | 100 | 100 |
| 18 | 5 | 30 | 30 | 18 | 12 | 2 | 2 | 0 | 12 | 18 | 100 | 100 | 100 | 100 |
| 19 | 5 | 30 | 30 | 19 | 12 | 2 | 1 | 0 | 15 | 18 | 100 | 100 | 100 | 100 |

### 2.3 Kartenkontrolle F₄₃ (σ direkt mit zulässiger Karte g)

| k | min_akt | b_sum | b_span | w | θ | r | σ_a | σ_c | σ_b | ε | dir | ≥3 | θ12 | ok |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 6 | 5 | 30 | 18 | 6 | 0 | 2 | 2 | 0 | -12 | -6 | 0 | 10 | 0 | 0 |
| 11 | 5 | 30 | 30 | 11 | 3 | 2 | 9 | 0 | -9 | 18 | 10 | 10 | 0 | 0 |
| 12 | 5 | 30 | 30 | 12 | 6 | 2 | 8 | 0 | -6 | 18 | 10 | 10 | 0 | 0 |
| 16 | 5 | 30 | 30 | 16 | 12 | 2 | 4 | 0 | 6 | 18 | 10 | 10 | 10 | 10 |

### 2.4 Universelle Lösung

**gerechnet (Programm)** — In allen zwölf Hesse-Fällen (F₇: fünf, F₁₃: fünf, F₄₃: zwei) gibt die universelle Lösung (k = dim S = 20) dieselben Zahlen:

| Größe | Wert |
|---|---|
| aktive Punkte je Gerade | 5 auf allen zwölf Geraden |
| d_P an den neun Wendepunkten | 2 |
| d_P an den zwölf Ecken | 1 |
| b_I (Summe und Spann) | 30, Blocksumme direkt |
| dim W_I | 20 |
| θ-Rang modulo V_I | 12 |
| r_I (Spann und blockweise) | 2 |
| σ_a, σ_c, σ_b | 0, 0, 18 |
| ε = 2b_I − 48 + 6 | 18, (X1) erfüllt |
| (V5): 2b_I ≥ 42 | 60 ≥ 42 |
| q_ω = 0 | auf keiner Geraden |

b_I = 30 ist die obere Schranke aus FC §5 (9·2 + 12·1). ε = 18 ist das obere Ende des Fensters 0 ≤ ε ≤ 18 aus FC §5.

### 2.5 Ablesung

**gerechnet (Programm)** — k = 2 bis 6 (verlangter Bereich): keine Lösung mit unabhängigen Klassen. Für k ≤ 9 füllt V_I schon ganz A⊗W aus (b_span = 3k), der Quotient (A⊗W)/V_I ist null, θ = 0. Die Blocksumme ist dann nicht direkt. Deshalb sind dort σ_a und σ_b negativ, was im echten Rahmen nicht vorkommen kann. Mindestens drei aktive Punkte je Gerade gibt es dagegen schon bei k = 2 (bis auf einen von 100 Versuchen über F₇).

**gerechnet (Programm)** — k = 10 bis 13: Blocksumme direkt (b_span = 30), aber θ ≤ 9 < 12. Ab k = 14 ist θ = 12 erreichbar (F₇: 84 von 100, F₁₃: 92 von 100), ab k = 15 in allen Versuchen. Das passt zur Zählung 3w − b_I ≥ 12 mit b_I = 30, also w ≥ 14.

**gerechnet (Programm)** — Bei direkter Blocksumme gilt in allen Zeilen σ_a = 20 − w, σ_c = 0, σ_b = 3w − 42 und ε = 18. Eine Lösung mit σ_a = σ_c = 0 ist also genau die mit w = 20, die universelle Lösung. Lösungen mit 14 ≤ w ≤ 19 erfüllen alle Bedingungen, haben aber σ_a = 20 − w > 0.

**gerechnet (Programm)** — κ zufällig und κ = 1 geben dieselbe universelle Lösung und bis auf die Streuung der Zufallsversuche (k = 2 bis 4, 10, 13, 14, 18, 19) dieselben Bereiche (Rohausgabe). Auch zwischen F₇, F₁₃ und F₄₃ unterscheiden sich nur diese Streuungen.

## 3. Gegenprobe

**gerechnet (Programm)** — Zwölf zufällige verschiedene Geraden, je drei Saaten über F₇ und F₁₃. Zwei Relationsräume: „zufällig“ (ρ¹, ρ² mit zufälligen Einträgen aus F_p^×, wie im Auftrag) und als Zusatz „Hesse-Muster“ (vier Gruppen zu je drei Geraden mit gemeinsamer Richtung (α, β) und zufälligem κ, auf denselben Zufallsgeraden). a_ω wie oben. Die Tabelle zeigt die universelle Lösung; die Rohausgabe enthält zusätzlich alle k.

| Körper | R | Saat | Punkte nach Geradenzahl | Rang | dim S | min_akt | b_I | w | θ | r | σ_a | σ_b | ε | ok |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| F_7 | zufällig | 1 | {2: 15, 3: 11, 4: 3} | 64 | 11 | 3 | 21 | 11 | 12 | 2 | 0 | 0 | 0 | ja |
| F_7 | zufällig | 2 | {2: 18, 3: 12, 4: 2} | 72 | 8 | 2 | 18 | 8 | 6 | 2 | 0 | -6 | -6 | nein |
| F_7 | zufällig | 3 | {2: 18, 3: 8, 4: 4} | 65 | 11 | 3 | 21 | 11 | 12 | 2 | 0 | 0 | 0 | ja |
| F_7 | Hesse-Muster | 1 | {2: 15, 3: 11, 4: 3} | 68 | 7 | 2 | 17 | 7 | 4 | 2 | 0 | -8 | -8 | nein |
| F_7 | Hesse-Muster | 2 | {2: 18, 3: 12, 4: 2} | 69 | 11 | 3 | 21 | 11 | 12 | 2 | 0 | 0 | 0 | ja |
| F_7 | Hesse-Muster | 3 | {2: 18, 3: 8, 4: 4} | 68 | 8 | 2 | 18 | 8 | 6 | 2 | 0 | -6 | -6 | nein |
| F_13 | zufällig | 1 | {2: 39, 3: 9} | 100 | 5 | 0 | 12 | 5 | 3 | 5 | 0 | -9 | -9 | nein |
| F_13 | zufällig | 2 | {2: 27, 3: 9, 4: 2} | 83 | 6 | 2 | 16 | 6 | 2 | 2 | 0 | -10 | -10 | nein |
| F_13 | zufällig | 3 | {2: 27, 3: 11, 4: 1} | 84 | 7 | 2 | 16 | 7 | 5 | 3 | 0 | -7 | -7 | nein |
| F_13 | Hesse-Muster | 1 | {2: 39, 3: 9} | 98 | 7 | 2 | 17 | 7 | 4 | 2 | 0 | -8 | -8 | nein |
| F_13 | Hesse-Muster | 2 | {2: 27, 3: 9, 4: 2} | 80 | 9 | 2 | 19 | 9 | 8 | 2 | 0 | -4 | -4 | nein |
| F_13 | Hesse-Muster | 3 | {2: 27, 3: 11, 4: 1} | 84 | 7 | 2 | 17 | 7 | 4 | 2 | 0 | -8 | -8 | nein |

**gerechnet (Programm)** — Über F₁₃ besteht keiner der sechs Fälle: Der skalare Lösungsraum hat Dimension 5 bis 9 statt 20, und die Klassen haben Rang ≤ 8. In zwei Fällen ist sogar r_I > 2, einmal sind drei Geraden ganz inaktiv. Über F₇ bestehen drei von sechs Fällen, jeweils mit b_I = 21, ε = 0, σ_a = σ_b = 0, also genau auf der Grenze von (V5). Die Geraden dort haben 8 bis 12 Dreifachpunkte und 2 bis 4 Vierfachpunkte. Die Ebene über F₇ hat nur 57 Punkte, darum haben zwölf Zufallsgeraden viele Mehrfachpunkte. Die Gegenprobe über F₇ ist damit keine generische Konfiguration.

**gerechnet (Programm)** — Unterschied zu Hesse: Hesse hat in allen Fällen dim S = 20, b_I = 30, w bis 20 und ε = 18. Die bestehenden F₇-Gegenproben haben dim S = 11, b_I = 21 und ε = 0. Über F₁₃ besteht keine Gegenprobe.

**offen** — Ich habe die universelle Lösung als günstigsten Fall für „aktiv“ und „θ unabhängig“ benutzt. Jede andere Lösung ist ihr Bild unter einer linearen Abbildung W_univ → W, und eine Abhängigkeit oder ein Nullblock bleibt unter so einer Abbildung erhalten. Diese Überlegung ist nicht gegengelesen. Das Programm rechnet aber zusätzlich alle k < dim S mit Zufallslösungen. Auch dort gibt es über F₁₃ keine Lösung (Rohausgabe, Spalte ok).

## 4. Offene Punkte

**offen** — Der Prüfstein ist lokal: V := V_I, Quotient modulo V_I, keine Operatoren T und N. σ_c = 0 folgt hier aus der Konstruktion. Ob die gefundenen Blockdaten zu einem globalen Rahmen mit V ⊇ V_I, globalem V∞ und exakter Quotientenbasis modulo V passen, ist nicht untersucht.

**offen** — Die zwei zusätzlichen Abhängigkeiten der 54 Gleichungen (Rang 40 statt 42) sind nicht erklärt.

**offen** — Die Deutung nach FC §5 (Lösung mit σ_a = σ_c = 0) trifft auf die universelle Lösung im lokalen Modell zu. Ich ziehe daraus keine weiteren Folgerungen.

## 5. Rohausgabe

Unveränderte Ausgabe von `python3 claudecode-hesse-pruefstein.py` (Laufzeit 27,3 s):

```
====================================================================================================
FIELD F_7, cube root of unity 2
Hesse triangles (alpha,beta): [(0, 1), (1, 4), (1, 1), (1, 2)]
Hesse lines (normal vectors, triangle): [((1, 0, 0), 0), ((0, 1, 0), 0), ((0, 0, 1), 0), ((1, 1, 1), 1), ((1, 2, 4), 1), ((1, 4, 2), 1), ((1, 1, 2), 2), ((1, 2, 1), 2), ((1, 4, 4), 2), ((1, 1, 4), 3), ((1, 2, 2), 3), ((1, 4, 1), 3)]
----------------------------------------------------------------------------------------------------
HESSE  p=7  kappa=random  seed=1
  points by number of lines: {2: 12, 4: 9} | incidences: 60 | equations: 54 rank 40 | scalar solution dim s0 = 20
  chart g: none over F_7 avoids all block points and all a_w; sigma columns from closed formulas (sigma_c = 0)
  a_w = [(0, 1, 2), (4, 0, 1), (1, 4, 0), (4, 6, 4), (6, 2, 1), (5, 3, 2), (3, 3, 4), (1, 4, 5), (6, 5, 4), (1, 5, 2), (6, 2, 2), (4, 1, 6)]
  rho1 = [0, 0, 0, 3, 1, 4, 4, 4, 6, 4, 2, 1]
  rho2 = [2, 5, 1, 5, 4, 2, 4, 4, 6, 1, 4, 2]
    k  trials min_act  b_sum  b_span   w  theta  r_span r_blk  s_a  s_c  s_b  eps  direct X1 V5 act>=3 th=12 ok
     2    20     4..5 25..30      6     2     0      6     2    -2    0  -12   -18     0  20  20  20   0   0
     3    20        5 29..30      9     3     0   3..4     2 -3..-2    0  -12 -21..-18     0  20  20  20   0   0
     4    20     4..5 29..30     12     4     0      2     2    -2    0  -12   -18     0  20  20  20   0   0
     5    20        5     30     15     5     0      2     2     0    0  -12   -12     0  20  20  20   0   0
     6    20        5     30     18     6     0      2     2     2    0  -12    -6     0  20  20  20   0   0
     7    20        5     30     21     7     0      2     2     4    0  -12     0     0  20  20  20   0   0
     8    20        5     30     24     8     0      2     2     6    0  -12     6     0  20  20  20   0   0
     9    20        5     30     27     9     0      2     2     8    0  -12    12     0  20  20  20   0   0
    10    20        5     30 29..30    10  0..1      2     2 9..10    0 -12..-11 16..18    13  20  20  20   0   0
    11    20        5     30     30    11     3      2     2     9    0   -9    18    20  20  20  20   0   0
    12    20        5     30     30    12     6      2     2     8    0   -6    18    20  20  20  20   0   0
    13    20        5     30     30    13     9      2     2     7    0   -3    18    20  20  20  20   0   0
    14    20        5     30     30    14 11..12      2     2     6    0    0    18    20  20  20  20  16  16
    15    20        5     30     30    15    12      2     2     5    0    3    18    20  20  20  20  20  20
    16    20        5     30     30    16    12      2     2     4    0    6    18    20  20  20  20  20  20
    17    20        5     30     30    17    12      2     2     3    0    9    18    20  20  20  20  20  20
    18    20        5     30     30    18    12      2     2     2    0   12    18    20  20  20  20  20  20
    19    20        5     30     30    19    12      2     2     1    0   15    18    20  20  20  20  20  20
   universal (k = s0 = 20): min_act 5, active [5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5], b_sum 30, b_span 30, w 20, theta 12, r_span 2, r_block 2, sigma_a 0, sigma_c 0, sigma_b 18, eps 18, q=0 on 0 lines, dP(flex) [2, 2, 2, 2, 2, 2, 2, 2, 2], dP(double) [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], X1 True, V5 True, ok True
----------------------------------------------------------------------------------------------------
HESSE  p=7  kappa=random  seed=2
  points by number of lines: {2: 12, 4: 9} | incidences: 60 | equations: 54 rank 40 | scalar solution dim s0 = 20
  chart g: none over F_7 avoids all block points and all a_w; sigma columns from closed formulas (sigma_c = 0)
  a_w = [(0, 5, 5), (2, 0, 1), (6, 5, 0), (6, 4, 4), (3, 4, 6), (4, 3, 6), (3, 1, 5), (1, 4, 5), (4, 5, 1), (4, 5, 3), (5, 4, 4), (5, 3, 4)]
  rho1 = [0, 0, 0, 3, 2, 6, 6, 3, 3, 5, 2, 5]
  rho2 = [1, 1, 1, 5, 1, 3, 6, 3, 3, 3, 4, 3]
    k  trials min_act  b_sum  b_span   w  theta  r_span r_blk  s_a  s_c  s_b  eps  direct X1 V5 act>=3 th=12 ok
     2    20     2..5 26..30      6     2     0      6     2    -2    0  -12   -18     0  20  20  19   0   0
     3    20     4..5 29..30      9     3     0      3     2    -3    0  -12   -21     0  20  20  20   0   0
     4    20        5     30     12     4     0      2     2    -2    0  -12   -18     0  20  20  20   0   0
     5    20        5     30     15     5     0      2     2     0    0  -12   -12     0  20  20  20   0   0
     6    20        5     30     18     6     0      2     2     2    0  -12    -6     0  20  20  20   0   0
     7    20        5     30     21     7     0      2     2     4    0  -12     0     0  20  20  20   0   0
     8    20        5     30     24     8     0      2     2     6    0  -12     6     0  20  20  20   0   0
     9    20        5     30     27     9     0      2     2     8    0  -12    12     0  20  20  20   0   0
    10    20        5     30 29..30    10  0..1      2     2 9..10    0 -12..-11 16..18    15  20  20  20   0   0
    11    20        5     30     30    11     3      2     2     9    0   -9    18    20  20  20  20   0   0
    12    20        5     30     30    12     6      2     2     8    0   -6    18    20  20  20  20   0   0
    13    20        5     30     30    13     9      2     2     7    0   -3    18    20  20  20  20   0   0
    14    20        5     30     30    14 11..12      2     2     6    0    0    18    20  20  20  20  16  16
    15    20        5     30     30    15    12      2     2     5    0    3    18    20  20  20  20  20  20
    16    20        5     30     30    16    12      2     2     4    0    6    18    20  20  20  20  20  20
    17    20        5     30     30    17    12      2     2     3    0    9    18    20  20  20  20  20  20
    18    20        5     30     30 17..18    12      2     2  2..3    0 9..12    18    20  20  20  20  20  20
    19    20        5     30     30 18..19    12      2     2  1..2    0 12..15    18    20  20  20  20  20  20
   universal (k = s0 = 20): min_act 5, active [5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5], b_sum 30, b_span 30, w 20, theta 12, r_span 2, r_block 2, sigma_a 0, sigma_c 0, sigma_b 18, eps 18, q=0 on 0 lines, dP(flex) [2, 2, 2, 2, 2, 2, 2, 2, 2], dP(double) [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], X1 True, V5 True, ok True
----------------------------------------------------------------------------------------------------
HESSE  p=7  kappa=random  seed=3
  points by number of lines: {2: 12, 4: 9} | incidences: 60 | equations: 54 rank 40 | scalar solution dim s0 = 20
  chart g: none over F_7 avoids all block points and all a_w; sigma columns from closed formulas (sigma_c = 0)
  a_w = [(0, 3, 6), (2, 0, 1), (6, 6, 0), (5, 1, 1), (4, 3, 1), (6, 4, 3), (2, 2, 5), (2, 5, 2), (4, 3, 3), (1, 5, 2), (1, 6, 4), (5, 3, 4)]
  rho1 = [0, 0, 0, 2, 3, 5, 4, 6, 5, 1, 5, 1]
  rho2 = [2, 5, 5, 1, 5, 6, 4, 6, 5, 2, 3, 2]
    k  trials min_act  b_sum  b_span   w  theta  r_span r_blk  s_a  s_c  s_b  eps  direct X1 V5 act>=3 th=12 ok
     2    20     3..5 26..30      6     2     0      6     2    -2    0  -12   -18     0  20  20  20   0   0
     3    20        5     30      9     3     0      3     2    -3    0  -12   -21     0  20  20  20   0   0
     4    20     4..5 29..30     12     4     0      2     2    -2    0  -12   -18     0  20  20  20   0   0
     5    20        5     30     15     5     0      2     2     0    0  -12   -12     0  20  20  20   0   0
     6    20        5     30     18     6     0      2     2     2    0  -12    -6     0  20  20  20   0   0
     7    20        5     30     21     7     0      2     2     4    0  -12     0     0  20  20  20   0   0
     8    20        5     30     24     8     0      2     2     6    0  -12     6     0  20  20  20   0   0
     9    20        5     30     27     9     0      2     2     8    0  -12    12     0  20  20  20   0   0
    10    20        5     30 29..30    10  0..1      2     2 9..10    0 -12..-11 16..18    19  20  20  20   0   0
    11    20        5     30     30    11     3      2     2     9    0   -9    18    20  20  20  20   0   0
    12    20        5     30     30    12     6      2     2     8    0   -6    18    20  20  20  20   0   0
    13    20        5     30     30    13     9      2     2     7    0   -3    18    20  20  20  20   0   0
    14    20        5     30     30    14 11..12      2     2     6    0    0    18    20  20  20  20  18  18
    15    20        5     30     30    15    12      2     2     5    0    3    18    20  20  20  20  20  20
    16    20        5     30     30    16    12      2     2     4    0    6    18    20  20  20  20  20  20
    17    20        5     30     30    17    12      2     2     3    0    9    18    20  20  20  20  20  20
    18    20        5     30     30    18    12      2     2     2    0   12    18    20  20  20  20  20  20
    19    20        5     30     30    19    12      2     2     1    0   15    18    20  20  20  20  20  20
   universal (k = s0 = 20): min_act 5, active [5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5], b_sum 30, b_span 30, w 20, theta 12, r_span 2, r_block 2, sigma_a 0, sigma_c 0, sigma_b 18, eps 18, q=0 on 0 lines, dP(flex) [2, 2, 2, 2, 2, 2, 2, 2, 2], dP(double) [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], X1 True, V5 True, ok True
----------------------------------------------------------------------------------------------------
HESSE  p=7  kappa=one  seed=1
  points by number of lines: {2: 12, 4: 9} | incidences: 60 | equations: 54 rank 40 | scalar solution dim s0 = 20
  chart g: none over F_7 avoids all block points and all a_w; sigma columns from closed formulas (sigma_c = 0)
  a_w = [(0, 5, 5), (3, 0, 3), (4, 4, 0), (4, 5, 5), (4, 3, 1), (1, 2, 6), (1, 3, 5), (4, 6, 5), (1, 6, 6), (4, 6, 1), (6, 2, 2), (5, 3, 4)]
  rho1 = [0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1]
  rho2 = [1, 1, 1, 4, 4, 4, 1, 1, 1, 2, 2, 2]
    k  trials min_act  b_sum  b_span   w  theta  r_span r_blk  s_a  s_c  s_b  eps  direct X1 V5 act>=3 th=12 ok
     2    20     4..5 27..30      6     2     0      6     2    -2    0  -12   -18     0  20  20  20   0   0
     3    20     4..5 29..30      9     3     0      3     2    -3    0  -12   -21     0  20  20  20   0   0
     4    20     4..5 29..30     12     4     0      2     2    -2    0  -12   -18     0  20  20  20   0   0
     5    20        5     30     15     5     0      2     2     0    0  -12   -12     0  20  20  20   0   0
     6    20        5     30     18     6     0      2     2     2    0  -12    -6     0  20  20  20   0   0
     7    20        5     30     21     7     0      2     2     4    0  -12     0     0  20  20  20   0   0
     8    20        5     30     24     8     0      2     2     6    0  -12     6     0  20  20  20   0   0
     9    20        5     30     27     9     0      2     2     8    0  -12    12     0  20  20  20   0   0
    10    20        5     30 29..30    10  0..1      2     2 9..10    0 -12..-11 16..18    18  20  20  20   0   0
    11    20        5     30     30    11     3      2     2     9    0   -9    18    20  20  20  20   0   0
    12    20        5     30     30    12     6      2     2     8    0   -6    18    20  20  20  20   0   0
    13    20        5     30     30    13  8..9      2     2     7    0   -3    18    20  20  20  20   0   0
    14    20        5     30     30    14 11..12      2     2     6    0    0    18    20  20  20  20  17  17
    15    20        5     30     30    15    12      2     2     5    0    3    18    20  20  20  20  20  20
    16    20        5     30     30    16    12      2     2     4    0    6    18    20  20  20  20  20  20
    17    20        5     30     30    17    12      2     2     3    0    9    18    20  20  20  20  20  20
    18    20        5     30     30    18    12      2     2     2    0   12    18    20  20  20  20  20  20
    19    20        5     30     30    19    12      2     2     1    0   15    18    20  20  20  20  20  20
   universal (k = s0 = 20): min_act 5, active [5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5], b_sum 30, b_span 30, w 20, theta 12, r_span 2, r_block 2, sigma_a 0, sigma_c 0, sigma_b 18, eps 18, q=0 on 0 lines, dP(flex) [2, 2, 2, 2, 2, 2, 2, 2, 2], dP(double) [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], X1 True, V5 True, ok True
----------------------------------------------------------------------------------------------------
HESSE  p=7  kappa=one  seed=2
  points by number of lines: {2: 12, 4: 9} | incidences: 60 | equations: 54 rank 40 | scalar solution dim s0 = 20
  chart g: none over F_7 avoids all block points and all a_w; sigma columns from closed formulas (sigma_c = 0)
  a_w = [(0, 1, 1), (3, 0, 3), (6, 6, 0), (3, 1, 3), (5, 4, 2), (5, 3, 2), (5, 5, 2), (2, 5, 2), (6, 4, 5), (6, 4, 1), (3, 4, 5), (4, 3, 5)]
  rho1 = [0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1]
  rho2 = [1, 1, 1, 4, 4, 4, 1, 1, 1, 2, 2, 2]
    k  trials min_act  b_sum  b_span   w  theta  r_span r_blk  s_a  s_c  s_b  eps  direct X1 V5 act>=3 th=12 ok
     2    20     3..5 26..30      6     2     0      6     2    -2    0  -12   -18     0  20  20  20   0   0
     3    20     4..5 29..30      9     3     0   3..4     2 -3..-2    0  -12 -21..-18     0  20  20  20   0   0
     4    20     4..5 29..30     12     4     0   2..3     2 -2..-1    0  -12 -18..-15     0  20  20  20   0   0
     5    20        5     30     15     5     0      2     2     0    0  -12   -12     0  20  20  20   0   0
     6    20        5     30     18     6     0      2     2     2    0  -12    -6     0  20  20  20   0   0
     7    20        5     30     21     7     0      2     2     4    0  -12     0     0  20  20  20   0   0
     8    20        5     30     24     8     0      2     2     6    0  -12     6     0  20  20  20   0   0
     9    20        5     30     27     9     0      2     2     8    0  -12    12     0  20  20  20   0   0
    10    20        5     30 29..30    10  0..1      2     2 9..10    0 -12..-11 16..18    16  20  20  20   0   0
    11    20        5     30     30    11     3      2     2     9    0   -9    18    20  20  20  20   0   0
    12    20        5     30     30    12     6      2     2     8    0   -6    18    20  20  20  20   0   0
    13    20        5     30     30    13     9      2     2     7    0   -3    18    20  20  20  20   0   0
    14    20        5     30     30    14 11..12      2     2     6    0    0    18    20  20  20  20  17  17
    15    20        5     30     30    15    12      2     2     5    0    3    18    20  20  20  20  20  20
    16    20        5     30     30    16    12      2     2     4    0    6    18    20  20  20  20  20  20
    17    20        5     30     30    17    12      2     2     3    0    9    18    20  20  20  20  20  20
    18    20        5     30     30    18    12      2     2     2    0   12    18    20  20  20  20  20  20
    19    20        5     30     30 18..19    12      2     2  1..2    0 12..15    18    20  20  20  20  20  20
   universal (k = s0 = 20): min_act 5, active [5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5], b_sum 30, b_span 30, w 20, theta 12, r_span 2, r_block 2, sigma_a 0, sigma_c 0, sigma_b 18, eps 18, q=0 on 0 lines, dP(flex) [2, 2, 2, 2, 2, 2, 2, 2, 2], dP(double) [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], X1 True, V5 True, ok True
----------------------------------------------------------------------------------------------------
CONTROL  p=7  rho=random  seed=1  lines=[(1, 3, 1), (1, 0, 4), (0, 1, 3), (1, 1, 0), (1, 3, 5), (1, 5, 2), (0, 1, 5), (1, 5, 6), (0, 1, 6), (1, 5, 0), (1, 2, 3), (1, 1, 1)]
  points by number of lines: {2: 15, 3: 11, 4: 3} | incidences: 75 | equations: 70 rank 64 | scalar solution dim s0 = 11
  chart g: none over F_7 avoids all block points and all a_w; sigma columns from closed formulas (sigma_c = 0)
  a_w = [(1, 3, 4), (0, 1, 0), (6, 2, 4), (3, 4, 3), (1, 0, 4), (3, 0, 2), (1, 5, 6), (5, 0, 5), (6, 5, 5), (2, 1, 5), (4, 5, 0), (0, 6, 1)]
  rho1 = [1, 3, 1, 4, 3, 2, 2, 3, 5, 3, 4, 4]
  rho2 = [6, 3, 4, 3, 4, 1, 4, 1, 5, 6, 5, 4]
    k  trials min_act  b_sum  b_span   w  theta  r_span r_blk  s_a  s_c  s_b  eps  direct X1 V5 act>=3 th=12 ok
     2    20     2..3 19..21      6     2     0      7     2    -1    0  -12   -15     0  20   9  18   0   0
     3    20        3 20..21      9     3     0      5     2    -1    0  -12   -15     0  20  19  20   0   0
     4    20        3 20..21     12     4     0   3..4     2 -1..0    0  -12 -15..-12     0  20  19  20   0   0
     5    20        3     21     15     5     0      2     2     0    0  -12   -12     0  20  20  20   0   0
     6    20        3     21     18     6     0      2     2     2    0  -12    -6     0  20  20  20   0   0
     7    20        3     21 20..21     7  0..1      2     2  3..4    0 -12..-11 -2..0    14  20  20  20   0   0
     8    20        3     21     21     8     3      2     2     3    0   -9     0    20  20  20  20   0   0
     9    20        3     21     21     9     6      2     2     2    0   -6     0    20  20  20  20   0   0
    10    20        3     21     21    10     9      2     2     1    0   -3     0    20  20  20  20   0   0
   universal (k = s0 = 11): min_act 3, active [5, 4, 5, 4, 4, 3, 5, 4, 4, 4, 4, 4], b_sum 21, b_span 21, w 11, theta 12, r_span 2, r_block 2, sigma_a 0, sigma_c 0, sigma_b 0, eps 0, q=0 on 0 lines, dP(flex) [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 2, 2, 2], dP(double) [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1], X1 True, V5 True, ok True
----------------------------------------------------------------------------------------------------
CONTROL  p=7  rho=random  seed=2  lines=[(1, 3, 3), (1, 2, 0), (1, 0, 6), (1, 5, 3), (1, 0, 2), (1, 6, 2), (1, 2, 6), (1, 0, 0), (1, 4, 4), (1, 2, 3), (1, 6, 4), (1, 5, 6)]
  points by number of lines: {2: 18, 3: 12, 4: 2} | incidences: 80 | equations: 76 rank 72 | scalar solution dim s0 = 8
  chart g: none over F_7 avoids all block points and all a_w; sigma columns from closed formulas (sigma_c = 0)
  a_w = [(1, 2, 0), (3, 2, 1), (1, 6, 1), (5, 5, 4), (3, 5, 2), (4, 6, 1), (2, 1, 4), (0, 4, 4), (6, 2, 0), (6, 1, 2), (1, 2, 2), (2, 3, 3)]
  rho1 = [6, 2, 3, 6, 5, 2, 6, 3, 6, 4, 6, 6]
  rho2 = [3, 1, 4, 6, 1, 2, 2, 6, 5, 1, 5, 3]
    k  trials min_act  b_sum  b_span   w  theta  r_span r_blk  s_a  s_c  s_b  eps  direct X1 V5 act>=3 th=12 ok
     2    20     0..2 15..18      6     2     0   6..7  2..3 -2..-1    0  -12 -18..-15     0  20   0   0   0   0
     3    20        2 17..18      9     3     0   3..4     2 -3..-2    0  -12 -21..-18     0  20   0   0   0   0
     4    20        2     18     12     4     0      2     2    -2    0  -12   -18     0  20   0   0   0   0
     5    20        2     18     15     5     0      2     2     0    0  -12   -12     0  20   0   0   0   0
     6    20        2     18 17..18     6  0..1      2     2  1..2    0 -12..-11 -8..-6    16  20   0   0   0   0
     7    20        2     18     18  6..7  0..3      2     2  1..2    0 -12..-9    -6    20  20   0   0   0   0
   universal (k = s0 = 8): min_act 2, active [3, 5, 3, 3, 2, 2, 3, 4, 4, 5, 5, 3], b_sum 18, b_span 18, w 8, theta 6, r_span 2, r_block 2, sigma_a 0, sigma_c 0, sigma_b -6, eps -6, q=0 on 0 lines, dP(flex) [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 2, 2], dP(double) [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1], X1 True, V5 False, ok False
----------------------------------------------------------------------------------------------------
CONTROL  p=7  rho=random  seed=3  lines=[(1, 2, 4), (1, 3, 6), (1, 4, 5), (0, 1, 0), (1, 1, 4), (1, 6, 2), (1, 3, 5), (1, 4, 0), (0, 1, 2), (1, 6, 4), (1, 0, 5), (0, 1, 4)]
  points by number of lines: {2: 18, 3: 8, 4: 4} | incidences: 76 | equations: 72 rank 65 | scalar solution dim s0 = 11
  chart g: none over F_7 avoids all block points and all a_w; sigma columns from closed formulas (sigma_c = 0)
  a_w = [(3, 3, 3), (3, 4, 1), (5, 5, 2), (2, 0, 5), (4, 5, 3), (0, 6, 3), (5, 5, 3), (6, 2, 2), (5, 3, 2), (6, 5, 5), (0, 1, 0), (5, 5, 4)]
  rho1 = [1, 1, 3, 6, 5, 6, 5, 3, 6, 1, 3, 6]
  rho2 = [2, 6, 2, 1, 4, 2, 4, 2, 3, 6, 4, 5]
    k  trials min_act  b_sum  b_span   w  theta  r_span r_blk  s_a  s_c  s_b  eps  direct X1 V5 act>=3 th=12 ok
     2    20     2..3 18..21      6     2     0   6..7     2 -2..-1    0  -12 -18..-15     0  20   9  16   0   0
     3    20        3 20..21      9     3     0   4..5     2 -2..-1    0  -12 -18..-15     0  20  17  20   0   0
     4    20     2..3 20..21     12     4     0   2..3     2 -2..-1    0  -12 -18..-15     0  20  18  18   0   0
     5    20        3     21     15     5     0      2     2     0    0  -12   -12     0  20  20  20   0   0
     6    20        3     21     18     6     0      2     2     2    0  -12    -6     0  20  20  20   0   0
     7    20        3     21 20..21     7  0..1      2     2  3..4    0 -12..-11 -2..0    16  20  20  20   0   0
     8    20        3     21     21     8     3      2     2     3    0   -9     0    20  20  20  20   0   0
     9    20        3     21     21     9     6      2     2     2    0   -6     0    20  20  20  20   0   0
    10    20        3     21     21    10     9      2     2     1    0   -3     0    20  20  20  20   0   0
   universal (k = s0 = 11): min_act 3, active [4, 5, 3, 4, 3, 4, 4, 4, 4, 4, 5, 3], b_sum 21, b_span 21, w 11, theta 12, r_span 2, r_block 2, sigma_a 0, sigma_c 0, sigma_b 0, eps 0, q=0 on 0 lines, dP(flex) [1, 1, 1, 1, 1, 1, 1, 1, 2, 2, 2, 2], dP(double) [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1], X1 True, V5 True, ok True
----------------------------------------------------------------------------------------------------
CONTROL  p=7  rho=hessepattern  seed=1  lines=[(1, 3, 1), (1, 0, 4), (0, 1, 3), (1, 1, 0), (1, 3, 5), (1, 5, 2), (0, 1, 5), (1, 5, 6), (0, 1, 6), (1, 5, 0), (1, 2, 3), (1, 1, 1)]
  points by number of lines: {2: 15, 3: 11, 4: 3} | incidences: 75 | equations: 70 rank 68 | scalar solution dim s0 = 7
  chart g: none over F_7 avoids all block points and all a_w; sigma columns from closed formulas (sigma_c = 0)
  a_w = [(3, 2, 5), (5, 0, 4), (0, 1, 2), (6, 1, 6), (3, 0, 5), (1, 0, 3), (3, 1, 4), (1, 3, 2), (5, 5, 5), (6, 3, 1), (2, 4, 6), (0, 1, 6)]
  rho1 = [0, 0, 0, 5, 6, 1, 3, 4, 1, 2, 4, 6]
  rho2 = [6, 1, 1, 6, 3, 4, 6, 1, 2, 3, 6, 2]
    k  trials min_act  b_sum  b_span   w  theta  r_span r_blk  s_a  s_c  s_b  eps  direct X1 V5 act>=3 th=12 ok
     2    20     0..2 12..17      6     2     0      7  2..4    -1    0  -12   -15     0  20   0   0   0   0
     3    20        2     17      9     3     0      5     2    -1    0  -12   -15     0  20   0   0   0   0
     4    20        2     17     12     4     0   3..4     2 -1..0    0  -12 -15..-12     0  20   0   0   0   0
     5    20        2     17     15     5     0      2     2     0    0  -12   -12     0  20   0   0   0   0
     6    20        2     17     17     6     1      2     2     1    0  -11    -8    20  20   0   0   0   0
   universal (k = s0 = 7): min_act 2, active [3, 3, 3, 3, 3, 3, 4, 4, 2, 3, 4, 3], b_sum 17, b_span 17, w 7, theta 4, r_span 2, r_block 2, sigma_a 0, sigma_c 0, sigma_b -8, eps -8, q=0 on 0 lines, dP(flex) [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 2, 2, 2], dP(double) [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], X1 True, V5 False, ok False
----------------------------------------------------------------------------------------------------
CONTROL  p=7  rho=hessepattern  seed=2  lines=[(1, 3, 3), (1, 2, 0), (1, 0, 6), (1, 5, 3), (1, 0, 2), (1, 6, 2), (1, 2, 6), (1, 0, 0), (1, 4, 4), (1, 2, 3), (1, 6, 4), (1, 5, 6)]
  points by number of lines: {2: 18, 3: 12, 4: 2} | incidences: 80 | equations: 76 rank 69 | scalar solution dim s0 = 11
  chart g: none over F_7 avoids all block points and all a_w; sigma columns from closed formulas (sigma_c = 0)
  a_w = [(1, 2, 0), (3, 2, 1), (1, 6, 1), (5, 5, 4), (3, 5, 2), (4, 6, 1), (2, 1, 4), (0, 4, 4), (6, 2, 0), (6, 1, 2), (1, 2, 2), (2, 3, 3)]
  rho1 = [1, 5, 6, 5, 2, 4, 1, 3, 6, 5, 4, 1]
  rho2 = [3, 1, 4, 2, 5, 3, 2, 6, 5, 5, 4, 1]
    k  trials min_act  b_sum  b_span   w  theta  r_span r_blk  s_a  s_c  s_b  eps  direct X1 V5 act>=3 th=12 ok
     2    20     2..3 19..21      6     2     0      6     2    -2    0  -12   -18     0  20  11  15   0   0
     3    20     2..3 19..21      9     3     0   3..4     2 -3..-2    0  -12 -21..-18     0  20  17  18   0   0
     4    20        3     21     12     4     0      2     2    -2    0  -12   -18     0  20  20  20   0   0
     5    20        3     21     15     5     0      2     2     0    0  -12   -12     0  20  20  20   0   0
     6    20        3     21     18     6     0      2     2     2    0  -12    -6     0  20  20  20   0   0
     7    20        3     21 20..21     7  0..1      2     2  3..4    0 -12..-11 -2..0    17  20  20  20   0   0
     8    20        3     21     21     8     3      2     2     3    0   -9     0    20  20  20  20   0   0
     9    20        3     21     21     9     6      2     2     2    0   -6     0    20  20  20  20   0   0
    10    20        3     21     21 9..10  6..9      2     2  1..2    0 -6..-3     0    20  20  20  20   0   0
   universal (k = s0 = 11): min_act 3, active [4, 5, 4, 4, 5, 3, 4, 4, 4, 6, 3, 4], b_sum 21, b_span 21, w 11, theta 12, r_span 2, r_block 2, sigma_a 0, sigma_c 0, sigma_b 0, eps 0, q=0 on 0 lines, dP(flex) [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 2, 2], dP(double) [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1], X1 True, V5 True, ok True
----------------------------------------------------------------------------------------------------
CONTROL  p=7  rho=hessepattern  seed=3  lines=[(1, 3, 3), (1, 2, 6), (1, 5, 6), (1, 3, 6), (1, 2, 1), (1, 5, 0), (1, 0, 2), (1, 4, 2), (1, 0, 4), (1, 0, 1), (1, 6, 1), (1, 4, 6)]
  points by number of lines: {2: 18, 3: 8, 4: 4} | incidences: 76 | equations: 72 rank 68 | scalar solution dim s0 = 8
  chart g: none over F_7 avoids all block points and all a_w; sigma columns from closed formulas (sigma_c = 0)
  a_w = [(0, 5, 2), (0, 3, 6), (6, 5, 3), (0, 3, 2), (2, 5, 2), (3, 5, 5), (3, 6, 2), (3, 2, 5), (1, 3, 5), (6, 2, 1), (0, 2, 2), (0, 6, 3)]
  rho1 = [5, 2, 1, 5, 6, 3, 1, 5, 5, 6, 4, 1]
  rho2 = [3, 4, 2, 6, 3, 5, 5, 4, 4, 0, 0, 0]
    k  trials min_act  b_sum  b_span   w  theta  r_span r_blk  s_a  s_c  s_b  eps  direct X1 V5 act>=3 th=12 ok
     2    20        2 15..18      6     2     0   6..7     2 -2..-1    0  -12 -18..-15     0  20   0   0   0   0
     3    20        2 16..18      9     3     0   4..5     2 -2..-1    0  -12 -18..-15     0  20   0   0   0   0
     4    20        2     18     12     4     0   2..3     2 -2..-1    0  -12 -18..-15     0  20   0   0   0   0
     5    20        2     18     15     5     0      2     2     0    0  -12   -12     0  20   0   0   0   0
     6    20        2     18 17..18     6  0..1      2     2  1..2    0 -12..-11 -8..-6    17  20   0   0   0   0
     7    20        2     18     18     7     3      2     2     1    0   -9    -6    20  20   0   0   0   0
   universal (k = s0 = 8): min_act 2, active [3, 3, 3, 4, 3, 4, 3, 4, 3, 2, 3, 3], b_sum 18, b_span 18, w 8, theta 6, r_span 2, r_block 2, sigma_a 0, sigma_c 0, sigma_b -6, eps -6, q=0 on 0 lines, dP(flex) [1, 1, 1, 1, 1, 1, 1, 1, 2, 2, 2, 2], dP(double) [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1], X1 True, V5 False, ok False
====================================================================================================
FIELD F_13, cube root of unity 3
Hesse triangles (alpha,beta): [(0, 1), (1, 10), (1, 4), (1, 12)]
Hesse lines (normal vectors, triangle): [((1, 0, 0), 0), ((0, 1, 0), 0), ((0, 0, 1), 0), ((1, 1, 1), 1), ((1, 3, 9), 1), ((1, 9, 3), 1), ((1, 1, 3), 2), ((1, 3, 1), 2), ((1, 9, 9), 2), ((1, 1, 9), 3), ((1, 3, 3), 3), ((1, 9, 1), 3)]
----------------------------------------------------------------------------------------------------
HESSE  p=13  kappa=random  seed=1
  points by number of lines: {2: 12, 4: 9} | incidences: 60 | equations: 54 rank 40 | scalar solution dim s0 = 20
  chart g: none over F_13 avoids all block points and all a_w; sigma columns from closed formulas (sigma_c = 0)
  a_w = [(0, 1, 9), (7, 0, 4), (12, 12, 0), (5, 11, 10), (10, 5, 3), (6, 5, 9), (1, 1, 8), (11, 9, 1), (1, 12, 11), (11, 10, 2), (7, 10, 5), (9, 5, 11)]
  rho1 = [0, 0, 0, 5, 2, 8, 8, 8, 11, 7, 4, 2]
  rho2 = [3, 10, 2, 11, 7, 2, 6, 6, 5, 6, 9, 11]
    k  trials min_act  b_sum  b_span   w  theta  r_span r_blk  s_a  s_c  s_b  eps  direct X1 V5 act>=3 th=12 ok
     2    20     4..5 28..30      6     2     0      6     2    -2    0  -12   -18     0  20  20  20   0   0
     3    20        5 29..30      9     3     0      3     2    -3    0  -12   -21     0  20  20  20   0   0
     4    20        5     30     12     4     0      2     2    -2    0  -12   -18     0  20  20  20   0   0
     5    20        5     30     15     5     0      2     2     0    0  -12   -12     0  20  20  20   0   0
     6    20        5     30     18     6     0      2     2     2    0  -12    -6     0  20  20  20   0   0
     7    20        5     30     21     7     0      2     2     4    0  -12     0     0  20  20  20   0   0
     8    20        5     30     24     8     0      2     2     6    0  -12     6     0  20  20  20   0   0
     9    20        5     30     27     9     0      2     2     8    0  -12    12     0  20  20  20   0   0
    10    20        5     30     30    10     0      2     2    10    0  -12    18    20  20  20  20   0   0
    11    20        5     30     30    11     3      2     2     9    0   -9    18    20  20  20  20   0   0
    12    20        5     30     30    12     6      2     2     8    0   -6    18    20  20  20  20   0   0
    13    20        5     30     30    13     9      2     2     7    0   -3    18    20  20  20  20   0   0
    14    20        5     30     30    14 11..12      2     2     6    0    0    18    20  20  20  20  19  19
    15    20        5     30     30    15    12      2     2     5    0    3    18    20  20  20  20  20  20
    16    20        5     30     30    16    12      2     2     4    0    6    18    20  20  20  20  20  20
    17    20        5     30     30    17    12      2     2     3    0    9    18    20  20  20  20  20  20
    18    20        5     30     30    18    12      2     2     2    0   12    18    20  20  20  20  20  20
    19    20        5     30     30    19    12      2     2     1    0   15    18    20  20  20  20  20  20
   universal (k = s0 = 20): min_act 5, active [5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5], b_sum 30, b_span 30, w 20, theta 12, r_span 2, r_block 2, sigma_a 0, sigma_c 0, sigma_b 18, eps 18, q=0 on 0 lines, dP(flex) [2, 2, 2, 2, 2, 2, 2, 2, 2], dP(double) [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], X1 True, V5 True, ok True
----------------------------------------------------------------------------------------------------
HESSE  p=13  kappa=random  seed=2
  points by number of lines: {2: 12, 4: 9} | incidences: 60 | equations: 54 rank 40 | scalar solution dim s0 = 20
  chart g: none over F_13 avoids all block points and all a_w; sigma columns from closed formulas (sigma_c = 0)
  a_w = [(0, 10, 10), (7, 0, 8), (12, 5, 0), (6, 1, 6), (8, 5, 9), (5, 8, 9), (1, 1, 8), (8, 7, 10), (7, 10, 8), (9, 7, 4), (9, 2, 8), (4, 3, 8)]
  rho1 = [0, 0, 0, 6, 3, 12, 11, 5, 5, 10, 4, 10]
  rho2 = [1, 2, 2, 8, 4, 3, 5, 7, 7, 3, 9, 3]
    k  trials min_act  b_sum  b_span   w  theta  r_span r_blk  s_a  s_c  s_b  eps  direct X1 V5 act>=3 th=12 ok
     2    20     4..5 27..30      6     2     0      6     2    -2    0  -12   -18     0  20  20  20   0   0
     3    20     4..5 29..30      9     3     0      3     2    -3    0  -12   -21     0  20  20  20   0   0
     4    20        5     30     12     4     0      2     2    -2    0  -12   -18     0  20  20  20   0   0
     5    20        5     30     15     5     0      2     2     0    0  -12   -12     0  20  20  20   0   0
     6    20        5     30     18     6     0      2     2     2    0  -12    -6     0  20  20  20   0   0
     7    20        5     30     21     7     0      2     2     4    0  -12     0     0  20  20  20   0   0
     8    20        5     30     24     8     0      2     2     6    0  -12     6     0  20  20  20   0   0
     9    20        5     30     27     9     0      2     2     8    0  -12    12     0  20  20  20   0   0
    10    20        5     30 29..30    10  0..1      2     2 9..10    0 -12..-11 16..18    19  20  20  20   0   0
    11    20        5     30     30    11     3      2     2     9    0   -9    18    20  20  20  20   0   0
    12    20        5     30     30    12     6      2     2     8    0   -6    18    20  20  20  20   0   0
    13    20        5     30     30    13     9      2     2     7    0   -3    18    20  20  20  20   0   0
    14    20        5     30     30    14 11..12      2     2     6    0    0    18    20  20  20  20  18  18
    15    20        5     30     30    15    12      2     2     5    0    3    18    20  20  20  20  20  20
    16    20        5     30     30    16    12      2     2     4    0    6    18    20  20  20  20  20  20
    17    20        5     30     30    17    12      2     2     3    0    9    18    20  20  20  20  20  20
    18    20        5     30     30    18    12      2     2     2    0   12    18    20  20  20  20  20  20
    19    20        5     30     30    19    12      2     2     1    0   15    18    20  20  20  20  20  20
   universal (k = s0 = 20): min_act 5, active [5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5], b_sum 30, b_span 30, w 20, theta 12, r_span 2, r_block 2, sigma_a 0, sigma_c 0, sigma_b 18, eps 18, q=0 on 0 lines, dP(flex) [2, 2, 2, 2, 2, 2, 2, 2, 2], dP(double) [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], X1 True, V5 True, ok True
----------------------------------------------------------------------------------------------------
HESSE  p=13  kappa=random  seed=3
  points by number of lines: {2: 12, 4: 9} | incidences: 60 | equations: 54 rank 40 | scalar solution dim s0 = 20
  chart g: none over F_13 avoids all block points and all a_w; sigma columns from closed formulas (sigma_c = 0)
  a_w = [(0, 5, 6), (4, 0, 5), (12, 8, 0), (9, 12, 5), (8, 5, 9), (11, 10, 1), (4, 3, 2), (9, 2, 11), (12, 5, 11), (11, 11, 12), (3, 2, 10), (5, 10, 9)]
  rho1 = [0, 0, 0, 3, 6, 10, 8, 11, 10, 2, 10, 1]
  rho2 = [4, 10, 9, 4, 8, 9, 6, 5, 1, 11, 3, 12]
    k  trials min_act  b_sum  b_span   w  theta  r_span r_blk  s_a  s_c  s_b  eps  direct X1 V5 act>=3 th=12 ok
     2    20     4..5 27..30      6     2     0      6     2    -2    0  -12   -18     0  20  20  20   0   0
     3    20     4..5 29..30      9     3     0      3     2    -3    0  -12   -21     0  20  20  20   0   0
     4    20        5     30     12     4     0      2     2    -2    0  -12   -18     0  20  20  20   0   0
     5    20        5     30     15     5     0      2     2     0    0  -12   -12     0  20  20  20   0   0
     6    20        5     30     18     6     0      2     2     2    0  -12    -6     0  20  20  20   0   0
     7    20        5     30     21     7     0      2     2     4    0  -12     0     0  20  20  20   0   0
     8    20        5     30     24     8     0      2     2     6    0  -12     6     0  20  20  20   0   0
     9    20        5     30     27     9     0      2     2     8    0  -12    12     0  20  20  20   0   0
    10    20        5     30 29..30    10  0..1      2     2 9..10    0 -12..-11 16..18    18  20  20  20   0   0
    11    20        5     30     30    11     3      2     2     9    0   -9    18    20  20  20  20   0   0
    12    20        5     30     30    12     6      2     2     8    0   -6    18    20  20  20  20   0   0
    13    20        5     30     30    13     9      2     2     7    0   -3    18    20  20  20  20   0   0
    14    20        5     30     30    14 11..12      2     2     6    0    0    18    20  20  20  20  18  18
    15    20        5     30     30    15    12      2     2     5    0    3    18    20  20  20  20  20  20
    16    20        5     30     30    16    12      2     2     4    0    6    18    20  20  20  20  20  20
    17    20        5     30     30    17    12      2     2     3    0    9    18    20  20  20  20  20  20
    18    20        5     30     30    18    12      2     2     2    0   12    18    20  20  20  20  20  20
    19    20        5     30     30    19    12      2     2     1    0   15    18    20  20  20  20  20  20
   universal (k = s0 = 20): min_act 5, active [5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5], b_sum 30, b_span 30, w 20, theta 12, r_span 2, r_block 2, sigma_a 0, sigma_c 0, sigma_b 18, eps 18, q=0 on 0 lines, dP(flex) [2, 2, 2, 2, 2, 2, 2, 2, 2], dP(double) [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], X1 True, V5 True, ok True
----------------------------------------------------------------------------------------------------
HESSE  p=13  kappa=one  seed=1
  points by number of lines: {2: 12, 4: 9} | incidences: 60 | equations: 54 rank 40 | scalar solution dim s0 = 20
  chart g: none over F_13 avoids all block points and all a_w; sigma columns from closed formulas (sigma_c = 0)
  a_w = [(0, 10, 4), (5, 0, 10), (8, 3, 0), (8, 2, 3), (4, 1, 5), (8, 11, 12), (7, 7, 4), (10, 9, 2), (12, 11, 5), (5, 11, 4), (10, 5, 9), (6, 5, 1)]
  rho1 = [0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1]
  rho2 = [1, 1, 1, 10, 10, 10, 4, 4, 4, 12, 12, 12]
    k  trials min_act  b_sum  b_span   w  theta  r_span r_blk  s_a  s_c  s_b  eps  direct X1 V5 act>=3 th=12 ok
     2    20     4..5 27..30      6     2     0      6     2    -2    0  -12   -18     0  20  20  20   0   0
     3    20        5     30      9     3     0      3     2    -3    0  -12   -21     0  20  20  20   0   0
     4    20        5     30     12     4     0      2     2    -2    0  -12   -18     0  20  20  20   0   0
     5    20        5     30     15     5     0      2     2     0    0  -12   -12     0  20  20  20   0   0
     6    20        5     30     18     6     0      2     2     2    0  -12    -6     0  20  20  20   0   0
     7    20        5     30     21     7     0      2     2     4    0  -12     0     0  20  20  20   0   0
     8    20        5     30     24     8     0      2     2     6    0  -12     6     0  20  20  20   0   0
     9    20        5     30     27     9     0      2     2     8    0  -12    12     0  20  20  20   0   0
    10    20        5     30 29..30    10  0..1      2     2 9..10    0 -12..-11 16..18    19  20  20  20   0   0
    11    20        5     30     30    11     3      2     2     9    0   -9    18    20  20  20  20   0   0
    12    20        5     30     30    12     6      2     2     8    0   -6    18    20  20  20  20   0   0
    13    20        5     30     30    13     9      2     2     7    0   -3    18    20  20  20  20   0   0
    14    20        5     30     30    14 11..12      2     2     6    0    0    18    20  20  20  20  18  18
    15    20        5     30     30    15    12      2     2     5    0    3    18    20  20  20  20  20  20
    16    20        5     30     30    16    12      2     2     4    0    6    18    20  20  20  20  20  20
    17    20        5     30     30    17    12      2     2     3    0    9    18    20  20  20  20  20  20
    18    20        5     30     30    18    12      2     2     2    0   12    18    20  20  20  20  20  20
    19    20        5     30     30    19    12      2     2     1    0   15    18    20  20  20  20  20  20
   universal (k = s0 = 20): min_act 5, active [5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5], b_sum 30, b_span 30, w 20, theta 12, r_span 2, r_block 2, sigma_a 0, sigma_c 0, sigma_b 18, eps 18, q=0 on 0 lines, dP(flex) [2, 2, 2, 2, 2, 2, 2, 2, 2], dP(double) [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], X1 True, V5 True, ok True
----------------------------------------------------------------------------------------------------
HESSE  p=13  kappa=one  seed=2
  points by number of lines: {2: 12, 4: 9} | incidences: 60 | equations: 54 rank 40 | scalar solution dim s0 = 20
  chart g: none over F_13 avoids all block points and all a_w; sigma columns from closed formulas (sigma_c = 0)
  a_w = [(0, 2, 2), (6, 0, 12), (12, 10, 0), (5, 4, 4), (10, 5, 3), (10, 7, 6), (7, 2, 10), (12, 3, 5), (6, 7, 1), (8, 10, 11), (5, 8, 12), (1, 2, 7)]
  rho1 = [0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1]
  rho2 = [1, 1, 1, 10, 10, 10, 4, 4, 4, 12, 12, 12]
    k  trials min_act  b_sum  b_span   w  theta  r_span r_blk  s_a  s_c  s_b  eps  direct X1 V5 act>=3 th=12 ok
     2    20     4..5 27..30      6     2     0      6     2    -2    0  -12   -18     0  20  20  20   0   0
     3    20     4..5 29..30      9     3     0      3     2    -3    0  -12   -21     0  20  20  20   0   0
     4    20        5     30     12     4     0      2     2    -2    0  -12   -18     0  20  20  20   0   0
     5    20        5     30     15     5     0      2     2     0    0  -12   -12     0  20  20  20   0   0
     6    20        5     30     18     6     0      2     2     2    0  -12    -6     0  20  20  20   0   0
     7    20        5     30     21     7     0      2     2     4    0  -12     0     0  20  20  20   0   0
     8    20        5     30     24     8     0      2     2     6    0  -12     6     0  20  20  20   0   0
     9    20        5     30     27     9     0      2     2     8    0  -12    12     0  20  20  20   0   0
    10    20        5     30 29..30    10  0..1      2     2 9..10    0 -12..-11 16..18    19  20  20  20   0   0
    11    20        5     30     30    11     3      2     2     9    0   -9    18    20  20  20  20   0   0
    12    20        5     30     30    12     6      2     2     8    0   -6    18    20  20  20  20   0   0
    13    20        5     30     30    13     9      2     2     7    0   -3    18    20  20  20  20   0   0
    14    20        5     30     30    14 11..12      2     2     6    0    0    18    20  20  20  20  19  19
    15    20        5     30     30    15    12      2     2     5    0    3    18    20  20  20  20  20  20
    16    20        5     30     30    16    12      2     2     4    0    6    18    20  20  20  20  20  20
    17    20        5     30     30    17    12      2     2     3    0    9    18    20  20  20  20  20  20
    18    20        5     30     30    18    12      2     2     2    0   12    18    20  20  20  20  20  20
    19    20        5     30     30    19    12      2     2     1    0   15    18    20  20  20  20  20  20
   universal (k = s0 = 20): min_act 5, active [5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5], b_sum 30, b_span 30, w 20, theta 12, r_span 2, r_block 2, sigma_a 0, sigma_c 0, sigma_b 18, eps 18, q=0 on 0 lines, dP(flex) [2, 2, 2, 2, 2, 2, 2, 2, 2], dP(double) [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], X1 True, V5 True, ok True
----------------------------------------------------------------------------------------------------
CONTROL  p=13  rho=random  seed=1  lines=[(1, 7, 0), (1, 1, 3), (1, 2, 4), (1, 8, 3), (1, 11, 5), (1, 8, 1), (1, 12, 8), (1, 1, 5), (1, 10, 12), (1, 5, 3), (1, 2, 8), (1, 5, 6)]
  points by number of lines: {2: 39, 3: 9} | incidences: 105 | equations: 108 rank 100 | scalar solution dim s0 = 5
  chart g: none over F_13 avoids all block points and all a_w; sigma columns from closed formulas (sigma_c = 0)
  a_w = [(0, 0, 11), (1, 6, 2), (12, 0, 10), (6, 5, 2), (1, 2, 11), (6, 3, 9), (1, 6, 12), (3, 4, 9), (8, 7, 0), (4, 6, 6), (2, 1, 6), (6, 11, 5)]
  rho1 = [1, 8, 5, 3, 4, 6, 10, 5, 7, 8, 11, 6]
  rho2 = [8, 5, 7, 1, 8, 2, 10, 11, 9, 7, 6, 2]
    k  trials min_act  b_sum  b_span   w  theta  r_span r_blk  s_a  s_c  s_b  eps  direct X1 V5 act>=3 th=12 ok
     2    20        0 11..12      6     2     0      7     5    -1    0  -12   -15     0  20   0   0   0   0
     3    20        0     12      9     3     0   5..6     5 -1..0    0  -12 -15..-12     0  20   0   0   0   0
     4    20        0     12  9..11  3..4  0..1      5     5 -1..0    0 -12..-11 -15..-11     0  20   0   0   0   0
     5    20        0     12 11..12  4..5  1..3      5     5     0    0 -11..-9 -11..-9    19  20   0   0   0   0
     6    20        0     12     12     5     3      5     5     0    0   -9    -9    20  20   0   0   0   0
   universal (k = s0 = 5): min_act 0, active [2, 0, 0, 4, 0, 5, 2, 3, 2, 4, 3, 4], b_sum 12, b_span 12, w 5, theta 3, r_span 5, r_block 5, sigma_a 0, sigma_c 0, sigma_b -9, eps -9, q=0 on 3 lines, dP(flex) [0, 0, 0, 1, 1, 1, 1, 1, 1], dP(double) [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1], X1 True, V5 False, ok False
----------------------------------------------------------------------------------------------------
CONTROL  p=13  rho=random  seed=2  lines=[(1, 7, 8), (1, 4, 6), (1, 2, 1), (1, 11, 9), (1, 0, 8), (0, 1, 10), (1, 6, 2), (1, 0, 3), (1, 9, 12), (1, 5, 4), (1, 12, 9), (1, 12, 12)]
  points by number of lines: {2: 27, 3: 9, 4: 2} | incidences: 89 | equations: 88 rank 83 | scalar solution dim s0 = 6
  chart g: none over F_13 avoids all block points and all a_w; sigma columns from closed formulas (sigma_c = 0)
  a_w = [(5, 5, 8), (0, 5, 1), (2, 12, 0), (10, 7, 12), (9, 4, 7), (5, 5, 6), (8, 11, 2), (4, 8, 3), (8, 1, 4), (11, 7, 8), (12, 4, 2), (0, 1, 12)]
  rho1 = [4, 6, 11, 10, 3, 12, 6, 11, 7, 12, 12, 5]
  rho2 = [1, 7, 11, 1, 4, 3, 12, 10, 1, 9, 5, 8]
    k  trials min_act  b_sum  b_span   w  theta  r_span r_blk  s_a  s_c  s_b  eps  direct X1 V5 act>=3 th=12 ok
     2    20        2 14..16      6     2     0      8     2     0    0  -12   -12     0  20   0   0   0   0
     3    20        2     16      9     3     0      6     2     0    0  -12   -12     0  20   0   0   0   0
     4    20        2     16     12     4     0      4     2     0    0  -12   -12     0  20   0   0   0   0
     5    20        2     16     15     5     0   2..3     2  0..1    0  -12 -12..-9     0  20   0   0   0   0
     6    20        2     16 15..16  5..6  0..2   2..3     2  0..1    0 -12..-10 -12..-9    16  20   0   0   0   0
   universal (k = s0 = 6): min_act 2, active [4, 4, 2, 3, 4, 4, 4, 2, 3, 4, 3, 2], b_sum 16, b_span 16, w 6, theta 2, r_span 2, r_block 2, sigma_a 0, sigma_c 0, sigma_b -10, eps -10, q=0 on 0 lines, dP(flex) [1, 1, 1, 1, 1, 1, 1, 1, 1, 2, 2], dP(double) [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1], X1 True, V5 False, ok False
----------------------------------------------------------------------------------------------------
CONTROL  p=13  rho=random  seed=3  lines=[(1, 3, 12), (1, 0, 1), (1, 8, 3), (1, 3, 3), (1, 7, 10), (1, 5, 12), (1, 8, 10), (1, 5, 2), (1, 9, 5), (1, 2, 12), (1, 7, 11), (1, 11, 7)]
  points by number of lines: {2: 27, 3: 11, 4: 1} | incidences: 91 | equations: 90 rank 84 | scalar solution dim s0 = 7
  chart g: none over F_13 avoids all block points and all a_w; sigma columns from closed formulas (sigma_c = 0)
  a_w = [(12, 7, 7), (11, 7, 2), (11, 4, 3), (8, 5, 1), (0, 11, 4), (2, 2, 12), (0, 11, 12), (5, 6, 2), (12, 3, 0), (3, 9, 8), (0, 7, 5), (2, 11, 1)]
  rho1 = [2, 1, 11, 1, 5, 5, 2, 5, 12, 10, 8, 6]
  rho2 = [9, 6, 2, 3, 3, 2, 12, 2, 2, 8, 2, 7]
    k  trials min_act  b_sum  b_span   w  theta  r_span r_blk  s_a  s_c  s_b  eps  direct X1 V5 act>=3 th=12 ok
     2    20        2 15..16      6     2     0      8     3     0    0  -12   -12     0  20   0   0   0   0
     3    20        2     16      9     3     0      6     3     0    0  -12   -12     0  20   0   0   0   0
     4    20        2     16     12     4     0      4     3     0    0  -12   -12     0  20   0   0   0   0
     5    20        2     16 14..15     5  0..1   3..4     3  0..2    0 -12..-11 -11..-6     0  20   0   0   0   0
     6    20        2     16 15..16     6  2..3      3     3  0..1    0 -10..-9 -9..-7    19  20   0   0   0   0
   universal (k = s0 = 7): min_act 2, active [4, 4, 2, 3, 3, 4, 4, 3, 3, 4, 2, 2], b_sum 16, b_span 16, w 7, theta 5, r_span 3, r_block 3, sigma_a 0, sigma_c 0, sigma_b -7, eps -7, q=0 on 0 lines, dP(flex) [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], dP(double) [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1], X1 True, V5 False, ok False
----------------------------------------------------------------------------------------------------
CONTROL  p=13  rho=hessepattern  seed=1  lines=[(1, 7, 0), (1, 1, 3), (1, 2, 4), (1, 8, 3), (1, 11, 5), (1, 8, 1), (1, 12, 8), (1, 1, 5), (1, 10, 12), (1, 5, 3), (1, 2, 8), (1, 5, 6)]
  points by number of lines: {2: 39, 3: 9} | incidences: 105 | equations: 108 rank 98 | scalar solution dim s0 = 7
  chart g: none over F_13 avoids all block points and all a_w; sigma columns from closed formulas (sigma_c = 0)
  a_w = [(0, 0, 7), (2, 12, 4), (11, 10, 2), (1, 5, 8), (12, 11, 2), (6, 6, 11), (1, 1, 0), (6, 2, 1), (1, 3, 5), (0, 3, 8), (8, 7, 7), (4, 12, 11)]
  rho1 = [0, 0, 0, 5, 11, 6, 2, 8, 3, 7, 5, 12]
  rho2 = [9, 10, 4, 9, 12, 3, 12, 9, 5, 5, 11, 3]
    k  trials min_act  b_sum  b_span   w  theta  r_span r_blk  s_a  s_c  s_b  eps  direct X1 V5 act>=3 th=12 ok
     2    20        2 16..17      6     2     0      7     2    -1    0  -12   -15     0  20   0   0   0   0
     3    20        2     17      9     3     0      5     2    -1    0  -12   -15     0  20   0   0   0   0
     4    20        2     17     12     4     0      3     2    -1    0  -12   -15     0  20   0   0   0   0
     5    20        2     17     15     5     0      2     2     0    0  -12   -12     0  20   0   0   0   0
     6    20        2     17     17     6     1      2     2     1    0  -11    -8    20  20   0   0   0   0
   universal (k = s0 = 7): min_act 2, active [4, 4, 3, 3, 3, 3, 4, 3, 2, 3, 3, 4], b_sum 17, b_span 17, w 7, theta 4, r_span 2, r_block 2, sigma_a 0, sigma_c 0, sigma_b -8, eps -8, q=0 on 0 lines, dP(flex) [1, 1, 1, 1, 1, 1, 1, 1, 1], dP(double) [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1], X1 True, V5 False, ok False
----------------------------------------------------------------------------------------------------
CONTROL  p=13  rho=hessepattern  seed=2  lines=[(1, 7, 8), (1, 4, 6), (1, 2, 1), (1, 11, 9), (1, 0, 8), (0, 1, 10), (1, 6, 2), (1, 0, 3), (1, 9, 12), (1, 5, 4), (1, 12, 9), (1, 12, 12)]
  points by number of lines: {2: 27, 3: 9, 4: 2} | incidences: 89 | equations: 88 rank 80 | scalar solution dim s0 = 9
  chart g: none over F_13 avoids all block points and all a_w; sigma columns from closed formulas (sigma_c = 0)
  a_w = [(9, 9, 4), (8, 1, 11), (5, 0, 8), (0, 5, 4), (2, 6, 3), (10, 0, 0), (5, 2, 11), (8, 8, 6), (4, 11, 12), (8, 8, 1), (11, 8, 4), (12, 6, 6)]
  rho1 = [8, 10, 10, 11, 10, 5, 9, 2, 8, 2, 8, 11]
  rho2 = [9, 8, 8, 6, 9, 11, 4, 11, 5, 4, 3, 9]
    k  trials min_act  b_sum  b_span   w  theta  r_span r_blk  s_a  s_c  s_b  eps  direct X1 V5 act>=3 th=12 ok
     2    20     0..2 16..19      6     2     0      8  2..3     0    0  -12   -12     0  20   0   0   0   0
     3    20        2     19      9     3     0      6     2     0    0  -12   -12     0  20   0   0   0   0
     4    20        2     19     12     4     0      4     2     0    0  -12   -12     0  20   0   0   0   0
     5    20        2     19     15     5     0   2..3     2  0..1    0  -12 -12..-9     0  20   0   0   0   0
     6    20        2     19     18     6     0      2     2     2    0  -12    -6     0  20   0   0   0   0
     7    20        2     19     19     7     2      2     2     2    0  -10    -4    20  20   0   0   0   0
     8    20        2     19     19     8     5      2     2     1    0   -7    -4    20  20   0   0   0   0
   universal (k = s0 = 9): min_act 2, active [5, 4, 3, 2, 3, 3, 5, 4, 3, 4, 3, 4], b_sum 19, b_span 19, w 9, theta 8, r_span 2, r_block 2, sigma_a 0, sigma_c 0, sigma_b -4, eps -4, q=0 on 0 lines, dP(flex) [1, 1, 1, 1, 1, 1, 1, 1, 1, 2, 2], dP(double) [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1], X1 True, V5 False, ok False
----------------------------------------------------------------------------------------------------
CONTROL  p=13  rho=hessepattern  seed=3  lines=[(1, 3, 12), (1, 0, 1), (1, 8, 3), (1, 3, 3), (1, 7, 10), (1, 5, 12), (1, 8, 10), (1, 5, 2), (1, 9, 5), (1, 2, 12), (1, 7, 11), (1, 11, 7)]
  points by number of lines: {2: 27, 3: 11, 4: 1} | incidences: 91 | equations: 90 rank 84 | scalar solution dim s0 = 7
  chart g: none over F_13 avoids all block points and all a_w; sigma columns from closed formulas (sigma_c = 0)
  a_w = [(7, 1, 10), (12, 9, 1), (11, 7, 8), (8, 5, 1), (0, 11, 4), (2, 2, 12), (0, 11, 12), (5, 6, 2), (12, 3, 0), (3, 9, 8), (0, 7, 5), (2, 11, 1)]
  rho1 = [8, 6, 9, 11, 8, 12, 3, 2, 12, 9, 9, 10]
  rho2 = [0, 0, 0, 11, 8, 12, 12, 8, 9, 5, 5, 7]
    k  trials min_act  b_sum  b_span   w  theta  r_span r_blk  s_a  s_c  s_b  eps  direct X1 V5 act>=3 th=12 ok
     2    20        2 16..17      6     2     0      8     2     0    0  -12   -12     0  20   0   0   0   0
     3    20        2     17      9     3     0      6     2     0    0  -12   -12     0  20   0   0   0   0
     4    20        2     17     12     4     0      4     2     0    0  -12   -12     0  20   0   0   0   0
     5    20        2     17     15     5     0      2     2     0    0  -12   -12     0  20   0   0   0   0
     6    20        2     17 16..17     6  1..2      2     2  0..1    0 -11..-10 -10..-8    19  20   0   0   0   0
   universal (k = s0 = 7): min_act 2, active [4, 3, 2, 3, 2, 4, 3, 2, 4, 5, 2, 4], b_sum 17, b_span 17, w 7, theta 4, r_span 2, r_block 2, sigma_a 0, sigma_c 0, sigma_b -8, eps -8, q=0 on 0 lines, dP(flex) [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 2], dP(double) [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1], X1 True, V5 False, ok False
====================================================================================================
CHART CHECK over F_43 (direct sigma computation with an admissible chart g)
----------------------------------------------------------------------------------------------------
HESSE  p=43  kappa=random  seed=1
  points by number of lines: {2: 12, 4: 9} | incidences: 60 | equations: 54 rank 40 | scalar solution dim s0 = 20
  chart g = [1, 42, 20]
  a_w = [(0, 2, 23), (28, 0, 40), (1, 41, 0), (18, 24, 1), (38, 39, 2), (21, 39, 42), (2, 4, 42), (42, 40, 19), (1, 38, 42), (14, 20, 11), (2, 19, 38), (15, 9, 5)]
  rho1 = [0, 0, 0, 17, 8, 32, 29, 31, 42, 25, 14, 7]
  rho2 = [9, 37, 5, 35, 19, 33, 37, 1, 18, 9, 36, 18]
    k  trials min_act  b_sum  b_span   w  theta  r_span r_blk  s_a  s_c  s_b  eps  direct X1 V5 act>=3 th=12 ok
     6     5        5     30     18     6     0      2     2     2    0  -12    -6     0   5   5   5   0   0
    11     5        5     30     30    11     3      2     2     9    0   -9    18     5   5   5   5   0   0
    12     5        5     30     30    12     6      2     2     8    0   -6    18     5   5   5   5   0   0
    16     5        5     30     30    16    12      2     2     4    0    6    18     5   5   5   5   5   5
   universal (k = s0 = 20): min_act 5, active [5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5], b_sum 30, b_span 30, w 20, theta 12, r_span 2, r_block 2, sigma_a 0, sigma_c 0, sigma_b 18, eps 18, q=0 on 0 lines, dP(flex) [2, 2, 2, 2, 2, 2, 2, 2, 2], dP(double) [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], X1 True, V5 True, ok True
----------------------------------------------------------------------------------------------------
HESSE  p=43  kappa=random  seed=2
  points by number of lines: {2: 12, 4: 9} | incidences: 60 | equations: 54 rank 40 | scalar solution dim s0 = 20
  chart g = [1, 19, 37]
  a_w = [(0, 28, 35), (33, 0, 31), (35, 15, 0), (33, 1, 9), (3, 20, 36), (24, 29, 37), (21, 6, 17), (28, 10, 41), (11, 41, 22), (12, 26, 30), (15, 27, 35), (12, 36, 25)]
  rho1 = [0, 0, 0, 24, 11, 20, 17, 39, 14, 39, 3, 38]
  rho2 = [4, 6, 6, 14, 10, 26, 38, 29, 6, 2, 20, 24]
    k  trials min_act  b_sum  b_span   w  theta  r_span r_blk  s_a  s_c  s_b  eps  direct X1 V5 act>=3 th=12 ok
     6     5        5     30     18     6     0      2     2     2    0  -12    -6     0   5   5   5   0   0
    11     5        5     30     30    11     3      2     2     9    0   -9    18     5   5   5   5   0   0
    12     5        5     30     30    12     6      2     2     8    0   -6    18     5   5   5   5   0   0
    16     5        5     30     30    16    12      2     2     4    0    6    18     5   5   5   5   5   5
   universal (k = s0 = 20): min_act 5, active [5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5], b_sum 30, b_span 30, w 20, theta 12, r_span 2, r_block 2, sigma_a 0, sigma_c 0, sigma_b 18, eps 18, q=0 on 0 lines, dP(flex) [2, 2, 2, 2, 2, 2, 2, 2, 2], dP(double) [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], X1 True, V5 True, ok True
====================================================================================================
total time 27.3 s
```

## Ergebnis

gerechnet (Programm): Auf der Hesse-Konfiguration über F₇ und F₁₃ gibt es lokale Blockdaten mit Blocktreue und exakter Quotientenbedingung modulo V_I, aber erst ab dim W ≥ 14 und nicht für k = 2 bis 6; die universelle Lösung (dim W_I = 20) hat b_I = 30, σ_a = σ_c = 0 im lokalen Modell und σ_b = ε = 18, und die Gegenprobe über F₁₃ scheitert in allen sechs Fällen.

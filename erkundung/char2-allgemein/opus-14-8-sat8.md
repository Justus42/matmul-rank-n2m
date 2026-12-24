Außerhalb der Stufen, ungeprüft, kein Status.

# opus-14-8-sat8 · Sättigung acht (h=7) für (2,2,1) und (2,2,2)

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| (2,2,1) im Zweig dim V_sat=8: ausgeschlossen | hergeleitet (Normalform, §1–§3) und nachgerechnet (Lift, §4–§6) | Profil 14.8, h=7, j=2 und j=3. Unter den übernommenen Eingängen §0. Fällt schon am universellen Zielspann. |
| (2,2,2) im Zweig dim V_sat=8: ausgeschlossen | hergeleitet und nachgerechnet, wie oben | wie oben |
| Binäre Normalform: X ≅ {(y,s)∈A⁵×F₂ : τ(y)=c·s}, die F_i lesen y_i ab, E⊗φ liest s ab. Das Zeilenbüschel τ=(τ₁,τ₂) hat genau zwei Klassen. | hergeleitet (§1), nachgerechnet (Klassen, §1.5) | dim V_sat=8, beliebiges h. Das Residuum c und E gehören zu h=7. |
| Abgleich mit DV: von den 328 Masken liegen 8 in Klasse I und 320 in Klasse II, keine außerhalb | nachgerechnet (§2) | Masken aus `chatgpt-14-8-d-vier/register/f4-high.txt` |
| V_H: sieben Klassen (Büschel, E, c), davon fünf mit Tafeln; 11276 Y-Tafeln | hergeleitet und nachgerechnet (§3) | h=7 |
| Keine der 11276 Tafeln hat die 42 Ziele im universellen Spann. `lift.cpp` und die unabhängige Fassung `universal.py` stimmen Tafel für Tafel überein (Rang und fehlende Ziele). | nachgerechnet (§4) | Positivkontrolle an diff-3-5 (Siebener): 34 von 400 Tafeln bestehen in beiden Programmen |
| Auch ohne den universellen Spann fällt jede Tafel im Ausgabelift und Punktpreis, bei u=2 und u=1 | nachgerechnet (§5) | zweiter Weg zum Ausschluss innerhalb von `lift.cpp`, unter den Eingängen von S §4(b), (c) |
| Dots Zweipunktbedingungen und χ werden für den Ausschluss nicht gebraucht. Die Indexkonvention aus Siebener §7.3 berührt ihn deshalb nicht. | hergeleitet (§6) | u=2, j=3 |
| Ein strukturelles Argument für das Scheitern am Spann habe ich nicht. Die φ-Projektion erklärt es für drei der fünf Modelle vollständig, für zwei teilweise. | nachgerechnet (§7) | beschreibend |

**Übernommen.** Lesestand ist commit [635abe25983c68b4a4bea62d6eec4800c3c472af](https://github.com/Justus42/matmul-rank-n2m/commit/635abe25983c68b4a4bea62d6eec4800c3c472af) (Merge #2047), HEAD von main beim Start der Sitzung. Die Auftragsdatei kam mit 55b886966107ca54793afade9fe13cc1e9271b75. Keine Fremdmodelle. Geändert werden nur dieser Bericht und der Ordner `opus-14-8-sat8/`.

**Übernommen.** Tupel (d_Ω,q_Ω,u): (2,2,1) ist u=1, (2,2,2) ist u=2. Profil 14.8: m=14, r=69, n=dim H=5. Bezeichnungen wie im Siebener-Bericht `opus-14-8-siebener.md` (im Folgenden S).

## 0. Eingänge

**Übernommen** (ungeprüft, wie in den Quellen):
- `chatgpt-14-8-d-vier.md` (DV):
  - §1.2: B_pur mit dim 23, die Sättigung V_sat nach (2) und V_H⊂V_sat;
  - §2: die Sättigungsliste, darunter 328 Masken mit dim V_sat=8, und das Register `chatgpt-14-8-d-vier/register/f4-high.txt`;
  - §2.1: H(v) hat injektive gemeinsame Auswertung auf X (dim X=14);
  - §2.4: bei dim V_sat=8 ist der Rang-eins-Anteil von V_sat genau A⊗φ mit binärem φ und ker φ=ΣB_p; H hat keinen Nichtnulloperator vom Rang ≤2.
- `chatgpt-14-8-bueschel.md`: k_H=14 und die Zeilenrelation R vom Rang drei, generisch und bei ω.
- Codex, `codex-14-8-schluss.md` §§1–5: Zweikanalform W_G=L₁(G;z)T₁+L₂(G;z)T₂ mit H(v)=ker L(v) bei h=7, c=dim H₀≤4, die Minorbedingung bei ω.
- Dot, `chatgpt-a2-webs-f2.md` §§3–5: dim K₁=2 (mit K₀=0), die Normalformen bei c=3 und c=4, j(ℒ)=2 bei u=1, das Zweipunktmodell mit (F2) und χ im Zweig u=2, j=3.
- S §2 (A1/A2-Familien der Y-Tafeln), S §3 (Normierung und Filter des Tafelgenerators), S §4 (Lift in drei Stufen) mit den Programmen `common.hpp`, `gen.cpp`, `lift.cpp`, `check.cpp` aus `opus-14-8-siebener/`. Sie sind unverändert kopiert; `lift.cpp` hat eine zusätzliche Ausgabezeile (Schalter `-ulog`, §4).
- GP-Blockformen und die Y-Bilanz wie in S §0.

S ist nicht gegengelesen. Der Ausschluss hier hängt an S §2 und §4(a) und an den Programmen von S.

## 1. Binäre Normalform (hergeleitet)

### 1.1 Restriktion auf X₀

Sei X₀=ker φ=ΣB_p, dim 13. Ein G∈Hom(X,A) verschwindet genau dann auf X₀, wenn G∈A⊗φ. Die Restriktion V_sat→Hom(X₀,A) hat also den Kern V_sat∩(A⊗φ)=A⊗φ (DV §2.4) und das Bild
```
W₅ := V_sat|X₀,  dim W₅ = 8−3 = 5.
```
Es gilt H(v)⊂V_H⊗F⊂V_sat⊗F (DV §1.2). H(v) enthält keinen Operator vom Rang ≤2, also gilt H(v)∩(A⊗φ⊗F)=0. Die Restriktion ist auf H(v) injektiv, ihr Bild liegt in W₅⊗F, und aus Dimensionsgründen ist
```
H(v)|X₀ = W₅⊗F.                                              (1)
```

### 1.2 Das Relationsbüschel T₀

H(v) wertet X injektiv aus, also wertet W₅ auch X₀ injektiv aus. Die 15 Zeilenformen e_jᵀG (j=0,1,2, G aus einer Basis von W₅) spannen X₀* (dim 13). Sie haben genau einen zweidimensionalen Relationsraum
```
T₀ ⊂ A*⊗W₅*,  dim T₀ = 15−13 = 2.
```
T₀ ist binär, weil X₀ und W₅ binär sind. Die Zeilenrelation R(v) von H(v) auf X ist auch eine Relation auf X₀. Über (1) liegt sie in T₀⊗F, ist nicht null und hat Rang drei, generisch und bei ω.

### 1.3 Koordinaten

Wähle F₀,…,F₄∈V_sat, deren Restriktionen eine Basis von W₅ bilden. Die Abbildung
```
X → A⁵×F₂,  x ↦ (F₀x,…,F₄x, φ(x))
```
ist injektiv: auf X₀ wegen der Injektivität von W₅, und φ trennt X₀ vom Rest. Ihr Bild hat Dimension 14, also Kodimension zwei. Auf s=0 ist es {τ(y)=0}, wobei τ=(τ₁,τ₂) eine Basis von T₀ ist, aufgefasst als Formen auf A⁵. Also
```
X ≅ { (y,s) ∈ A⁵×F₂ : τ_k(y) = c_k s, k=1,2 },  F_i(y,s)=y_i,  (aφ)(y,s)=a·s.   (2)
```
Ersetzt man F_i durch F_i+b_iφ (b_i∈A), so wird y_i durch y_i+b_i s ersetzt und c durch c+τ(b). τ: A⁵→F₂² ist surjektiv, also lässt sich c in V_sat auf null normieren. V_sat ist dann der Spann der F_i und von A⊗φ.

### 1.4 V_H bei h=7

V_H⊂V_sat enthält alle H(v). Nach (1) ist V_H|X₀=W₅, also
```
dim(V_H∩A⊗φ) = 7−5 = 2,  V_H∩(A⊗φ) = E⊗φ,  E⊂A eine Ebene.
```
Das deckt sich mit DV §3.3 (≥2 und A⊗φ⊄V_H) und gibt hier genau zwei. Wähle die Hebungen F_i in V_H. Dann gilt (2) mit einem c∈F₂², und V_H=⟨F₀,…,F₄⟩⊕E⊗φ. Erlaubt bleiben die Verschiebungen F_i→F_i+b_iφ mit b_i∈E. Sie ändern c um τ(b). Das Residuum ist also
```
c ∈ F₂² / τ(E⁵).
```
Die Daten von V_H sind damit das Büschel τ, die Ebene E=ker ν (ν∈A*∖0) und die Klasse von c.

### 1.5 Büschelklassen

**Hergeleitet.** τ_k=Σ_i u_{k,i}⊗y_i mit u_{k,i}∈A*. Fasse die fünf Paare (u_{1,i},u_{2,i})∈F₂⁶ als Spalten auf. Ein Basiswechsel in W₅ (GL₅) wirkt durch Spaltenoperationen. Das Büschel ist also bis auf GL₅ durch den Spaltenraum M⊂F₂⁶ bestimmt. Es bleiben GL₃ auf A und GL₂ auf der Büschelbasis. Notwendige Bedingungen:
1. τ₁,τ₂ unabhängig;
2. ein Element vom Rang drei im Büschel über dem algebraischen Abschluss. Das ist für R(v) nötig. Geprüft wird an τ₁+aτ₂ mit a⁷+a+1=0. Die 3×3-Minoren sind Polynome vom Grad ≤3 in a und verschwinden dort nur, wenn sie identisch verschwinden. Der Test ist also exakt;
3. reine Hülle von V_sat mindestens 23: B_pur liegt nach Definition (DV (2)) in der reinen Hülle von V_sat.

Die reine Hülle von V_sat in (2) mit c=0: aus aφx∈⟨p⟩ für alle a folgt s=0, und y_i=t_i p mit τ_k(tp)=0. Ihre Dimension ist 30+dim M−Σ_p dim(pᵀM). Dabei ist pᵀM das Bild von M unter (u,w)↦(u·p, w·p)∈F₂². `normal.py` rechnet sie für die überlebenden Klassen auch als Spann nach.

**Nachgerechnet** (`normal.py`, `ref/normal.txt`): 2823 Unterräume M der Dimension 1 bis 5. Nach Bedingung 1 bleiben 2778, nach 2 bleiben 1952, nach 3 bleiben 189. Sie bilden unter GL₃×GL₂ genau zwei Bahnen. Mit y_i=(y_{i,0},y_{i,1},y_{i,2}):

| Klasse | M | Bahn | τ₁ | τ₂ | Ränge τ₁, τ₂, τ₁+τ₂ |
|---|---|---:|---|---|---|
| I | ⟨1,2,32⟩ | 168 | y_{0,0}+y_{1,1} | y_{2,2} | 2, 1, 3 |
| II | ⟨1,2,4,8⟩ | 21 | y_{0,0}+y_{1,1}+y_{2,2} | y_{3,0} | 3, 1, 3 |

(Bitkodierung der Spalte: u_{1,i} in den Bits 0–2, u_{2,i} in den Bits 3–5.) Beide Klassen haben reine Hülle genau 23, ΣB_p=X₀ (dim 13), und die Sättigung dieser Hülle hat wieder Dimension 8. Beide haben auch einen F₄-Punkt vom Rang drei.

## 2. Abgleich mit den 328 Masken (`dvcheck.py`)

**Nachgerechnet** (`ref/dvcheck.txt`). Für jede Maske mit Sättigungszuwachs drei im Register:
- B_p=p⊗D_p aus den gespeicherten Zeilen;
- T₀ als F₄-Annullator von ΣB_p in den 15 Zeilenformen der fünf Labels; er enthält R;
- Spaltenraum in F₄⁶; jedes g∈GL₂(F₄) auf der Büschelbasis, für das gM eine reduzierte Stufenbasis mit Einträgen in F₂ hat, gibt ein binäres Büschel;
- Nachschlagen in den zwei Bahnen von §1.5.

Ergebnis: 328 Masken, davon 8 in Klasse I und 320 in Klasse II. Keine Maske fällt heraus. Beide Klassen kommen also wirklich vor. Gegenprobe `dvcheck all` (§9): mit allen Masken ab Zuwachs zwei melden 1456 Masken einen eindimensionalen Annullator, wie es bei dim V_sat=7 sein muss.

## 3. V_H-Klassen, Modelle und Y-Tafeln

**Nachgerechnet** (`ec.py`, `ref/ec.txt`). Die Paare (ν, c mod τ(E⁵)) unter dem Stabilisator des Büschels (Ordnung 6 bei I, 48 bei II):

| Modell | Büschel | ν | E | c | dim τ(E⁵) |
|---|---|---:|---|---:|---:|
| I-1-0 | I | 1 | ⟨2,4⟩ | 0 | 2 |
| I-4-0 | I | 4 | ⟨1,2⟩ | 0 | 1 |
| I-4-2 | I | 4 | ⟨1,2⟩ | (0,1) | 1 |
| I-5-0 | I | 5 | ⟨2,5⟩ | 0 | 2 |
| II-1-0 | II | 1 | ⟨2,4⟩ | 0 | 1 |
| II-1-2 | II | 1 | ⟨2,4⟩ | (0,1) | 1 |
| II-2-0 | II | 2 | ⟨1,4⟩ | 0 | 2 |

c=(0,1) heißt τ₁(y)=0, τ₂(y)=s. Gegenprobe `ec noshift`: ohne die Verschiebungen b∈E⁵ gäbe es bei I zwölf statt vier Klassen.

**Hergeleitet.** `models8.py` schreibt jedes Modell im Format von S `models.py`: 16 Koordinaten (Bit 3i+j ist y_{i,j}, Bit 15 ist s), die beiden Gleichungen (2), sieben Generatoren F₀,…,F₄, e₁φ, e₂φ (e₁,e₂ Basis von E) und die erlaubten Verschiebungen F_i→F_i+e_jφ, die τ(y)=cs erhalten. Das ist die vollständige binäre Tafel von V_H, analog DV (7).

**Nachgerechnet** (`gen.cpp`, `ref/gen.txt`). Spalten wie in S §3:

| Modell | B* | Klassen | c≤4, H₀ | h=7 | Rang bei ω | davon c=3 / c=4 |
|---|---:|---:|---:|---:|---:|---:|
| I-1-0 | 23 | 4864 | 3472 | 3240 | 1172 | 1172 / 0 |
| I-4-0 | 23 | 7680 | 5568 | 5340 | 0 | – |
| I-4-2 | 23 | 1536 | 1456 | 1348 | 924 | 924 / 0 |
| I-5-0 | 23 | 8704 | 6528 | 6168 | 3316 | 3272 / 44 |
| II-1-0 | 23 | 7680 | 5664 | 5436 | 0 | – |
| II-1-2 | 23 | 1536 | 1504 | 1384 | 1384 | 1384 / 0 |
| II-2-0 | 23 | 8704 | 6672 | 6292 | 4480 | 4424 / 56 |

Zusammen 11276 Tafeln. `check.cpp` prüft für die ersten 300 Tafeln jedes Modells 330465 zufällige Elemente der Ω- und Blockkerne gegen die direkt ausmultiplizierten Polynomidentitäten (`ref/check.txt`).

## 4. Universeller Zielspann

**Übernommen (S §4(a)).** Reine Hülle, alle verträglichen Blockprodukte aller Punkte und alle Ω-Kandidaten werden aufgespannt. Die 42 Ziele τ_{i,x}=e_i z₀⊗x z₁+e_i z₁⊗x z₀ müssen in diesem Spann liegen. Das ist eine notwendige Bedingung jeder Zerlegung, unabhängig von Blockzahl, u und j.

**Nachgerechnet** (`lift.cpp -ulog`, `ref/summary.txt`). Keine der 11276 Tafeln besteht:

| Modell | Tafeln | universeller Spann | u=2: Lift | u=1: Lift |
|---|---:|---:|---:|---:|
| I-1-0 | 1172 | 0 | 0 | 0 |
| I-4-2 | 924 | 0 | 0 | 0 |
| I-5-0 | 3316 | 0 | 0 | 0 |
| II-1-2 | 1384 | 0 | 0 | 0 |
| II-2-0 | 4480 | 0 | 0 | 0 |

**Nachgerechnet** (`universal.py`, `ref/universal.txt`, `ref/compare.txt`). Eine zweite Fassung rechnet in den ursprünglichen 16 Koordinaten statt in den 14 transformierten von `lift.cpp`. Die Ω-Produkte erzeugt sie aus der A2-Form (Dot §1): Gρ(z)=λ_Gℓ(z)+L₁(G;z)u₁+L₂(G;z)u₂ mit u_i∈A, λ∈V_H*. `lift.cpp` löst stattdessen ℓ×Gρ=L·T mit ℓ·T_i=0 direkt. Je Tafel gibt sie den Rang des Spanns, die Zahl der Basisziele außerhalb, die Kodimension des erreichten Zielraums und die φ-Diagnose von §7 aus.
- Für jede der 11276 Tafeln stimmen Tafel, Rang und Zahl der fehlenden Basisziele mit der UNIV-Zeile von `lift.cpp` überein (sortierter Vergleich je Modell).
- Mindestens fünf Basisziele fehlen in jeder Tafel (II-1-2: sechs). Die Kodimension des Zielraums im Spann ist mindestens zwei (II-2-0, 216 Tafeln), sonst mindestens drei.
- **Verdrehung:** Die ersten 150 Tafeln jedes Modells, ersetzt durch äquivalente (Zeilen-GL₂, inneres GL₂, Modellverschiebung, je Tafel verschieden), geben dieselben Ränge und Kodimensionen (`ref/twist.txt`).
- **Positivkontrolle** (`ref/control.txt`): S-Modell diff-3-5, erste 400 Tafeln. Beide Programme stimmen Tafel für Tafel überein, und 34 Tafeln bestehen in beiden. Der Test scheitert also nicht trivial. Ohne Ω-Produkte, ohne Blockprodukte oder ohne den λ-Term besteht dort keine Tafel mehr.

Kodimensionen je Modell (`ref/universal.txt`, Kodimension:Tafeln):

| Modell | Kodimension des Zielraums |
|---|---|
| I-1-0 | 4:712, 6:460 |
| I-4-2 | 4:464, 6:460 |
| I-5-0 | 3:88, 4:920, 5:480, 6:780, 7:472, 8:480, 9:96 |
| II-1-2 | 4:464, 6:920 |
| II-2-0 | 2:216, 3:600, 4:1240, 5:408, 6:1536, 7:480 |

## 5. Ausgabelift ohne universellen Spann

**Nachgerechnet** (`lift.cpp -fault=universal`, `ref/nouniversal.txt`). Schaltet man Stufe (a) ab, laufen alle Tafeln durch den Ausgabelift (b) und den Punktpreis (c) von S §4. Ergebnis: bei u=2 und u=1 besteht keine Tafel, ohne Suchgrenze (capped 0). Das ist ein zweiter Weg zum Ausschluss. Er hängt an S §4(b), (c) und den übernommenen Eingängen dort (Normalendecodierung, ξ, DV §3.1, Punktpreis).

Wo die Blocksätze scheitern, summiert über alle Tafeln (Zahl der Blocksätze, die über alle Schlüsselräume der Dimension ≤u spätestens an der genannten Stufe scheitern; keiner scheitert an der Normalenkonsistenz, keiner besteht):

| Modell | u | ξ sichtbar | Ein-Normalen-Filter | Ausgaberang | Punktpreis |
|---|---:|---:|---:|---:|---:|
| I-1-0 | 2 | 31280 | 27056 | 21360 | 0 |
| I-1-0 | 1 | 130640 | 32752 | 169456 | 0 |
| I-4-2 | 2 | 35880 | 22272 | 13920 | 0 |
| I-4-2 | 1 | 137080 | 27840 | 110432 | 0 |
| I-5-0 | 2 | 27064 | 31856 | 43024 | 0 |
| I-5-0 | 1 | 125736 | 112208 | 211248 | 0 |
| II-1-2 | 2 | 125120 | 35264 | 27840 | 0 |
| II-1-2 | 1 | 640320 | 42688 | 280256 | 0 |
| II-2-0 | 2 | 107488 | 53368 | 73199 | 25 |
| II-2-0 | 1 | 617632 | 156576 | 489824 | 0 |

Nur 25 Blocksätze in II-2-0 bei u=2 erreichen den Punktpreis, und sie scheitern dort.

## 6. Dots Zweipunktbedingungen, χ und die Konvention aus S §7.3

**Hergeleitet.** Der Auftrag verlangt den Lift mit Dots Zweipunktbedingungen und χ. Diese Bedingungen gelten nur im Zweig u=2, j(ℒ)=3. Sie fordern dort zusätzlich (Dot §5):
- je einen Zusatzblock an zwei Punkten p,q∈E mit den Formen z₁ bzw. z₀;
- (F2) an jeder Ω-Zeile;
- χ≠0 im Schlüsselraum.

Jede dieser Forderungen ist eine weitere notwendige Bedingung neben dem universellen Spann. Die Menge der Tafeln, die den Spann erreichen, ist schon leer. Mit Dots Bedingungen bleibt sie leer. Für j=2 und für u=1 gibt es keine Zusatzbedingung, der Spann schließt aber auch dort alles aus.

Ich habe (F2) und χ deshalb nicht in den Lift eingebaut. Die Indexkonvention aus S §7.3 ist hier ohne Belang: kein Programm dieses Ordners wertet (F2) oder χ aus. Würde man sie einbauen, müsste man sie in den ρ-Koordinaten mit vertauschten B-Indizes anwenden (S §7.3), sonst entstünde ein falscher Ausschluss. Ein Ausschluss, der schon vorher feststeht, wird davon nicht berührt.

## 7. Wo der Spann scheitert (beschreibend)

**Nachgerechnet** (`universal.py`, Spalte phimiss, `ref/universal.txt`). Wendet man φ auf den rechten Faktor jedes Produkts an, so wird aus ℓ⊗ρ ein Element von (A⊗P₁)⊗P₁. Reine Produkte gehen auf null, weil reine x in X₀ liegen. Ein Ziel τ_{i,x} mit φ(x)=1 geht auf e_i⊗J mit J=z₀⊗z₁+z₁⊗z₀. Liegt ein e_i⊗J nicht im φ-projizierten Spann, fällt die Tafel schon daran. Die Spalte zählt die i∈{0,1,2}, für die das so ist:

| Modell | phimiss: Tafeln |
|---|---|
| I-1-0 | 3:1172 |
| I-4-2 | 3:924 |
| I-5-0 | 0:1432, 2:720, 3:1164 |
| II-1-2 | 3:1384 |
| II-2-0 | 0:1904, 1:952, 3:1624 |

In I-1-0, I-4-2 und II-1-2 erreicht keine Tafel auch nur eines der drei e_i⊗J. In I-5-0 und II-2-0 bestehen 3336 Tafeln die φ-Projektion. Sie scheitern im Kern von φ. Einen Beweis in Prosa, warum die Ziele unerreichbar sind, habe ich nicht gefunden. Der Ausschluss ruht auf der Rechnung mit zwei unabhängigen Fassungen.

## 8. Ergebnis je Tupel und Grenzen

**Hergeleitet und nachgerechnet.**
- **(2,2,2), u=2:** Im Zweig dim V_sat=8 bei h=7 ausgeschlossen, für j=2 und j=3. Alle sieben V_H-Klassen sind erfasst. Zwei haben keine Tafel, die fünf übrigen scheitern am universellen Spann.
- **(2,2,1), u=1:** ebenso ausgeschlossen. Der Spann hängt nicht von u ab.

Grenzen:
- Der Ausschluss gilt unter den Eingängen in §0, insbesondere S §2 (Vollständigkeit der Familien A1, A2), S §4(a) und der Vollständigkeit der Sättigungsliste in DV §2.
- Die Normalform in §1 benutzt aus DV nur: ker φ=ΣB_p, A⊗φ⊂V_sat, kein Operator vom Rang ≤2 in H, injektive Auswertung. Die Masken selbst gehen nur in den Abgleich §2 ein. §1.5 klassifiziert unabhängig von ihnen.
- Nur h=7. h=8 schließt DV §3.3 bei u=1,2 aus. h=6 gehört nicht zu diesem Auftrag; die Zweikanalform der Programme setzt h=7 voraus.
- Die D₂-Klassen (S §8.1) bleiben offen. Sie sind nicht Gegenstand dieses Berichts.

Die Abbruchregel greift nicht: der erste Ansatz (Normalform, dann voller Lift) hat das Ziel erreicht.

## 9. Gegenproben

**Nachgerechnet** (`ref/gegenproben.txt`). Jede Stufe wird einmal bewusst verfälscht durchlaufen und mit der unverfälschten Ausgabe verglichen, wie in S §10. DIFF heißt, der Vergleich erkennt die Verfälschung. ABORT heißt, der Lauf bricht an einer eingebauten Prüfung ab. SAME heißt, keine Wirkung.

- **`normal.py`**: `indep` (Unabhängigkeit nicht geprüft), `rank` (Rang drei nicht geprüft), `bstar` (reine Hülle nicht geprüft).
- **`ec.py`**: `noshift` (Verschiebungen b∈E⁵ nicht herausgeteilt).
- **`dvcheck.py`**: `all` (alle Masken statt nur dim V_sat=8).
- **`models8.py`**: `noc` (Residuum c weggelassen), verglichen über die Ausgabe von `gen.cpp`.
- **`gen.cpp`**, Modelle I-5-0 und II-1-2, Ausgabe samt Tafeldatei: `minor`, `h0`, `h7`, `f4` wie in S §10.
- **`lift.cpp`**, erste 150 Tafeln von I-5-0 und II-2-0, mit UNIV-Zeilen: `universal`, `omega`, `lT` wie in S §10.
- **`universal.py`**, dieselben Tafeln: `noomega` (keine Ω-Produkte), `noblocks` (keine Blockprodukte), `nolambda` (ohne λ-Term).

| Gegenprobe | Ergebnis |
|---|---|
| `normal indep` | ABORT |
| `normal rank` | DIFF |
| `normal bstar` | DIFF |
| `ec noshift` | DIFF |
| `dvcheck all` | DIFF |
| `models noc gen` | DIFF |
| `gen minor I-5-0` | DIFF |
| `gen minor II-1-2` | DIFF |
| `gen h0 I-5-0` | DIFF |
| `gen h0 II-1-2` | DIFF |
| `gen h7 I-5-0` | DIFF |
| `gen h7 II-1-2` | DIFF |
| `gen f4 I-5-0` | DIFF |
| `gen f4 II-1-2` | SAME |
| `lift universal I-5-0` | DIFF |
| `lift universal II-2-0` | DIFF |
| `lift omega I-5-0` | ABORT |
| `lift omega II-2-0` | ABORT |
| `lift lT I-5-0` | SAME |
| `lift lT II-2-0` | SAME |
| `universal noomega I-5-0` | DIFF |
| `universal noomega II-2-0` | DIFF |
| `universal noblocks I-5-0` | DIFF |
| `universal noblocks II-2-0` | DIFF |
| `universal nolambda I-5-0` | DIFF |
| `universal nolambda II-2-0` | DIFF |

**Nachgerechnet.** Jede Stufe wird wenigstens einmal erkannt, mit zwei Ausnahmen ohne Wirkung:
- `lift lT`: ℓ·T₂=0 folgt aus den W-Gleichungen (S §10), das Streichen ändert keinen Kern.
- `gen f4 II-1-2`: dort entfernt die Stufe ohnehin nichts (1384 vor und nach). Bei I-5-0 wird sie erkannt.

`normal indep` bricht ab: ein abhängiges Büschel gibt in (2) einen Raum X der Dimension 15, und die eingebaute Prüfung dim X=14 schlägt an. `lift omega` bricht wie in S ab. Die Gegenproben an `universal.py` zeigen, dass jede der drei Produktsorten den Spann vergrößert; an der Positivkontrolle (§4) lässt jede von ihnen allein keine Tafel mehr bestehen.

## 10. Reproduktion

`sh opus-14-8-sat8/run.sh` übersetzt `gen.cpp`, `lift.cpp` und `check.cpp` und erzeugt alle Ausgaben neu: Normalform, Klassen, Abgleich, Modelle, Tafeln, Lift mit UNIV-Zeilen, `universal.py` auf allen Tafeln mit Vergleich, Verdrehung, Positivkontrolle, Lift ohne universellen Spann und Gegenproben. Am Ende vergleicht es mit `diff -u` jede Datei gegen `ref/`, die Tafeldateien über `cksum` (POSIX). Rückgabe 0 nur bei identischem Vergleich. Es laufen höchstens zwei Prozesse gleichzeitig. Die Python-Programme werden mit `-B` gestartet und laden Nachbardateien nur über `runpy` mit absolutem Pfad, der Lauf funktioniert also mit gesetztem PYTHONSAFEPATH. Gelesen werden außerdem `../opus-14-8-siebener/models.py` (Positivkontrolle) und `../chatgpt-14-8-d-vier/register/f4-high.txt` (Abgleich).

**Nachgerechnet.** Vergleichslauf auf zwei Kernen (`taskset -c 0,1`), mit gesetztem PYTHONSAFEPATH: Rückgabe 0, Referenzvergleich identisch, 1047 s (rund 17,5 Minuten) einschließlich Übersetzen und Gegenproben. Der Schreiblauf für `ref/` brauchte 1000 s. Den größten Teil nehmen `universal.py` auf allen Tafeln und der Lift ohne universellen Spann ein. Auf langsameren Rechnern bleibt Abstand zur Grenze von 30 Minuten, aber nicht viel.

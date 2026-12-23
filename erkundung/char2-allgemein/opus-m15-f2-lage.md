Außerhalb der Stufen, ungeprüft, kein Status.

# ⟨3,2,15⟩ über F₂: Lage und erste Ausschlüsse

- **Auftrag:** opus-m15-f2-lage (`erkundung/char2-allgemein/auftrag-opus-m15-f2-lage.md`).
- **Lesestand:** `main` bei `45eab05`.
- **Programme und Ausgaben:** `erkundung/char2-allgemein/opus-m15-f2-lage/`, Reproduktion mit `run.sh` (nur Python-Standardbibliothek, etwa vierzig Sekunden; Referenzausgaben in `ref/*.txt`; `sh run.sh --mark15` rechnet zusätzlich `mark15.py` aus `opus56-moonshot-m14-m15/` nach, etwa fünf Minuten).
- **Kennzeichnung:** *hergeleitet* (hier von mir hergeleitet), *nachgerechnet* (von einem Programm im Ordner ausgerechnet oder von mir nachgelaufen), *übernommen* (aus der genannten Datei, von mir nicht neu durchgesehen), *vermutet*. Das einzige Statuswort in diesem Bericht ist „vermutet“. Wo ein Satz auf einem übernommenen Eingang ruht, steht der Eingang dabei.
- **Bezeichnungen** wie in `opus-m14-f2-lage.md` (dort §1): Profil (v,g,d,e,h*,n,s), r = 74, m = 15, V Pfadraum, f(U) = Σ_c dim(D_c ∩ (A ⊗ U)) für rechte Unterräume U (bei g = 0), f_j das Maximum über U der Dimension j, H-Raum der Dimension n, k_H = dim HP₁, ρ_H, u, d_Ω, q, Paarzahl β, π′. Für straffe Verfahren wie in `chatgpt-typ-3000.md` und `opus56-moonshot-m14-m15.md` §1.5: Ω mit m + 1 = 16 Stellen, Farben c = 0, 1, 2 (0 die Ausnahmefarbe), T_c, r_c, W_c, w_c, G_{P,c}, e_c, Stellenabbildung φ, b = dim ker φ, markierte Daten (N, w_T, ds, w^T).
- **Eingang R₂(k) = 5k für k ≤ 14** (Auftrag). Die 70 (k = 14) wird im straffen Zweig nicht gebraucht; wo sie sonst eingeht, steht in §4.

## Tafel

| Profil | Ergebnis | Belegart | verwendete Eingänge |
|---|---|---|---|
| Restliste | 305 DIM-Zeilen → 21 Kubik → 17 (d = 0 ⇒ 3n ≤ m) → 11 Lemma F → 8 Q0 → 5 nach 2g ≤ d + e: 15.1, 15.2, 15.3, 15.9, 15.10. Gleich der Liste der Quelle und der Architekturkarte, ebenso die lokalen H-Tupel (18, 10, 43). | nachgerechnet (`profile15.py`) | E1, E2 |
| 15.1 = (3,0,0,0,7,3,0), Zweirelationenfall | fällt | übernommen (typ-3000 §3) | E4, E5 |
| 15.1, Einrelationenrest (65 markierte Datensätze nach (Q), davon 62 nach opus56 §6 offen) | **fällt.** β (13 Datensätze) mit den Sechser-Kosets aus typ-4001 §4; α (48) mit der Rechtskürzung aus typ-4001 §4, ergänzt um die Stellen mit einem Nullwert im Quotienten; die vier Zwölfer (darunter γ) mit einem exakten Fortsetzungstest. | hergeleitet (α, β, Reduktion der Zwölfer), nachgerechnet (`rest15.py`, `zwoelfer.py`, Nachlauf `mark15.py`) | E3–E7, R₂(3) = 15, R₂(2) = 11 |
| Jedes straffe binäre 74er-Verfahren | fällt; der Ausschluss benutzt n nicht. | hergeleitet aus der Zeile davor; n-Unabhängigkeit nachgerechnet (Zähler `normal` in `mark15.py` greift nie) | wie oben |
| 15.2 = (4,0,0,1,4,4,0) | fällt (straff). Zweiter Weg zu typ-4001. | hergeleitet | wie oben; E8 |
| 15.3 = (4,0,1,0,4,4,0), θ = 0 | fällt: Nach (H5) hat der Spann eine straffe Basis, und die ist 15.2. | hergeleitet | E2, Zeile davor |
| 15.3, θ ≥ 1 | offen. f₁ ≤ 1 braucht die 70 oder den Ausschluss von 14.3 mit θ ≥ 1. Die beiden 13.3-Schlussbilanzen haben bei 15 negativen Spielraum (−1, −2). | hergeleitet; Bilanzen nachgerechnet (`bilanz15.py`) | E9–E12 |
| 15.9, 15.10 (eine Satz-I-Klasse, nur θ ≥ 1) | offen. Teilt sich nach k_H: Bei k_H = 15 (8 + 27 lokale Tupel) gilt f₁ ≤ 1 ohne die 70. Bei k_H = 14 (2 + 16 Tupel) braucht f₁ ≤ 1 nur den Ausschluss von 14.8. | hergeleitet (Satz P übernommen) | E2, E9, E10 |
| Wo wird die 70 gebraucht? | Im straffen Zweig nirgends. Sonst nur bei f₁: für 15.3 (Teil 14.3, θ ≥ 1) und für 15.9, 15.10 mit k_H = 14 (Teil 14.8). | hergeleitet | §4 |

`erkundung/lage-n2m.md` (Zeile m = 15) nennt als offen 15.1, 15.3, 15.9, 15.10. Nach diesem Bericht bleiben 15.3 mit θ ≥ 1 sowie 15.9 und 15.10. Bei 15.1 hängt das an den Eingängen E3–E7 und an der Herleitung in §3. Nichts davon ist gegengelesen.

# Teil 1: Lage

## 1. Eingänge (übernommen)

1. **E1, DIM und Filter** aus `chatgpt-f2-kubik-m12-15.md` §§1–2 (Restlisten `chatgpt-f2-kubik-m12-15/restlisten.json`), Lemma F und Q0 aus `a10-a12/opus-binaerer-schritt-m10-12.md`, 2g ≤ d + e aus `chatgpt-m15-frobenius-koszul.md` §1 [gg: Opus #1865]. Lokale H-Tupel, (G3) und K+ aus `chatgpt-f2-architektur.md` mit `architecture.json`. Wie in `opus-m14-f2-lage.md` §1.1.
2. **E2, Satz I, Hüllensatz, (H5)** aus `moonshots/3213-fanokern/fable-beweisarchitektur-m13.md` (FA) §§3–4: Für g = 0 ist θ = 0 gleichwertig mit einer Basis mit d = 0 und mit einer straffen Basis.
3. **E3, straffe Maschine** aus `a10-a12/fable-beweisarchitektur.md` (FB) §§1–5: Wörterbuch, Satz 1/1′, Lemma S (f(U) ≤ r − 3j − R(m − j)), Lemma H/P (eine Tensorrelation ist eine affine Funktion des Punktes und trifft mindestens sechs Punkte), Satz 2 (Mindestgewicht neun). Rahmenbrücke g = d = 0 ⇒ |Ω| = m + 1.
4. **E4, typ-3000** (`chatgpt-typ-3000.md`): §1 Schnittstabilität (eine kritische Rechtskürzung eines straffen Verfahrens ist straff, wenn das Ziel g = 0 hat), §2 Relationsdimension b ∈ {1, 2} und Punktüberschuss, §3 Zweirelationenfall bei 15, §5 Einrelationentafel bei 15. §§1–4 bei 14 [gg: Opus #1967, `opus-gegenlesung-typ-3000-4001.md`].
5. **E5, Ausschlüsse straffer Verfahren kleinerer Breite**: kein straffer 69er (typ-3000 §§1–4 [gg: Opus #1967, dort §1.4: „Der Ausschluss ist also einer aller straffen binären 69er-Verfahren“]), kein straffer 64er (OA §§1–2 mit RF, wie #1967 §1.5), kein straffer 59er und 54er (AS §§3–6 [gg: Helium #1699], wie #1967 §1.5).
6. **E6, opus56** (`opus56-moonshot-m14-m15.md`, nicht gegengelesen): Quotientenlemma (Q) §3, markierter Test `mark15.py` und `planes15.py` §§4–5, Liste der Überlebenden in `survivors-0.json` bis `survivors-3.json`.
7. **E7, typ-4001 §4** (`chatgpt-typ-4001.md`): Klassen im Rechtsquotienten (Schranken 1 und 2), Sechser-Kosets, Rechtskürzung. Von mir durchgesehen; die hier benutzten Teile stehen in §3 mit eigener Begründung.
8. **E8, Untergrenzen** nach `lage-n2m.md` §1 (B-040, B-043): R₂(11) ≥ 54, R₂(12) ≥ 59, R₂(13) ≥ 64, R₂(14) ≥ 69; exakte Ränge R₂(k) = 5k für 3 ≤ k ≤ 10, R₂(2) = 11, R₂(1) = 6. Im Folgenden „B-040“ für die Untergrenzen bei 11 bis 14, wie in der Lage bei 14.
9. **E9, Satz P und Satz P′** (`chatgpt-13-3-punktdirektheit.md` §1.2 [gg: Opus #1942]; `opus-m14-f2-lage.md` §3.2, nicht gegengelesen): Bei g = 0 und einer binären Geraden U mit f(U) ≥ 2 verschwindet jede generische H-Abbildung auf U, und der Quotient hat n′ = n, k_H′ = k_H. Für eine Ebene mit f(U) ≥ 4 ist n′ ≥ n − 1. Bei Dimension drei trägt der Schluss nicht (Lage 14 §3.3).
10. **E10, Stand bei 14** nach `auftrag-opus-14-3-theta.md`: 14.1, 14.2, θ = 0 von 14.3 fallen (#1967); 14.7 fällt (#2010); 14.8 ist bis auf die Tupel (2,2,1) bis (2,2,3) bearbeitet; 14.3 mit θ ≥ 1 ist offen.
11. **E11, 60 ohne E₁₁** [gg: Opus #1974]; die 55 hängt an E₁₁ (`lage-n2m.md` §1, §3).
12. **E12, 13.3-Werkzeuge** wie in `opus-m14-f2-lage.md` §§1, 4 aufgezählt (Paarzählung, Normalenpreis, Lemma K, K3, S24, ℰ).

## 2. Restliste (nachgerechnet)

`profile15.py` zählt DIM neu auf und wendet die Filter in der Reihenfolge der Quelle an (Teil A der Ausgabe):

| m | DIM | Kubik | d = 0 ⇒ 3n ≤ m | Lemma F | Q0 | 2g ≤ d + e |
|---|---|---|---|---|---|---|
| 13 | 162 | 10 | 7 | 5 | 5 | 3 |
| 14 | 225 | 15 | 10 | 7 | 7 | 5 |
| 15 | 305 | 21 | 17 | 11 | 8 | 5 |

Bei 15 bleiben 15.1 = (3,0,0,0,7,3,0), 15.2 = (4,0,0,1,4,4,0), 15.3 = (4,0,1,0,4,4,0), 15.9 = (5,0,1,1,1,5,0), 15.10 = (5,0,2,0,1,5,0). Lemma F streicht 15.4, 15.5, 15.7, 15.13, 15.14, 15.16; Q0 streicht 15.8, 15.11, 15.15; 2g ≤ d + e streicht 15.6, 15.12, 15.17. Das Programm vergleicht mit `restlisten.json` (Kubik-Quelle) und `architecture.json` (Architekturkarte); beide stimmen überein (Assertion).

**Rahmenzahlen (nachgerechnet, Teil B).** Alle fünf: dim V = dim S = 29, ρ_J = 16; dim C = 45, 45, 46, 46, 47. Satz-I-Klassen: {15.1}; {15.2, 15.3} mit (v,g,h*,n,s,d+e) = (4,0,4,4,0,1); {15.9, 15.10} mit (5,0,1,5,0,2). Der d = 0-Vertreter der letzten Klasse wäre (5,0,0,2,1,5,0) und verletzt Q0 (6n = 30 > 29). Also haben 15.9 und 15.10 stets θ ≥ 1 (hergeleitet aus E2).

**Lokale Tupel (nachgerechnet, Teil C).** Nach (G3) k_H ≥ 3n − 1 und K+: 15.3 hat 18 Tupel (k_H = 11: 2, k_H = 12: 16), 15.9 hat 10 (k_H = 14: 2, k_H = 15: 8), 15.10 hat 43 (k_H = 14: 16, k_H = 15: 27), genau wie in `architecture.json`. Das Sättigungslemma aus `chatgpt-14-7-ziel-b.md` §1.3 streicht bei 15 kein weiteres Tupel. Die Tupel von 15.3 sind dieselben wie bei 13.3 und 14.3 ((11,21), (12,23), (12,24) für (k_H, L)).

**Abgleich (hergeleitet).** `lage-n2m.md` nennt 15.1, 15.3, 15.9, 15.10 als offen; 15.2 fehlt dort zu Recht (typ-4001). Die Architekturkarte führt alle fünf als Liste nach dem Filter; das ist kein Widerspruch. Ihr Satz „der H-Quadrikpreis lässt k_H = 12, 13 bei 15.10 entfallen“ ist in der Tupelliste schon enthalten: Bei 15.10 gibt es nach (G3) nur k_H ∈ {14, 15}.

## 3. Der straffe Zweig bei 15

### 3.1 S1 bei 15 ohne 55, 60, 65 und 70

**Hergeleitet, wie #1967 §1.5 bei 14.** Sei ein straffes binäres 74er-Verfahren gegeben und U ein rechter Unterraum der Dimension j, k = 15 − j. Dann gilt f(U) ≤ 2j − 1:

| j | Schranke aus Lemma S mit B-040 | bei Gleichheit | Eingang |
|---|---|---|---|
| 1 | f ≤ 74 − 3 − 69 = 2 | straffer 69er | kein straffer 69er (#1967) |
| 2 | f ≤ 4 | straffer 64er | OA mit RF |
| 3 | f ≤ 6 | straffer 59er | AS |
| 4 | f ≤ 8 | straffer 54er | AS |
| 5 bis 12 | f ≤ 2j − 1 direkt | – | R₂(k) = 5k, 3 ≤ k ≤ 10 |
| 13, 14 | f ≤ 24 bzw. 26 | – | R₂(2) = 11, R₂(1) = 6 |

Bei Gleichheit in den Zeilen 1 bis 4 hat der projizierte Produktspann Dimension 5k − 1, ist nach B-040 minimal, und alle Profile bei k = 11 bis 14 haben g = 0 (`profile15.py` Teil A für 13, 14; #1967 §1.5 für 11, 12). Nach der Schnittstabilität (E4 §1) gibt es eine straffe Basis, also ein straffes Verfahren der Breite k, das es nach E5 nicht gibt. Die Zahlen stehen in Teil D der Ausgabe (nachgerechnet). Weder 55 noch 60, 65 oder 70 gehen ein.

### 3.2 Relationsdimension und Einrelationentafel (übernommen, nachvollzogen)

typ-3000 §2 gibt bei 15 Defekt r_c − w_c ≤ 3, Σ e_c ≤ 1 und b ∈ {1, 2}. Den Schritt „Defekt drei ⇒ e_c ≤ 1“ habe ich nachvollzogen (hergeleitet): Zwei unabhängige Relationen geben lokale Dimensionen 14 − z + z₀ und rechten Rang ≤ 8 − z + z₀; der lokale Tensorrelationskern hat Dimension genau zwei (bei drei oder mehr reichen die sieben disjunkten Evaluationskerne nicht), also Defekt ≥ 4 > 3. Der Zweirelationenfall b = 2 fällt nach typ-3000 §3 (übernommen; die Zählung `capuniv.cpp` verwendet als einzigen Gewichtsfilter das Mindestgewicht neun, keinen Filter in n). Es bleibt b = 1 mit Ausnahmefarbe 0, e_0 = 1, e_1 = e_2 = 0, Σ r_c = 29, (r; w) ∈ {(11,8,10); (9,8,9)}, {(11,8,10); (9,8,10)}, {(11,9,9); (9,9,9)}, {(12,8,9); (10,8,9)} (typ-3000 §5).

Nach (Q) bleiben 65 markierte Datensätze (opus56 §4). **Nachgerechnet:** `mark15.py m15 0..3` in einer Kopie neu gelaufen (4,5 Minuten auf vier Prozessen); `survivors-0.json` bis `survivors-3.json` sind zeichengleich mit dem Repo. `rest15.py` sortiert sie:

| Typ | (N, w_T) | Fall (r; w) | a = w − ds | Anzahl |
|---|---|---|---|---|
| β | (9, 9) | (11,9,9); (9,9,9) | (4,3,3) | 8 |
| β | (9, 9) | (12,8,9); (10,8,9) | (4,3,3) | 5 |
| α | (11, 12) | (11,8,10); (9,8,10) | (2,1,2) | 12 |
| α | (11, 12) | (11,9,9); (9,9,9) | (2,1,2) und (2,2,1) | 12 + 12 |
| α | (11, 12) | (12,8,9); (10,8,9) | (2,1,2) | 12 |
| Zwölfer | (12, 14) | je Fall einer, (11,9,9) zweimal | – | 4 |

In allen 65 gilt ds = w^T und r_c = w_c in den Farben 1 und 2 (volle rechte Rangzahl der gewöhnlichen Farben); in β zusätzlich r_c − ds_c = 3 in den Farben 1 und 2 (nachgerechnet, `rest15.py`). Drei der vier Zwölfer schließt opus56 §6 von Hand aus; der vierte ist γ.

### 3.3 Klassen im Rechtsquotienten (Rahmen für α und β)

**Hergeleitet (nach typ-4001 §4).** Sei U = W^T (Dimension j = w_T), Z = W/U, q = 15 − j, a_c = dim W̄_c ≤ w_c − w^T_c. Die 16 Klassen bilden eine Basis von A ⊗ W modulo V₀ (dim 29). Nach A ⊗ Z projiziert müssen sie einen Raum der Dimension mindestens Q = 3q − (29 − D_T) erzeugen, D_T = Σ ds_c, denn V₀ ∩ A ⊗ U enthält die markierten Endpunkttensoren, und diese sind direkt. Markierte Stellen und Stellen mit einem Quotientenwert null geben die Klasse null. Je zwei Farben erzeugen Z (l = 0, der dritte Wert ist die Summe), also a_i + a_j ≥ q. Die Quotiententripel (t₀, t₁, t₂) mit t_c ∈ W̄_c und Summe null bilden einen Raum der Dimension L = Σ a_c − q, und jede Projektion auf eine Farbe ist surjektiv.

**Hilfssatz (hergeleitet).** Hat die gewöhnliche Farbe c volle rechte Rangzahl auch im Quotienten (r_c − ds_c = a_c), dann ist W̄_c = ⊕_P Ḡ_{P,c} direkt. Denn T_c = ⊕_P P ⊗ G_{P,c} (e_c = 0), r_c = w_c heißt Σ_P dim G_{P,c} = dim Σ_P G_{P,c}, und modulo U bleibt der Rang r_c − ds_c = Σ_P dim Ḡ_{P,c} genau dann erhalten, wenn die Summe der Ḡ direkt ist (reine Tensoren mit unabhängigen rechten Faktoren sind unabhängig). Folge: Ein Nichtnullwert t_c legt den Farbe-c-Punkt der Stelle fest.

### 3.4 β fällt (Sechser-Kosets)

**Hergeleitet.** β: j = 9, q = 6, D_T = 17, also Q = 18 − 12 = 6. a_c ≤ (4,3,3); a₁ + a₂ ≥ 6 erzwingt a₁ = a₂ = 3, also a ∈ {(4,3,3), (3,3,3)}. In den Farben 1 und 2 ist r_c − ds_c = 3 = a_c, der Hilfssatz greift.
- a = (3,3,3): L = 3. Schranke 1 von typ-4001 §4 (Klassenrang ≤ r_c − ds_c + 3(L − a_c) = 3) gibt 3 < 6.
- a = (4,3,3): L = 4. Für Farbe c ∈ {1, 2} hat die Projektion des Tripelraums auf W̄_c einen Kern k_c der Dimension eins. Bei einer Zerlegung von W̄_c in Punkträume der Dimensionen d liefert ein Punkt höchstens min(3, d + 1, (2^d − 1)·2) Klassen (Schranke 2): 3 für d = 3 und d = 2, 2 für d = 1. Nur die Zerlegung 1 + 1 + 1 erreicht 6. Dann sind in Farbe c genau sechs Tripel zulässig (drei Nebenklassen von k_c), und jedes Tripel gibt höchstens eine Klasse, weil beide gewöhnlichen Farben den Rahmen festlegen. Für sechs Klassen müssen die beiden Sechsermengen S₁ und S₂ gleich sein. k₁ ≠ k₂, sonst wäre ein Tripel mit t₁ = t₂ = 0 ungleich null. Die gemeinsame Menge ist dann invariant unter ⟨k₁, k₂⟩ (vier Elemente) und enthält 0 nicht, ihre Größe ist durch vier teilbar. 6 ist es nicht. Widerspruch.

Kein Schritt benutzt n oder ein Profil. Alle 13 β-Datensätze fallen.

### 3.5 α fällt (Rechtskürzung mit Ergänzung)

**Hergeleitet.** α: j = 12, q = 3, D_T = 22, Q = 9 − 7 = 2. a ≤ w − w^T, eine Permutation von (2,1,2) mit der Eins in einer gewöhnlichen Farbe c₁; a_i + a_j ≥ 3 erzwingt a = w − w^T, also L = 2 und genau drei Nichtnulltripel. Die Projektion auf die Farbe mit a = 2 ist ein Isomorphismus, kein Nichtnulltripel hat dort eine Null. Die Projektion auf c₁ hat einen Kern der Dimension eins. Also:
- τ₁, τ₂: alle drei Werte ungleich null. Nach dem Hilfssatz (r_c − ds_c = a_c in beiden gewöhnlichen Farben) legt jedes den Rahmen fest.
- τ₃: Wert null in Farbe c₁, die beiden anderen Werte gleich, ein fester Vektor z ≠ 0 von Z.

typ-4001 §4 spricht nur von τ₁ und τ₂ („höchstens zwei Ω-Stellen außerhalb U“) und übergeht die Stellen mit Tripel τ₃. Sie liegen ebenfalls außerhalb von U. Ich ersetze den Basiswechsel durch eine Zählung, die τ₃ mitnimmt.

**Zählung.** Sei U′ = U, wenn keine Stelle das Tripel τ₃ hat, sonst U′ = U + ⟨z̃⟩ mit einem Urbild z̃ von z (Dimension 13). Betrachte im Raum F₂^Ω der formalen Stellenkombinationen den Unterraum K, erzeugt von allen Stellen mit Werten in U′ und von den Summen je zweier Stellen mit Tripel τ₁ (ebenso τ₂). Die Stellen mit τ₁ haben alle denselben Rahmen, ihre Summen haben also Werte in U′ an denselben Punkten. dim K ≥ 16 − 2 = 14.
- φ bildet K in ⊕_{P,c} (G_{P,c} ∩ U′) ab. Die Summe der Werte jeder Stelle ist null, also liegt das Bild im Kern der Summation σ nach U′, und σ ist dort surjektiv (die Werte der Stellen in U′ spannen U′: die markierten spannen U, die τ₃-Stellen geben z̃).
- Σ_{P,c} dim(G_{P,c} ∩ U′) ≤ f(U′) + 1: Die gewöhnlichen Farben sind punktdirekt, Farbe 0 hat einen Punktüberschuss.
- Also dim ker(φ|_K) ≥ dim K − (f(U′) + 1 − dim U′). Mit b = 1 folgt 14 ≤ f(U′) − dim U′ + 2.
- U′ = U: Lemma S mit R₂(3) = 15 gibt f(U) ≤ 74 − 36 − 15 = 23, also 14 ≤ 13. Widerspruch.
- U′ = U + ⟨z̃⟩: Lemma S mit R₂(2) = 11 gibt f(U′) ≤ 74 − 39 − 11 = 24 (schärfer als S1 mit 25), also 14 ≤ 13. Widerspruch.

Alle 48 α-Datensätze fallen. Der Schluss benutzt weder n noch einen Basiswechsel; er braucht nur, dass Stellen mit gleichem Nichtnulltripel in beiden gewöhnlichen Farben denselben Rahmen haben. Dieselbe Zählung trägt für den Fall j = 13 von typ-4001 §4 (15.2), wenn dort Stellen mit einem Nullwert im Quotienten vorkommen; das habe ich nicht weiter verfolgt.

### 3.6 Die vier Zwölfer fallen (exakter Fortsetzungstest)

**Reduktion (hergeleitet).** N = 12, w_T = 14, U = W^T, W = U ⊕ ⟨u*⟩, M = 4 unmarkierte Stellen. In jedem der vier Datensätze ist eine gewöhnliche Farbe c_s gesättigt (ds = r) und die andere, c_x, hat ds = r − 1 und w − w^T = 1 (`zwoelfer.py` prüft das an den Daten).
- c_s: Mit T_{c_s} = ⊕_P P ⊗ G_{P,c_s} gleich dem markierten Anteil ist G_{P,c_s} = G^T_{P,c_s}, und jede unmarkierte Stelle hat ihren c_s-Punkt unter den markierten Punkten und ihren Wert dort (opus56 §6, Sättigung). Insbesondere W_{c_s} ⊆ U.
- c_x: W = W_{c_s} + W_{c_x} (l = 0) ⊆ U + W_{c_x}, also W_{c_x} ⊄ U und W_{c_x} ∩ U = W^T_{c_x} (Dimension w − 1). Mit r = w ist W_{c_x} = ⊕_P G_{P,c_x} direkt, und genau ein Punkt P* bekommt eine neue Dimension: G_{P*,c_x} = G^T_{P*,c_x} ⊕ ⟨x⟩ mit x ∉ U. Ich setze u* = x.
- Farbe 0: Wert und Punkt sind die Summen der beiden anderen. Die Summe der lokalen Stellenkerne der Ausnahmefarbe ist 16 − r_0 − 1 (typ-3000 §5) und wird von den markierten Gruppen schon ausgeschöpft (je Gruppe eine Relation). Also ist der Farbe-0-Wert jeder unmarkierten Stelle unabhängig modulo der Werte, die an ihrem Punkt schon liegen.

Jede unmarkierte Stelle ist damit eine von endlich vielen Kandidatinnen.

**Test (nachgerechnet, `zwoelfer.py`, 31 Sekunden).** Für jedes P* ∈ {1, …, 7} und jede Viermenge von Kandidatinnen, mit monotonem Abschneiden (Rangschranken r_c, w_c, Punktdirektheit der Farben 1 und 2, Farbe 0 mit höchstens einem Überschuss, φ-Rang = Stellenzahl − 1), dann der volle Test: r und w genau, Punktdimension der Farbe 0 gleich r_0 + 1, dim ker φ = 1, V₀ direkt der Dimension 29, 16 unabhängige Klassen modulo V₀ (Klassen wie in `mark15.py`), genau eine Tensorrelation der Farbe 0, und sie trifft mindestens sechs Punkte. Ergebnis:

| Fall (r; w) | Schlüssel | gesättigt / Überschuss | vollständige Viermengen | woran sie scheitern | übrig |
|---|---|---|---|---|---|
| (11,8,10); (9,8,10) (γ) | (12,14,(8,8,9)) | 1 / 2 | 87 | Ränge 63, V₀ nicht direkt 24 | 0 |
| (11,9,9); (9,9,9) | (12,14,(8,9,8)) | 1 / 2 | 63 | Ränge 63 | 0 |
| (11,9,9); (9,9,9) | (12,14,(8,8,9)) | 2 / 1 | 63 | Ränge 63 | 0 |
| (12,8,9); (10,8,9) | (12,14,(9,8,8)) | 1 / 2 | 84 | Ränge 84 | 0 |

Damit fällt γ, und die drei Handschlüsse von opus56 §6 sind unabhängig bestätigt.

### 3.7 Folgerungen

**Hergeleitet.** Unter E3–E8 gibt es kein straffes binäres 74er-Verfahren für ⟨3,2,15⟩:
- b = 2 fällt nach typ-3000 §3, b = 1 nach §§3.2–3.6.
- Kein Schritt benutzt n. Bei `mark15.py` habe ich das nachgesehen: Der einzige n-abhängige Filter (Zeile 162, Schwelle 9 = 3n für n = 3, aus `mark14.py`) greift in keinem der vier Läufe; der Zähler `normal` kommt in keiner Ausgabe vor (nachgerechnet).

Daraus:
1. **15.1 fällt.**
2. **15.2 fällt** (g = d = 0, also straff). Das ist ein zweiter Weg neben typ-4001, analog #1967 §1.4.
3. **15.3 mit θ = 0 fällt:** Nach (H5) hat der Spann eine straffe Basis; in ihr ist d + e = 1 und d = 0, also ist es ein 15.2-Verfahren.

Für die Kette werden 55, 60, 65 und 70 nicht gebraucht. Benutzt werden B-040 bei 11 bis 14, die Ausschlüsse straffer Verfahren der Breiten 11 bis 14 (E5), R₂(3) = 15, R₂(2) = 11 und die exakten Ränge bis 10.

## 4. Wo die 70 gebraucht wird

**Lemma S bei m = 15 (nachgerechnet, `profile15.py` Teil D).** f_j ≤ 74 − 3j − R(15 − j):

| j | mit R = 5k | mit B-040 | Ersatz ohne 5k |
|---|---|---|---|
| 1 | f₁ ≤ 1 (70) | f₁ ≤ 2 | Satz P: Quotient ist ein binärer 69er mit n′ = n, k_H′ = k_H |
| 2 | f₂ ≤ 3 (65) | f₂ ≤ 4 | Satz P′: binärer 64er mit n′ ≥ n − 1 |
| 3 | f₃ ≤ 5 (60) | f₃ ≤ 6 | keiner (Satz P′ trägt bei j = 3 nicht); 60 nach #1974 ohne E₁₁ |
| 4 | f₄ ≤ 7 (55) | f₄ ≤ 8 | keiner; 55 hängt an E₁₁ |
| ≥ 5 | f_j ≤ 2j − 1 bzw. 24, 26 | gleich | – |

**f₁ (hergeleitet).** Sei U eine binäre Gerade mit f(U) = 2. Der Quotient ist ein binärer 69er mit n′ = n und k_H′ = k_H (Satz P). Profile bei 14 (Teil E der Ausgabe): n′ = 3: 14.1; n′ = 4: 14.2, 14.3; n′ = 5: 14.7, 14.8.
- **15.1, 15.2:** straff, f₁ ≤ 1 nach S1 ohne 70 (§3.1).
- **15.3 (n = 4):** Quotient 14.2 (fällt) oder 14.3. 14.3 mit θ = 0 fällt (#1967). Also braucht f₁ ≤ 1 den Ausschluss von **14.3 mit θ ≥ 1** oder die 70.
- **15.9, 15.10 mit k_H = 15:** k_H′ = 15 > 14 = m′ ist unmöglich. f₁ ≤ 1 gilt ohne die 70 und ohne jeden Ausschluss bei 14.
- **15.9, 15.10 mit k_H = 14:** Quotient 14.7 (fällt, #2010) oder 14.8. f₁ ≤ 1 braucht den Ausschluss von **14.8** oder die 70.

**f₂ (hergeleitet).** Ebene U mit f(U) = 4: Quotient binärer 64er mit n′ ≥ n − 1. Bei 13: n′ = 3: 13.1; n′ = 4: 13.2, 13.3; kein n′ = 5.
- n = 5: 13.2, 13.3; n = 4: 13.1, 13.2, 13.3. 13.1 ist straff und fällt ohne die 65 (E5).
- f₂ ≤ 3 braucht also den Ausschluss von 13.2 und 13.3, das ist der Kern der 65 (`lage-n2m.md`: 13.3 in Prosa, gegengelesen in allen π′).
- Die 65 selbst ist Eingang des Auftrags.

**Ergebnis.** Die 70 geht nur über f₁ ein. Sie lässt sich ersetzen:
- bei 15.3 durch den Ausschluss von 14.3 mit θ ≥ 1;
- bei 15.9 und 15.10 durch den Ausschluss von 14.8, und das nur für k_H = 14.

Die übrigen Schritte, die ich übertragen habe (K3 bei j = 1 mit B-040, siehe §5), brauchen sie nicht. Dass die 70 sonst nirgends eingeht, ist für die noch nicht geschriebenen Ketten von 15.3, 15.9 und 15.10 nur vermutet.

## 5. Werkzeugübertrag je Profil

Grundlage: `bilanz15.py` (nachgerechnet; Kontrolle: die Spielräume bei 13 und 14 aus der Lage bei 14 werden reproduziert, (0,0,1): 1 bzw. 0, π′ = 5: 2 bzw. 0).

### 5.1 15.1, 15.2, θ = 0 von 15.3 (straffer Zweig)

| Werkzeug | Übertrag |
|---|---|
| Schnittstabilität, S1 | wörtlich, neue Zahlen in der Tafel §3.1 (j = 1 mit dem 69er-Ausschluss) |
| Relationstest, b ∈ {1, 2} | wörtlich (Defekt ≤ 3 statt ≤ 2) |
| markierter Test `mark14.py` | als `mark15.py` mit (Q) (opus56) |
| Fortsetzungsschlüsse bei 14 (typ-3000 §4) | N = 9: Graphargument fällt weg (Q = 6 statt 5); ersetzt durch Sechser-Kosets. N = 11: wörtlich die Rechtskürzung, aber mit der τ₃-Ergänzung und R₂(2) = 11 an der Ebene U + ⟨z̃⟩. N = 12: das Argument der affinen Ergänzung fällt weg; ersetzt durch Sättigung, Klassenpaar oder den exakten Test |

### 5.2 15.3 mit θ ≥ 1 (Klasse von 13.3 und 14.3)

| Werkzeug | Übertrag | Zahl bei 15 |
|---|---|---|
| Satz I, (H5), Satz P, Lemma D, lokale Tupel | wörtlich | Tupel gleich wie bei 13.3, 14.3 |
| Paarzählung | wörtlich (Formel) | β ≥ 26 + u + d_Ω − 2q, π′ ≤ 3 + 2q − u − d_Ω, max π′ = 5 |
| 13.3-Schlussbilanz (0,0,1) | fällt weg | Bedarf 25, β = 26, Spielraum −1 (bei 14: 0) |
| 13.3-Schlussbilanz π′ = 5 (Normalenpreis) | fällt weg | Bedarf 28, Hülle 30, Spielraum −2 (bei 14: 0) |
| K3, Geradenkern | wörtlich mit B-040 statt 70 | projizierter Spann ≤ 68 < 69 |
| K3, Ebenenkern | trägt nicht | ≤ 65 gegen 64 |
| S24 | neue Zahl | ker F ≥ 5 (dim V = 29, 6n = 24) |
| ℰ : X → A ⊗ M | neue Zahl | F₂¹⁵ → F₂¹², ker ℰ ≥ 3: statt der Kerngeraden von 13.3 ein Kernraum der Dimension drei; f auf ihm ≤ 5 braucht die 60 (f₃) |
| f₁ ≤ 1 | neue Zahl | braucht 14.3 mit θ ≥ 1 oder die 70 (§4) |

Hergeleitet aus den Formeln von E12 mit den Zahlen von `bilanz15.py`. Die Kette von 14.3 mit θ ≥ 1 (laufender Auftrag `auftrag-opus-14-3-theta.md`) ist das Vorbild. Schon bei 14 war der Spielraum null; bei 15 ist er negativ. Die wörtliche Übertragung der 13.3-Kette trägt also nicht.

### 5.3 15.9 und 15.10 (Klasse von 14.7 und 14.8)

| Werkzeug | Übertrag |
|---|---|
| Satz-I-Klasse, nur θ ≥ 1 | wörtlich (Q0 gegen den d = 0-Vertreter) |
| f₁ ≤ 1 | bei k_H = 15 ohne Eingang, bei k_H = 14 über 14.8 (§4) |
| f₂ ≤ 3 | Satz P′ und Kern der 65 (n′ ∈ {4, 5}, nur 13.2, 13.3) |
| ℰ | neu: Bei k_H = 15 ist ℰ : F₂¹⁵ → A ⊗ H (Ziel 15) möglicherweise ein Isomorphismus; bei 14.7, 14.8 war ℰ nie surjektiv (k_H ≤ 14 < 15). S24 gibt nichts (6n = 30 > 29). |
| Büschelkette 14.7 und 14.8-Blöcke | nicht wörtlich. Bei 14.7 war k_H = m (ρ_H = 0, HP₁ = J). Bei 15 ist k_H = 15 = m der entsprechende Fall (ρ_H = 0, L = 29 = dim S). k_H = 14 ist bei 15 ein Fall mit ρ_H = 1 und Kodimension eins, den es bei 14 in dieser Klasse nicht gab. |
| Sättigungslemma | streicht bei 15 nichts über K+ hinaus (nachgerechnet, Teil C) |

**Hergeleitet:** Die Zahlen folgen aus den lokalen Tupeln. **Vermutet:** Der Teil k_H = 15 ist dem Fall 14.7 strukturell am nächsten (HP₁ = J). Dort sollte die Büschelkette mit neuen Zahlen tragen. Der Teil k_H = 14 ist neu.

## 6. Korrekturen und Ergänzungen an Texten im Repo (hergeleitet)

1. **`lage-n2m.md`, Zeile m = 15:** „Offen: 15.1 (Einrelationenrest, 62 Datensätze)“. Nach §3 fällt 15.1 unter E3–E7, ebenso θ = 0 von 15.3. Offen bleiben 15.3 mit θ ≥ 1, 15.9 und 15.10. Das ist nicht gegengelesen.
2. **`chatgpt-typ-4001.md` §4, Rechtskürzung:** „höchstens zwei Ω-Stellen außerhalb U“ übergeht Stellen mit einem Nullwert im Quotienten (Tripel τ₃). §3.5 ergänzt das. Für 15.2 selbst habe ich nicht nachgesehen, ob solche Stellen dort vorkommen; nach §3.7 fällt 15.2 auch ohne diesen Schritt.
3. **`chatgpt-typ-3000.md` §5:** „Ich schließe den Einrelationenfall bei 15 nicht aus.“ Die Fortsetzungsschlüsse aus typ-4001 §4 und §3.6 hier schließen ihn, zusammen mit (Q) aus opus56.
4. **`opus56-moonshot-m14-m15.md` §7, „Vermutet“:** α und β fallen nicht mit einem Universalraum über die unmarkierten Stellen, sondern mit den Quotientenargumenten §§3.4–3.5. γ fällt mit dem Fortsetzungstest §3.6, nicht mit einem Zusatzargument über Farbe 0 allein.

## 7. Abgebrochene Ansätze (mit Hängestelle)

- **15.3 mit θ ≥ 1:** Wörtlicher Übertrag der beiden 13.3-Schlussbilanzen. Spielraum −1 und −2 (§5.2). Hängestelle: eine zusätzliche Einheit in der Paarzahl oder im Normalenpreis. Die neuen Werkzeuge aus 14.7, 14.8 (Büschel, Sättigung, Nullfarbensatz) habe ich hier nicht angesetzt, weil die laufende Arbeit an 14.3 mit θ ≥ 1 zeigen soll, ob sie die fehlende Einheit schon bei 14 liefern.
- **15.9, 15.10:** Übertrag von S24 und ℰ aus 13.3. Er trägt nicht (§5.3). Hängestelle: der Fall k_H = 15 mit möglicherweise bijektivem ℰ.
- **Straffer Zweig, N = 9 nach typ-3000 §4 (Graphargument):** Q = 6 statt 5, das Argument gibt höchstens 4. Ersetzt durch die Sechser-Kosets (§3.4).

Eine eigene Datei in `versuche/` habe ich nicht angelegt, weil der Auftrag genau eine Datei mit Ordner verlangt.

# Teil 2: Plan für den Rest

**Reihenfolge.** Zuerst prüfen, ob der straffe Zweig trägt. Dann die beiden Hälften von 15.9 und 15.10 nach k_H trennen. 15.3 kommt zuletzt, weil es von 14.3 mit θ ≥ 1 abhängt.
- Der Teil k_H = 15 hängt an keinem offenen Ergebnis bei 14.
- Der Teil k_H = 14 wartet auf 14.8.
- 15.3 mit θ ≥ 1 wartet auf 14.3 mit θ ≥ 1, weil dort dieselben Werkzeuge mit Spielraum null erprobt werden.

**Vorgeschlagene Aufträge (höchstens fünf).**

1. **Gegenlesung des straffen Zweigs bei 15.** Positivliste: dieser Bericht §§1–3 mit Ordner; `chatgpt-typ-3000.md` §§1–3, 5 mit `chatgpt-typ-3000/`; `opus56-moonshot-m14-m15.md` §§3–7 mit Ordner; `chatgpt-typ-4001.md` §4; FB §§1–5. Kern: der Hilfssatz §3.3, die Zählung §3.5 mit τ₃, die Reduktion §3.6 und die n-Unabhängigkeit §3.7.
2. **15.9 und 15.10 mit k_H = 15.** Ziel: Ausschluss unter R₂(k) = 5k für k ≤ 14. f₁ ≤ 1 gilt hier ohne Eingang. Zu prüfen ist, ob die Büschelkette von 14.7 (k_H = m) mit neuen Zahlen trägt und was ein bijektives ℰ liefert. Vorbild sind die Berichte zu 14.7 (`chatgpt-bueschel-r2.md`, `chatgpt-14-7-ziel-b.md`) und der H-Quadrikpreis aus `chatgpt-f2-architektur.md`.
3. **15.9 und 15.10 mit k_H = 14,** nach dem Abschluss von 14.8. Die Stelle mit ρ_H = 1 und Kodimension eins ist neu; Vorbild sind die 14.8-Berichte.
4. **15.3 mit θ ≥ 1,** nach dem Ergebnis von `auftrag-opus-14-3-theta.md`. Neue Zahlen: ker ℰ ≥ 3, ker F ≥ 5, Spielraum der Schlussbilanzen −1 und −2. Zu klären ist, ob der Weg über 14.3 die fehlende Einheit bei 15 doppelt liefert.
5. **Atlas der Rangeingänge bei 15.** Wie `chatgpt-13-3-ohne-fuenfundfuenfzig.md` bei 13: Wo im 15er-Gerüst werden f₂ ≤ 3 (65), f₃ ≤ 5 (60) und f₄ ≤ 7 (55) tatsächlich gebraucht? Hängt m = 15 an E₁₁? Sinnvoll erst nach 2 bis 4.

# Anhang

## Programme, Rechenblöcke, Verbrauch

| Datei | Inhalt | Laufzeit |
|---|---|---|
| `profile15.py` | Teil A Restliste bei 13, 14, 15 gegen Quelle und Architektur; B Rahmenzahlen, Satz-I-Klassen; C lokale Tupel, Sättigungslemma; D Lemma S; E Quotientenlisten für Satz P und P′ | < 1 s |
| `bilanz15.py` | Paarzählung, 13.3-Schlussbilanzen, K3, S24 und ℰ bei 13, 14 (Kontrolle) und 15 | < 1 s |
| `rest15.py` | Sortierung der 65 Überlebenden aus opus56 in α, β, Zwölfer; Auslösebedingungen | < 1 s |
| `zwoelfer.py` | exakter Fortsetzungstest der vier Zwölfer | 31 s |
| `run.sh` | alle vier Programme, Vergleich mit `ref/*.txt`; `--mark15` zusätzlich `mark15.py` aus `opus56-moonshot-m14-m15/` in einem temporären Ordner mit Vergleich der JSON-Dateien | 40 s bzw. etwa 5 min |

`PYTHONSAFEPATH=1 sh run.sh` gibt Rückgabecode 0 (getestet, auch aus einem fremden Arbeitsordner). Rechenblöcke: der längste war der Nachlauf von `mark15.py` mit 4,5 Minuten Wandzeit. Insgesamt deutlich unter einer Stunde Rechenzeit. Keine Subagenten, keine Fremdmodell-Anfragen.

## Gelesen

`CLAUDE.md`; der Auftrag; `STATUS.md` (Kopf); `erkundung/lage-n2m.md`; `versuche/README.md`, `versuche/V-M1415-moonshot-restprofile.md`; `chatgpt-f2-architektur.md` mit Ordner; `chatgpt-m15-frobenius-koszul.md`; `chatgpt-f2-kubik-m12-15.md` (Restlisten); `chatgpt-typ-3000.md` mit Ordner; `chatgpt-typ-4001.md` mit `pruefe15.py` und Referenz; `opus56-moonshot-m14-m15.md` mit Ordner; `opus-m14-f2-lage.md` mit Ordner; `opus-gegenlesung-typ-3000-4001.md`; `a10-a12/fable-beweisarchitektur.md` §§1–5; `chatgpt-14-7-ziel-b.md` §§0–1; `chatgpt-gegenlesung-m14-lage.md` (K6); `auftrag-opus-14-3-theta.md`; Einträge in `erkundung/stand.yml`.

## Offenlegung

Aus dem Projektgedächtnis wurde mir nichts eingeblendet. Alle übernommenen Eingänge sind Texte ohne Status unter `erkundung/`. Die Ergebnisse dieses Berichts hängen an ihnen, vor allem an typ-3000, opus56 (nicht gegengelesen), typ-4001 §4 und FB.

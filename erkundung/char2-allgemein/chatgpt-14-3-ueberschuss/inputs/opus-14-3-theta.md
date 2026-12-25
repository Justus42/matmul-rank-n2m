Außerhalb der Stufen, ungeprüft, kein Status.

# Profil 14.3 mit θ ≥ 1: Übertrag der 13.3-Kette auf ⟨3,2,14⟩ über F₂

Auftrag `auftrag-opus-14-3-theta.md`. Ziel: 14.3 = (4,0,1,0,3,4,0) mit θ ≥ 1 für R₂ = 70 ausschließen, unter R₂(k) = 5k für k ≤ 13. Ergebnis in einem Satz: Die Kette trägt als Gerüst. Vier Zweige fallen wörtlich, zwei weitere fallen mit einer neuen Rechnung. Alle Zweige, die bei 13 an einer Bilanz mit Schlupf 1 oder 2 hingen, sind bei 14 offen. Grund ist überall derselbe: Der Kern von ℰ ist bei 14 eine Ebene K statt einer Geraden. Damit sind billige Kollisionen (α = 0) in zwei oder drei Farben zugleich möglich. Die neuen Werkzeuge aus 14.7/14.8 greifen dort nicht.

## Übersicht

| Zweig | Ergebnis | Belegart | verwendete Eingänge |
|---|---|---|---|
| θ = 0 | nicht Teil dieses Auftrags | übernommen | fällt mit 14.2, typ-3000/4001 (#1967) |
| Gerüst: Satz I, Paarzahl, Paket-Formeln, Lemma S, σ = 0 | trägt wörtlich | hergeleitet, nachgerechnet (`bilanz.py`) | E1–E6 |
| π′ = 3 mit q = 0, Tupel (0,0,0) | ausgeschlossen, wörtlich | übernommen (D3 §2) | E1, E5 |
| π′ = 3, (1,0,1) | ausgeschlossen, wörtlich | übernommen (D3 §4.1) | E5 |
| π′ = 4, (1,0,1) | ausgeschlossen, wörtlich | übernommen (D3 §2) | E5 |
| π′ = 5 (nur (0,0,1)), alle drei Kollisionen voll | ausgeschlossen, 33 > 28 | hergeleitet, nachgerechnet | E1–E7 |
| π′ = 5, genau eine billige Farbe | ausgeschlossen, neue Zahl 30 > 28 bzw. 32 > 28 | hergeleitet, nachgerechnet (`billig.py`) | E1–E7, §3 |
| π′ = 5, eine billige Farbe vom Rang-2-Typ in einer Zweier- oder Dreiergruppe | ausgeschlossen (f₁-Verträglichkeit) | hergeleitet, nachgerechnet | §3 |
| π′ = 5, zwei billige Farben vom kollinearen Typ | **offen**, 27 ≤ 28, Hängestelle H1 | hergeleitet | §§3–4 |
| π′ = 5, drei billige Farben vom kollinearen Typ | **offen**, 24 ≤ 28, Hängestelle H1 | hergeleitet | §§3–4 |
| π′ = 4, (0,0,1) (siebte Y) | reduziert auf die Dreiecksbilanz von π′ = 5; **offen** an H1 | hergeleitet | D3 §4, §4 |
| π′ = 4, (0,1,1), θ = 1, §2 (Paketgerade verlassen) | **offen**, Schlupf 1 statt 0, Hängestelle H3a | hergeleitet, nachgerechnet | §5 |
| π′ = 4, (0,1,1), θ = 1, Zeilen „billig/voll in c“, „billig c/voll d“, „voll/voll in c“ | ausgeschlossen, neue Zahlen 24 > 23 | hergeleitet, nachgerechnet | §5, unter H3a |
| π′ = 4, (0,1,1), θ = 1, Zeile „voll c/billig d“ | **offen**, 23 = 23, Hängestelle H3b | nachgerechnet | §5 |
| π′ = 4, (0,1,1), θ = 1, billig/billig (neu bei 14) | **offen**, 22 bzw. 21 ≤ 23, Hängestelle H3b | nachgerechnet | §5 |
| π′ = 4, (0,1,1), θ = 2 | **offen**, nicht übertragen, Hängestelle H4 | – | – |
| π′ = 3, (0,0,1), Q ≠ R | reduziert auf die Dreiecksbilanz; **offen** an H1 | hergeleitet | D3 §4.1, §4 |
| π′ = 3, (0,0,1), Q = R, beide voll | ausgeschlossen, 26 > 24 | hergeleitet, nachgerechnet | §6 |
| π′ = 3, (0,0,1), Q = R, voll + billig vom Rang-2-Typ | ausgeschlossen, neue Zahl 25 > 24 | hergeleitet, nachgerechnet | §6 |
| π′ = 3, (0,0,1), Q = R, voll + billig kollinear | **offen**, 24 = 24, Hängestelle H2 | hergeleitet, nachgerechnet | §6 |
| π′ = 3, (0,0,1), Q = R, beide billig | **offen**, 22 ≤ 24, Hängestelle H2 | hergeleitet, nachgerechnet | §6 |
| π′ = 3, (0,1,1) und (1,1,1) | **offen**, nicht übertragen, Hängestelle H5 | – | G3 (k_H = 11 neu möglich bei (1,1,1)) |
| π′ = 1, π′ = 2 | **offen**, nicht übertragen, Hängestelle H6 | – | K2 von Dot |
| κ₀-Schranken (k₀ = 14, 13, 12 der straffen Kette) | **offen** außer K5, Hängestelle H7 | übernommen (K5) | E3 |

„Voll“ heißt α ≠ 0, „billig“ heißt α = 0 (Bezeichnung aus `chatgpt-13-3-pi-vier.md` §3). Zahlen der Form „a > b“ sind Untergrenzen der Farbhülle bzw. der Paarzahl gegen den vorhandenen Wert.

## 1. Eingänge

Jede Aussage dieses Berichts steht unter den folgenden Eingängen. Keinen davon habe ich selbst nachgerechnet oder gegengelesen.

- **E0** R₂(⟨3,2,k⟩) = 5k für k ≤ 13 (Auftrag). Davon gebraucht: R(13) = 65, R(12) = 60, R(11) = 55.
- **E1** Satz I, Hüllensatz, (H5), (K1)–(K4), (K6)–(K8), Paarbasis: `fable-beweisarchitektur-m13.md` §§0–6, Übertrag nach §9 dort.
- **E2** Paarzahl β ≥ dim V − 3d + u + d_Ω − 2q und u ≤ d_Ω + q: Dot, `chatgpt-gegenlesung-m14-lage.md` K3/K4, Herleitung `chatgpt-straffe-kette-13-3.md` §2.
- **E3** (K5) k₀ ≤ m bei m = 14: Dots Ergänzung K1 in `chatgpt-gegenlesung-m14-lage.md`. Sie setzt den Ausschluss straffer 69er voraus, also θ = 0 von 14.2/14.3 (typ-3000/4001, #1967, dort mit B-040).
- **E4** Lemma D (u ≥ 3n − k_H), H-Quadrikpreis G3 (`chatgpt-f2-architektur.md` §1.2): bei 14.3 gilt k_H ∈ {11, 12}; k_H = 11 nur bei (d_Ω, q) = (1,1), u ∈ {1,2}.
- **E5** Pakettheorie D3 §2 (t = π′ − 1 − q, a_Y = 2π′ − u − d_Ω − q, Dreierpakete, paarweise triviale L_c), D3 §3.1 (Dreiecksform), §3.2 (σ = 0, H binär), §4 und §4.1: `chatgpt-13-3-pi-drei.md`.
- **E6** Lemma S in der Form f(U) ≤ r − 3j − R(m − j) für einen binären Teilraum U ⊆ X der Dimension j, mit dem zugehörigen Quotienten der Länge r − 3j − f(U) (FA, Opus-Lage). Satz P und seine Umkehrung (U ⊆ ker ℰ ⇒ n′ = n, k_H′ = k_H): `opus-m14-f2-lage.md`.
- **E7** Normalenpreis D3 §3.3 und `chatgpt-13-3-pi-vier.md` §3: bei binärem, surjektivem ℰ hat eine volle Farbe dim U_c ≥ 11, jede Farbe dim U_c ≥ 6. Klassenformel (Lemma K) und Hülle (2,1,1) aus `opus-13-3-pi-drei-quotient.md` §§3–4. Querbudget μ_c ≤ 3t_c aus `chatgpt-13-3-pi-vier.md` §3.
- **E8** Hopcroft–Kerr: R(⟨2,2,n⟩) ≥ ⌈7n/2⌉ über F₂ (wie in `chatgpt-13-3-pi-vier.md` §2 benutzt).

## 2. Das Gerüst bei m = 14

**Nachgerechnet (`bilanz.py`).** 14.3 erfüllt x = 5r − 24m = 9 = v + g + 2d + 2e + h*, n = 4, ρ = 15. Es gilt dim V = 2m − 1 = 27; die Farbhülle hat bei θ = 1 die Dimension 28 (bei 13: 26).

**Nachgerechnet.** Unter E0 liefert Lemma S bei 14 dieselben Zahlen wie bei 13: f₁ ≤ 1, f₂ ≤ 3, f₃ ≤ 5 (69 − 3 − 65, 69 − 6 − 60, 69 − 9 − 55).

**Hergeleitet aus E2, nachgerechnet.** Bei d = 1 gilt π′ ≤ 3 + 2q − u − d_Ω, also derselbe Bereich wie bei 13:

| (u, d_Ω, q) | π′ ≤ | \|Ω\| | \|Y\| |
|---|---:|---:|---:|
| (0,0,0) | 3 | 15 | 54 |
| (0,1,0) | 2 | 16 | 53 |
| (1,1,0) | 1 | 17 | 52 |
| (0,0,1) | 5 | 16 | 53 |
| (1,0,1), (0,1,1) | 4 | 17 | 52 |
| (1,1,1) | 3 | 18 | 51 |
| (2,1,1) | 2 | 19 | 50 |

**Hergeleitet.** Die Formeln t = π′ − 1 − q und a_Y = 2π′ − u − d_Ω − q aus D3 §2 hängen nur an der Paarbasis (2β Paarglieder, m + 1 + 2π′ Kernterme) und nicht an m. Die Ausschlüsse von D3 §2 und §4.1 benutzen nur die Paket- und Nullfarbenstruktur. Sie tragen daher **wörtlich**: π′ = 3 mit q = 0; π′ = 4 mit (1,0,1); π′ = 3 mit (1,0,1).

**Hergeleitet.** Das σ = 0-Argument von D3 §3.2 trägt. Es braucht dim M_f = 4 aus 3 dim M_f ≤ m. Bei m = 14 schließt 3 · 5 = 15 > 14 den Wert 5 weiter aus.

**Hergeleitet aus E4.** Für π′ ≥ 4 ist k_H = 12 (G3 erlaubt k_H = 11 nur bei π′ ≤ 3). Dort ist ℰ: X → A ⊗ M binär und surjektiv vom Rang 12, und **ker ℰ = K ist eine binäre Ebene** (dim X = 14). Bei 13 war es eine Gerade. Das ist die einzige strukturelle Änderung zwischen 13 und 14 in den Zweigen mit θ = 1.

## 3. Billige Kollisionen über einer Kernebene

Hier steht das neue Werkzeug. Die Zweige in §§4–6 benutzen es.

**Übernommen (D3 §3.3).** Eine Kollision der Farbe c zwischen verschiedenen Punkten P, Q schreibt sich roh als Σ_R R ⊗ w_R = 0 (R ∈ A∖0). Dabei sind w_P, w_Q die nichtreinen Rechten nach erlaubter Änderung durch B_c, und die übrigen w_R sind pur. Nach ℰ gilt ℰ(w_R) = R ⊗ α mit gemeinsamem α. Bei α = 0 („billig“) liegen alle w_R in K. Jedes R ∉ {P, Q} mit w_R ≠ 0 trägt einen reinen Pfad R ⊗ w_R in B_c.

**Hergeleitet, Lemma H.** Die Lösungen von Σ_R R ⊗ w_R = 0 mit w_R ∈ K sind genau die affinen Abbildungen w_R = x(R) + x₀ mit x: A → K linear und x₀ ∈ K, also 2⁸ = 256 Stück. Der Grund: Σ_{R≠0} R = 0, und Σ_{R: R_i = 1} R = 0 für jede Koordinate i. Die Dimension stimmt (14 − 6 = 8). **Nachgerechnet:** `billig.py` zählt alle 4⁷ Tupel durch und findet genau diese 256.

**Hergeleitet, Klassifikation.** Unter f₁ ≤ 1 dürfen zwei verschiedene reine Pfade nicht über derselben Geraden ⟨k⟩ liegen. Damit bleiben genau zwei Typen:

- **kollinear:** x vom Rang 1, x = λ ⊗ k, x₀ = k. Dann ist w = k auf der Fano-Geraden ker λ ∌ 0, P und Q liegen darauf, w_P = w_Q = k, und es gibt genau einen reinen Pfad (P + Q) ⊗ k. Bei 13 ist das der einzige Typ.
- **Rang 2:** x surjektiv, x₀ ≠ 0, w_P, w_Q die beiden Werte ≠ x₀ mit je zwei Urbildern. Es gibt drei reine Pfade, deren Werte ganz K∖0 durchlaufen.

Alle anderen Fälle (x = 0; Rang 1 mit x₀ = 0 oder x₀ ∉ ⟨k⟩; Rang 2 mit x₀ = 0) geben zwei reine Pfade über einer Geraden. **Nachgerechnet:** `billig.py` findet über alle P < Q genau 63 kollineare und 504 Rang-2-Relationen und keine weiteren.

**Hergeleitet, Kernanteil.** Es gilt dim D_c = dim U_c + dim(D_c ∩ A ⊗ K), denn ker(id ⊗ ℰ) = A ⊗ K. Die Farbkomponenten P ⊗ w_P, Q ⊗ w_Q und die reinen Pfade liegen in D_c ∩ A ⊗ K. Ihr Spann hat beim kollinearen Typ Dimension 2, beim Rang-2-Typ Dimension 4 (**nachgerechnet**, `billig.py`, für jede Relation). Mit dim U_c ≥ 6 (E7) folgt:

- billige Farbe vom kollinearen Typ: dim D_c ≥ 8;
- billige Farbe vom Rang-2-Typ: dim D_c ≥ 10;
- volle Farbe: dim D_c ≥ 11.

**Hergeleitet, Verträglichkeit.** Reine Pfade liegen in B = ⊕ B_c. Reine Pfade verschiedener Farben sind also verschiedene Elemente von V ∩ (A ⊗ ⟨k⟩)³, auch am selben Punkt. Wegen f₁ ≤ 1 kommt deshalb jedes k ∈ K∖0 in höchstens einer Farbe als Wert eines reinen Pfades vor. Folgerungen:

- Eine Rang-2-Farbe verbraucht alle drei k. Neben ihr gibt es keine zweite billige Farbe.
- Zwei kollineare billige Farben haben verschiedene k.
- Drei kollineare billige Farben brauchen alle drei k. Dann ist f(K) = 3, also Gleichheit in Lemma S (f₂ ≤ 3).

**Hergeleitet aus E6.** Für eine kollineare billige Farbe c ist f(⟨k_c⟩) = 1. Der Quotient nach der binären Geraden ⟨k_c⟩ ⊆ ker ℰ hat die Länge 69 − 3 − 1 = 65 = R(13). Er ist also ein optimaler binärer 65er für ⟨3,2,13⟩ mit n′ = 4 und k_H′ = 12. Das ist kein Widerspruch unter den vorhandenen Eingängen. Bei 13 ist der entsprechende Schritt der optimale 60er aus D3 §4.1, den Opus in `opus-13-3-pi-drei-quotient.md` über die Klassenformel geschlossen hat.

## 4. π′ = 5 und die Dreiecksbilanz

**Übernommen, mit E2 hergeleitet.** π′ = 5 verlangt (u, d_Ω, q) = (0,0,1). Dann ist k_H = 12 (Lemma D mit u = 0). Die Dreiecksform D3 §3.1 trägt wörtlich: θ = 1, drei Kollisionen an verschiedenen Paketpunkten. Farbe 0 kollidiert zwischen P₁ und P₂, Farbe 1 zwischen P₀ und P₂, Farbe 2 zwischen P₀ und P₁.

**Hergeleitet, nachgerechnet (`billig.py`, `bilanz.py`).** Mit §3 gilt gegen die Hülle 28:

| billige Farben | Typen | Untergrenze Σ dim D_c | Ergebnis |
|---|---|---:|---|
| 0 | – | 33 | ausgeschlossen |
| 1 | kollinear | 30 | ausgeschlossen |
| 1 | Rang 2 | 32 | ausgeschlossen |
| 2 | kollinear, kollinear (k ≠ k′) | 27 | offen |
| 2 | mit Rang 2 | – | unverträglich (§3) |
| 3 | kollinear ×3 (alle k) | 24 | offen |
| 3 | mit Rang 2 | – | unverträglich (§3) |

Das gilt für kollineare und nichtkollineare Lagen der drei Paketpunkte. `billig.py` geht alle Lagen und alle Typwahlen durch. Bei 13 ist schon die Zeile „eine billige Farbe“ mit 11 + 11 + 6 = 28 > 26 ausgeschlossen, und zwei billige Farben verbietet f₁ über der Kerngeraden.

**Übernommen (D3 §4, §4.1), hergeleitet für 14.** Zwei weitere Zweige enden bei 13 in genau dieser Dreiecksbilanz („wieder 28 > 26“): π′ = 4 mit (0,0,1) (siebte Y) und π′ = 3 mit (0,0,1), Q ≠ R. Ihre vorgelagerten Schritte benutzen nur Paket- und Nullfarbenstruktur sowie §3.2 von D3. Sie tragen wörtlich. Beide Zweige fallen daher bei 14 bis auf dieselben zwei offenen Zeilen. Ob in diesen beiden Zweigen die Dreiecksform genau wie bei π′ = 5 vorliegt (drei Kollisionen zwischen drei verschiedenen Punkten, ein volles Paket als Quelle), entnehme ich D3 §4/§4.1 („§3.2 und §3.3 greifen wörtlich“). Selbst nachgerechnet habe ich das nicht.

**Hängestelle H1.** Gesucht ist eine fehlende Einheit (Zeile 2) bzw. fünf (Zeile 3) in der Farbhülle bei billigen kollinearen Farben über verschiedenen Geraden von K. Drei Ansätze habe ich versucht:

1. *Kernanteil feiner zählen.* In der billigen Farbe c enthält D_c ∩ A ⊗ K genau ⟨P ⊗ k_c, Q ⊗ k_c⟩. Andere Farben tragen über reine Pfade nichts bei, weil reine Pfade einfarbig sind. Mehr erzwingt die Relation nicht. Ergebnis: 27.
2. *Lemma S an K.* In Zeile 2 ist f(K) ≥ 2, in Zeile 3 ist f(K) = 3. Der Quotient nach K hat dann Länge 69 − 6 − f(K) ≥ 60 = R(12). Gleichheit in Zeile 3 gibt einen optimalen 60er, aber keinen Widerspruch.
3. *Quotient nach einer Kerngeraden ⟨k_c⟩.* Er gibt einen optimalen 65er mit n′ = 4, k_H′ = 12 (§3). Über 65er mit n = 4 liegt kein Ausschluss vor.

Damit ist der Zweig nach der Abbruchregel beendet. **Die genaue Hängestelle:** Gebraucht wird entweder eine Strukturaussage über optimale binäre 65er für ⟨3,2,13⟩ mit n = 4 und binärem surjektivem ℰ, oder ein Hüllenpreis von mindestens 9 (statt 8) für eine kollineare billige Farbe neben einer vollen. Das Zweite reicht nur für Zeile 2 (11 + 9 + 9 = 29 > 28). **Vermutet:** Zeile 3 (24 ≤ 28) braucht ein anderes Argument als die Hülle, etwa die Klassenformel aus `opus-13-3-pi-drei-quotient.md` am 60er-Quotienten nach K.

## 5. π′ = 4 mit (0,1,1)

**Nachgerechnet (`bilanz.py`).** Bei 14 ist β = 23, die Querkonstante 3m − 2 − β = 17 (bei 13: 16). Das Querbudget μ_c = max(0, 17 + β_c − 3w_c) ≤ 3t_c mit w_c ≤ β_c gibt β_c ≥ 6 (t_c ≤ 2), ≥ 7 (t_c ≤ 1), ≥ 9 (t_c = 0, Kollisionsfarbe).

**Hergeleitet, §2 von `chatgpt-13-3-pi-vier.md` (Paketgerade verlassen) trägt nicht wörtlich.** Dort folgt aus „innen ≥ 8, außen ≥ m“ bei 13 die Gleichheit 8 + 13 = 21 = β. Bei 14 steht 8 + 14 = 22 < 23 = β; es bleibt Schlupf 1. Die äußeren reinen Rechten müssen also keine Basis von X mehr sein. Dazu kommt die Schranke κ₀ ≤ 8, die dort ohne Herleitung eingeht und bei 14 neu zu begründen ist. Im Fall h = 4 wäre die Vergleichsgröße ⟨2,2,10⟩ statt ⟨2,2,9⟩: Urbildrang 2 · 10 + 12 = 32 gegen Hopcroft–Kerr ⌈70/2⌉ = 35. Das gibt mehr Luft als bei 13 (30 gegen 32). **Vermutet:** §2 überträgt sich mit Schlupf 1. **Hängestelle H3a:** die Fallunterscheidung innen/außen = (8,15) oder (9,14) und die κ₀-Schranke bei 14.

**Hergeleitet, Falltabelle unter H3a, nachgerechnet.** Die Zeilen aus `chatgpt-13-3-pi-vier.md` §3 mit den Zahlen bei 14 (β = 23):

| bekannte Kollision | zweite Kollision | Untergrenze | Ergebnis |
|---|---|---:|---|
| billig | voll in c | 12 + 6 + 6 = 24 | ausgeschlossen |
| billig | voll in d ≠ c | 9 + 9 + 6 = 24 | ausgeschlossen |
| voll | voll in c | 12 + 6 + 6 = 24 | ausgeschlossen |
| voll | billig in d ≠ c | 10 + 7 + 6 = 23 | offen, Schlupf 0 |
| billig | billig in d ≠ c, anderes k (neu) | 9 + 7 + 6 = 22 | offen |
| billig | billig in c, anderes k (neu) | 9 + 6 + 6 = 21 | offen |

Die beiden letzten Zeilen gibt es bei 13 nicht: Dort verbietet f₁ über der Kerngeraden den zweiten reinen K₀-Pfad. Bei 14 erlaubt §3 einen zweiten über einer anderen Geraden von K. Die Zeilen 1 und 3 benutzen bei 13 „der pure K₀-Kern kommt hinzu“ mit Beitrag 1. Ich habe den Beitrag unverändert eingesetzt; mit §3 ist er beim kollinearen Typ eher 2, was die Zeilen nur verstärkt.

**Hängestelle H3b.** Drei Ansätze an der Zeile „voll/billig in d“:

1. Kernanteil 2 der billigen Farbe aus §3. Er wirkt auf dim D_d, nicht auf β_d. Die Verteilung der Hüllenüberschüsse Σ(dim D_c − β_c) = π′ + θ = 5 auf die Farben kenne ich bei π′ = 4 nicht. Kein Gewinn.
2. Quotient nach ⟨k_d⟩ gibt wie in §3 einen optimalen 65er. Kein Widerspruch.
3. Normalenpreis mit zwei verschiedenen α in einer Farbe (12 + ⌈6/2⌉ + 6 + 6) greift nur bei zwei vollen Relationen in derselben Farbe. Nicht anwendbar.

Gebraucht wird eine Einheit in der Querbudget-Bilanz der billigen Farbe d oder eine Aussage über die Hüllenverteilung bei π′ = 4, θ = 1.

**θ = 2 (Hängestelle H4).** `chatgpt-13-3-pi-vier-theta-zwei.md` habe ich nicht auf 14 umgerechnet. Ob dort m-abhängige Rechnungen eingehen, habe ich nicht festgestellt. Für diesen Zweig liegt nichts vor.

## 6. π′ = 3

**(0,0,0) und (1,0,1): wörtlich ausgeschlossen** (§2).

**(0,0,1), Q = R ≠ P.** **Hergeleitet:** Die Herleitung von Q = R (D3 §4.1) trägt wörtlich; Q ≠ R führt auf H1 (§4). Bei Q = R gilt mit β = 24, dim E₀ = β + 1 = 25, dim E/E₀ = 3m − β − 1 = 17 und der Hülle (2,1,1) die Klassenformel dim E/E₀ ≤ 3 dim Ŵ_c − β_c + i_c mit i = (0,1,1), dim Ŵ₀ ≤ β₀ + 2, Ŵ₁ = W₁, Ŵ₂ = W₂. **Nachgerechnet:** β₀ ≥ 6 (17 ≤ 2β₀ + 6), β₁, β₂ ≥ 8 (17 ≤ 2β_c + 1). Diese Zahlen und die Hülle (2,1,1) übernehme ich aus der Struktur von `opus-13-3-pi-drei-quotient.md` §§3–4. Ob dort ein Schritt an m = 13 hängt (etwa an der Kerngeraden), habe ich nur für die Kollisionspreise neu durchgesehen, nicht für die Klassenformel selbst.

Eine volle Farbe hat dim D_c ≥ 11 und dim D_c = β_c + 1, also β_c ≥ 10. Eine billige Farbe hat dim D_c ≥ 6 + Kernanteil, also β_c ≥ 7 (kollinear) bzw. ≥ 9 (Rang 2). **Nachgerechnet (`bilanz.py`, `billig.py`):**

| Farben 1, 2 | Untergrenze Σβ_c | Ergebnis |
|---|---:|---|
| voll, voll | 6 + 10 + 10 = 26 | ausgeschlossen |
| voll, billig Rang 2 | 6 + 9 + 10 = 25 | ausgeschlossen (neu bei 14) |
| voll, billig kollinear | 6 + 8 + 10 = 24 | offen, Schlupf 0 |
| billig, billig (kollinear, k ≠ k′) | 6 + 8 + 8 = 22 | offen |
| billig, billig mit Rang 2 | – | unverträglich (§3) |

Bei 13 verbot f₁ zwei billige Farben, und die Zeile „voll, billig“ gab 5 + 8 + 10 = 23 > 22.

**Hergeleitet, Gleichheitsstruktur der Zeile „voll, billig kollinear“.** Gleichheit 24 = 24 erzwingt:

- β₀ = 6; die Klassenformel hat dort Schlupf 1 (17 ≤ 2 · 6 + 6 = 18);
- β₁ = 8 mit Gleichheit 17 = 2 · 8 + 1, also dim W₁ = β₁ = 8;
- β₂ = 10, also dim D₂ = 11 = dim U₂ + dim(D₂ ∩ A ⊗ K). Das erzwingt dim U₂ = 11 genau und D₂ ∩ A ⊗ K = 0.

Die billige Farbe c = 1 hat den kollinearen Typ, mit dem reinen Pfad (P + Q) ⊗ k₁ in B₁.

**Hängestelle H2.** Drei Ansätze an der Zeile „voll, billig kollinear“:

1. *Kernanteil in die Klassenformel.* In Farbe 1 liegen P ⊗ k₁ und Q ⊗ k₁ in D₁ und gehören zu einer Klasse in D₁/B₁, deren Rechte k₁ schon in W₁ liegt. Das ist mit Ŵ₁ = W₁ verträglich. Kein Gewinn.
2. *Quotient nach ⟨k₁⟩:* optimaler 65er mit n′ = 4 (§3). Die Defektklasse der Farbe 1 verschwindet dabei wie in D3 §4.1. Der Quotient ist also wieder „rein“ in dieser Farbe. Kein Widerspruch.
3. *Quotient nach K:* f(K) ≥ 1. Ein Widerspruch entstünde erst bei f(K) ≥ 4. Kein Gewinn.

Gebraucht wird eine Einheit in der Klassenformel bei β₀ = 6, wo sie Schlupf 1 hat, oder in dim U₂ = 11. **Vermutet:** Die Gleichheit dim U₂ = 11 zusammen mit D₂ ∩ A ⊗ K = 0 ist der aussichtsreichste Ansatz. Das Minimum 11 aus `normalpreis.c` (Opus) müsste dann mit der Zusatzbedingung „kein Kernanteil“ neu aufgezählt werden. Bei M = F₂⁴ und 16⁷ Tupeln ist das eine Rechnung in der Größe der vorhandenen.

**(0,1,1) und (1,1,1) (Hängestelle H5).** Diese Zweige hängen bei 13 an Registern und markierten Tests mit m-abhängigen Zahlen (D3 §§5–6, Register mit 111 bzw. 88 Zeilen, `chatgpt-13-3-pi-drei-null-eins-eins*.md`, `chatgpt-13-3-pi-drei-eins-eins-eins.md`). Nicht übertragen. **Hergeleitet aus E4:** Bei (1,1,1) ist bei 14 k_H = 11 möglich (ρ_H = 1, quadratischer H-Kern R · P₁). Dann ist ℰ nicht surjektiv, und der Normalenpreis E7 gilt in dieser Form nicht. Das ist ein Unterfall, den es bei 13 nicht gab. Das Festigkeitslemma (`chatgpt-f2-architektur.md` §2.3, g = 0, d_Ω = d) ist m- und n-frei. Es liefert bei d_Ω = 1 einen festen binären Rechtsraum W_P an jedem Punkt. **Vermutet:** Es ist der passende Ersatz für die m-abhängigen Rahmentests in (0,1,1) und (1,1,1). Ich habe es nicht ausgeführt.

## 7. π′ = 1, π′ = 2 und κ₀

**Übernommen (Dot K2).** A1–A6 gelten nur für π′ = 1. Die Zweige π′ = 1, 2 sind bei 14.3 nicht automatisch ausgeschlossen.

**Hängestelle H6.** `chatgpt-13-3-pi-eins.md` schließt θ = 2 über Querkanal und binäre Punktkapazität aus und κ₀ ≤ 8 bei θ = 1 durch eine Fano-Aufzählung. Die Restfälle κ₀ = 9…11 gehen dort über Tripel (6,7,11), (7,8,9) mit den Zahlen 15 + β_c ≤ 3w_c und 24 = Σβ_c von m = 13. Bei 14 lauten die Zahlen 17 + β_c ≤ 3w_c (wie in §5) und Σβ_c = 26. Die Tripeltabelle ist neu aufzustellen. Für π′ = 2 gilt dasselbe (`chatgpt-13-3-pi-zwei*.md`).

**Hängestelle H7.** K5 (k₀ ≤ 14) liegt vor (E3). Die straffe Kette bei 13 senkt κ₀ von 14 auf 11 über Budgets und Rahmentests mit m-abhängigen f_j und großen Rechnungen (`chatgpt-straffe-kette-13-3.md`, Tests N = 9…12, quot1all). Bei 14 sind diese Rechnungen mit k₀ ≤ 14, |Ω| = 15 + u + d_Ω + q und den Werten aus §2 neu zu fahren. Nicht ausgeführt.

## 8. Die neuen Werkzeuge aus 14.7/14.8

- **Büschel und alternierender Kern** (`chatgpt-bueschel-r2.md`): S_alt = ker Λ mit dim S_alt ≥ 3h − 17. Die 17 ist die Dimension des Ausgaberaums bei n = 5. **Hergeleitet:** Bei n = 4 (14.3) hat ℰ das Ziel A ⊗ M mit dim 12. Die Schranke wird dann zu 3h − 12 mit anderem h. Sie trifft keine der offenen Zeilen, weil dort ℰ binär und surjektiv ist und die fehlende Einheit in der Kernebene liegt, nicht im Bild.
- **Sättigungssatz** (`chatgpt-14-8-d-vier.md` §2): Er spricht über eine F₄-Farbe und Fano-Punktmuster bei d = 4. **Hergeleitet:** Bei θ = 1 ist nach D3 §3.2 alles binär (σ = 0). Eine F₄-Farbe kommt in H1–H3 nicht vor.
- **Nullfarbensatz** (`chatgpt-14-8-d-vier.md` §3.2): Er braucht eine gemeinsame projektive Nullfarbe z* über F₂(z) von Rechtsformen in V_H. **Vermutet:** Er ist bei θ = 2 (H4, und Fall h = 5 in H3a) einschlägig, bei θ = 1 leer.
- **H-Quadrikpreis G3:** benutzt (E4). Er fixiert k_H = 12 für π′ ≥ 4 und öffnet k_H = 11 bei (1,1,1) und (2,1,1).
- **Festigkeitslemma:** siehe H5.

**Ergebnis für den Auftrag (hergeleitet):** Die Zweige mit Schlupf 0 bei 14 (H1 Zeile 2 ist 27 ≤ 28, H2 und H3b sind 24 = 24 bzw. 23 = 23) liegen alle bei θ = 1 mit binärem ℰ. Dort liefert keines der vier 14.7/14.8-Werkzeuge die fehlende Einheit.

## 9. Gescheiterte Ansätze

Sie stehen hier statt unter `versuche/`, weil der Auftrag genau eine Datei verlangt.

- *Geteilte reine Pfade.* Zuerst habe ich zugelassen, dass zwei billige Farben denselben reinen Pfad R ⊗ k gemeinsam benutzen. Damit schienen bei 14 auch Rang-2-Typen in mehreren Farben verträglich. Das ist falsch: Reine Pfade liegen in B = ⊕ B_c und sind einfarbig. `billig.py` prüft die korrigierte Form. Die Rang-2-Zeilen fallen dadurch heraus.
- *Hüllenpreis über Fremdkomponenten.* Ich hatte versucht, die Komponenten der reinen Pfade in den anderen Farben in D_{c′} ∩ A ⊗ K mitzuzählen. Das gibt nichts, weil reine Pfade dort null sind.
- *Lemma S an K als Widerspruch.* f(K) ≤ 3 ist in allen offenen Zeilen erfüllt. Die Gleichheit f(K) = 3 (drei billige Farben) gibt nur einen optimalen 60er.

## 10. Reproduktion

Ordner `opus-14-3-theta/`:

- `bilanz.py`: alle Bilanzen dieses Berichts bei m = 13 (Kontrolle gegen die 13.3-Berichte) und m = 14.
- `billig.py`: Lemma H durch Aufzählung, Klassifikation der billigen Relationen über K = F₂², Kernanteile, alle Typwahlen im Dreieck und am Punktpaar (P, Q).
- `bilanz-referenz.txt`, `billig-referenz.txt`: Referenzausgaben.
- `run.sh`: POSIX, vergleicht mit den Referenzen und endet mit Rückgabewert 0, auch mit PYTHONSAFEPATH=1. Laufzeit etwa 12 s, nur Python-Standardbibliothek.

Die m = 13-Zeilen von `bilanz.py` geben die bekannten Werte wieder: 33/30/28 > 26 bei π′ = 5, β₀ ≥ 5 und β_c ≥ 8 mit 23 > 22 bei (0,0,1), 16 und 22 > 21 bei π′ = 4, ⟨2,2,9⟩: 30 gegen 32. Die Zeilen „neu bei 14“ sind bei 13 nicht einschlägig.

## 11. Gelesen, Offenlegung, Verbrauch

Gelesen: `CLAUDE.md`, der Auftrag, `opus-m14-f2-lage.md` mit Programmen, `chatgpt-gegenlesung-m14-lage.md`, `begleitchat-lesenotiz.md` (Teil zu 13.3 und m = 14), `fable-beweisarchitektur-m13.md`, `chatgpt-straffe-kette-13-3.md` §2, `chatgpt-13-3-pi-drei.md`, `opus-13-3-pi-drei-quotient.md`, `chatgpt-13-3-pi-vier.md` §§2–3, `chatgpt-13-3-pi-eins.md` (Übersicht), `chatgpt-f2-architektur.md` §§1.2, 2.3, `chatgpt-14-8-d-vier.md` und `chatgpt-bueschel-r2.md` (gezielte Abschnitte), `versuche/README.md`, `versuche/V-M1415-moonshot-restprofile.md`. 14.8 habe ich nicht bearbeitet.

Offenlegung: In der Lesenotiz und in Dots Gegenlesung standen Zwischenstände anderer Berichte. Ich habe sie als Eingänge benutzt und oben benannt. Prüfurteile habe ich keine übernommen.

Verbrauch: keine Subagenten, keine Fremdmodell-Anfragen. Zwei Rechenblöcke unter einer Minute (`bilanz.py`, `billig.py`), dazu Kontrollläufe von `run.sh`.

Außerhalb der Stufen, ungeprüft, kein Status.

# 14.8, injektiver Fall j = 1: Typen „linear“ und „voll“ (Hängestelle H2)

Auftragsnummer: `opus-vh-14-8-injektiv` ([Auftrag](auftrag-opus-vh-14-8-injektiv.md)). Lesestand: `main` bei d9e277d (Merge #2219). Programme: [opus-vh-14-8-injektiv/](opus-vh-14-8-injektiv/), Start mit `sh run.sh` (etwa 15 Minuten auf vier Kernen, knapp 30 Minuten Rechenzeit; braucht `cc` und `python3`). Die Programme benutzen das Modell aus [opus-vh-14-8/](opus-vh-14-8/) unverändert.

Kennzeichnung: **[H]** hier hergeleitet, ohne fremde Prüfung. **[N]** nachgerechnet mit einem Programm des Ordners. **[Ü]** übernommen, mit Quelle. **[V]** vermutet. „Alter Bericht“ ist `opus-vh-14-8.md` (nicht gegengelesen). „Dot“ ist `chatgpt-f2-verdrehungspreis.md` mit der Gegenlesung `antigravity-gegenlesung-verdrehungspreis.md` (#2214). R₂(14) ist kein Eingang.

## Ergebnistafel

| Nr. | Aussage | Geltung | Art |
|---|---|---|---|
| E1 | **Normalform t = 2.** Jede Lage mit t = 2 geht durch einen Basiswechsel auf U in den vollen Typ H₁ = s U₁ + U₂, H₂ = s U₂ + U₃ über. Die Lücke aus §4.2 des alten Berichts ist damit geschlossen; H2 besteht genau aus den Typen „linear“ (t = 1) und „voll“ (t = 2). | 14.8, j = 1, Ker κ = 0 | [H] §2 |
| E2 | **Preisformel.** Beschreibt man R blockweise durch Abbildungen f_b: A → V = R* mit Spann F ⊆ Hom(A, V), so ist der OQ-Preis beim vollen Typ dim Aff − dim F, beim linearen Typ dim Aff − dim((V₁ + F) ∩ (V₂ + F)). Aff, V₁, V₂ sind lineare Bedingungen in A und V (§3). Der Preis hängt nur am Spann der Abbildungen und an den bewegten Karten. | beide Typen | [H] Skizze §3; [N] gegen `Model.price` |
| E3 | **Vollständige Durchmusterung.** Alle Relationsräume werden durchlaufen: 14 Bahnen des bewegten Teils R_U beim linearen Typ (eine weitere scheitert an k_H), 815 Bahnen beim vollen Typ (aus 136 164 R_U, deren 35 Ebenen die Paartafel bestehen), jeweils mit allen Unterräumen der konstanten Spalten bis r ≤ n₀. Das sind 843 737 678 bzw. 678 065 330 Lagen. | beide Typen | [N] §4 |
| E4 | **Überlebende.** Eingangstest, Preis ≤ e, k_H = m und Ker κ = 0 bestehen beim linearen Typ 979 Lagen in 226 Bahnen, beim vollen Typ 8 Lagen in 8 Bahnen. Bei e = 0 (a_Ω = 3) bleiben 6 Bahnen des linearen Typs (Preis 0, r = 2), beim vollen Typ keine. Bei e = 1 (a_Ω = 4) bleiben alle 234 Bahnen. Jede Überlebende ist in voller Breite (6 Blöcke, dim W = 14) mit dem Modell des alten Berichts nachgerechnet. | a = 3 und a = 4 | [N] §5 |
| E5 | **Gegenbeispiel zur Vermutung aus §4.5 des alten Berichts.** Der volle Typ fällt nicht vollständig am Eingang, und der lineare Typ hat Überlebende mit Preis 0 und 1, nicht ≥ 5. Die Stichproben waren dichte Zufallsrelationen; die Überlebenden sind dünn besetzt. | 14.8, H2 | [N] §5 |
| E6 | **Gegenmodell.** Linearer Typ, r = 2, Preis 0: ρ₁ = u₁¹ + c₁¹ + c₁², ρ₂ = u₁², ρ₃ = u₂¹ + c₂¹ + c₂³, ρ₄ = u₂³ (obere Zahl: Koordinate in A). Das Modell besteht Eingangstest, OQ bei e = 0 und k_H = m, und es hat Ker κ = 0. Für den vollen Typ steht ein Gegenmodell mit Preis 1 in §5.3. | a = 3 (linear), a = 4 (beide) | [N] §5.3 |
| E7 | **Tripel helfen nicht.** Jede lineare Bedingung aus Teilräumen von R (Einzel-, Paar-, Tripelhüllen) folgt aus dem vollen Eingangstest auf W, weil der Fixpunkttest monoton ist. Die Überlebenden bestehen ihn, also auch jede solche Bedingung. | beide Typen | [H] §4.3 |
| E8 | **Hängestelle H2 bleibt, mit Gegenmodell.** Mit den linearen Mitteln (Eingangsfixpunkt, OQ, k_H, Ker κ, freie Blöcke, Tripelhüllen) ist H2 nicht zu schließen. Ein Ausschluss braucht nichtlineare Information wie bei H1. | 14.8 | [N]/[H] §7 |

**Gesamt.** H2 ist im folgenden Sinn entschieden: Die linearen Tests schließen den injektiven Fall nicht aus. Für beide Typen gibt es Gegenbeispiele zur Vermutung aus §4.5 des alten Berichts, beim linearen Typ sogar bei a_Ω = 3. Die Liste der Überlebenden ist vollständig, soweit die Preisformel (E2) stimmt; die Gegenbeispiele selbst hängen nicht an der Formel, sie sind direkt im Modell des alten Berichts nachgerechnet. 14.8 bleibt bei a_Ω = 3 und a_Ω = 4 offen. Die Abbruchregel greift: Ansätze ohne Fortschritt stehen in `versuche/V-VH148I-opus-vh-14-8-injektiv.md`, das Gegenmodell in E6 und §5.3.

## 1. Rahmen

[Ü] (Alter Bericht §4.1) Bei Ker κ = 0 und j = 1 hat T die Basis G₁, …, G_n, G_+. Die Auswertung X → A^{n+1} ist injektiv, ihr Bild W hat Dimension 14 in F₂¹⁸. Der Relationsraum R = Ann(W) ist vierdimensional, der Outputüberschuss ist e = a − 3 ∈ {0, 1}. Die Blöcke sind: die bewegten Blöcke U_i (zwei beim linearen, drei beim vollen Typ) und n₀ konstante Blöcke (n₀ = 4 bzw. 3). Es gilt R ∩ (A* ⊗ M₀) = 0, also ist die Einschränkung R → R_U auf den bewegten Teil ein Isomorphismus.

[H] **Abbildungsform.** Ich schreibe R blockweise: Für den Block b sei f_b: A → V := R*, a ↦ (ρ_k(a im Block b))_k. Beim linearen Typ heißen die bewegten Abbildungen h₁, h₂, beim vollen h₁, h₂, h₃, die konstanten y₁, …, y_{n₀}. Eine Abbildung ist eine 4 × 3-Matrix über F₂. Umgekehrt liefert jede Familie von Abbildungen, deren Bilder V aufspannen, ein vierdimensionales R. Die Bedingung R ∩ (A* ⊗ M₀) = 0 heißt: Die bewegten Abbildungen spannen zusammen V auf, die Matrix [h₁ | h₂] bzw. [h₁ | h₂ | h₃] hat Rang 4.

[Ü] **Reduktionen** (Dot §4.3, Gegenlesung: trägt):
- Freie konstante Blöcke (y_j = 0) tragen nichts bei. Man rechnet mit den r ≤ n₀ wirksamen konstanten Spalten.
- Basiswechsel unter den konstanten Karten und das Addieren einer konstanten Karte zu einer bewegten Karte ändern die Transporterklasse nicht. In der Abbildungsform heißt das: Nur der Spann S̄ der y_j modulo ⟨h_i⟩ zählt. Er ist ein Unterraum der Dimension r ≤ n₀ im Quotienten Hom(A, V)/⟨h_i⟩ der Dimension 10 bzw. 9.
- [Ü] (Alter Bericht, `injektiv.DUALS`) GL₃ wirkt auf A, GL₄ wirkt auf V (Basiswechsel in R).

[Ü] **Tests** (Dot, Gegenlesung trägt; alter Bericht §1, §4):
- Eingangsfixpunkttest: W_out = {x ∈ W : τ(A ⊗ x) ⊆ P}. Fällt der Fixpunkt unter W, so fällt die Lage.
- OQ-Preis: rank τ(L₀^⊥) modulo P_Y, mit L₀ = [A]_× T. Er muss ≤ e sein.
- k_H = m: hängt nur an R_U (`injektiv.kH_ok`, über GF(2⁸)).
- [H] Ker κ = 0 (Definition des Falls). Ein Kernelement ist Σ_a e_a ⊗ G_a mit G_a ∈ T, für das die Matrix (G₁x, G₂x, G₃x) für jedes x symmetrisch ist (alter Bericht §1). Schreibt man G_a = Σ_b c_{a,b} pr_b, so heißt das: Die drei Kovektoren φ_{aa'}(c) = Σ_b (c_{a,b} e*_{a'} + c_{a',b} e*_a)|_b liegen in R. Das ist eine lineare Bedingung an c; `lage.kappa_kernel_dim` rechnet sie aus. Auf freien Blöcken muss c verschwinden.

## 2. Normalform bei t = 2

[H] Bei t = 2 ist U dreidimensional, und die bewegten Transporter bilden den Kern einer primitiven Polynomnormalen N(s) = (c₁(s), c₂(s), c₃(s)) vom Grad 2. Nach §4.2 des alten Berichts spannen die Koeffizienten den ganzen Raum der Formen vom Grad 2. Also gilt N(s) = C · (1, s, s²)ᵀ mit C ∈ GL₃(F₂). Ein durch C bestimmter Basiswechsel auf U macht daraus N(s) = (1, s, s²). Deren Kern wird von H₁ = s U₁ + U₂ und H₂ = s U₂ + U₃ aufgespannt: (1, s, s²) · (s, 1, 0) = 0 und (1, s, s²) · (0, s, 1) = 0. Der Basiswechsel ist eine andere Koordinatenwahl in T: Der Spann der Hüllelemente bleibt derselbe, die Transporter werden nur in der neuen Basis geschrieben. Die Tests hängen davon nicht ab. Damit ist jede Lage mit t = 2 vom vollen Typ.

## 3. Preisformel

### 3.1 Aussage

[H] Es sei F ⊆ Hom(A, V) der Spann aller Blockabbildungen und F(a) = {f(a) : f ∈ F} ⊆ V für a ≠ 0. Es sei

  Aff = {Funktionen a ↦ φ(a) + c auf A \ 0 : φ ∈ Hom(A, V), c ∈ V, φ(a) + c ∈ F(a) für alle a ≠ 0}.

Für den linearen Typ seien

  V₁ = {a ↦ h₂φ(a) + h₂(c) : φ ∈ End A, c ∈ Ker h₁, h₁ ∘ φ ∈ ⟨h₂, y₁, …, y_r⟩, h₂φ(a) + h₂(c) ∈ F(a) für alle a},

und V₂ ebenso mit vertauschten Rollen von h₁ und h₂. Dann ist

- voller Typ: Preis = dim Aff − dim F,
- linearer Typ: Preis = dim Aff − dim((V₁ + F) ∩ (V₂ + F)).

Hier wird F als Raum von Funktionen auf A \ 0 gelesen (f ↦ (f(a))_a ist injektiv).

### 3.2 Herleitung (Skizze)

[H] Die Schritte:
1. Für jedes Y-Linkspaar reduziert sich die Rechtsbedingung auf a × H(s)ρ(s) = 0. Darum haben (a, 0), (0, a) und (a, a) dieselben Rechten Rt_a, und P_Y = Q ⊕ Q mit Q = Σ_a a ⊗ Rt_a ⊆ (A ⊗ W)².
2. Mit τ(y) = (p_u 0, p_v y, q_u y, q_v 0) folgt: Preis = dim L₀^⊥ − dim(L₀^⊥ ∩ Q₁ ∩ Q₂), wobei Q₁ = {y : (y, 0) ∈ Q} und Q₂ = {y : (0, y) ∈ Q}.
3. L₀^⊥ besteht aus den y ∈ A ⊗ W, deren 3 × 3-Blöcke symmetrisch sind (Kern der blockweisen Antisymmetrisierung).
4. Beim vollen Typ ist Rt_a = W_a × W_a mit reinen Vektoren, also Q₁ = Q₂ = Σ_a a ⊗ W_a. Beim linearen Typ haben die Y-Rechten die Form u = (a ⊗ μ; λ₀ a, z), v = (a ⊗ ν; z + λ a, λ₁ a). Dualisieren nach V gibt Aff (aus L₀^⊥) und F bzw. (V₁ + F) ∩ (V₂ + F) (aus dem Schnitt mit Q₁ ∩ Q₂).

Schritt 4 ist hier nur skizziert. Die Formel trägt deshalb das Zeichen [H] nur für die Schritte 1 bis 3; als Ganzes stützt sie sich auf die Nachrechnung:

[N] Die Formel stimmt mit `Model.price` des alten Berichts überein: bei 60 Zufallslagen in Gegenprobe G4 (C = Formel = `Model.price`), bei allen 857 Einzelbit-Nachbarn der Preis-0- und der vollen Überlebenden mit Preisen von 0 bis 5 (G5) und bei allen 987 Überlebenden (§5.1). In Entwurfsrechnungen, die nicht in `run.sh` stehen, kamen 60 Zufallslagen (Brute-Force-Formel gegen `Model.price`) und 3 000 Zufallslagen (C gegen Python) ohne Abweichung dazu.

[H] Folgerung: Der Preis hängt nur am Spann ⟨h_i, y_j⟩ und an den bewegten Karten. Er ist also invariant unter GL_r und unter y_j ↦ y_j + h_i. Das passt zur Reduktion aus Dot §4.3.

### 3.3 Was der Preis allein nicht leistet

[N] Der Preis ist nicht monoton in den konstanten Spalten; in Entwurfsrechnungen (nicht in `run.sh`) änderte er sich beim Hinzufügen einer Spalte um −2 bis +6. Er ist bei kleinem r oft 0 oder 1. Preis ≤ 1 haben beim linearen Typ 9 526 Lagen, beim vollen 952 (Tafel in `ref/ausgabe.txt`). Der Preis entscheidet H2 also nicht; man braucht den Eingangstest dazu (§4).

## 4. Durchmusterung

### 4.1 Linearer Typ

[N] Die 15 GL₃-Bahnen der vierdimensionalen R_U ⊂ A* ⊗ U = F₂⁶ (alter Bericht, `injektiv.ru_orbits`); eine scheitert an k_H. Für jede der übrigen 14 durchläuft `preis.c` alle Unterräume S̄ der Dimension r ≤ 4 im zehndimensionalen Quotienten Hom(A, V)/⟨h₁, h₂⟩: 1 + 1023 + 174 251 + 6 347 715 + 53 743 987 je Bahn. Zusammen 843 737 678 Lagen.

### 4.2 Voller Typ

[N] Hier sind die R_U ⊂ F₂⁹ zu viele für eine Bahnliste von Hand (3 309 747 Unterräume). Ich filtere zuerst mit der Paartafel des alten Berichts (`injektiv.pair_orbits`, `pair_closure`): Eine Ebene R' ⊆ R muss eine Hülle der Dimension ≤ 4 haben, die A* ⊗ M₀ nur in 0 trifft, für irgendeine Wahl konstanter Spalten. Begründung [Ü] alter Bericht §4.1 (Monotonie der Hülle): Besteht R, so liegt die Hülle jeder Ebene in R. Alle 35 Ebenen von R_U müssen also eine erlaubte Spaltenwahl haben. Das lassen 136 164 von 3 309 747 R_U stehen, in 815 GL₃-Bahnen (der Filter ist GL₃-invariant, das prüft `eingaben.py`). Alle 815 bestehen k_H. Für jede durchläuft `preis.c` alle S̄ der Dimension r ≤ 3 im neundimensionalen Quotienten: 831 982 je Bahn, zusammen 678 065 330 Lagen.

### 4.3 Filterkette

[N] Für jede Lage mit Preis ≤ 1 (dem größten erlaubten e):
1. Eingangsfixpunkttest im reduzierten Modell (r konstante Blöcke);
2. Ker κ;
3. für die Überlebenden alles noch einmal in voller Breite (6 Blöcke, dim W = 14), mit `Model.input_fixpoint`, `Model.price`, `kH_ok` und Ker κ;
4. Bahnen unter GL₄ × GL₃ (Stabilisator der bewegten Karten) und den Verschiebungen y_j ↦ y_j + h_i. Als Invariante dient der Spann ⟨h_i, y_j⟩, minimiert über den Stabilisator.

[N] `auswertung.py` prüft für jede Bahn und jedes r, dass `preis.c` genau [q, r]₂ Unterräume besucht hat (Gaußscher Binomialkoeffizient). Keine Abweichung.

[H] **Zu E7 (Tripel).** Der Fixpunkttest ist monoton: Aus W ⊆ W' folgt P(W) ⊆ P(W') und damit W_out(W) ⊆ W_out(W'). Besteht W, so liegt W im Fixpunkt jedes W' ⊇ W, also liegt die Hülle jedes Teilraums R' ⊆ R in R (Einzel-, Paar-, Tripelhüllen). Jede solche Bedingung folgt also aus dem Test auf W selbst. Der vollständige Test auf W ist hier für jede Lage mit Preis ≤ 1 gerechnet. Eine Tripelbedingung kann deshalb keine weitere Lage ausschließen.

## 5. Ergebnis

### 5.1 Zahlen

[N] Abschnitt „price ≤ 1“ von `ref/ausgabe.txt` (r = Zahl der wirksamen konstanten Spalten):

| Typ | r | Preis | fällt am Eingang | Ker κ ≠ 0 | überlebt |
|---|---|---|---|---|---|
| linear | 0 | 0 / 1 | 10 / 3 | – | 0 |
| linear | 1 | 0 / 1 | 205 / 1 554 | – | 0 |
| linear | 2 | 0 | 174 | – | 6 |
| linear | 2 | 1 | 4 333 | 144 | 156 |
| linear | 3 | 1 | 1 869 | 36 | 732 |
| linear | 4 | 1 | 219 | – | 85 |
| voll | 0, 1, 2 | 1 | 39, 285, 458 | – | 0 |
| voll | 3 | 1 | 162 | – | 8 |

[N] In voller Breite: alle 987 Überlebenden haben dim W = 14, bestehen den Eingangstest, haben `Model.price` gleich dem Preis aus `preis.c`, bestehen k_H und haben Ker κ = 0.

[N] Bahnen der Überlebenden:

| Typ | r | Preis | Bahnen | gilt bei |
|---|---|---|---|---|
| linear | 2 | 0 | 6 | a = 3 und a = 4 |
| linear | 2 | 1 | 27 | a = 4 |
| linear | 3 | 1 | 165 | a = 4 |
| linear | 4 | 1 | 28 | a = 4 |
| voll | 3 | 1 | 8 | a = 4 |

Zusammen 234 Bahnen. Die Stabilisatoren der bewegten Karten haben die Ordnungen 1, 2, 4 und 24. Weitere Symmetrien (etwa ein Tausch U₁ ↔ U₂ mit s ↦ 1/s) habe ich nicht benutzt; die Bahnzahlen sind obere Schranken für die Zahl der Klassen.

### 5.2 Vollständigkeit

Die Liste ist vollständig unter drei Voraussetzungen:
- die Preisformel E2 (sonst könnte `preis.c` eine Lage mit Preis ≤ 1 zu hoch bewerten);
- die Reduktionen aus Dot §4.3 (freie Blöcke, Verschiebungen) und die GL₃-Symmetrie des alten Berichts;
- beim vollen Typ die Paartafel des alten Berichts.

[N] Die Gegenproben G2 und G3 (§6) stützen die zweite Voraussetzung; G4, G5 und die Vergleiche aus §3.2 stützen die erste.

Die Gegenbeispiele (E5, E6) hängen an keiner dieser Voraussetzungen: Sie sind direkt im Modell des alten Berichts gerechnet.

### 5.3 Gegenmodelle

[N] **Linear, Preis 0** (E6). Koordinaten u₁, u₂ (bewegt), c₁, c₂ (konstant), dazu zwei freie konstante Blöcke. Obere Zahl: Koordinate in A = F₂³.

  ρ₁ = u₁¹ + c₁¹ + c₁², ρ₂ = u₁², ρ₃ = u₂¹ + c₂¹ + c₂³, ρ₄ = u₂³.

In Abbildungsform: h₁(e₁) = ε₁, h₁(e₂) = ε₂, h₁(e₃) = 0; h₂(e₁) = ε₃, h₂(e₂) = 0, h₂(e₃) = ε₄; y₁(e₁) = y₁(e₂) = ε₁, y₁(e₃) = 0; y₂(e₁) = y₂(e₃) = ε₃, y₂(e₂) = 0. In voller Breite: dim W = 14, Eingangsfixpunkt W, Preis 0, k_H = m, Ker κ = 0 (`ref/ausgabe.txt`, Abschnitt „counter-models“). Das Modell besteht also alle linearen Tests auch bei a = 3.

[N] **Voll, Preis 1.** Koordinaten u₁, u₂, u₃ (bewegt), c₁, c₂, c₃ (konstant, alle drei wirksam):

  ρ₁ = u₂¹ + c₁¹, ρ₂ = u₁² + u₂², ρ₃ = u₁¹ + u₂³ + u₃² + c₂¹ + c₃², ρ₄ = u₂³ + u₃³.

In voller Breite: dim W = 14, Eingangsfixpunkt W, Preis 1, k_H = m, Ker κ = 0. Es besteht also alle linearen Tests bei a = 4. Die acht Bahnvertreter des vollen Typs stehen in Abbildungsform in `ref/ausgabe.txt`; alle bestehen dieselben Tests.

[V] Beide Modelle sind lokale Quotientenmodelle. Ob sie sich zu einer Brent-Lösung fortsetzen, habe ich nicht untersucht.

## 6. Gegenproben

[N] `gegenproben.py`, Ausgabe `ref/gegenproben.txt`:

- **G1 (verfälschte Transporterbedingung).** Die Überlebenden werden mit falschem Transporter gerechnet: linear mit H = U₁ + s² U₂ (quadratischer Typ), voll mit dem linearen Transporter (dritter bewegter Block als konstant). Linear: Das Urteil kippt bei allen 979 Lagen. Voll: Es kippt bei 2 von 8. Die Tests sehen also den Transporter.
- **G2 (verfälschte Relationen, Vollständigkeit).** Jede Einzelbitänderung der Abbildungen der 6 linearen Preis-0-Lagen und der 8 vollen Lagen (Rang 4 bleibt). Von 281 bzw. 576 Nachbarn bestehen 52 bzw. 48 alle Tests. Jeder dieser Nachbarn wird durch GL₄ × GL₃ auf einen durchmusterten Vertreter gebracht und liegt in einer der 234 Bahnen. Keiner liegt außerhalb.
- **G3 (Symmetrie).** 40 Überlebende und 40 gestörte Lagen, je zweimal zufällig mit GL₄ × GL₃ und Verschiebungen y_j ↦ y_j + h_i transformiert: In allen 160 Fällen bleibt das volle Urteil (dim W, Eingang, Preis, k_H, Ker κ) gleich.
- **G4 (Preis, verfälschter Typ).** 60 Zufallslagen: C-Programm, Python-Formel und `Model.price` stimmen überein. Mit absichtlich falschem Typ (lineare Formel auf vollen Lagen) weicht der Preis bei 5 von 32 Lagen ab.
- **G5 (Preis an der Grenze).** Die 857 Nachbarn aus G2, mit allen Preisen: C-Programm und `Model.price` stimmen bei allen überein (Preise 0: 30, 1: 211, 2: 186, 3: 341, 4: 76, 5: 13). Die Durchmusterung verwirft eine Lage nur bei Preis > 1; hier verwirft sie keine zu Unrecht.

## 7. Hängestelle H2

[H] Mit den linearen Mitteln ist H2 nicht zu schließen. Die 234 Bahnen bestehen:
- den Eingangsfixpunkttest (und damit jede Hüllenbedingung aus Teilräumen von R, E7);
- den OQ-Preis bei e = 1, die 6 linearen Preis-0-Bahnen auch bei e = 0;
- k_H = m und Ker κ = 0;
- in voller Breite, also mit freien Blöcken.

[V] Wie bei H1 (alter Bericht §5.1) braucht ein Ausschluss nichtlineare Information: die Paarung der Ω-Stellen mit ihren linken Paaren und den Brent-Abgleich außerhalb des Quotienten.

[N] Kleinstes Gegenmodell: E6 (linear, r = 2, vier Relationen mit je höchstens drei Termen).

Die Abbruchregel greift hier: Die drei Ansätze ohne Fortschritt (Preis allein, Paarfilter beim linearen Typ, Stichproben) stehen in `versuche/V-VH148I-opus-vh-14-8-injektiv.md`.

## 8. Zu H1

[V] Die Preisformel E2 braucht nur die Struktur der Y-Rechten. Ich vermute, dass sie sich mit einem Zusatzblock für die Kerngerade auf H1 überträgt und die 3 + 29 Bahnen dort in eine vollständige Aufzählung über Abbildungen A → V einbettet. Entscheiden würde auch das H1 nicht, denn das Gegenmodell aus §5.1 des alten Berichts besteht Eingang und Preis bereits.

## 9. Programme und Verbrauch

| Datei | Inhalt |
|---|---|
| `preis.c` | Durchmusterung: alle S̄ bis r ≤ rmax je Zeile, Preis nach E2; Testmodus für einzelne Lagen |
| `preisformel.py` | Preisformel in Python: Brute-Force-Fassung und lineare Fassung |
| `lage.py` | Abbildungsform ↔ Relationen, Eingangstest, Ker κ, k_H, volle Breite (benutzt `../opus-vh-14-8/`) |
| `eingaben.py` | Eingabezeilen: R_U-Bahnen (linear), Paarfilter und GL₃-Bahnen (voll) |
| `auswertung.py` | Filterkette, volle Breite, Bahnen, Gegenmodelle |
| `gegenproben.py` | G1–G5 |
| `run.sh` | alles, Vergleich mit `ref/` (Rückgabecode 0 bei Gleichheit) |
| `ref/` | `eingaben.txt`, `ausgabe.txt`, `ueberlebende.txt` (alle 987 Lagen), `gegenproben.txt` |

Verbrauch: keine Subagenten, keine Fremdmodell-Anfragen. Rechenblöcke: `run.sh` braucht etwa 15 Minuten; der längste einzelne Schritt ist `eingaben.py full` mit etwa 6 Minuten.

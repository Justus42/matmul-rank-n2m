Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung: Frobenius-Schnitt bei ⟨3,3,m⟩ über F_q

Autor: Claude Code (Opus).

| Punkt | Urteil | Begründung in einem Satz | Belegart |
|---|---|---|---|
| 1. Kette D_j | trägt | C₁ ⊆ D₁ ⊆ C₀, (L12) gibt codim ≤ g, und w ↦ fw induziert injektive Abbildungen D_j/D_{j+1} → D_{j−1}/D_j; Nullkoordinaten von f stören nicht. | hergeleitet, (L12) übernommen (#1596) |
| 2. f^q w ∈ J | trägt | f^{q−1}w ∈ C₀, und C₀ ist abgeschlossen unter Multiplikation mit jedem q_x ∈ 𝒜, also f · f^{q−1}w ∈ J. | hergeleitet |
| 3. Frobenius-Identität | trägt | a_p(x)_t^q = α_t(x^{[q]} p^{[q]}) = a_{p′}(x^{[q]})_t braucht nur, dass die Koeffizienten von α_t in F_q liegen; aus u ⊙ b(η′) = f^q ⊙ u ⊙ b(η) folgt die Identität koordinatenweise. | hergeleitet, gerechnet |
| 4. Brent-Schluss | trägt | Brent über F mit A = x p′ und B = Σ τ_j y_jᵀ gibt W(a_{p′}(x) ⊙ b(η)) = x ⊗ p′η ohne η ∈ p′^⊥; x₀^{[q]}, x₁^{[q]} sind unabhängig, also p′η = 0, und {η : pη = p′η = 0} hat Dimension m. | hergeleitet, gerechnet |
| 5. Endrechnung | trägt | 3m ≤ 2s + e + g folgt aus l ≤ m + e; mit s ≤ m + (q−1)g und g ≤ 4e folgt m ≤ (8q−3)e. | hergeleitet, (Bil) übernommen (#1596) |
| 6a. Übertragung auf n, p ≥ 3 | trägt | R(n,p,m) ≥ R(n,p−1,m) + m und die Symmetrie R(n,p,m) = R(p,n,m) geben R(n,p,m) ≥ (n+p)m + ⌈m/(8q−3)⌉. | hergeleitet aus übernommenem Lemma |
| 6b. Oberseite 6 + 24/q | trägt | Mit d = q − 1 und 9 Variablen ist N_q/N_{q−1} = (q+8)/q, also R/m ≤ 3 + 3(q+8)/q = 6 + 24/q; die Auswertung auf F_q⁹ ist in den Graden q − 1 und q injektiv. | hergeleitet, gerechnet |

Keine Lücke in 1–5 gefunden. Damit trägt nach meiner Lesung die Schranke R_{F_q}(⟨3,3,m⟩) ≥ 6m + ⌈m/(8q − 3)⌉ für jede Primzahlpotenz q und jedes m ≥ 1, unter den übernommenen Bausteinen (Bil) und (L12).

**Lesestand.** `main` bei `6424d27` (nach Merge von #1616).

**Gelesen.** `CLAUDE.md`; der Auftrag `auftrag-opus-gegenlesung-frobenius.md`; `chatgpt-333-koerperabstand-frobenius.md` (ganz); `erkundung/fable-333-plus-eins.md` §§0–4; `opus-gegenlesung-koerperabstand-333.md` Kurztabelle und Teil A; `opus-gegenlesung-koerperabstand.md` §§4–5 (für das Eliminationslemma); `erkundung/moonshots/openrouter/astra-steigung-n2m.md` §1 und §6.5 (für die Oberseite); Stellen in `begleitchat-pruefung.md` und `chatgpt-koerperabstand-333-dickson.md`, nur um die Konstante 9/1511 zuzuordnen. `PROTOKOLL.md`, `STATUS.md` und `LOG.md` habe ich nicht gelesen, weil der Auftrag außerhalb der Stufen liegt.

**Verbrauch.** Zwei Python-Programme ohne Fremdbibliotheken, exakt in GF(2¹²), GF(3⁷) und modulo q (Anhang). Laufzeit zusammen etwa 22 Sekunden. Keine Subagenten, keine Fremdmodell-Anfrage. Ins Projektgedächtnis ist nichts eingeblendet worden.

---

## Schreibweise

Ich benutze Fables §1 wörtlich. K = F_q, F = K(z₁, z₂), p = (1, z₁, z₂), T = p^⊥ mit Basis τ_j = e_{j+1} − z_j e₁, U = T ⊗ Y. Für eine Spalte x ∈ F³ und eine beliebige Zeile p̃ ∈ F³ setze ich

a_{p̃}(x)_t = α_t(x p̃), also a(x) = a_p(x).

Für η = Σ_j τ_j ⊗ y_j ∈ F³ ⊗ Y ist b(η)_t = β_t(Σ_j τ_j y_jᵀ), und p̃η := Σ_j (p̃ τ_j) y_j ∈ Y. Für η ∈ U ist pη = 0.

Dots Multiplikator ist f = a(x₁)/u mit u = a(x₀), also koordinatenweise f_t = a(x₁)_t / a(x₀)_t. Das ist wohldefiniert, weil Fable x₀ so wählt, dass u keine Nullkoordinate hat (F ist unendlich, kein L_t(p) ist null). f ist das Element q_{x₁} von 𝒜. Ist x₁ der zweite Basisvektor, so ist f = q₁; Dot verlangt nur „x₀, x₁ unabhängig“, und alles Folgende gilt für jedes solche x₁.

Dots D_j ist nicht Fables D. Ich schreibe 𝔇_j für Dots Kette, um die Verwechslung mit D = ker F₁ ∩ ker F₂ ⊆ U zu vermeiden:

𝔇_j = {w ∈ F^r : f^i ⊙ w ∈ C₀ für 0 ≤ i ≤ j}, also 𝔇₀ = C₀.

Die 𝔇_j sind F-Unterräume, weil w ↦ f ⊙ w linear ist. Es ist s = dim D = dim C₀, denn C₀ = u ⊙ b(D) und w ↦ u ⊙ w, η ↦ b(η) sind injektiv.

---

## 1. Die Kette 𝔇_j

**hergeleitet.**

- **C₁ ⊆ 𝔇₁.** Sei v ∈ C₁. Dann ist v ∈ C₀ (C₁ ⊆ C₀ nach Definition). Weiter liegt f ⊙ v in J (Monom vom Grad 1, f ∈ 𝒜 ist Linearkombination von 1, q₁, q₂) und q_i ⊙ f ⊙ v in J (Grad 2). Also f ⊙ v ∈ C₀ und v ∈ 𝔇₁.
- **𝔇₁ ⊆ C₀** nach Definition. Also dim C₀ − dim 𝔇₁ ≤ dim C₀/C₁ = dim V₂ ≤ g nach (L12).
- **Wohldefiniert.** Ist w ∈ 𝔇_j, so liegt f^i ⊙ (f ⊙ w) = f^{i+1} ⊙ w für i ≤ j − 1 in C₀, also f ⊙ w ∈ 𝔇_{j−1}. Ebenso bildet f den Raum 𝔇_{j+1} in 𝔇_j ab. Die Abbildung 𝔇_j/𝔇_{j+1} → 𝔇_{j−1}/𝔇_j, [w] ↦ [f ⊙ w], ist also wohldefiniert.
- **Injektiv.** Ist w ∈ 𝔇_j und f ⊙ w ∈ 𝔇_j, so ist f^i ⊙ w ∈ C₀ für i ≤ j und f^{i+1} ⊙ w ∈ C₀ für i ≤ j, zusammen für i ≤ j + 1. Also w ∈ 𝔇_{j+1}.
- **Folgerung.** dim 𝔇_j/𝔇_{j+1} ≤ dim 𝔇_{j−1}/𝔇_j ≤ … ≤ dim 𝔇₀/𝔇₁ ≤ g, also dim 𝔇_{q−1} ≥ s − (q−1)g. Für q = 2 ist das nur der erste Schritt.

**Nullkoordinaten von f.** Sie sind erlaubt. f wird nie invertiert, nur multipliziert; alle Schritte sind lineare Algebra über F. Die einzige Division ist die durch u, und u hat keine Nullkoordinate.

**übernommen (Quelle: `opus-gegenlesung-koerperabstand-333.md`, #1596, Punkt A1).** (L12) gilt für jedes e.

**Urteil 1: trägt.**

## 2. f^q w ∈ J

**hergeleitet.** Sei w ∈ 𝔇_{q−1}. Dann ist v := f^{q−1} ⊙ w ∈ C₀ = {v ∈ J : q₁ ⊙ v, q₂ ⊙ v ∈ J}. Weil f = c₀ + c₁q₁ + c₂q₂ mit c_i ∈ F und J ein Unterraum ist, liegt f ⊙ v = f^q ⊙ w in J. Ebenso liegt w selbst in J (C₀ ⊆ J).

Schreibe w = u ⊙ b(η) und f^q ⊙ w = u ⊙ b(η′) mit η, η′ ∈ U. Das geht, weil J = u ⊙ b(U) ist; η und η′ sind eindeutig, weil b injektiv ist ((E2), Fable §1).

Bemerkung: Dot braucht von w nur w ∈ J und f^q ⊙ w ∈ J. Die Kette dient allein dazu, einen großen Raum solcher w zu finden.

**Urteil 2: trägt.**

## 3. Die Frobenius-Identität

**hergeleitet.** Schreibe α_t(Z) = Σ_{i,j} A_t[i,j] Z[i,j] mit A_t ∈ K^{3×3}. Dann ist a_{p̃}(x)_t = Σ_{i,j} A_t[i,j] x_i p̃_j. In Charakteristik ℓ mit q = ℓ^f ist z ↦ z^q ein Ringhomomorphismus von F, und A_t[i,j]^q = A_t[i,j], weil A_t[i,j] ∈ F_q. Also

a_p(x)_t^q = Σ_{i,j} A_t[i,j] x_i^q p_j^q = a_{p′}(x^{[q]})_t mit p′ = p^{[q]} = (1, z₁^q, z₂^q).

Benutzt wird nur, dass die **linken** Koeffizienten in F_q liegen. β_t und C_t gehen nicht ein.

Aus u ⊙ b(η′) = f^q ⊙ u ⊙ b(η) folgt nach Division durch u (keine Nullkoordinate) b(η′) = f^q ⊙ b(η), also koordinatenweise

a(x₀)_t^q · b(η′)_t = a(x₁)_t^q · b(η)_t, das heißt a_{p′}(x₀^{[q]})_t · b(η′)_t = a_{p′}(x₁^{[q]})_t · b(η)_t.

Das ist Dots Gleichung. Zusammenhang der Größen: u = a(x₀) und f = a(x₁)/a(x₀) hängen von p und von x₀, x₁ ab. Der Frobenius-Twist wirkt auf die drei linken Daten x₀, x₁, p, also auf die Werte a(x)_t, und auf nichts anderes. b(η), b(η′) bleiben ungetwistet, η und η′ sind die ursprünglichen rechten Eingaben in p^⊥ ⊗ Y. Das ist die Lesart der Präzisierung im Auftrag, und sie ist die richtige: Ein Twist auch von b(η) würde β_t^q verlangen und die rechte Seite verlassen.

**gerechnet (Programm 1).** Für q = 2, 3, 4 je 2000 Zufallsfälle: A_t zufällig über F_q (für q = 4 im Teilkörper GF(4) ⊂ GF(2¹²)), x und p = (1, z₁, z₂) zufällig in GF(2¹²) bzw. GF(3⁷). Die Identität a_p(x)_t^q = a_{p′}(x^{[q]})_t hält in allen Fällen. In Programm 2 (unten) wird die koordinatenweise Gleichung zusätzlich für tatsächliche Vektoren w, f^q w einer echten Zerlegung bestätigt.

**Urteil 3: trägt.**

## 4. Der Brent-Schluss

**hergeleitet.** Die Zerlegung erfüllt AB = Σ_t α_t(A) β_t(B) C_t als Polynomidentität über K, also für alle A ∈ F^{3×3}, B ∈ F^{3×m}. Setze A = x p̃ für eine beliebige Zeile p̃ und B = Σ_j τ_j y_jᵀ. Dann ist AB = x (p̃B) = x ⊗ Σ_j (p̃τ_j) y_j, also

W(a_{p̃}(x) ⊙ b(η)) = x ⊗ p̃η für jedes η ∈ F³ ⊗ Y und jede Zeile p̃.

Für p̃ = p ist das (E1). Für p̃ = p′ muss η nicht in p′^⊥ ⊗ Y liegen; die rechte Seite ist dann eben nicht null. Das ist der Punkt der Präzisierung: Brent wird zweimal mit demselben Schnitt p′ angewandt, mit den rechten Eingaben η′ bzw. η. W auf beide Seiten der Gleichung aus 3:

x₀^{[q]} ⊗ p′η′ = x₁^{[q]} ⊗ p′η.

**Unabhängigkeit von x₀^{[q]} und x₁^{[q]}.** Die 2×2-Minoren der Matrix (x₀^{[q]} x₁^{[q]}) sind die q-ten Potenzen der Minoren von (x₀ x₁), und nicht alle sind null, weil z ↦ z^q injektiv ist. Also sind x₀^{[q]}, x₁^{[q]} linear unabhängig über F, und aus der Gleichung folgt p′η = 0 und p′η′ = 0.

**Unabhängigkeit von p und p′.** z₁ ist transzendent über K, also z₁^q ≠ z₁, und der Minor aus den ersten beiden Koordinaten ist z₁^q − z₁ ≠ 0.

**Dimension.** Schreibe η als Element von F³ ⊗ Y. pη = 0 und p′η = 0 heißt η ∈ (p^⊥ ∩ p′^⊥) ⊗ Y. Der Schnitt ist eine Gerade in F³ (aufgespannt von p × p′), also hat der Raum die Dimension m. Die Abbildung 𝔇_{q−1} → U, w ↦ η, ist injektiv (w = u ⊙ b(η)) und landet in diesem Raum. Also

s − (q−1)g ≤ dim 𝔇_{q−1} ≤ m.

**gerechnet (Programm 2).** Zwei Zerlegungen von ⟨3,3,m⟩ über F_q, jede mit zufälligen P, Q ∈ GL₃(F_q), R ∈ GL_m(F_q) verschränkt und Brent exakt nachgeprüft:

- Strassen-Blöcke, m = 4, r = 34;
- Astras Produktregel-Konstruktion mit d = 1, m = 9, r = 162 (die Interpolationspunkte liegen in F_q⁹).

Spezialisiert an einem zufälligen Punkt z ∈ E² mit z₁, z₂ ∉ F_q und zufälligem x₀, x₁, x₂. Für die Kette 𝔇_j sind alle Rechnungen vorhanden, aber 𝔇_{q−1} ist in allen Beispielen null (s = 0 bei Strassen, s = 2 und 𝔇₁ = 0 bei der Produktregel). Der Schluss aus 2–4 braucht aber nur w ∈ J mit f^j ⊙ w ∈ J. Darum habe ich zusätzlich Z_j = {η ∈ U : f^j ⊙ u ⊙ b(η) ∈ J} berechnet und geprüft, ob Z_j ⊆ ker p^{[j]}. Je zwei Zufallspunkte:

| q | Zerlegung | j | dim Z_j | dim Z_j ∩ ker p^{[j]} | Kontrolle: dim Z_j ∩ ker p^{[j+1]} |
|---|---|---|---|---|---|
| 2 | Produktregel | 1 | 2 | 2 | 1 |
| 2 | Produktregel | 2 = q | 1 | 1 | 0 |
| 2 | Produktregel | 4 = q² | 1 | 1 | 0 |
| 3 | Produktregel | 3 = q | 1 | 1 | 0 |
| 3 | Produktregel | 9 = q² | 1 | 1 | 0 |
| 4 | Produktregel | 4 = q | 1 | 1 | 0 |
| 2, 3, 4 | Produktregel | übrige j | 0 | 0 | 0 |
| 2, 3, 4 | Strassen | alle | 0 | 0 | 0 |

Bei j = q liegt Z_q in ker p^{[q]}, wie behauptet. Die Kontrollspalte zeigt, dass die Bedingung nicht leer ist: Mit dem falschen Twist p^{[q+1]} fällt der Vektor heraus. Für j = 1 ist die Aussage trivial (p^{[1]} = p, pη = 0 für jedes η ∈ U). Für jedes η ∈ Z_q prüft das Programm außerdem die koordinatenweise Identität aus 3 und beide getwisteten Brent-Gleichungen W(a_{p′}(x^{[q]}) ⊙ b(·)) = x^{[q]} ⊗ p′(·) exakt. Alle Prüfungen halten. Die Beispiele sind klein und weit von optimal (e ≥ 10). Sie belegen die Identitäten, nicht die Größenordnung.

**Urteil 4: trägt.**

## 5. Endrechnung

**hergeleitet.**

- Aus g = 2h − l, h = 2m − s und l ≤ m + e (Fable §1, P ⊆ 𝒦) folgt g ≥ 4m − 2s − m − e, also **3m ≤ 2s + e + g**.
- Mit s ≤ m + (q−1)g aus 4: 3m ≤ 2m + 2(q−1)g + e + g, also **m ≤ e + (2q−1)g**.
- Mit g ≤ 4e aus (Bil) (alle Schlupfgrößen ε₁, ε₂, t₁ sind nichtnegativ): m ≤ e + 4(2q−1)e = **(8q−3)e**.
- e ist ganz, also e ≥ ⌈m/(8q−3)⌉ und r = 6m + e ≥ 6m + ⌈m/(8q−3)⌉. Für m ≥ 1 ist damit auch e ≥ 1; der Fall e ≤ 0 ist durch (Bil) ohnehin ausgeschlossen (e = 0 gibt g = 0 und dann m ≤ 0).
- q = 2: 8q − 3 = 13. Die Zahl 9/1511 für den Dickson-Ansatz stimmt mit `chatgpt-koerperabstand-333-dickson.md` überein (nicht nachgerechnet).

**übernommen (Quelle: #1596, Punkt A1).** (Bil) gilt für jedes e. Weitere Annahmen: keine an m; keine Minimalität der Zerlegung; die Nullterme sind gestrichen (Fable §1). (MAC2), (AS) und (K) werden nicht benutzt.

**gerechnet (Programm 2).** In allen Beispielen gilt g ≤ 4e und dim C₀ − dim C₁ ≤ g; die Quotientendimensionen der 𝔇-Kette fallen.

**Urteil 5: trägt.**

## 6. Kurz: Übertragung und Oberseite

**6a. hergeleitet aus übernommenem Lemma.** Übernommen (Quelle: `chatgpt-literaturwache-konstruktion.md` §4.2, gegengelesen in `opus-gegenlesung-koerperabstand.md` §4): R(n,p,m) ≥ R(n,p−1,m) + m, über jedem Körper. Die Symmetrie R(n,p,m) = R(p,n,m) gilt über jedem Körper (Transposition gibt ⟨n,p,m⟩ ~ ⟨m,p,n⟩, zyklische Vertauschung über die Spurform; ⟨p,n,m⟩ ist die Transposition von ⟨m,n,p⟩, und das ist eine zyklische Vertauschung von ⟨n,p,m⟩). Damit für n, p ≥ 3:

R(n,p,m) ≥ R(n,3,m) + (p−3)m = R(3,n,m) + (p−3)m ≥ R(3,3,m) + (n+p−6)m ≥ (n+p)m + ⌈m/(8q−3)⌉.

Die Aufrundung bleibt erhalten, weil die Zusatzterme ganz sind. Der Zuschlag ist ⌈m/(8q−3)⌉ über der Grundsteigung n + p, unabhängig von n und p. Bei innerer Dimension zwei (p = 2) erreicht die Elimination ⟨3,3,m⟩ nicht, Dots Satz dazu ist richtig. **Trägt.**

**6b. hergeleitet.** Astras §1 mit p = 3 (A ∈ F^{3×3}, B ↔ (f₀, f₁, f₂) ∈ P_d³, 9 Variablen X_{ik}) gibt (AB)_i = D_i(af) − aD_i(f) mit 3 Produkten in P_{d+1} und 3 in P_d, also R ≤ 3N_{d+1} + 3N_d mit N_d = C(d+8, 8), sobald die Auswertung auf P_{d+1} und P_d an Punkten aus F_q⁹ bijektiv gemacht werden kann. Die Identität (1) ist exakt in jeder Charakteristik.

- Die Auswertung einer Form vom Grad e auf ganz F_q⁹ ist injektiv, wenn die Reduktion X_i^q ↦ X_i die Monome vom Grad e injektiv auf reduzierte Monome (alle Exponenten ≤ q − 1) abbildet; reduzierte Polynome verschwinden auf F_q⁹ nur, wenn sie null sind. Für e ≤ q − 1 ist nichts zu reduzieren. Für e = q werden nur die Monome X_i^q reduziert, zu X_i, und X_i hat den Grad 1 < q, kollidiert also mit keinem unreduzierten Monom vom Grad q und mit keinem anderen X_j. Dots Begründung stimmt. Für e = q + 1 kollidieren X_i^q X_j und X_i X_j^q, dort ist Schluss.
- Mit d = q − 1 ist m = N_{q−1} und N_q/N_{q−1} = (q+8)/q, also R/m ≤ 3 + 3(q+8)/q = **6 + 24/q**. Weil R(⟨3,3,m⟩) subadditiv in m ist (Spaltenblöcke), ist die Grenzsteigung das Infimum der Quotienten und höchstens 6 + 24/q.
- Mit 1/(8q−3) unten und 24/q oben ist der Zuschlag Θ(1/q). Für q ≤ 8 ist die Oberseite 6 + 24/q ≥ 9 schwächer als die triviale 9; an der Größenordnung ändert das nichts.

**gerechnet.** Programm 2 baut die Konstruktion für d = 1 über F₂, F₃ und F₄ und prüft Brent exakt; bei q = 2 ist das genau d = q − 1, und r/m = 162/9 = 18 = 6 + 24/2. Programm 3 bestimmt den Rang der Auswertung auf dem vollen Gitter: voller Rang für alle Grade e ≤ q, Rangabfall bei e = q + 1 (q = 2 mit 9 und 6 Variablen, q = 3 mit 5, q = 5 mit 3 Variablen). **Trägt.**

**offen.** Die Konstante: Zwischen 1/(8q−3) und 24/q liegt der Faktor 24(8q−3)/q, also 156 bei q = 2 und gegen 192 für großes q. Ob 𝔇_{q−1} wirklich so groß werden kann, wie die Abschätzung erlaubt, habe ich nicht untersucht. Die Wahl von f (eine Richtung) gegenüber der vollen Kette mit (MAC2) ist nicht verglichen.

---

## Anhang: Programme

Programm 1 ist `program1` in `frob.py`. Programm 2 sind `program2` (Kette 𝔇_j), `program3` (Produktregel-Zerlegung) und `program4` (die Z_j-Tabelle) in `frob.py`. Programm 3 ist `grid.py`. Aufruf: `python3 frob.py` (etwa 22 Sekunden) und `python3 grid.py` (Programm 3; unter einer Sekunde). Python 3.13, nur Standardbibliothek.

### frob.py

```python
#!/usr/bin/env python3
"""Checks for the Frobenius cut on <3,3,m> over F_q (q = 2, 3, 4).

Program 1: the coordinatewise identity a_p(x)_t^q = a_{p^[q]}(x^[q])_t for
random alpha_t over F_q and random x, p in an extension field E.

Program 2: an actual decomposition of <3,3,m> over F_q (Strassen blocks,
sandwiched by random GL over F_q, Brent checked exactly), specialised at a
random point z of E (z not in F_q).  Computes J, C_0, C_1, g, the chain D_j
for f = a(x_1)/a(x_0), and checks: C_1 in D_1, the quotient dimensions are
non-increasing, dim D_{q-1} >= s - (q-1)g, f^q w in J, the Frobenius identity
for w and f^q w, the Brent consequence, and p' eta = 0 on D_{q-1}.
Program 3 (program3): the product-rule decomposition over F_q. Program 4
(program4): Z_j = {eta : f^j u b(eta) in J} and the check Z_q in ker p^[q].
Exact arithmetic in GF(p^k) via log/exp tables.
"""
import random, itertools, sys


class GF:
    def __init__(self, p, k):
        self.p, self.k, self.n = p, k, p ** k
        self.digits = [tuple((a // p ** i) % p for i in range(k)) for a in range(self.n)]
        # find a primitive polynomial by brute force
        for cand in itertools.product(range(p), repeat=k):
            if cand[0] == 0:
                continue
            exp = [0] * (self.n - 1)
            cur = [1] + [0] * (k - 1)
            ok = True
            seen = set()
            for i in range(self.n - 1):
                v = self.enc(cur)
                if v in seen:
                    ok = False
                    break
                seen.add(v)
                exp[i] = v
                # multiply by X modulo X^k - sum cand_i X^i  (X^k = sum cand_i X^i)
                top = cur[-1]
                cur = [0] + cur[:-1]
                cur = [(c + top * cand[i]) % p for i, c in enumerate(cur)]
            if ok and len(seen) == self.n - 1:
                self.exp = exp + exp
                self.log = [None] * self.n
                for i, v in enumerate(exp):
                    self.log[v] = i
                return
        raise RuntimeError('no primitive polynomial')

    def enc(self, d):
        return sum(c * self.p ** i for i, c in enumerate(d))

    def add(self, a, b):
        if self.p == 2:
            return a ^ b
        da, db = self.digits[a], self.digits[b]
        return self.enc([(x + y) % self.p for x, y in zip(da, db)])

    def neg(self, a):
        if self.p == 2:
            return a
        return self.enc([(-x) % self.p for x in self.digits[a]])

    def sub(self, a, b):
        return self.add(a, self.neg(b))

    def mul(self, a, b):
        if a == 0 or b == 0:
            return 0
        return self.exp[self.log[a] + self.log[b]]

    def inv(self, a):
        assert a != 0
        return self.exp[(self.n - 1 - self.log[a]) % (self.n - 1)]

    def pw(self, a, e):
        if a == 0:
            return 0 if e > 0 else 1
        return self.exp[(self.log[a] * e) % (self.n - 1)]

    def subfield(self, q):
        """elements of GF(q) inside self (q | ... must divide)."""
        assert (self.n - 1) % (q - 1) == 0
        step = (self.n - 1) // (q - 1)
        return [0] + [self.exp[i * step] for i in range(q - 1)]

    def fromint(self, c):
        """integer c (in Z) as element of the prime field"""
        return c % self.p


# ---------------- linear algebra over E ----------------

def rref(E, rows, ncols):
    rows = [list(r) for r in rows]
    piv = []
    rk = 0
    for c in range(ncols):
        pr = next((i for i in range(rk, len(rows)) if rows[i][c]), None)
        if pr is None:
            continue
        rows[rk], rows[pr] = rows[pr], rows[rk]
        iv = E.inv(rows[rk][c])
        rows[rk] = [E.mul(iv, x) for x in rows[rk]]
        for i in range(len(rows)):
            if i != rk and rows[i][c]:
                f = rows[i][c]
                rows[i] = [E.sub(x, E.mul(f, y)) for x, y in zip(rows[i], rows[rk])]
        piv.append(c)
        rk += 1
    return rows[:rk], piv


def rank(E, rows, ncols):
    return len(rref(E, rows, ncols)[0]) if rows else 0


def nullspace(E, rows, ncols):
    """basis of {v : rows . v = 0}"""
    if not rows:
        return [[1 if i == j else 0 for j in range(ncols)] for i in range(ncols)]
    R, piv = rref(E, rows, ncols)
    free = [c for c in range(ncols) if c not in piv]
    basis = []
    for fc in free:
        v = [0] * ncols
        v[fc] = 1
        for r, pc in zip(R, piv):
            v[pc] = E.neg(r[fc])
        basis.append(v)
    return basis


def matvec(E, M, v):  # M as list of rows
    out = []
    for row in M:
        s = 0
        for a, b in zip(row, v):
            if a and b:
                s = E.add(s, E.mul(a, b))
        out.append(s)
    return out


def transpose(M):
    return [list(c) for c in zip(*M)]


def matmul(E, A, B):
    Bt = transpose(B)
    return [[matvec(E, [r], c)[0] for c in Bt] for r in A]


def inverse(E, M):
    n = len(M)
    aug = [list(M[i]) + [1 if i == j else 0 for j in range(n)] for i in range(n)]
    R, piv = rref(E, aug, 2 * n)
    assert piv == list(range(n)), 'singular'
    return [r[n:] for r in R]


# ---------------- program 1 ----------------

def program1(E, q, trials=2000):
    K = E.subfield(q)
    for _ in range(trials):
        al = [[random.choice(K) for _ in range(3)] for _ in range(3)]
        x = [random.randrange(E.n) for _ in range(3)]
        p = [1, random.randrange(E.n), random.randrange(E.n)]
        lhs = 0
        for i in range(3):
            for j in range(3):
                lhs = E.add(lhs, E.mul(al[i][j], E.mul(x[i], p[j])))
        lhs = E.pw(lhs, q)
        rhs = 0
        for i in range(3):
            for j in range(3):
                rhs = E.add(rhs, E.mul(al[i][j], E.mul(E.pw(x[i], q), E.pw(p[j], q))))
        assert lhs == rhs
    return trials


# ---------------- decompositions ----------------

def strassen_333(E, m):
    """<3,3,m> over the prime field, m even; terms (alpha 3x3, beta 3xm, C 3xm)."""
    one, mo = 1, E.fromint(-1)
    terms = []

    def z(r, c):
        return [[0] * c for _ in range(r)]
    S = [  # (A coeffs on (i,j) in 2x2, B coeffs on (j,k), C coeffs on (i,k))
        ({(0, 0): one, (1, 1): one}, {(0, 0): one, (1, 1): one}, {(0, 0): one, (1, 1): one}),
        ({(1, 0): one, (1, 1): one}, {(0, 0): one}, {(1, 0): one, (1, 1): mo}),
        ({(0, 0): one}, {(0, 1): one, (1, 1): mo}, {(0, 1): one, (1, 1): one}),
        ({(1, 1): one}, {(1, 0): one, (0, 0): mo}, {(0, 0): one, (1, 0): one}),
        ({(0, 0): one, (0, 1): one}, {(1, 1): one}, {(0, 0): mo, (0, 1): one}),
        ({(1, 0): one, (0, 0): mo}, {(0, 0): one, (0, 1): one}, {(1, 1): one}),
        ({(0, 1): one, (1, 1): mo}, {(1, 0): one, (1, 1): one}, {(0, 0): one}),
    ]
    for c0 in range(0, m, 2):
        for a, b, c in S:
            al, be, C = z(3, 3), z(3, m), z(3, m)
            for (i, j), v in a.items():
                al[i][j] = v
            for (j, k), v in b.items():
                be[j][c0 + k] = v
            for (i, k), v in c.items():
                C[i][c0 + k] = v
            terms.append((al, be, C))
        for i in range(3):
            for j in range(3):
                for k in (c0, c0 + 1):
                    if i < 2 and j < 2:
                        continue
                    al, be, C = z(3, 3), z(3, m), z(3, m)
                    al[i][j] = 1
                    be[j][k] = 1
                    C[i][k] = 1
                    terms.append((al, be, C))
    return terms


def brent_ok(E, terms, m):
    for i, j, j2, k, i2, k2 in itertools.product(range(3), range(3), range(3), range(m), range(3), range(m)):
        s = 0
        for al, be, C in terms:
            if al[i][j] and be[j2][k] and C[i2][k2]:
                s = E.add(s, E.mul(al[i][j], E.mul(be[j2][k], C[i2][k2])))
        want = 1 if (j == j2 and i == i2 and k == k2) else 0
        if s != want:
            return False
    return True


def rand_gl(E, K, n):
    while True:
        M = [[random.choice(K) for _ in range(n)] for _ in range(n)]
        if rank(E, M, n) == n:
            return M


def sandwich(E, K, terms, m):
    P, Q, R = rand_gl(E, K, 3), rand_gl(E, K, 3), rand_gl(E, K, m)
    Pi, Qi, Ri = inverse(E, P), inverse(E, Q), inverse(E, R)
    out = []
    for al, be, C in terms:
        al2 = matmul(E, matmul(E, transpose(P), al), transpose(Q))
        be2 = matmul(E, matmul(E, transpose(Qi), be), transpose(R))
        C2 = matmul(E, matmul(E, Pi, C), Ri)
        out.append((al2, be2, C2))
    return out


# ---------------- program 2 ----------------

def program2(E, q, m, seed, base=None):
    random.seed(seed)
    K = E.subfield(q)
    terms = sandwich(E, K, base if base is not None else strassen_333(E, m), m)
    assert brent_ok(E, terms, m)
    r = len(terms)
    e = r - 6 * m
    Kset = set(K)
    while True:
        z1, z2 = random.randrange(E.n), random.randrange(E.n)
        if z1 not in Kset and z2 not in Kset:
            break
    p = [1, z1, z2]
    pq = [E.pw(c, q) for c in p]
    tau = [[E.neg(z1), 1, 0], [E.neg(z2), 0, 1]]
    X = rand_gl(E, list(range(E.n)), 3)
    x = [[X[i][c] for i in range(3)] for c in range(3)]   # columns x_0, x_1, x_2

    def a(xv, pv):
        return [sum_E(E, [E.mul(al[i][j], E.mul(xv[i], pv[j])) for i in range(3) for j in range(3)]) for al, _, _ in terms]

    def bvec(eta):  # eta = (y1, y2) as flat list length 2m
        out = []
        for _, be, _ in terms:
            s = 0
            for jj in range(2):
                for row in range(3):
                    if tau[jj][row] == 0:
                        continue
                    for k in range(m):
                        y = eta[jj * m + k]
                        if y and be[row][k]:
                            s = E.add(s, E.mul(be[row][k], E.mul(tau[jj][row], y)))
            out.append(s)
        return out

    def W(vec):  # 3 x m matrix flat
        out = [0] * (3 * m)
        for c, (_, _, C) in zip(vec, terms):
            if c == 0:
                continue
            for i in range(3):
                for k in range(m):
                    if C[i][k]:
                        out[i * m + k] = E.add(out[i * m + k], E.mul(c, C[i][k]))
        return out

    u = a(x[0], p)
    if any(c == 0 for c in u):
        return None
    ui = [E.inv(c) for c in u]
    qx = [[E.mul(c, d) for c, d in zip(a(x[i], p), ui)] for i in range(3)]
    unit = [[1 if j == i else 0 for j in range(2 * m)] for i in range(2 * m)]
    Bcols = [bvec(ev) for ev in unit]
    N = transpose([[E.mul(uu, bb) for uu, bb in zip(u, col)] for col in Bcols])  # r x 2m
    assert rank(E, transpose(N), r) == 2 * m, 'b not injective at this point'
    Lnull = nullspace(E, transpose(N), r)  # rows lambda with lambda . (col of N) = 0 -> left null of N

    def inJcond(mult_list):
        """rows (in eta-coords) of conditions: for each multiplier vector g, g*N eta in J"""
        rows = []
        for g in mult_list:
            G = [[E.mul(g[t], N[t][c]) for c in range(2 * m)] for t in range(r)]
            for lam in Lnull:
                rows.append([sum_E(E, [E.mul(lam[t], G[t][c]) for t in range(r)]) for c in range(2 * m)])
        return rows

    def mono(al, be_):
        return [E.mul(E.pw(c1, al), E.pw(c2, be_)) for c1, c2 in zip(qx[1], qx[2])]
    D0 = nullspace(E, inJcond([mono(1, 0), mono(0, 1)]), 2 * m)
    s = len(D0)
    C1 = nullspace(E, inJcond([mono(1, 0), mono(0, 1), mono(2, 0), mono(1, 1), mono(0, 2)]), 2 * m)
    Pspan = [list(col) for col in transpose(N)]
    for i in (1, 2):
        Pspan += [[E.mul(qx[i][t], N[t][c]) for t in range(r)] for c in range(2 * m)]
    l = rank(E, Pspan, r) - 2 * m
    h = 2 * m - s
    g = 2 * h - l
    # C_0 as subspace of F^r and its left null
    C0vecs = [matvec(E, N, d) for d in D0]
    C0null = nullspace(E, C0vecs, r) if C0vecs else [[1 if i == j else 0 for j in range(r)] for i in range(r)]
    f = qx[1]
    # D_j in eta coordinates: f^i N eta in C_0 for i <= j
    Dims = []
    conds = []
    Dbases = []
    for j in range(q):
        fj = [E.pw(c, j) for c in f]
        G = [[E.mul(fj[t], N[t][c]) for c in range(2 * m)] for t in range(r)]
        for lam in C0null:
            conds.append([sum_E(E, [E.mul(lam[t], G[t][c]) for t in range(r)]) for c in range(2 * m)])
        Dj = nullspace(E, conds, 2 * m)
        Dims.append(len(Dj))
        Dbases.append(Dj)
    assert Dims[0] == s
    # C_1 in D_1
    if q >= 2:
        assert rank(E, Dbases[1] + C1, 2 * m) == len(Dbases[1])
    quot = [Dims[j] - Dims[j + 1] for j in range(q - 1)]
    assert all(quot[j + 1] <= quot[j] for j in range(len(quot) - 1)), quot
    assert s - len(C1) <= g, (s, len(C1), g)
    assert Dims[q - 1] >= s - (q - 1) * g
    # Frobenius and Brent for each basis vector of D_{q-1}
    fq = [E.pw(c, q) for c in f]
    Nt = transpose(N)
    checked = 0
    for eta in Dbases[q - 1]:
        w = matvec(E, N, eta)
        fw = [E.mul(c, d) for c, d in zip(fq, w)]
        # solve N eta' = fw
        sol = solve(E, N, fw)
        assert sol is not None, 'f^q w not in J'
        eta2 = sol
        b1, b2 = bvec(eta), bvec(eta2)
        ap0 = a([E.pw(c, q) for c in x[0]], pq)
        ap1 = a([E.pw(c, q) for c in x[1]], pq)
        for t in range(r):
            assert E.mul(ap0[t], b2[t]) == E.mul(ap1[t], b1[t])
        # Brent: W(a_{p'}(x) . b(eta)) = x (x) p' eta
        for xv, eb, bb in ((x[0], eta2, b2), (x[1], eta, b1)):
            xq = [E.pw(c, q) for c in xv]
            lhs = W([E.mul(c, d) for c, d in zip(a(xq, pq), bb)])
            peta = [E.add(E.mul(dot(E, pq, tau[0]), eb[k]), E.mul(dot(E, pq, tau[1]), eb[m + k])) for k in range(m)]
            rhs = [E.mul(xq[i], peta[k]) for i in range(3) for k in range(m)]
            assert lhs == rhs
        peta = [E.add(E.mul(dot(E, pq, tau[0]), eta[k]), E.mul(dot(E, pq, tau[1]), eta[m + k])) for k in range(m)]
        assert all(c == 0 for c in peta), 'p\' eta != 0'
        checked += 1
    assert Dims[q - 1] <= m
    return dict(q=q, m=m, r=r, e=e, l=l, s=s, h=h, g=g, dimC1=len(C1), D=Dims, bound=s - (q - 1) * g, checked=checked,
                g_le_4e=g <= 4 * e)


def dot(E, a, b):
    return sum_E(E, [E.mul(x, y) for x, y in zip(a, b)])


def sum_E(E, xs):
    s = 0
    for v in xs:
        if v:
            s = E.add(s, v)
    return s


def solve(E, N, rhs):
    r, n = len(N), len(N[0])
    aug = [list(N[t]) + [rhs[t]] for t in range(r)]
    R, piv = rref(E, aug, n + 1)
    if n in piv:
        return None
    sol = [0] * n
    for row, pc in zip(R, piv):
        sol[pc] = row[n]
    return sol


# ---------------- product-rule decomposition over F_q (Astra §1, n = p = 3) ----------------

def monos(nv, deg):
    if nv == 1:
        return [(deg,)]
    return [(i,) + rest for i in range(deg, -1, -1) for rest in monos(nv - 1, deg - i)]


def ev_mono(E, pt, mono):
    v = 1
    for c, ex in zip(pt, mono):
        v = E.mul(v, E.pw(c, ex))
    return v


def interp_points(E, K, deg, nv=9):
    """greedy choice of points of K^nv such that evaluation on P_deg is bijective"""
    ms = monos(nv, deg)
    pts, rows = [], []
    allpts = list(itertools.product(K, repeat=nv))
    random.shuffle(allpts)
    for pt in allpts:
        row = [ev_mono(E, pt, mo) for mo in ms]
        if rank(E, rows + [row], len(ms)) == len(rows) + 1:
            pts.append(pt)
            rows.append(row)
            if len(rows) == len(ms):
                break
    assert len(rows) == len(ms), ('evaluation not injective in degree', deg)
    Vi = inverse(E, rows)   # Vi[mono_index][j] = coeff of mono in Lagrange L_j
    return pts, ms, Vi


def product_rule_333(E, K, d):
    nv = 9   # variables X_{ik}, index 3*i+k
    md = monos(nv, d)
    m = len(md)
    idx_d = {mo: c for c, mo in enumerate(md)}
    terms = []
    Q, m1, V1 = interp_points(E, K, d + 1)
    for j, pt in enumerate(Q):
        al = [[pt[3 * i + k] for k in range(3)] for i in range(3)]
        for k in range(3):
            be = [[0] * m for _ in range(3)]
            for c, mo in enumerate(md):
                be[k][c] = ev_mono(E, pt, mo)
            C = [[0] * m for _ in range(3)]
            # D_i(g) = sum_k d/dX_{ik} g_k ; g_k gets L_j
            for mi, mo in enumerate(m1):
                coef = V1[mi][j]
                if coef == 0:
                    continue
                for i in range(3):
                    v = 3 * i + k
                    if mo[v] == 0:
                        continue
                    der = list(mo); der[v] -= 1
                    fac = E.mul(coef, E.fromint(mo[v]))
                    if fac:
                        cc = idx_d[tuple(der)]
                        C[i][cc] = E.add(C[i][cc], fac)
            terms.append((al, be, C))
    if d >= 1:
        R, m0, V0 = interp_points(E, K, d)
        for j, pt in enumerate(R):
            al = [[pt[3 * i + k] for k in range(3)] for i in range(3)]
            for i in range(3):
                # beta = D_i(f)(pt) = sum_k (d/dX_{ik} f_k)(pt)
                be = [[0] * m for _ in range(3)]
                for k in range(3):
                    v = 3 * i + k
                    for c, mo in enumerate(md):
                        if mo[v] == 0:
                            continue
                        der = list(mo); der[v] -= 1
                        be[k][c] = E.add(be[k][c], E.mul(E.fromint(mo[v]), ev_mono(E, pt, der)))
                C = [[0] * m for _ in range(3)]
                for mi, mo in enumerate(m0):
                    C[i][idx_d[mo]] = E.neg(V0[mi][j])
                terms.append((al, be, C))
    terms = [t for t in terms if any(any(r) for r in t[0]) and any(any(r) for r in t[1]) and any(any(r) for r in t[2])]
    return terms, m


def program3(E, q, d, seed):
    random.seed(seed)
    K = E.subfield(q)
    terms, m = product_rule_333(E, K, d)
    assert brent_ok(E, terms, m), 'Brent fails'
    return terms, m


def program4(E, q, terms, m, seed, exps):
    """Z_j = {eta : f^j u b(eta) in J}; report dim Z_j and dim of {eta in Z_j : p^[j] eta = 0}
    (p^[j] = coordinatewise j-th power of p).  Dot's step says: for j = q, Z_q lies in ker p^[q]."""
    random.seed(seed)
    K = E.subfield(q)
    terms = sandwich(E, K, terms, m)
    assert brent_ok(E, terms, m)
    r = len(terms)
    Kset = set(K)
    while True:
        z1, z2 = random.randrange(E.n), random.randrange(E.n)
        if z1 not in Kset and z2 not in Kset:
            break
    p = [1, z1, z2]
    tau = [[E.neg(z1), 1, 0], [E.neg(z2), 0, 1]]
    X = rand_gl(E, list(range(E.n)), 3)
    x = [[X[i][c] for i in range(3)] for c in range(3)]

    def a(xv):
        return [sum_E(E, [E.mul(al[i][j], E.mul(xv[i], p[j])) for i in range(3) for j in range(3)]) for al, _, _ in terms]
    u = a(x[0])
    if any(c == 0 for c in u):
        return None
    f = [E.mul(c, E.inv(d)) for c, d in zip(a(x[1]), u)]
    cols = []
    for jj in range(2):
        for k in range(m):
            col = []
            for (_, be, _), uu in zip(terms, u):
                s = sum_E(E, [E.mul(be[row][k], tau[jj][row]) for row in range(3) if be[row][k] and tau[jj][row]])
                col.append(E.mul(uu, s))
            cols.append(col)
    N = transpose(cols)
    assert rank(E, cols, r) == 2 * m
    Lnull = nullspace(E, cols, r)
    out = {}
    for j in exps:
        fj = [E.pw(c, j) for c in f]
        rows = [[sum_E(E, [E.mul(lam[t], E.mul(fj[t], N[t][c])) for t in range(r)]) for c in range(2 * m)] for lam in Lnull]
        Z = nullspace(E, rows, 2 * m)
        dimZ = len(Z)
        if j == q:
            # coordinatewise Frobenius identity and the twisted Brent identity on Z_q
            pq = [E.pw(c, q) for c in p]
            xq0, xq1 = [E.pw(c, q) for c in x[0]], [E.pw(c, q) for c in x[1]]
            def ap(xv):
                return [sum_E(E, [E.mul(al[i][jj], E.mul(xv[i], pq[jj])) for i in range(3) for jj in range(3)]) for al, _, _ in terms]
            A0, A1 = ap(xq0), ap(xq1)
            for eta in Z:
                w = matvec(E, N, eta)
                eta2 = solve(E, N, [E.mul(c, d) for c, d in zip(fj, w)])
                assert eta2 is not None
                ui = [E.inv(c) for c in u]
                b1 = [E.mul(c, d) for c, d in zip(w, ui)]
                b2 = [E.mul(c, d) for c, d in zip(matvec(E, N, eta2), ui)]
                for t in range(r):
                    assert E.mul(A0[t], b2[t]) == E.mul(A1[t], b1[t])
                    assert E.mul(E.pw(u[t], q), b2[t]) == E.mul(E.pw(E.mul(f[t], u[t]), q), b1[t])
                for Ax, xq, ee, bb in ((A0, xq0, eta2, b2), (A1, xq1, eta, b1)):
                    lhs = [0] * (3 * m)
                    for c, (_, _, C) in zip([E.mul(g1, g2) for g1, g2 in zip(Ax, bb)], terms):
                        if c:
                            for i in range(3):
                                for k in range(m):
                                    if C[i][k]:
                                        lhs[i * m + k] = E.add(lhs[i * m + k], E.mul(c, C[i][k]))
                    pe = [E.add(E.mul(dot(E, pq, tau[0]), ee[k]), E.mul(dot(E, pq, tau[1]), ee[m + k])) for k in range(m)]
                    assert lhs == [E.mul(xq[i], pe[k]) for i in range(3) for k in range(m)]
        res = [dimZ]
        for jj in (j, j + 1):   # j + 1 is a control: there the twist is wrong
            pj = [E.pw(c, jj) for c in p]
            coef = [dot(E, pj, tau[0]), dot(E, pj, tau[1])]
            cond = [[coef[0] if c == k else 0 for c in range(m)] + [coef[1] if c == k else 0 for c in range(m)] for k in range(m)]
            # dimension of Z intersect ker p^[jj]
            res.append(dimZ - rank(E, [matvec(E, cond, v) for v in Z], m) if Z else 0)
        out[j] = tuple(res)
    return out


if __name__ == '__main__':
    fields = {2: GF(2, 12), 3: GF(3, 7), 4: GF(2, 12)}
    random.seed(1)
    for q, E in fields.items():
        print('program 1, q =', q, ':', program1(E, q), 'random identities hold')
    exps = {2: [1, 2, 3, 4], 3: [2, 3, 4, 9], 4: [2, 3, 4, 8]}
    for q, E in fields.items():
        cases = (('strassen', (strassen_333(E, 4), 4)), ('product rule d=1', program3(E, q, 1, 5)))
        for name, (terms, m) in cases:
            for seed in range(2):
                res, sd = None, seed
                while res is None:
                    res = program2(E, q, m, 1000 + sd, base=terms); sd += 11
                print('program 2,', name, res)
                res, sd = None, seed
                while res is None:
                    res = program4(E, q, terms, m, 2000 + sd, exps[q]); sd += 13
                print('program 4,', name, 'q =', q, 'r =', len(terms), 'm =', m,
                      'j: (dim Z_j, dim Z_j cap ker p^[j], control dim Z_j cap ker p^[j+1])', res)
```

### grid.py

```python
#!/usr/bin/env python3
"""Evaluation of homogeneous forms of degree e in k variables on the full grid F_q^k:
injective for e <= q, not injective for e = q + 1 (control).  q prime here."""
import itertools

def monos(nv, deg):
    if nv == 1:
        return [(deg,)]
    return [(i,) + rest for i in range(deg, -1, -1) for rest in monos(nv - 1, deg - i)]

def rank_mod(rows, p):
    rows = [r[:] for r in rows]; rk = 0; ncols = len(rows[0])
    for c in range(ncols):
        pr = next((i for i in range(rk, len(rows)) if rows[i][c] % p), None)
        if pr is None: continue
        rows[rk], rows[pr] = rows[pr], rows[rk]
        iv = pow(rows[rk][c], p - 2, p)
        rows[rk] = [x * iv % p for x in rows[rk]]
        for i in range(len(rows)):
            if i != rk and rows[i][c] % p:
                f = rows[i][c]; rows[i] = [(x - f * y) % p for x, y in zip(rows[i], rows[rk])]
        rk += 1
    return rk

for q, k in ((2, 9), (2, 6), (3, 5), (5, 3)):
    pts = list(itertools.product(range(q), repeat=k))
    for e in range(1, q + 2):
        ms = monos(k, e)
        rows = [[1 if False else 0 for _ in pts] for _ in ms]
        for i, mo in enumerate(ms):
            for j, pt in enumerate(pts):
                v = 1
                for c, ex in zip(pt, mo):
                    v = v * pow(c, ex, q) % q
                rows[i][j] = v
        print(f'q={q} k={k} e={e}: monomials {len(ms)}, rank of evaluation {rank_mod(rows, q)}')
```

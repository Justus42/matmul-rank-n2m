Außerhalb der Stufen, ungeprüft, kein Status.

# Fable: rk(L) bei ⟨n,2,m⟩ – drei Basispunkte, das Bündel der S_x und der Raum K_const

**Kurzantwort.** Ein Wachstum von rk L in m habe ich nicht erreicht, also auch keine Steigung über n + 2. Hergeleitet ist eine Reduktion: rk L ≥ ((n−2)m + δ − κ₀)/4, wobei κ₀ die Dimension eines konkreten Matrixraums K_const der Zerlegung ist und δ = r − (n+2)m. Das Hindernis ist damit benannt: Es fehlt eine obere Schranke κ₀ ≤ (n−2−ε)m, und die volle Brent-Identität liefert mir bisher nur κ₀ ≤ (n−1)(m−1).

| Aussage | Belegart | Fehlender Schritt |
|---|---|---|
| (U) rk L + m = dim S_x mit S_x = span_r{a_r(x) ⊗ b_r(x)}. Yangs rk L ist der Wert an einem Basispunkt x ∈ P¹. | hergeleitet (§1) | Abgleich mit Yangs Normalisierung am PDF: Ich setze voraus, dass der Basispunkt generisch wählbar ist. |
| (D) Für Zerlegungen mit linear unabhängigen α_r ⊗ β_r (insbesondere minimale): rk L ≥ (r − (n+3)m)/3. | hergeleitet (§2) | Gegenlesen. Die Schranke greift erst ab r > (n+3)m, also nicht im gefragten Bereich. |
| (★) dim Y + (r − nm) ≤ 4(m + rk L), gleichwertig κ₀ ≥ (n−2)m + δ − 4·rk L. | hergeleitet (§3), über die Zerfällung eines Bündels auf P¹ | Gegenlesen von §3, vor allem der Gradschranke 0 ≤ q_j ≤ 2. |
| (K) K_const enthält keine Matrix vom Rang eins. | hergeleitet (§4), benutzt die Brent-Gleichungen (00) und (11) | Reicht nur für κ₀ ≤ (n−1)(m−1), also für keine Steigung. |
| (R) r ≥ (n+2)m + (n−4)/(7n−4) · ((n−2)m − κ₀). Mit κ₀ ≤ (n−2−ε)m folgte die Steigung n + 2 + ε(n−4)/(7n−4). | hergeleitet (§5) aus (★) und Yangs (2) mit Lemma 11 | Die obere Schranke für κ₀ fehlt. Das ist der eigentliche offene Schritt. |
| (H) Für n = 2 ist die erhoffte Schranke für κ₀ falsch (Strassen-Blöcke: κ₀ ≥ m/2 > 0). Ein Argument muss n ≥ 3 und die Kürze der Zerlegung benutzen. | gerechnet von Hand (§6) | Keine Aussage für n ≥ 5 nahe (n+2)m. |
| (O) Ein Teilmodell, das alle Brent-Gleichungen mit g und D(e_{i,1}) erfüllt und rk L = O(1) hat, habe ich weder gefunden noch ausgeschlossen. | offen (§7) | Entweder κ₀ beschränken oder ein Modell mit fast konstantem S_x bauen. |

**Lesestand und Autor.** Repo github.com/Justus42/matmul-rank-n2m, Commit d18aae5af3a053bb576ed7ae566196b1e39be3fb. Gelesen: der Auftrag, die Gemini-Nachlese `gemini-app-yang-rkl.md` und Dots Bericht `chatgpt-333-brent-ausserhalb-huelle.md` als Methodenbeispiel. Das Yang-PDF und die Werkzeuge aus `erkundung/format-npm/` (S1, (RT)/(RI), (MM)) lagen mir nicht vor und sind nicht benutzt. Autor: Claude Fable 5.2 über die Anthropic-API, Denkstufe high. Kein Lean, keine numerische Suche, keine Repo-Änderung.

## 0. Was aus Yang vorausgesetzt wird

**übernommen (Gemini-Nachlese zu Yang, arXiv:2609.14393v3, Teil 1–3).** Ich benutze nur:
- Gleichung (2): r ≥ (n+2)m + (rk H − rk L)/(n−1).
- Lemma 11 in der Anwendung rk H ≥ (n−2)/2 · rk L.
- Lemma 8: rk L ≥ n − 1.
- Die Normalisierung: F unendlich, kein α_r ≡ 0, D(e_{0,0}) invertierbar, dazu die starke Normalisierung aus Lemma 6.

Laut Nachlese brauchen Lemma 10 und (2) nur die Invertierbarkeit von D(e_{0,0}). Ich setze zusätzlich voraus, dass Yangs Basiswechsel generisch gewählt werden darf. Das ist am PDF zu prüfen.

## 1. Umformulierung: rk L ist eine Spanndimension

**hergeleitet.** Schreibe α_r als n×2-Matrix A_r und β_r als 2×m-Matrix B_r, mit α_r(A) = Σ (A_r)_{ik} A_{ik} und analog für β_r. Die Spalten von A_r seien a_r⁰, a_r¹ ∈ (Fⁿ)\*, die Zeilen von B_r seien b_r⁰, b_r¹ ∈ (F^m)\*. Für x = (x₀, x₁) ∈ F² setze

- a_r(x) = x₀ a_r⁰ + x₁ a_r¹,
- b_r(x) = −x₁ b_r⁰ + x₀ b_r¹,
- σ_r(x) = a_r(x) ⊗ b_r(x) ∈ (Fⁿ ⊗ F^m)\*,
- S_x = span_r{σ_r(x)}.

Die Brent-Identität lautet in dieser Schreibweise Σ_r a_r^k ⊗ b_r^l ⊗ C_r = δ_{kl} · Id für k, l ∈ {0,1}.

**hergeleitet.** Am Basispunkt x = e₀ ist f_i(u) = D(e_{i,0})𝓑(u) für u ∈ U der Vektor mit Einträgen a_r⁰(e_i) · b_r¹(u). Also ist J + im l = Σ_i f_i(U) das Bild der Abbildung Fⁿ ⊗ F^m → F^r mit Zeilen σ_r(e₀), und

(U) rk L + m = dim S_{e₀}.

Ein Basiswechsel in GL₂ ersetzt e₀ durch einen beliebigen Punkt x. Yangs rk L ist daher der Wert einer Funktion auf P¹. Ich schreibe s für ihren generischen Wert (zugleich ihr Maximum) und δ = r − (n+2)m.

**hergeleitet.** Starke Normalisierung besagt in dieser Sprache: K_x := S_x^⊥ ⊂ Fⁿ ⊗ F^m enthält keinen Tensor vom Rang eins. Über algebraisch abgeschlossenem Körper folgt dim K_x ≤ (n−1)(m−1), also s ≥ n − 1. Das ist Lemma 8.

**hergeleitet.** Geminis Krylov-Modell ist in dieser Sprache der Fall S_x = Raum der Hankel-Formen, aufgespannt von v_n(λ) ⊗ v_m(λ) mit v_k(λ) = (1, λ, …, λ^{k−1}). Es betrifft einen einzigen Basispunkt. Alles Folgende benutzt mehrere Basispunkte zugleich und damit die Gleichungen mit D(e_{i,1}).

## 2. Drei Basispunkte: eine Schranke im falschen Bereich

**hergeleitet.** Sei R = span_r{α_r ⊗ β_r} im Raum der Bilinearformen auf F^{n×2} × F^{2×m}. Dieser Raum ist (Fⁿ ⊗ F^m)\* ⊗ gl₂\*. Für eine minimale Zerlegung sind die α_r ⊗ β_r linear unabhängig, also dim R = r. Das bleibt unter Körpererweiterung erhalten. Wegen Brent enthält R den nm-dimensionalen Raum (Fⁿ ⊗ F^m)\* ⊗ tr. Der Quotient R̄ hat Dimension r − nm = 2m + δ.

**hergeleitet.** Der Quotient gl₂\*/tr ist der Raum der quadratischen Formen in x. Jedes φ ∈ R̄ ist also eine quadratische Abbildung x ↦ φ_x, und α_r ⊗ β_r geht auf σ_r(x). Damit gilt φ_x ∈ S_x für alle x. Eine quadratische Form auf P¹ mit drei Nullstellen ist null. Die Auswertung an drei verschiedenen generischen Punkten ist daher injektiv, R̄ → S_{x₁} ⊕ S_{x₂} ⊕ S_{x₃}. Es folgt 2m + δ ≤ 3(m + s), also

(D) rk L ≥ (r − (n+3)m)/3.

**hergeleitet.** Die Auswertung an zwei Punkten hat als Kern nur Elemente der Form ℓ₁(x)ℓ₂(x) · ψ mit konstantem ψ ∈ S_const := ∩_x S_x (Schnitt über generische x). Also dim S_const ≥ δ − 2s.

**hergeleitet.** Zusammen mit Yang bringt (D) nichts für die Steigung. Die Schranke wird erst positiv, wenn r > (n+3)m schon bekannt ist. Eingesetzt in r ≥ (n+2)m + c · rk L liefert sie dann weniger als die Annahme. Sie zeigt aber: Liegt der wahre Rang über (n+3+ε)m, dann wächst rk L in jeder minimalen Zerlegung linear.

## 3. Das Bündel der S_x und die Ungleichung (★)

**hergeleitet.** Sei 𝒮 das saturierte Unterbündel des trivialen Bündels mit Faser (Fⁿ ⊗ F^m)\* über P¹, dessen generische Faser S_x ist. Sein Rang ist m + s. Nach Grothendieck (gültig über jedem Körper) ist 𝒮 ≅ ⊕_j O(−q_j) mit q_j ≥ 0. Die σ_r sind Schnitte von 𝒮(2) und erzeugen die generische Faser. Ein Summand von negativem Grad in 𝒮(2) hätte keine Schnitte. Also gilt 0 ≤ q_j ≤ 2 für alle j.

**hergeleitet.** Zwei Abzählungen:
- R̄ liegt in H⁰(𝒮(2)), also 2m + δ ≤ Σ_j (3 − q_j).
- Sei Y der Spann aller Koeffizienten der σ_r, also Y = Σ_r A_r 𝔰 B_r mit 𝔰 = spurlose 2×2-Matrizen. Durch Interpolation ist Y = S_{x₁} + S_{x₂} + S_{x₃} für drei verschiedene Punkte. Die Abbildung Fⁿ ⊗ F^m → H⁰(𝒮\*) hat den Kern Y^⊥, also dim Y ≤ Σ_j (q_j + 1).

Die Summe beider Zeilen ist unabhängig vom Zerfällungstyp:

(★) dim Y + (r − nm) ≤ 4(m + s).

**hergeleitet.** Y^⊥ ist der Raum

K_const = { t ∈ F^{n×m} : A_r^T t B_r^T ∈ F · I₂ für alle r }.

Denn t ⊥ A_r 𝔰 B_r heißt, dass A_r^T t B_r^T auf allen spurlosen Matrizen verschwindet. Mit κ₀ = dim K_const ist (★) gleichwertig zu

κ₀ ≥ (n−2)m + δ − 4s, also rk L ≥ ((n−2)m + δ − κ₀)/4.

In Yangs Schreibweise ist t = (u₀, …, u_{n−1}) ∈ Uⁿ, mit ū_i für u_i in der oberen Zeile. Dann sind die Bedingungen:
- Σ_i D(e_{i,0})𝓑(u_i) = 0,
- Σ_i D(e_{i,1})𝓑(ū_i) = 0,
- Σ_i [D(e_{i,1})𝓑(u_i) − D(e_{i,0})𝓑(ū_i)] = 0.

Die dritte Zeile ist die Verallgemeinerung von Yangs g auf alle Zeilenindizes. K_const liegt also genau in dem Teil der Brent-Struktur, den der Auftrag anspricht.

**hergeleitet.** Folgerung für die Termstruktur: Für t ∈ K_const sei λ_r(t) der Skalar. Brent gibt Σ_r λ_r(t) C_r = t, also ist λ auf K_const injektiv. Ein Term mit λ_r ≢ 0 hat rk A_r = rk B_r = 2. Ist rk L klein, dann haben mindestens (n−2)m + δ − 4s Terme beidseitig Rang zwei, und ihre Kegelschnitte x ↦ σ_r(x) liegen in einem Raum Y der Dimension höchstens 2m + 4s − δ.

## 4. Was die volle Brent-Identität über K_const sagt

**hergeleitet.** K_const enthält keine Matrix vom Rang eins. Für t = a ⊗ b hat A_r^T t B_r^T Rang ≤ 1 und ist nur als Nullmatrix skalar. Dann gilt für jedes r: α_r(a ⊗ ·) = 0 oder β_r(· ⊗ b) = 0. Also Σ_r α_r(a ⊗ x) β_r(y ⊗ b) C_r = 0, im Widerspruch zu Brent, das (x·y) · a ⊗ b verlangt. Dieses Argument benutzt die Gleichungen (00) und (11), nicht nur ein Teilmodell.

**hergeleitet.** Über algebraisch abgeschlossenem Körper folgt κ₀ ≤ (n−1)(m−1). In (★) eingesetzt ergibt das 4s ≥ δ + (n−1) − m, was für große m leer ist. Jede Bedingung der Art „K_const meidet Matrizen vom Rang ≤ k“ senkt κ₀ nur um eine Konstante mal m bei k ≥ 2, genauer auf (n−k)(m−k). Erst der Ausschluss aller Ränge ≤ 3 gäbe κ₀ ≤ (n−3)(m−3) und damit s ≥ (m + δ)/4 − O(1).

**hergeleitet.** Rang ≥ 2 allein ist kein Hindernis für die Zugehörigkeit zu K_const. Für ⟨3,2,3⟩ in Charakteristik 0 spannen die Rang-eins-Elemente A ⊗ B mit BA ∈ F · I₂ den ganzen Annihilator von I₃ ⊗ 𝔰 auf (Zerlegung von gl₃ ⊗ gl₂ in vier irreduzible Stücke, drei davon werden getroffen). Es gibt also Zerlegungen, wenn auch lange, mit I₃ ∈ K_const. Eine Schranke für κ₀ muss die Termzahl r benutzen.

## 5. Kopplung mit Yang

**hergeleitet.** Sei c = (n−4)/(2(n−1)). Yangs (2) mit Lemma 11 gibt δ ≥ c · s am generischen Basispunkt. Mit 4s ≥ (n−2)m + δ − κ₀ folgt δ(4 − c) ≥ c((n−2)m − κ₀), also

(R) r ≥ (n+2)m + (n−4)/(7n−4) · ((n−2)m − κ₀).

Für n = 5 ist der Vorfaktor 1/31. Jede Schranke κ₀ ≤ (n−2−ε)m für minimale Zerlegungen höbe die Steigung auf n + 2 + ε(n−4)/(7n−4). Umgekehrt muss jede minimale Zerlegung mit r = (n+2)m + o(m) für n ≥ 5 κ₀ ≥ (n−2)m − o(m) haben.

**offen.** Mit Lemma 13 und ρ statt Lemma 11 verbessert sich nur der Vorfaktor. Ich habe das nicht ausgerechnet.

## 6. Härtetest an Strassen

**gerechnet (von Hand).** Für Strassens sieben Terme von ⟨2,2,2⟩ ist B_r A_r in allen Fällen skalar: einmal I₂ (Term (A₁₁+A₂₂)(B₁₁+B₂₂)), sechsmal 0. Also liegt I₂ in K_const. Für ⟨2,2,m⟩ als Summe von m/2 Strassen-Blöcken ist κ₀ ≥ m/2, während (n−2)m = 0 ist. Die erhoffte Schranke κ₀ ≤ (n−2−ε)m ist für n = 2 also falsch.

**hergeleitet.** Für Blockzerlegungen von ⟨n,2,m⟩ aus Strassen-Blöcken (r = 7nm/4) enthält K_const die nm/4 Blockidentitäten. Das liegt für n ≥ 3 unter (n−2)m und widerspricht der Hoffnung nicht. Diese Zerlegungen sind aber lang. Ob κ₀ ≤ nm/4 allgemein gilt, weiß ich nicht.

## 7. Das benannte Hindernis

**hergeleitet.** Alle Abzählungen aus §2 und §3 sind mit s = O(1) verträglich, sobald S_x fast konstant in x ist. Hat 𝒮 etwa m triviale Summanden und nur O(s) Summanden vom Grad −1 oder −2, dann gilt 3i₀ + 2i₁ + i₂ ≈ 3m ≥ 2m + δ, und dim Y ≈ m + O(s). Die Ungleichung (★) ist dann weit von Gleichheit entfernt. Der Mechanismus, der rk L klein hält, ist also: Die Räume J + im l an verschiedenen Basispunkten fallen fast zusammen, und der gemeinsame Annihilator K_const ist fast so groß wie ein einzelnes K_x.

**hergeleitet.** Das konstante Hankel-Modell (S_x gleich dem Hankel-Raum für alle x) erfüllt alle Abzählungen, scheitert aber für n ≥ 3 an Brent. Auf der rationalen Normalkurve vom Grad n − 1 liegt keine Gerade. Also wäre jeder Term vom Typ Rang eins mal Rang eins, und dann läge auch A_r B_r in Y. Brent (00) verlangt aber, dass die A_r B_r ganz (Fⁿ ⊗ F^m)\* aufspannen. Allgemein gilt Y + span_r{A_r B_r} = alles, also müssen mindestens κ₀ Terme A_r B_r ∉ Y haben. Das ist dieselbe Aussage wie am Ende von §3.

**offen.** Zwei Wege sehe ich:
- **Schranke für κ₀.** Gesucht ist ein Argument, dass ein Raum von n×m-Matrizen t mit A_r^T t B_r^T skalar für alle r bei r ≈ (n+2)m Dimension höchstens (n−2−ε)m hat. Die linearen Folgerungen aus Brent für t ∈ K_const sind mit Σ_r λ_r(t) C_r = t erschöpft. Nötig ist ein Rang- oder Substitutionsargument, das die Termzahl einbezieht. Naheliegend ist ein Analogon zu Yangs Φ für die drei Relationen aus §3. Hier könnten S1 oder (MM) ansetzen; ich kenne sie nicht.
- **Teilmodell.** Gesucht ist eine Familie (A_r, B_r) mit mindestens (n−2)m − O(1) beidseitig vollen Termen, deren Kegelschnitte in einem Raum Y der Dimension 2m + O(1) liegen, ohne Rang-eins-Matrix in Y^⊥. Ein solches Modell erfüllte die Gleichungen (01), (10) und die g-Gleichungen auf K_const. Es wäre das Hindernis in der Form, die der Auftrag nennt. Ich habe keines gefunden und keines ausgeschlossen.

**offen.** Zuerst gegenzulesen sind §3 (Gradschranke, Identifikation Y^⊥ = K_const, Summe der beiden Abzählungen) und die Voraussetzung in §0, dass Yangs Basispunkt generisch gewählt werden darf. Aus diesem Bericht folgt keine Steigung über n + 2.
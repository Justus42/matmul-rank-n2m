Außerhalb der Stufen, ungeprüft, kein Status.

# Über F₂ über die Steigung 44/9 hinaus: ein Null-Defekt-Satz mit Fehlerpreis

**Auftragsnummer:** `fable-randtyp-steigung` (`erkundung/moonshots/claude/auftrag-fable-randtyp-steigung.md`). **Autor:** Claude Code (Fable), eine Sitzung, keine Subagenten, keine Fremdmodelle. **Datum:** 23.12.2026.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **Satz 1.** dim K₂(H) ≤ 7D + 5u − 3μ₀ ≤ 12(g + d + q) ≤ 24(g + d). Dabei ist K₂(H) der Raum der quadratischen Relationen auf H, D die Dimension des Raums aller ersten Brent-Fehler, u = dim(K′ ∩ F^Ω). | hergeleitet (§§2–5); die Teilaussagen an 600 Testverfahren nachgerechnet | jedes binäre Verfahren jeder Breite im bewegten Rahmen. Eingänge: Lemma F und q ≤ g + d (beide übernommen) |
| **20m ≥ 181k + g + 60e** für k = 5m − r. Also **181·R_{F₂}(⟨3,2,m⟩) ≥ 885·m** für jedes m. | hergeleitet aus Satz 1; das lineare Zertifikat ist nachgerechnet | F₂, alle m; zusätzlicher Eingang n ≥ 3k + g + d (übernommen, Lean) |
| Steigung über F₂ mindestens 885/181 = 44/9 + 1/1629 ≈ 4,88950 | hergeleitet | asymptotisch |
| Der Randtyp g = e = 0, d = 1, ρ_H = 1, m = 9k + 2 hat dim K₂(H) = k + 2 und fällt für k ≥ 23 (bei u = 1 schon für k ≥ 18). | hergeleitet | der Preis wächst mit k, die Fehlerräume nicht |
| Mit Dots Zeilen zusammen: erste neue Untergrenze bei m = 209 (1023 statt 1022), danach bei m = 218, 227, … | nachgerechnet (Profilarithmetik, keine Verfahren) | m ≤ 700 ausgezählt; Dots Schranke (B) ist Eingang |
| Im Randtyp ist HP₁ = J und HP₂ = S. Die k − 1 = h* quadratischen Relationen jenseits der Vielfachen der linearen Relation sind genau die Nicht-Koszul-Syzygien von J. | hergeleitet | Randtyp |
| dim D₁ = g + d_Ω + q, genau. | hergeleitet aus Dots Formel für M_{Y,0}; nachgerechnet | alle Testverfahren |
| q = 0 gilt nicht allgemein: Testverfahren mit q = 1, 2, 3. Es entsteht dort aus wiederholten rechten Faktoren auf einer Fano-Geraden. | nachgerechnet | 113 von 219 so gebauten Testverfahren; sonst überall q = 0 |
| Die Konstante 24 ist das Hindernis. Mit dim K₂(H) ≤ β(g + d) folgt m/k ≥ 9 + 1/(β − 4); β = 6 gäbe 93/19. | hergeleitet (Arithmetik); dass β kleiner als 24 sein kann, ist vermutet | — |
| Kein Testverfahren mit ρ_H > 0 oder K₂(H) ≠ 0 gefunden. | nachgerechnet | 600 Testverfahren und eine Suche über 100 638 weitere (§7) |

## Kurzantwort

1. **Ja, es geht über 44/9, aber nur knapp.** Die Technik bleibt im Randtyp nicht stehen. Der Null-Defekt-Satz (d = 0 ⇒ 6n ≤ dim S) lässt sich so fassen, dass er Fehler verträgt: Jede quadratische Relation auf H kostet eine Dimension in Räumen, die nur von g, d und q abhängen.
2. **Warum der Randtyp fällt.** Dort ist 6n − dim S = k + 2. Es braucht also k + 2 quadratische Relationen auf H. Alle Fehlerräume haben aber Dimension höchstens 2, und Satz 1 lässt höchstens 24 Relationen zu.
3. **Was neu ist.** Der bisherige Weg zu 327/67 (`chatgpt-m18-f2-fortsetzung.md` §3) schätzt den Y-Rang des Brent-Fehlers mit q_Y ≤ 4ν + h* ab. Der Summand h* wächst im Randtyp mit k und macht die Zeile dort wertlos. Alle ersten Brent-Fehler liegen aber in einem festen Raum D₁ der Dimension g + d_Ω + q (§2). Das ersetzt h* durch einen Defektterm. Die übrigen Bausteine (Dreieckskopplung, E, EE) stehen im Bestand; ich habe sie in §§3–5 neu hergeleitet, damit der Schluss in einem Stück lesbar ist.
4. **Wie viel.** 181·R ≥ 885·m. Das sind 1/1629 über 44/9. Für einzelne Breiten wirkt es erst ab m = 209.
5. **Wo es hängt.** An der Konstanten in Satz 1. Der teure Summand ist 6B: Alle sechs Einträge einer Relation werden in den Kern von ψ gezwungen. Drei Hebel dafür stehen in §8, keiner ist ausgeführt.
6. **Nicht gegengelesen.** Die Herleitung ist kurz (§§2–5 und zwei Zeilen Arithmetik). Der Kernschritt von Satz 1 ließ sich nicht an echten Kernvektoren nachrechnen, weil kein vorliegendes oder erzeugtes Verfahren eine quadratische Relation auf H hat.

---

**Belegarten.** *hergeleitet*: eigene Herleitung in diesem Text. *nachgerechnet*: mit einem Programm aus `fable-randtyp-steigung/` gerechnet. *übernommen (Fundstelle)*: aus der genannten Datei, nicht neu hergeleitet. *vermutet*: nicht belegt. Eine Kennzeichnung gilt bis zur nächsten. Nichts hier ist gegengelesen. Kein Lean.

**Lesestand.** Der Auftrag kam mit dem Merge von #1980 nach `main` (`640be3b`, Auftragsdatei aus Commit `757b473`). Begonnen habe ich bei `241f9fc` und den Auftrag vom Zweig des Pull Requests gelesen; am Ende steht der Zweig auf `d1c00b9`. `git diff 241f9fc d1c00b9` ist leer für `lean/`, `versuche/`, `verfahren/`, `erkundung/steigung-fuenf/pappus/` und alle unten genannten Eingänge. Gelesen: `CLAUDE.md`; `char2-allgemein/chatgpt-f2-kopplungspreis-44-9.md` (ganz); `opus-gegenlesung-kopplungspreis.md` (ganz); `a10-a12/opus-binaerer-schritt-m10-12.md` (ganz); `char2-allgemein/chatgpt-m18-f2-fortsetzung.md` (ganz); `chatgpt-steigung-39-8.md` (ganz); `chatgpt-kernungleichung.md` §1 bis (10); `chatgpt-restprofile-9-11.md` §0–§2.1; `chatgpt-f2-architektur.md` Tafel und §1.2; `lean/YangBounds/SlopePairSpace.lean` und `SlopeOmega.lean` (Aussagen und Kommentare, keine Beweise); mein eigener Bericht `moonshots/claude/fable-ersparnis-und-steigung.md`; aus `versuche/` die Liste und V-ES, V-K1, V-M17, V-M1415. `PROTOKOLL.md`, `STATUS.md` und `LOG.md` habe ich nicht gelesen; der Auftrag liegt außerhalb der Stufen und nennt sie nicht.

## 1. Rahmen und Schreibweise

**Übernommen (`opus-binaerer-schritt-m10-12.md` §1.1, §2.2; `chatgpt-steigung-39-8.md` §1).** Gegeben ist ein Verfahren Σ_t α_t(A)·β_t(B)·C_t = AB der Länge r für ⟨3,2,m⟩ über F₂, ohne Term mit α_t = 0. L_t ∈ F₂^{3×2} ist die Koeffizientenmatrix von α_t. Gerechnet wird über einem unendlichen Körper F ⊇ F₂ im bewegten skalierten Rahmen: einer Farbe g ∈ F², einer zweiten Farbe g′, einer Basis x₀, x₁, x₂ von F³ und Vektoren w_Q, w_π ∈ F² mit g·w_Q = 0, g′·w_Q = 1, g·w_π = 1, g′·w_π = 0. Auf V = F^r wird koordinatenweise multipliziert.

- a_i(t) = x_iᵀL_t g / λ_t und b_i(t) = x_iᵀL_t g′ / λ_t mit λ_t = x₀ᵀL_t g ≠ 0. Also a₀ = 1. P₁ = ⟨1, a₁, a₂⟩, P₂ = ⟨a_i a_k⟩.
- Q(y)(t) = β_t(w_Q yᵀ), π(y)(t) = β_t(w_π yᵀ) für y ∈ F^m. J = im Q. Beide Abbildungen sind injektiv.
- Γ(v) = Σ_t v_t λ_t C_t, K′ = ker Γ. In der Ausgabebasis zu x gilt **Brent**:

  Γ(a_i π(y)) = Γ(b_i Q(y)) = e_i yᵀ, Γ(a_i Q(y)) = Γ(b_i π(y)) = 0.  (B)

- Ω ist die Menge der Stellen mit Rang L_t = 2, Y der Rest. Auf Y ist b = b₀·a. N = a × b ist auf Y null und auf Ω nicht. c_i = b_i + a_i b₀ (Charakteristik 2), also c₀ = 0 und N = (a₁c₂ + a₂c₁, c₂, c₁).
- S = JP₁ ⊆ K′, C = K′P₁, H = {h ∈ J : a₁h, a₂h ∈ J}, W = {h ∈ H : a₁h, a₂h ∈ H}, U = K′ ∩ F^Ω. n = dim H, u = dim U, q = dim (F^Ω + C)/C.
- k = 5m − r. dim K′ = 2m − k. g = dim K′ − dim S, also dim S = 2m − k − g. d ist durch dim C = 3m + g + d erklärt; das ist die Definition d = ℓ − K₀ − ρ_J des Projekts.
- Θ(j) = Σ b_i j_i für j ∈ J³. J³₀ = {j ∈ J³ : Σ a_i j_i = 0} sind die linearen Syzygien von J.

**Hergeleitet.** Γ∘Θ ist auf J³ bijektiv, denn Γ(Σ b_i Q(y_i)) = Σ e_i y_iᵀ. Also gilt V = K′ ⊕ Θ(J³), und Θ ist injektiv.

**Übernommen, drei Eingänge.**
- **(Ü1)** n ≥ 3k + g + d. Das ist e ≥ 0 in `lean/YangBounds/SlopeDimensions.lean` (`slope_dimension_identities`, `koszul_defects_nonneg`), für jeden skalierten Rahmen. Ich schreibe n = 3k + g + d + e.
- **(Ü2)** q ≤ g + d. `lean/YangBounds/SlopePairSpace.lean`, `qOm_le`, für jeden skalierten Rahmen über einem unendlichen Körper.
- **(Ü3) Lemma F.** Aus h₀ + a₁²h₁ + a₂²h₂ = 0 mit h_i ∈ J folgt h_i = 0. Daraus W = 0. `opus-binaerer-schritt-m10-12.md` §1.1–§1.2, im bewegten Rahmen nach §2.2; Lean nur im Erkundungspaket `paket-lemma-f`.

Mehr geht nicht ein. Insbesondere brauche ich weder die Lean-Sätze mit `Moves` (u_S + ν ≤ d + q, „Fehler liegen in S“) noch Dots §§3–4.

## 2. Der Paarraum

**Hergeleitet.** Es sei

  𝔻 = {(f, w) ∈ K′ × K′ : w = b₀f auf Y}, D₁ = {f : (f, w) ∈ 𝔻 für ein w}, D = dim D₁.

Dazu δ(f, w) = b₀f + w ∈ F^Ω und M₀ = {f ∈ K′ : b₀f ∈ K′}, μ₀ = dim M₀.

**(P1)** Es gilt U ⊆ D₁, dim 𝔻 = D + u, dim δ(𝔻) = D + u − μ₀ und **D ≤ g + d + q**.
- Der Kern von (f, w) ↦ f ist 0 × U. Der Kern von δ ist {(f, b₀f) : f ∈ M₀}.
- L₀ = {f ∈ K′ : b₀f ∈ C} hat Dimension g + d. Begründung: V/C wird von den Klassen der b_i Q(y) aufgespannt, weil V = K′ + Θ(J³) und K′ ⊆ C. Es ist c_i Q(y) = (b_i Q(y) + a_i π(y)) + a_i·(b₀Q(y) + π(y)) ∈ K′ + a_iK′ ⊆ C nach (B). Also ist b_i Q(y) ≡ b₀·(a_i Q(y)) modulo C, und a_i Q(y) ∈ K′. Die Abbildung K′ → V/C, f ↦ [b₀f], ist damit surjektiv, und dim V/C = 2m − k − g − d.
- Für (f, w) ∈ 𝔻 ist [b₀f] = [b₀f + w] ∈ (F^Ω + C)/C, weil w ∈ C. Die Abbildung D₁ → (F^Ω + C)/C hat ihren Kern in L₀. Also D ≤ (g + d) + q.

**Übernommen und hergeleitet.** Die Einschränkung von D₁ auf Y ist genau Dots Raum M_{Y,0} = {f ∈ K′|_Y : b₀f ∈ K′|_Y}, und D₁ ∩ F^Ω = U. Mit dim M_{Y,0} = g + d_Ω + q − u (`chatgpt-f2-kopplungspreis-44-9.md` §4, gegengelesen in #1977) folgt **D = g + d_Ω + q**. Für Satz 1 genügt die Ungleichung aus (P1).

## 3. Fehler auf H und auf Syzygien

**Hergeleitet.** Für h = Q(y) ∈ H sei a_i h = Q(y_i) und p_i(h) = π(y_i). Setze

  ψ(h) = p₀(h) + b₀h, u_i(h) = p_i(h) + a_iψ(h) + b_i h, w_i(h) = b₀p_i(h) + b_i p₀(h) (i = 1, 2; u₀ = 0).

**(P2)** (u_i(h), w_i(h)) ∈ 𝔻 und δ(u_i(h), w_i(h)) = c_iψ(h).
- Γ(u_i(h)) = e₀y_iᵀ + e_i yᵀ + e₀y_iᵀ + e_i yᵀ = 0 nach (B); dabei ist a_i b₀h = b₀Q(y_i). Γ(w_i(h)) = 0.
- b₀u_i + w_i = a_i b₀ψ + b_i(b₀h + p₀) = c_iψ. Auf Y ist c_i = 0.

Es sei ψ_Ω die Einschränkung von ψ auf Ω, **B** ihr Rang auf H und **E** ihr Kern in H. Es sei EE = u₁(E) + u₂(E).

**(P2′)** B ≤ D + u − μ₀ und EE ⊆ M₀.
- Wähle (λ₁, λ₂) ∈ F² so, dass c_λ = λ₁c₁ + λ₂c₂ auf ganz Ω nicht verschwindet. Das geht, weil (c₁, c₂) auf Ω nicht null ist und F unendlich ist. Dann ist h ↦ c_λψ(h) = δ(u_λ(h), w_λ(h)) eine Abbildung nach δ(𝔻) vom Rang B.
- Für h ∈ E ist δ(u_i(h), w_i(h)) = 0, also b₀u_i(h) = w_i(h) ∈ K′.

**(P3)** Für eine Syzygie j = (Q(y_i)) ∈ J³₀ seien u_B(j) = Σ a_i π(y_i) + Σ b_i Q(y_i) und w_B(j) = Σ b_i π(y_i). Dann ist (u_B(j), w_B(j)) ∈ 𝔻, also **u_B(j) ∈ D₁**.
- Γ verschwindet auf beiden nach (B). Auf Y ist Θ(j) = b₀Σ a_i j_i = 0, also u_B = Σ a_i π(y_i) und w_B = b₀u_B.

Das ist der Punkt, an dem der Bestand h* braucht: Dort wird der Y-Rang von u_B über die Koszul-Syzygien (4ν) und den Rest (h*) gezählt. Nach (P3) ist er höchstens dim D₁|_Y = D − u, gleich welche Syzygie.

## 4. Die Kopplungsidentität

**Hergeleitet (in anderer Schreibweise übernommen: `chatgpt-kernungleichung.md` (5), dort für Einträge in E).** Für eine 3×3-Matrix T mit Einträgen in H sei j_i = Σ_k a_k T_ik ∈ J, e_i(T) = Σ_k u_k(T_ik), Ψ(T) = Σ_{i,k} a_i a_k ψ(T_ik) und ũ(T) = Σ a_i π(j_i) + Σ b_i j_i.

**(P4)** Σ_{i,k} (a_i b_k + a_k b_i) T_ik = Σ_i a_i e_i(T) + ũ(T) + Ψ(T).
- Aus der Definition ist p_k(h) = u_k(h) + a_kψ(h) + b_k h, auch für k = 0. Also π(j_i) = Σ_k p_k(T_ik) = e_i(T) + Σ_k a_kψ(T_ik) + Σ_k b_k T_ik. Mit a_i multiplizieren, summieren und Σ b_i j_i = Σ b_i a_k T_ik addieren.

Für eine obere Dreiecksmatrix ist die linke Seite N·z mit z = (T₁₂, T₀₂, T₀₁). Ist außerdem aᵀTa = Σ a_i j_i = 0, so ist j ∈ J³₀ und ũ(T) = u_B(j) ∈ D₁.

**In Worten.** N·z ist die Polarform der quadratischen Relation in Richtung der zweiten Farbe. (P4) sagt: Eine quadratische Relation auf H ist bis auf Fehler auch in erster Ordnung in der Farbe eine Relation.

## 5. Satz 1

K₂(H) sei der Raum der oberen Dreiecksmatrizen T mit Einträgen in H und Σ_{i≤k} a_i a_k T_ik = 0. Es ist dim K₂(H) = 6n − dim HP₂.

**(P5) Hergeleitet (im Bestand: `chatgpt-restprofile-9-11.md` §2.1).** Ist T ∈ K₂(H) und N·z(T) = 0, so ist T = 0.
- ζ = a × z hat Einträge in HP₁ ⊆ J und a·ζ = 0, und N·z = Θ(ζ). Θ ist injektiv, also ζ = 0, also z = z₀·a. Dann sind z₀, a₁z₀, a₂z₀ ∈ H, also z₀ ∈ W = 0.
- T ist dann diagonal mit Σ a_i²T_ii = 0, und Lemma F gibt T = 0.

**Satz 1 (hergeleitet).** dim K₂(H) ≤ 6B + 3·dim EE + (D − u) ≤ 7D + 5u − 3μ₀.

**Herleitung.** K₂(E) seien die T ∈ K₂(H) mit allen Einträgen in E. Der Quotient K₂(H)/K₂(E) liegt in (H/E)⁶, also dim K₂(H) ≤ 6B + dim K₂(E). Für T ∈ K₂(E) betrachte

  Φ(T) = (e₀(T)|_Ω, e₁(T)|_Ω, e₂(T)|_Ω, u_B(Ta)|_Y) ∈ (EE|_Ω)³ × D₁|_Y.

Es sei Φ(T) = 0. Auf Ω ist Ψ(T) = 0, weil alle Einträge in E liegen, und (P4) gibt dort N·z = u_B(Ta). Auf Y sind beide Seiten null. Also ist N·z = u_B(Ta) in V. Links steht ein Element von Θ(J³), rechts eines von K′, und K′ ∩ Θ(J³) = 0. Also N·z = 0 und nach (P5) T = 0. Damit ist Φ injektiv, und dim K₂(E) ≤ 3·dim EE + dim D₁|_Y = 3·dim EE + D − u. Die zweite Ungleichung des Satzes ist (P2′). ∎

**Folgerung.** Mit u ≤ D ≤ g + d + q und (Ü2): dim K₂(H) ≤ 12(g + d + q) ≤ 24(g + d). Bei g = d = 0 ist das der Null-Defekt-Satz für diesen Fall.

## 6. Die Steigung

**Hergeleitet.** Vier Zeilen:
- **(I1)** HP₂ ⊆ S, also 6n − dim K₂(H) ≤ 2m − k − g.
- **(I2)** HP₁ ⊆ J, also 3n − ρ_H ≤ m. Dabei ist ρ_H die Dimension der linearen Relationen auf H.
- **(I3)** Satz 1.
- **(I4)** ρ_H ≤ u. Das ist der Frobenius-Dreh aus Dots §2, hier mit U statt U_S: In der ursprünglichen binären Außenbasis seien ã_i die linken Werte, und R = (h_i) ∈ H³ erfülle Σ ã_i h_i = 0. Dann liegt Σ ã_i²h_i in S ⊆ K′, verschwindet auf Y (dort ist ã = μ_t·p mit p ∈ F₂³, also ã_i² = μ_t ã_i) und ist nach Lemma F nur für R = 0 null.

Mit n = 3k + g + d + e, u ≤ D ≤ g + d + q, q ≤ g + d und μ₀, g, e ≥ 0 ergibt sich als Identität linearer Formen

  **20m − 181k = (I1) + 18·(I2) + (I3) + 18·(I4) + 23·[D − u] + 30·[g + d + q − D] + 30·[g + d − q] + 3μ₀ + g + 60e ≥ 0.**

**Nachgerechnet** (`schranke.py`, Teil A, exakt). Mit r = 5m − k folgt 181r ≥ 885m. Ein Verfahren mit Nulltermen wird durch Streichen nur kürzer. Also

  **181·R_{F₂}(⟨3,2,m⟩) ≥ 885·m für jedes m,** Steigung ≥ 885/181 ≈ 4,889503.

Die Zeile ist scharf für das lineare Programm: g = e = 0, q = d, D = u = ρ_H = 2d, k = 20d, m = 181d erfüllt alle Zeilen mit Gleichheit. Das ist kein Verfahren, sondern die Ecke, an der die Konstante 24 gebraucht wird.

**Der Randtyp (hergeleitet).** Bei g = e = 0, d = 1, ρ_H = 1, n = 3k + 1, m = 9k + 2:
- k_H = 3n − 1 = m, also HP₁ = J und HP₂ = JP₁ = S.
- dim K₂(H) = 6n − dim S = (18k + 6) − (17k + 4) = k + 2. Davon sind 3 die Vielfachen der linearen Relation. Die übrigen k − 1 = h* entsprechen den Syzygien von J außerhalb der Koszul-Syzygien Δ(H³): Wegen J = HP₁ hat jede Syzygie von J Einträge in HP₁ und ist damit eine quadratische Relation auf H.
- D = d_Ω + q = 2 und u ≤ 2. Satz 1 gibt dim K₂(H) ≤ 24, bei u = 1 sogar ≤ 19. Also k ≤ 22, bei u = 1 k ≤ 17.

Das ist der Preis, der mit k wächst: Der Randtyp braucht h* = k − 1 Syzygien von J, die keine Koszul-Syzygien sind, und jede von ihnen verbraucht eine Fehlerdimension.

**Nachgerechnet (`schranke.py`, Teile B und C; Profilarithmetik).** Mit den Zeilen aus Dots Prüfer und der neuen Zeile 6n − dim S ≤ 24(g + d):

| m | k höchstens, bisher | k höchstens, neu | R mindestens, bisher | R mindestens, neu |
|---:|---:|---:|---:|---:|
| 209 | 23 | 22 | 1022 | 1023 |
| 218 | 24 | 23 | 1066 | 1067 |
| 227 | 25 | 24 | 1110 | 1111 |
| 371 | 41 | 40 | 1814 | 1815 |
| 380 | 42 | 41 | 1858 | 1859 |

Unter m = 209 ändert sich nichts. Bis m = 700 verbessert die neue Zeile 105 Breiten um eins. Das ist keine Profilliste; die Tafel zeigt nur, ab wo die Aussage greift.

## 7. Was die Rechnung zeigt

**Nachgerechnet.** Programme in `fable-randtyp-steigung/`, Rechnung über GF(2¹⁶) in einem Zufallsrahmen, die zweite Farbe in zwei Dritteln der Fälle die Frobenius-Farbe g^{[2]}, sonst zufällig.

- **Bekannte binäre Verfahren** (`grundverfahren.py`): Hopcroft–Kerr 5 bis 8, die binären 79er, 84er, 89er und Summen. Alle haben g = d = q = u = 0 und D = 0; der Defekt steckt allein in e. Alle Fehler sind null, K₂(H) = 0. An ihnen lässt sich Satz 1 nicht prüfen.
- **Testverfahren mit Defekten** (`erzeuger.py`, `stichprobe.py`, 600 Stück, zwei Startwerte). Ein binäres Verfahren ist dasselbe wie eine Familie von Matrizen T_L, L ∈ F₂^{3×2} ∖ 0, mit sechs linearen Bedingungen; die Länge ist Σ Rang T_L. Die Testverfahren entstehen, indem dieselbe Rang-eins-Matrix zu drei T_L mit L₁ + L₂ + L₃ = 0 addiert wird („bewegt“), und durch angehängte Terme mit gleichem rechten Faktor auf einer Fano-Geraden („Gerade“). Sie sind nicht minimal. Die Aussagen der §§2–5 gelten für jedes binäre Verfahren.
- **Geprüft wird je Verfahren:** Brent im Rahmen; Lemma F; (Ü1) und (Ü2); (P1) mit D ≤ g + d + q und dim L₀ = g + d; D = g + d_Ω + q; (P2) und (P2′); (P3) für eine Basis von J³₀; (P4) für drei zufällige T; die Ungleichungen von Satz 1 und (I1), (I4). Alle 600 bestehen.
- **Spannweite:** d bis 19, g bis 11, q bis 3, D bis 23, u bis 11, B bis 3. In 44 Verfahren ist B > 0, in 12 ist EE ≠ 0.
- **Grenze der Probe:** In keinem Verfahren ist ρ_H > 0 oder K₂(H) ≠ 0. Auch eine Suche über 100 638 weitere Testverfahren derselben Bauart (`suche_k2.py`, Summen mit n bis 10, davon 94 185 mit n ≥ 2; `ausgaben/suche-seed1.txt`, `-seed2.txt`) fand keines. Der Kernschritt von Satz 1 (Φ injektiv) und (P5) sind deshalb nur hergeleitet, nicht an echten Relationen nachgerechnet. Die Suche sagt nichts über besondere Verfahren; bei q hat dieselbe Bauart zunächst getäuscht (zweite Beobachtung unten).

**Nachgerechnet (zwei Beobachtungen zu q).**
- In allen 322 „bewegten“ und 59 unveränderten Verfahren ist q = 0, und C = K′P₁ ist unter a₁, a₂ invariant. In 113 der 219 Verfahren mit Geraden-Termen ist q > 0. q = 0 ist also kein Satz.
- Immer gilt N·(J + π(F^m)) + U ⊆ C ∩ F^Ω (hergeleitet aus (B), im Programm kontrolliert). q ist damit höchstens die Zahl der linearen Abhängigkeiten unter den Tensoren n_t ⊗ B_t, t ∈ Ω, die U nicht erklärt; n_t ist die Normale der Fano-Geraden der Stelle.

## 8. Wo die Technik steht

**Hergeleitet (Arithmetik, `schranke.py` Teil A).** An der Ecke g = e = 0, q = d, ρ_H = 2d gibt dim K₂(H) ≤ β·d die Zeilen m ≥ 9k + d und 2m ≥ 19k − (β − 6)d, zusammen m/k ≥ 9 + 1/(β − 4):

| β | m/k mindestens | Steigung mindestens |
|---:|---:|---:|
| 24 (Satz 1) | 181/20 | 4,88950 |
| 17 | 118/13 | 4,88983 |
| 12 | 73/8 | 4,89041 |
| 8 | 37/4 | 4,89189 |
| 6 | 19/2 | 4,89474 (= 93/19) |

β = 6 ist die Grenze dieser Art Argument: Die Vielfachen der linearen Relationen geben immer dim K₂(H) ≥ 3ρ_H, und ρ_H darf nach Dots (K+) bis 2d − 1 gehen. Die obere Seite 79/16 = 4,9375 liegt weit darüber.

**Vermutet (drei Hebel, keiner ausgeführt).**
1. **Fehler in F_ℛ sind umsonst.** An der Ecke ist U = D₁ fast gleich dem Frobenius-Relationsraum F_ℛ. Dots (NS) sagt, dass F_ℛ keine lineare Syzygie trägt. Das Fehlertripel E(h) = a × u(h) erfüllt a·E(h) = 0 und liegt in D₁³; liegt es in F_ℛ³, so ist es null. Der Rang der Fehler auf H ist damit höchstens 3(D − ρ_H) statt D. Grob gerechnet hebt das m/k von 9,050 auf etwa 9,07. Das wäre ein zweiter Eingang (Dots §3) für wenig Gewinn.
2. **6B.** Der Verlust entsteht, weil alle sechs Einträge von T in E gezwungen werden. Die Projektion T ↦ z(T) ist auf K₂(H) schon injektiv (P5); gebraucht würde eine Aussage, dass mit z ∈ E³ auch der Diagonalteil bis auf Fehler in E liegt. Mein Versuch über die Frobenius-Farbe scheiterte (§9).
3. **K₂(H) = ℛ·P₁ bis auf Fehler.** Für k = 1, g = 0 und d + e ≤ 2 leitet Dot in `chatgpt-f2-architektur.md` §1.2 her, dass ρ_H ≤ 1 ist und bei ρ_H = 1 der quadratische Kern genau aus den Vielfachen der einen linearen Relation besteht (übernommen, nicht geprüft). Gälte dim K₂(H) ≤ 3ρ_H + c·(g + d + q − ρ_H) allgemein, so wäre β nahe 6.

**Vermutet.** Bei minimalen Verfahren könnte q = 0 gelten; die Gegenbeispiele in §7 sind nicht minimal. Mit q = 0 gäben dieselben Zeilen m ≥ 46k/5, also Steigung 225/46 ≈ 4,8913. Einen Grund dafür habe ich nicht.

**Zur Formalisierung.** Satz 1 lebt in einem festen skalierten Rahmen und braucht aus der Binarität nur Lemma F. (I4) braucht zusätzlich die binäre Außenbasis. Die Zeilen (Ü1) und (Ü2) stehen im Hauptbaum. Neu zu schreiben wären 𝔻 und D₁ für K′ statt für S (in `SlopePairSpace.lean` steht die Fassung mit S), (P4) für beliebige Einträge und der Schluss von §5.

## 9. Was nicht geklappt hat

Einzelheiten in `versuche/V-RS-randtyp-steigung.md`.
- **q = 0 als Satz.** Alle zuerst gerechneten Testverfahren hatten q = 0 und ein invariantes C. Mit q = 0 fiele der Randtyp sofort. Gezielt gebaute Verfahren widerlegen es.
- **Halbierung von 6B über die Frobenius-Farbe.** Der Diagonalteil von Ψ(T) wird zu μ·κ + b₀·q(z) mit einem κ ∈ K′, das in keinem kleinen Raum liegt.
- **Ein Verfahren mit quadratischer Relation auf H.** Nicht gefunden, weder unter den Dateien noch in rund 100 000 erzeugten Testverfahren.
- **Reines Zählen.** Die Hilbert-Funktion von H im Randtyp (n, m, 17k + 4) widerspricht keiner Zählidentität; das war nach `fable-ersparnis-und-steigung.md` §8 zu erwarten.

## 10. Programme und Aufwand

Ordner `fable-randtyp-steigung/`, Python 3 mit numpy, eigene lineare Algebra über GF(2¹⁶). `run.sh` erzeugt `ausgaben/`.

| Programm | Inhalt |
|---|---|
| `lib.py` | Körper, Rang, Kern, Schnitt, Einlesen, direkte Summe |
| `raeume.py` | Rahmen, alle Räume der §§1–5, die Kontrollen als `assert` |
| `erzeuger.py` | Testverfahren mit Defekten |
| `grundverfahren.py` | Tafel der bekannten binären Verfahren |
| `stichprobe.py` | 300 Testverfahren je Startwert, Zählung |
| `suche_k2.py` | Suche nach ρ_H > 0 oder K₂(H) ≠ 0 |
| `schranke.py` | Zertifikat für 20m ≥ 181k, Profilauszählung, Randtyp |

Drei Rechenblöcke von zwölf: (1) Aufbau und erste Stichproben, zusammen unter 5 Minuten; (2) `run.sh`, 75 Sekunden; (3) `suche_k2.py`, zwei Läufe zu je 10 Minuten nebeneinander. Die Suche gehört nicht zu `run.sh`; der Aufruf steht dort als Kommentar.

Grenzen: Ränge über GF(2¹⁶) in einem Zufallsrahmen können kleiner ausfallen als im bewegten Rahmen; zwei Startwerte geben dasselbe Bild. Die Testverfahren sind weit von minimalen Verfahren entfernt.

## 11. Nächster Schritt

1. Gegenlesung von §§2–6. Zu prüfen sind vor allem (P1) (Surjektivität von f ↦ [b₀f]), (P4) und der Schluss K′ ∩ Θ(J³) = 0 in §5.
2. Hebel 1 aus §8 ausschreiben, wenn eine größere Zahl gewünscht ist; Hebel 2 und 3 brauchen eine neue Idee.
3. Die Frage, ob minimale binäre Verfahren q = 0 haben.

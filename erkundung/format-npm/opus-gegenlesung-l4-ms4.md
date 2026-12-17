Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung: Lücke L4 und Mehrschnitt (MS4) für L2 (Leser 1)

Auftrag: `erkundung/format-npm/auftrag-gegenlesung-l4-ms4.md`, Abschnitt „Leser 1“. Leser: Claude Code (Opus 5.5). Lesestand: `main` bei Commit `1fb66c74eeac0583500e8ec42e7a6098e8e4cdf1` (Merge von Pull Request #1496). (hergeleitet)

**Gelesen.** `CLAUDE.md`; den Auftrag; L4 = `opus-ch-luecken.md` §§1, 3 und 6 (dazu die Ergebniszeilen und §2 zur Einordnung); M = `chatgpt-l2-restprofile.md` ganz. Aus der Grundlage nach Bedarf: S1 = `chatgpt-stapleton-plus-eins.md` §§3–4.4 und die Stelle (10); S2 = `chatgpt-stapleton-plus-zwei.md`, nur die Stelle (Q-out) und Schritt 1 der Filterliste; `antigravity-stapleton-potential.md` §2.1 bis §2.1.2. `fable-delta-positiv.md` habe ich nicht geöffnet. (KZ) und (CH) gehen nur als Aussage ein, so wie L4 §1 sie wiedergibt. Alle Pfade liegen unter `erkundung/format-npm/`. Die Antwort von Leser 2 habe ich nicht gesehen. Aus dem Projektgedächtnis wurde mir nichts eingeblendet. (hergeleitet)

**Verbrauch.** Ein Rechenblock von unter einer Minute (Kontrollrechnung in Anhang A). Keine Subagenten, keine Fremdmodelle, kein Lean. (hergeleitet)

## Urteil

| Punkt | Gegenstand | Urteil |
|---|---|---|
| 1 | (CH-w), (CH*), Kneser-Kette (L4 §1) | **trägt.** Umformungen nachgerechnet. Die Kette gilt bei d = 5, a = 2, m ≥ 6 nach AG §2.1.2 und bei d = a = 3, m ≥ 4 nach dem eigenen Schluss in L4 §1. |
| 2 | L4 §3, sechs Schritte | **trägt.** Jeder Schritt ist nachgerechnet. Alle Werkzeuge sind bei d = 5, a = 2, m ≥ 6 anwendbar, ihre Voraussetzungen sind geprüft (Abschnitt 2). |
| 3 | M §1, Konstanz von S′ | **trägt.** Die Kürzung von diag(u₀) stimmt: D^∨ = diag(u₀)D₀ und Ŵ* = diag(u₀)W₀*. Die Blockzerlegung von D₀ ist über K definiert, und dim S₀ = j. |
| 4 | M §2, Rangbudget je Schnitt | **trägt.** S′⊗T* ⊆ 𝓡 ist S1 (5) unter U = Y^a ≅ T⊗Y. dim 𝓡 = rk M = dim P = am + l. Die Minoren sind Polynome über K in jeder Karte, also gilt die Schranke an jedem p ≠ 0 und für jedes v ∈ p^⊥. |
| 5 | M §2, gemeinsame rechte Richtung | **trägt.** Jede Zeile [A_i(p₀)⊗B_i(v)] wird in drei Zeilen der festen Punkte p₁, p₂, p₃ zerlegt. Benutzt werden nur die drei Schranken an diesen Punkten. Für p′_i wird keine Schranke benutzt. |
| 6 | M §2, Erzeugung | **trägt.** Die Brent-Identität bei A = xp₀, B = vyᵀ gibt xyᵀ. Jede Form auf X⊗Y ist eine Kombination der Zeilen L_t(p₀)⊗B_t(v), also auch jede Form auf E⊗Y. |
| 7 | M §3, Zusammensetzung | **trägt, relativ** zu S1, S2, (KD), (K-DG), (KZ)/(CH) und zur Restliste L4 §6. 3m ≤ (m+2) + 9 gibt m ≤ 5, also fallen beide Profile für jedes m ≥ 6. Daraus folgt R_K(⟨4,4,m⟩) ≥ 8m + 4. Die Vollständigkeit der Restliste habe ich nur teilweise nachgerechnet (Abschnitt 7). |
| 8 | Reichweite bei a = 2 | **trägt.** (MS4) gilt bei dim E = a = 2 (n = 4 oder 5, p = 3) für Profile mit Δ = 0 unverändert in der Form a·m − dim D_E ≤ a·B_*, also a·m − j ≤ a·B_*. Kein Schritt ändert sich in der Sache, nur die Zahlen (Abschnitt 8). |

Kein Punkt trägt nicht. Die Abbruchregel kam nicht zur Anwendung. (hergeleitet)

## 1. (CH-w), (CH*) und Kneser-Kette

**übernommen (L4 §1, S1 §§3–4.1).** Bezeichnungen: d = n − 1, a = p − 1, ρ = d + u, l = ρ + q, B_* = l − aw, σ_w = w − (h − d²). (CH) lautet (a − 1)B_* ≥ ad − ρ. Der Stern (S1 (2)) lautet h ≥ (d−1)ρ + δ + (d−2)q/2, bei d = 3 schärfer h ≥ 2ρ + δ + t mit q ≤ 2t.

**hergeleitet.** (CH-w): Setzt man ein, so wird (CH) zu (a−1)(d + u + q − aw) ≥ (a−1)d − u. Das ist gleichwertig zu a(a−1)w ≤ (a−1)(u+q) + u = au + (a−1)q. Das stimmt mit L4 überein.

**hergeleitet.** (CH*): Aus der Definition von σ_w und dem Stern folgt w = h − d² + σ_w ≥ −d + (d−1)u + δ + (d−2)q/2 + σ_w. Setzt man das in (CH-w) ein und teilt durch a(a−1) > 0, erhält man δ + σ_w + (d − 1 − 1/(a−1))u + ((d−2)/2 − 1/a)q ≤ d. Bei d = 3 tritt t ≥ ⌈q/2⌉ an die Stelle von q/2. Die vier Tabellenzeilen habe ich einzeln nachgerechnet: L4 (5,2) gibt 3u + q, L3 (4,2) gibt 2u + q/2, L1 (3,2) gibt u + ⌈q/2⌉ − q/2, L2 (3,3) gibt 3u/2 + ⌈q/2⌉ − q/3. Alle stimmen.

**hergeleitet.** Kette bei n = 6, p = 3 (d = 5, a = 2). L4 übernimmt (K-DG-Kette) aus AG §2.1.2. Die Voraussetzungen e = d, d ≥ 4, a ≥ 2 und m ≥ d + 1 = 6 sind erfüllt. Ich habe den Beweisschritt von AG bei diesen Werten nachgerechnet. Angenommen, σ_w < 5 − l/2. Dann ist σ_w ≤ 4 = d − 1, und w ≤ l/2 < 5 − σ_w gilt wegen B_* ≥ 0. Das sind die Voraussetzungen von (K-DG) mit σ_w. Weiter gilt j ≥ m − 5 + 4u + δ + 3q/2 + σ_w und damit (5 − σ_w + j) − l ≥ m − 5 + 3u + δ + q/2 ≥ 1. Beide Terme im Minimum von (K-DG) liegen also über l, ein Widerspruch. Das ergibt 2σ_w ≥ 10 − l.

**hergeleitet.** Kette bei d = a = 3 (L4 §1, eigener Schluss für n = p = 4). Aus σ_w < 3 − l/3 und l ≥ 3 folgt σ_w ≤ 1 ≤ d − 1, und w ≤ l/3 < 3 − σ_w gilt wegen B_* ≥ 0. Die Voraussetzungen von (K-DG) sind also erfüllt. Der verschärfte Stern gibt j = m + h − 9 + σ_w ≥ m − 3 + 2u + δ + ⌈q/2⌉ + σ_w. Daraus folgt 3 − σ_w + 2j − l ≥ 2m − 6 + σ_w + 3u + 2δ + (2⌈q/2⌉ − q), was für m ≥ 4 positiv ist (σ_w ≥ 0 nach S1 (4)). Zusammen mit 3(3 − σ_w) > l widerspricht das (K-DG). Das Ergebnis stimmt mit AG §2.1.3 Punkt 4 überein, wo dieselbe Rechnung bei m = 5 steht. Die Kette σ_w ≥ 3 − l/3 gilt.

## 2. L4 §3

**hergeleitet.** Anwendbarkeit bei d = 5, a = 2, m ≥ 6, Länge 9m + 5:

- (CH) verlangt m ≥ d, erfüllt.
- (K-DG-Kette) verlangt e = d, d ≥ 4, a ≥ 2 und m ≥ 6, erfüllt (Abschnitt 1).
- S1 (1) gilt ohne Bedingung.
- S1 (7) verlangt j ≤ m + d − 1, also w ≤ d − 1. Es wird nur bei w = 0 benutzt.
- S1 (10) verlangt s ≥ 2. Es wird in Schritt 4 mit s ≥ 6 benutzt.
- (Q-out) (S2 §3.1) verlangt s > 0, Schranke Q_n − 1 = d(d+3)/2 = 20. Es wird nur im Fall s > 0 benutzt.

S1 (7) in Profilform: j + B_* = m + w + l − aw ≥ m + d + a − 1 ist gleichwertig zu l ≥ d + a − 1 + (a−1)w. Das ist die Form in L4.

**hergeleitet.** Die Schritte im Einzelnen:

1. (CH*) bei (5, 2): δ + σ_w + 3u + q ≤ 5.
2. Die Kette mit l = 5 + u + q gibt 2σ_w ≥ 5 − u − q.
3. Das Doppelte von 1 zusammen mit 2 gibt 2δ + 5 − u − q + 6u + 2q ≤ 10, also 2δ + 5u + q ≤ 5. Daraus folgt u ≤ 1, und u = 1 erzwingt δ = q = 0.
4. Bei δ = 0 gibt S1 (1) ρ ≤ k ≤ ρ, also k = 5 + u ≤ 6. Dann ist s = 2m − k ≥ 6, und (10) verlangt k ≥ 9, ein Widerspruch. Also ist δ ≥ 1 und damit u = 0, ρ = 5, δ ≤ 2 und q ≤ 5 − 2δ.
5. Im Fall s > 0 gilt k + l ≤ (5 + 4δ) + (10 − 2δ) = 15 + 2δ ≤ 19 < 20.
6. Im Fall s = 0 ist k = 2m ≥ 12 und k ≤ 5 + 4δ ≤ 13. Weil k gerade ist, folgt k = 12, m = 6, δ = 2 und q ≤ 1.
   - Bei q = 0: Aus 1 folgt σ_w ≤ 3, aus 2 folgt σ_w ≥ 5/2, also σ_w = 3. Der Stern gibt h ≥ 20 + 2 = 22, also w = h − 22 ≥ 0. (CH-w) gibt 2w ≤ 0, also w = 0. S1 (7) verlangt dann l ≥ 6, aber l = 5.
   - Bei q = 1: Aus 1 und 2 folgt σ_w = 2. Der Stern gibt h ≥ 23,5, also h ≥ 24 und w = h − 23 ≥ 1. (CH-w) gibt 2w ≤ 1, ein Widerspruch.

Kein Schritt hängt von m über die genannten Bedingungen hinaus ab. Der Schluss gilt für jedes m ≥ 6, relativ zu S1, S2 (Q-out), (K-DG) und (CH). (hergeleitet)

## 3. M §1: Konstanz des Ausgabedualraums

**übernommen (S1 §§3, 4.3).** u = A_{x₀} ist koordinatenweise nichtnull, Ŵ = W diag(u), 𝒦 = ker Ŵ, D^∨ = (𝒜𝒦)^⊥, G = 𝒜D^∨, R = (Ŵ*)⁻¹G. W hat die Spalten O_t über K, ist also W₀ aus M.

**hergeleitet.** Kürzung. Es gilt 𝒦 = diag(u)⁻¹(𝒦₀⊗F). Weil das Hadamard-Produkt kommutiert, ist 𝒜𝒦 = diag(u)⁻¹𝒜(𝒦₀⊗F). Unter der Standardpaarung gilt ⟨y, u⁻¹c⟩ = ⟨u⁻¹y, c⟩, also D^∨ = diag(u)D₀ mit D₀ = (𝒜(𝒦₀⊗F))^⊥. Ebenso G = diag(u)𝒜D₀. Δ = 0 heißt G = D^∨, also 𝒜D₀ = D₀, weil diag(u) invertierbar ist. Aus Ŵ = W₀diag(u) folgt Ŵ* = diag(u)W₀*. Darum ist (Ŵ*)⁻¹(diag(u)D₀) = (W₀*)⁻¹D₀. Der Faktor kürzt sich, wie M sagt.

**hergeleitet.** Blockzerlegung. Die Klassen I_ν sind die Klassen der Relation „q_x(t) = q_x(t′) für alle x“. Für je zwei Klassen ist die Menge der x mit gleichem Wert ein echter Unterraum. Über dem unendlichen F trennt also ein x alle Klassen. Weil D₀ unter 𝒜 stabil ist, ist es auch unter den Polynomen in q_x stabil. Lagrange-Interpolation gibt 1_{I_ν} ∈ F[q_x], also D₀ = ⊕_ν (D₀ ∩ F^{I_ν}). Für y ∈ (𝒦₀⊗F)^⊥ mit Träger in I_ν gilt ⟨y, q_xκ⟩ = c_ν(x)⟨y, κ⟩ = 0. Mit 1 ∈ 𝒜 folgt D₀ ∩ F^{I_ν} = (𝒦₀⊗F)^⊥ ∩ F^{I_ν} = (𝒦₀^⊥ ∩ K^{I_ν})⊗F, denn Schnitte über K definierter Räume vertauschen mit Skalarerweiterung. Die Partition ist eine endliche kombinatorische Größe, der Koordinatenraum K^{I_ν} ist also über K definiert, auch wenn man die Partition über F bestimmt. Weil W₀ surjektiv ist, ist W₀* injektiv mit Bild 𝒦₀^⊥. Also gilt S′_F = S₀⊗F mit dim_K S₀ = dim D₀ = dim G = j.

**hergeleitet.** Bemerkung ohne Einfluss auf das Urteil: Die Partition hängt über 𝒜 von P₀ ab. Für (MS4) wird S₀ aber nur an einem einzigen generischen Punkt gebraucht (Karte p₀ = 1). Auf andere Karten kommt man über die Minoren (Abschnitt 4), nicht über S₀ an einem zweiten Punkt.

## 4. M §2: Rangbudget je Schnitt

**hergeleitet.** Inklusion und Dimension. In S1 ist M: X⊗U → P, U = Y^a. Mit der Basis v_i = e_i − z_ie₀ von T = P₀^⊥ gilt U ≅ T⊗Y über η ↦ Σ v_i⊗y_i. Darum ist (X⊗U)* ≅ (X⊗Y)*⊗T*. Unter dieser Gleichsetzung ist R^{⊕a} = S′_F⊗T*, und S1 (5) ist genau S′_F⊗T* ⊆ row M = 𝓡. Die t-te Koordinatenform von M ist x⊗η ↦ u_t⁻¹α_t(xP₀)β_t(Σ v_iy_iᵀ) = u_t⁻¹·(L_t(P₀)⊗B_t|_T)(x⊗η). Der Zeilenraum der rohen Zeilen ist also gleich row M, nicht nur generisch. Schließlich gilt dim 𝓡 = rk M = dim P = b + l = am + l. Daraus folgt B_* = am + l − aj, wie in S1 §4.3. Bei den L2-Profilen ist B_* = 3m + 9 − 3(m+2) = 3.

**hergeleitet.** Schranke am generischen Punkt. S′⊗T* liegt im Kern der Abbildung 𝓡 → Q_E⊗T* (Einschränkung auf E⊗Y, dann modulo D_E). Das Bild hat also Dimension höchstens (am + l) − aj = B_*.

**hergeleitet.** Spezielle Punkte. In der Karte p₀ = 1 mit der Basis e_j − p_je₀ von T sind die Einträge der Zeilen [A_i(p)⊗B_i(e_j − p_je₀)] modulo des konstanten D_E Polynome in p₁, p₂, p₃ mit Koeffizienten in K. Am generischen Punkt (1, z) ist der Rang höchstens B_*. Also verschwinden alle (B_*+1)-Minoren identisch, und die Schranke gilt an jedem Punkt mit p₀ ≠ 0 über jeder Erweiterung. Nun sei p_s = 1 eine andere Karte. Am generischen Punkt dieser Karte ist p₀ ≠ 0. Dort geht man durch Skalierung p ↦ p/p₀ zu einem Punkt der Karte 0 über, dabei gilt A_i(λp) = λA_i(p) und T bleibt gleich. Der Basiswechsel in T ist invertierbar. Der generische Rang in Karte s ist also höchstens B_*, und die Minoren von Karte s verschwinden ebenfalls identisch. Jedes p ≠ 0 liegt in einer der p Karten. Für v ∈ p^⊥ ist v eine Kombination der Kartenbasis von T. Die Auswertung bei v ist eine lineare Abbildung (E⊗Y)*⊗T* → (E⊗Y)*, die D_E⊗T* auf D_E abbildet. Das gibt (Schnitt). An keinem speziellen p wird eine Normierung u_t ausgewertet. Das ist richtig, wie M sagt.

## 5. M §2: gemeinsame rechte Richtung

**hergeleitet.** A_i: V_K* → E*, p ↦ L_i(p)|_E, ist K-linear. Es gilt dim V* = 4 > 3 = dim E*, also gibt es ein κ_i ≠ 0 im Kern über K. Man wählt v mit κ_i(v) ≠ 0 für alle i. Das geht über einer rein transzendenten Erweiterung L, weil es nur endlich viele i gibt. Dann wählt man p₁, p₂, p₃ als Basis von v^⊥ ⊂ V_L* und p₀ mit p₀v = 1. Für p′_i = p₀ − κ_i/κ_i(v) gilt p′_iv = 0 und A_i(p′_i) = A_i(p₀). Mit p′_i = Σ_j c_{ij}p_j folgt A_i(p₀)⊗B_i(v) = Σ_j c_{ij}·A_i(p_j)⊗B_i(v). Jeder Summand ist ein Vielfaches einer Zeile des Schnitts am festen Punkt p_j, und v ∈ p_j^⊥.

Der Schluss benutzt also nur die drei Schranken (Schnitt) an p₁, p₂ und p₃. Diese drei Punkte hängen nicht von i ab. Die Koeffizienten c_{ij} hängen von i ab. Das schadet nicht, denn es wird nur verwendet, dass jede Zeile im Summenraum Σ_j span_t{[A_t(p_j)⊗B_t(v)]} liegt. Dieser Raum hat Dimension höchstens 3B_*. Für p′_i selbst wird keine Rangschranke benutzt und keine addiert. Die Frage aus M §3 (iii) ist damit verneint. (hergeleitet)

## 6. M §2: Erzeugung

**hergeleitet.** Für A = xp₀ (n × p) und B = vyᵀ (p × m) gilt AB = (p₀v)xyᵀ = xyᵀ. Die Brent-Identität ist eine Polynomidentität über K und gilt deshalb über L. Sie gibt x⊗y = Σ_t L_t(p₀)(x)·B_t(v)(y)·O_t. Für φ ∈ (X⊗Y)* folgt φ = Σ_t φ(O_t)·L_t(p₀)⊗B_t(v) als Bilinearform, denn beide Seiten stimmen auf allen x⊗y überein. Jede Form auf E⊗Y lässt sich auf X⊗Y fortsetzen. Die Zeilen A_t(p₀)⊗B_t(v) spannen also (E⊗Y)*_L ganz auf, und ihre Klassen spannen Q_E⊗L auf. Mit Abschnitt 5 folgt dim Q_E = 3m − dim D_E ≤ 3B_*, also (MS4).

## 7. M §3: Zusammensetzung

**hergeleitet.** Die Restriktion S₀ → D_E ist surjektiv, also dim D_E ≤ j = m + 2. Mit B_* = 3 folgt 3m ≤ m + 2 + 9, also 2m ≤ 11 und m ≤ 5. Beide Profile (k = 6 und k = 7) haben σ_w = 0. Wegen 0 ≤ Δ ≤ σ_w (AG §2.1, aus S1 (4)) ist dann Δ = 0, und §1 von M ist anwendbar. Die Profilwerte habe ich nachgerechnet: w = h − 9 + σ_w = 2, l = 9, B_* = l − 3w = 3. Das Argument unterscheidet nicht nach k und benutzt weder (KZ)-Gleichheit noch die Überlappung ι. Die (KZ)-Nachrechnung in M §1 geht in den Ausschluss nicht ein. Ich habe sie nicht nachgerechnet.

**hergeleitet.** Folgerung für R_K. Angenommen, R_K(⟨4,4,m⟩) ≤ 8m + 3 für ein m ≥ 6. S1 schließt jede kürzere Länge aus (L4 §1, übernommen), also hat eine minimale Zerlegung die Länge 8m + 3 = (n+p)m + d. Nach der Restliste hat sie eines der zwei Profile, und (MS4) schließt beide aus. Also gilt R_K(⟨4,4,m⟩) ≥ 8m + 4 für m ≥ 6 und jeden Körper K, relativ zu S1, S2, (KD), (K-DG), (KZ)/(CH), (HK+)/(P-sub) und S1 §7.3/§7.4 (Übertragung auf a = 3), so wie L4 §6 sie verwendet.

**hergeleitet (teilweise).** Restliste L4 §6. Nachgerechnet habe ich Schritt 6 mit u = 0: Für q = 0, …, 6 lassen (CH*) und die Kette σ_w ≥ ⌈(6 − q)/3⌉ genau (q, δ) ∈ {(0,1), (3,1), (4,1), (6,2)} zu. Bei q = 6 braucht das den Schur-Filter q ≤ 4 für δ = 1. Nachgerechnet habe ich auch die Werte des Profils (6,2): t = 3, h ≥ 11, w ≤ 2 nach (CH-w), k ∈ {5, 6, 7}, sowie die Fälle u = 1 und u ≥ 2. Die Ausschlüsse durch (HK+)/(P-sub) (k = 5) und durch S1 §7.3/§7.4 habe ich nicht nachgerechnet, ebenso wenig die volle Abzählung. (offen)

## 8. Reichweite bei a = 2

**hergeleitet (nur Lesung).** Ich lese M für n ∈ {4, 5}, p = 3, a = 2, dim E = 2, und halte dabei X = K^n und V = K^p auseinander. In M haben beide Dimension 4.

- §1 benutzt nur Δ = 0, 1 ∈ 𝒜 und W₀ über K, nicht n, p oder a.
- Das Rangbudget gilt mit B_* = am + l − aj, mit T = p^⊥ der Dimension a und mit p = 3 Karten.
- Der Kernschritt braucht dim V* = a + 1 > a = dim E*. Das ist genau die Wahl dim E = a, und sie ist möglich, weil n ≥ a.
- v^⊥ hat Dimension a, also gibt es a Schnitte p₁, …, p_a. Die Erzeugung braucht nur p₀v = 1.

Daraus folgt a·m − dim D_E ≤ a·B_*, und mit dim D_E ≤ j folgt a·m − j ≤ a·B_*, für jedes Profil mit Δ = 0. In der Sache ändert sich kein Schritt, nur die Zahlen: 4 → p Karten, 3 → a Schnitte, dim E = 3 → a. Was sich ändert, ist allein §3 von M, also welche Profile Δ = 0 haben und welche Werte j und B_* sie haben. Ob die Ungleichung Profile von L1 oder L3 trifft, habe ich nicht untersucht (keine neue Herleitung). (offen)

## 9. Kleinere Anmerkungen ohne Einfluss auf das Urteil

- M §1 schreibt D₀ für (𝒜(𝒦₀⊗F))^⊥. In S2 und L4 §6 bezeichnet D₀ etwas anderes. Bei Weiterverwendung sollte man umbenennen. (hergeleitet)
- M §1 setzt X_K = V_K = K⁴. Bei Übertragung auf n ≠ p muss man die Räume trennen (Abschnitt 8). (hergeleitet)
- Die Kopfzeile von M nennt „Renormalisierung und gemeinsames rechtes v“ als fehlenden Schritt. Beide sind hier gelesen (Abschnitte 3–5). (hergeleitet)

## Anhang A: Kontrollrechnung

**hergeleitet (Rechnung).** Das Skript lag im Scratchpad und wurde nicht ins Repo gelegt. Es nimmt die Zerlegung Strassen⊗Strassen von ⟨4,4,4⟩ (Länge 49), prüft die Brent-Identität und rechnet über F_q mit q = 2³¹ − 1 an zufälligen Punkten P₀ = (1, z) die Größen von S1 aus. Ergebnis an zwei unabhängigen Punkten:

- b = 12, l = 21, j = 9, Δ = 0, B_* = 6;
- rk 𝓡 = 33 = am + l, und R⊗T* ⊆ 𝓡;
- R ist an beiden Punkten derselbe Raum, wie die Konstanz in M §1 erwarten lässt;
- für ein zufälliges E der Dimension 3 ist dim D_E = 9, also 3m − dim D_E = 3 ≤ 18.

Die Schnittdimension modulo D_E ist 3 ≤ B_*, an speziellen Punkten (p₀ = 0 bzw. p = (1, 0, 0, ∗)) und für v ∈ p^⊥. Die Spur-1-Zeilen spannen (E⊗Y)* (Rang 12). Die Rechnung ist eine Plausibilitätsprobe an einer Zerlegung, die nicht die Länge 8m + 3 hat. Sie ist kein Beleg für die Allgemeinheit. (hergeleitet, Rechnung)

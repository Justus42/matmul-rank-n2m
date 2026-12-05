Denkt nach 17 Min. und 20 Sek.

Außerhalb der Stufen, ungeprüft, kein Status.

rk ρ ≥ 3 bei u = 3: Ergebnis der eigenen Rechnung
0. Ergebnis

offen — Die Herleitung von rk ρ ≥ 3 ist mir nicht gelungen. Die Ränge 1 und 2 sind weiterhin nicht ausgeschlossen, ein Gegenbeispiel habe ich auch nicht. Nichts von dem Folgenden ist maschinell nachgerechnet.

hergeleitet (Prosa) — Neu gegenüber D und C40 sind fünf Punkte:

Die Umformung Ψ = Id − N und rk ρ ≥ rk Ψ stimmen (§1).
Die Schranke 3 wäre scharf: Es gibt eine zulässige Instanz mit u = 3, rk ρ = 3 und dim D_inv = 12 (§2). Der Befund „stets rk ρ ≥ 4" ist also ein Stichprobeneffekt.
Eine Blockungleichung über „dichte" Stellenmengen liefert dim D_inv ≥ 12 für eine Teilklasse und verkleinert die offene Frage auf Systeme mit sechs Stellen (§3).
D_inv^⊥ hat eine explizite duale Beschreibung (§4).
Der Eigenwertweg kann aus den Identitäten für N_i T_j allein nicht folgen (§1).
1. Prüfung von Ψ = Id − N

hergeleitet (Prosa) — Die Umformung stimmt.

W_0 = n·U³ hat Dimension 9, weil n· auf 𝒯 ⊇ U³ injektiv ist. Also ist dim Q = 3, und [t] ↦ (n·t)‾ ist eine Bijektion T_0 → Q.
Die Abbildung s ↦ (n×s)‾ verschwindet auf U³ (Komponenten n_j x_k − n_k x_j ∈ W_0) und auf nE.
Mit n×(c×t) = c(n·t) − n_c t folgt Ψ(e_i ⊗ q) = e_i ⊗ q − Σ_j e_j ⊗ N_i T_j q. Der Block (j,i) von N ist also N_i T_j.
Σ_i N_i T_i q = (n·t)‾ = q, also tr N = 3 und tr Ψ = 6.
Ψ ist die Verkettung von ρ mit der Abbildung E³/𝒦 → Q³, daher rk Ψ ≤ rk ρ.

hergeleitet (Prosa) — Zwei Einschränkungen dieses Wegs:

Die Abbildung E³/𝒦 → Q³ geht von Dimension 15 nach 9 und hat einen Kern der Dimension ≥ 6. Die Aussage dim ker(Id − N) ≤ 6 ist daher hinreichend, aber stärker als nötig.
Die Identitäten für die Blöcke N_i T_j schließen nicht einmal Rang 1 aus. Abstraktes Modell: Q = F³ mit Basis q_0, q_1, q_2, X = Q³, T_j die Einbettung des j-ten Summanden, N_i T_j := δ_ij·id − 2E_ji. Dann ist Σ_i N_i T_i = id und Ψ(e_i ⊗ q_b) = 2δ_ib Σ_j e_j ⊗ q_j. Dieses Ψ hat in Charakteristik ≠ 2 Rang 1 und erfüllt (40.7).

Der Eigenwertweg braucht also die multiplikative Struktur von E, etwa die Kommutativität n_l n_j = n_j n_l wie in (40.10).

2. Instanz mit u = 3 und rk ρ = 3

hergeleitet (Prosa) — Konstruktion als direkte Summe Ω = Ω_1 ⊔ Ω_2 mit 9 und 3 Stellen und V = V_1 ⊕ V_2. Dann zerfallen 𝓛, 𝒯, U_max und D_inv blockweise. Der Körper braucht mindestens 9 Elemente.

Neunerblock. Seien x_1, …, x_9 ∈ F verschieden.

A^ω = (x_ω³, 1, 0), B^ω = (0, x_ω³, 1), also n^ω = (1, −x_ω³, x_ω⁶) ≠ 0.
M_1 = {(p(x_ω))_ω : deg p ≤ 2}, V_1 = M_1^⊥, dim V_1 = 6.
κ_1(ζ) = ζ_0 − x³ζ_1 + x⁶ζ_2 durchläuft alle Polynome vom Grad ≤ 8 genau einmal. Also ist κ_1 bijektiv und damit 𝓛_1 bijektiv (D §2).
Σ(A_i M_1 + B_i M_1) besteht aus den Polynomen vom Grad ≤ 5, also dim U_1 = 9 − 6 = 3.
Dann ist 𝒯_1 = U_1³ aus Dimensionsgründen und D_1 = ℋ_1 mit dim D_1 = 9. Das ist das Argument von D §4 mit 9 statt 12 Stellen.

Dreierblock. Stellen α, β, γ, V_2 = {v : v^α + v^β + v^γ = 0}, Parameter p, q, r ≠ 0 mit p ≠ qr.

Stelle	A	B	n
α	e_1	e_1 − p e_2	−p e_0
β	e_0	q e_2	−q e_1
γ	r e_0 + e_1	e_1	r e_2
Die Normalen sind unabhängig, also ist κ_2 und damit 𝓛_2 bijektiv.
U_2 = {z : Σ z^ω A^ω = 0 = Σ z^ω B^ω} führt auf z^γ(p − qr) = 0, also U_2 = 0.
𝒯_2 = {t : Σ t^ω×A^ω = 0 = Σ t^ω×B^ω} hat die Parameterform t^α = (σ, −qrθ/p, −τ), t^β = (pσ/q, −rθ, −rτ), t^γ = (−σ, θ, τ). Einsetzen bestätigt beide Summen.
Die Zeilen (g_i | h_i) von (−t×B | t×A), als Funktionen auf (α, β, γ), sind:
Zeile 0: (−τ − qrθ, qrθ, τ | τ, 0, −τ)
Zeile 1: (−pσ, pσ, 0 | 0, −rτ, rτ)
Zeile 2: (−σ, 0, σ | σ, rθ, −σ − rθ)
Ihr Spann ist D_2 = span{v_1, v_2, v_3} mit v_1 = (−1,0,1 | 1,0,−1), v_2 = (−1,1,0 | 0,0,0), v_3 = (0,0,0 | 0,−1,1). Also ist dim D_2 = 3, während V_2 ⊕ V_2 Dimension 4 hat.

hergeleitet (Prosa) — Zusammen: dim V = 8, 𝓛 ist bijektiv, U_max = U_1 ⊕ 0 hat Dimension 3, und die neun n_i u_l spannen E_1 auf. Die Voraussetzungen aus D §1 gelten also. Es ist dim D_inv = 9 + 3 = 12 und rk ρ = 3.

In den Koordinaten (σ, θ, τ) → (v_1, v_2, v_3) hat L_c die Determinante r(qr − p)·c_0 c_1 c_2. (L) gilt also genau für c außerhalb der drei Ebenen des Dreierblocks. Für festes t hat (E) die Determinante r(qr − p)·στθ. Außerdem ist hier rk Ψ = rk ρ = 3.

offen — Die Instanz sollte mit claudecode-m11-dinv.py geprüft werden, etwa mit x_ω = 1, …, 9, p = q = 1, r = 2 über GF(2³¹ − 1). Erwartet wird (u, dim D_inv, rk ρ) = (3, 12, 3). Ob solche Blocksummen in einem vollständigen Verfahren auftreten können, liegt außerhalb von D §1.

3. Blockungleichung

hergeleitet (Prosa) — Ein „System der Größe k" habe 3k Stellen, dim V = 2k und bijektives 𝓛. D §§2–3 und C40 §4.1 benutzen die Zahl 12 nicht. Für jede Teilmenge Ω' gilt dim(V ∩ E_Ω') ≤ 2|Ω'|/3, weil 𝓛 auf (V ∩ E_Ω')³ injektiv nach E_Ω'² abbildet. Ω_1 heiße dicht, wenn |Ω_1| = 3k_1 und Gleichheit gilt.

Sei Ω_1 dicht, V_1 = V ∩ E_{Ω_1} und V_2 = V|_{Ω∖Ω_1}. Dann sind (Ω_1, V_1) und (Ω∖Ω_1, V_2) wieder Systeme, denn 𝓛_1 ist injektiv und 𝓛_2 surjektiv bei gleichen Dimensionen. 𝓛^{-1} ist blockdreieckig:

Für w mit Träger in Ω_1 ist Θ_i(w) = Θ_i^{(1)}(w).
Für alle w ist Θ_i(w)|{Ω∖Ω_1} = Θ_i^{(2)}(w|{Ω∖Ω_1}).

Daraus folgt


$$\dim D_{\rm inv}\ \ge\ \dim D^{(1)}_{\rm inv}+\dim D^{(2)}_{\rm inv}.$$

hergeleitet (Prosa) — Jedes System der Größe 1 hat dim D_inv ≥ 3.

Bei u = 1 ist D_inv = ℋ.
Bei u = 0 ist dim 𝒯 = 3. Das Argument von C40 §4.1 gibt eine generische Richtung c mit 𝒯 ∩ cE = 0 und n_c ohne Nullkoordinate. Dann ist Θ_c injektiv.

Folgerung: Lässt sich Ω so in vier Tripel zerlegen, dass jede Anfangsvereinigung dicht ist, dann ist dim D_inv ≥ 12, unabhängig von u.

hergeleitet (Prosa) — Direkte Summen geben notwendige Teilaussagen. Sei (k,u) die Aussage „rk ρ ≥ 3 für Systeme der Größe k mit dim U_max = u". Durch Anfügen eines Dreierblocks mit u = 1 folgt (4,3) ⟹ (3,2) ⟹ (2,1). Ein solcher Block ist zum Beispiel (A,B) = (e_0,e_1), (e_1,e_2), (−e_0−e_1, −e_1−e_2) mit V = 1^⊥. Die Aussage (1,0) gilt nach dem vorigen Absatz.

offen — Schon (2,1) habe ich nicht entschieden: sechs Stellen, dim V = 4, u = 1.

4. Duale Form

hergeleitet (Prosa) — Sei M = V^⊥. Dann ist 𝒯^⊥ = A×M³ ⊕ B×M³. Ein Paar (α,β) ∈ E² liegt genau dann in D_inv^⊥, wenn e_i×(βA − αB) ∈ 𝒯^⊥ für alle i gilt. In Matrixform heißt das [βA − αB]× = C_1[A]× + C_2[B]_× mit C_1, C_2 ∈ M^{3×3}. Auswerten auf A und B gibt (C_1 − β)n = 0 = (C_2 + α)n. Die Zeilen von C_1 − β und C_2 + α liegen also in span(A,B). Der Rest der Gleichung erzwingt einen gemeinsamen Mittelterm b. Ergebnis:


$$D_{\rm inv}^{\perp}=\{(\alpha,\beta):\ \exists\,a,b,d\in E^3:\ \beta\delta_{ij}+a_iA_j+b_iB_j\in M,\ \ -\alpha\delta_{ij}+b_iA_j+d_iB_j\in M\ \ \forall i,j\}.$$

Triviale Lösungen sind α, β ∈ M mit a = b = d = 0. Es gilt rk ρ = 7 − dim(D_inv^⊥/M²). Die Zielaussage lautet dual: Der Raum der nichttrivialen Lösungen ist höchstens vierdimensional.

An der Instanz aus §2 kontrolliert: D_2^⊥ = M² ⊕ F·((0,0,1),(0,1,1)), passend zur direkten Rechnung.

hergeleitet (Prosa) — Für Dreierblöcke mit unabhängigen Normalen liefert die duale Form: dim D_2 = 3 gilt genau dann, wenn es zu jeder Stelle κ ein Büschelelement a_κ = λ_κ A + μ_κ B gibt, das an den beiden anderen Stellen in der Ebene der Stelle κ liegt. In §2 sind das A, B und A − B. Zwei dieser Büschelelemente können nicht übereinstimmen. Sonst läge ein Vektor ≠ 0 in allen drei Ebenen.

5. Die fehlende Aussage

offen — Es fehlt (L) für eine einzige generische Richtung im Sinn von (40.2). Nach Normierung c = e_0 (n_0 ohne Nullkoordinate, U^{(0)} = U) lautet sie:

Es gibt kein ξ ∈ U∖{0} und kein τ ∈ E mit τA_1 − ξA_0 n_2/n_0, τB_1 − ξB_0 n_2/n_0, τA_2 + ξA_0 n_1/n_0, τB_2 + ξB_0 n_1/n_0 ∈ V.

Das ist (S_0) mit y = ξ/n_0 und gleichwertig zu H(0,U) ∩ im Θ_0 = 0, also (40.3).

Eine dritte Fassung: 𝒳 ist der Raum der V-wertigen linearen Syzygien F = λF¹ + μF² des Büschels λA + μB, über g = F², h = −F¹. Es darf kein solches F mit nullter Komponente F_0 = (λA_0 + μB_0)·ξ und ξ ∈ U∖{0} geben.

Die kleinste Instanz dieser Aussage ist (2,1).

offen — Jede Herleitung muss die Gleichheit rk ρ = 3 aus §2 zulassen. Ansätze mit Ziel „≥ 4" scheiden aus. Die polynomiale Familie (40.4)–(40.5) habe ich nicht weitergebracht.

6. Gestalt eines Gegenbeispiels

übernommen (Quelle) — Notwendig sind D §5.5 und C40 §§4.1–4.3: (L) scheitert für jedes c, (E) für jedes t, und generisch ist y(c) ≠ 0.

hergeleitet (Prosa) — Zusätzlich folgt aus §3:

Keine Kette dichter Tripel. Insbesondere darf der Defekt nicht auf einem dichten Tripel sitzen.
In §2 scheitert (L) genau auf den drei Ebenen des Dreierblocks. Ein Gegenbeispiel muss dieses Scheitern auf ganz ℙ² ausdehnen.

offen — Konkrete Kandidaten in Blockform:

6 + 6. Sechs Ebenen c_0 − s_ω c_1 + s_ω² c_2 = 0 mit s_ω = x_ω², also Tangentialebenen eines quadratischen Kegels. Mit A = (x², 1, 0), B = (0, x², 1) und M = Polynome vom Grad ≤ 1 bilden sie einen Block mit u = 2. Dazu kommen sechs Ebenen, die ein (2,1)-System mit rk ρ ≤ 2 tragen. Hat u_0 ∈ U keine Nullkoordinate, so ist ein (2,1)-System nach Umskalierung durch sechs Rang-2-Matrizen a^ω = (A^ω; B^ω) und sechs Gewichte p_ω ∈ F² gegeben, mit drei Bedingungen:
Σ_ω p_ω ⊗ a^ω = 0,
die p_ω ⊗ n^ω bilden eine Basis von F⁶,
die p_ω ⊗ a^ω spannen genau fünf Dimensionen auf.
9 + 3. Drei Ebenen mit Normalen e_2, e_0, e_0 − e_1 + e_2 (der Block mit u = 1 aus §3) und neun Ebenen eines (3,2)-Systems mit rk ρ ≤ 2.
Unzerlegbar. Zwölf Ebenen ohne dichte echte Teilmenge.

Ob eines davon existiert, ist offen. Der Suchraum für (2,1) ist deutlich kleiner als der bisher abgesuchte.

7. Charakteristik

hergeleitet (Prosa) — §§2–4 gelten in jeder Charakteristik; §2 verlangt nur |F| ≥ 9. In Charakteristik 2 ist (40.7) leer (2q = 0). Auf der Ebene von Ψ ist dort nicht einmal Ψ = 0 ausgeschlossen.

übernommen (Quelle) — rk ρ ≥ 1 gilt nach C40 §§4.4–4.5 in jeder Charakteristik. In Charakteristik ≠ 2 gibt es zusätzlich keinen gemeinsamen Radikalvektor [t].

offen — Mehr als rk ρ ≥ 1 ist in keiner Charakteristik hergeleitet. Für m = 11 bleibt (11,14) im Zweig u = 3 offen. Nach §2 hätte die Schwelle 12 gegenüber dim W_I ≤ 11 keine Reserve.
Außerhalb der Stufen, ungeprüft, kein Status.

# Koszul-Kette in der Steigungsabrechnung: Nachrechnung der Kettenzeile, neue Zeilen, LP

Auftrag: `erkundung/steigung-150-31/auftrag-fable-koszul-kette.md`. Eine Sitzung, keine Subagenten, keine Fremdmodelle. Datum: 07.12.2026.

## 0. Ergebnis vorab

**Erreichte Steigung: keine Verbesserung.** Bei 2 ≠ 0 bleibt das LP bei 606/125, über jedem Körper und bei 2 = 0 bei 591/122.

Der Grund in drei Sätzen: Alle Kettenidentitäten bis zur kubischen Stufe beschränken s − i nach oben durch v, nämlich `(s − i) + h₁ ≤ 2v` und `2(s − i) + h₂ − h₁ ≤ 3v` (§3.1). Jede untere Schranke für s − i, h₁ oder h₂ ist deshalb zugleich eine untere Schranke für v, und beide Grenzprofile haben v = 0. Die einzige untere Schranke für s − i, die ich herleiten konnte (Zeile Z2 in §3.3), lautet bei 2 ≠ 0 `3(s − i) ≥ 5t − B − 3R − 5ν`; auf der optimalen Seitenfläche des LP liegt ein Punkt mit B = 5t und R = ν = 0, dort ist sie mit flacher Kette (i = s, h₂ = 0) genau scharf.

Was der Bericht enthält:

1. **Teil 1 (§2).** Die Zeile der Wegekarte stimmt. Bei δ_T = 0 ist sie dieselbe Zeile wie Q23 aus R8: Mit `Δ_H = (s − i) + h₁` und `χ = h₂ − 3h₁` ist `6Δ_H + 2χ = 6(s − i) + 2h₂`.
2. **Kettenidentitäten (§3.1).** Neu ist die kubische Stufe `dim HP₃ = n + 9v − 6(s − i) − h₃` mit h₃ ≥ 0. Aus allen Stufen folgen nur obere Schranken für s − i.
3. **Zeile Z2 (§3.3).** Bei 2 ≠ 0 gilt `2t + 3t₃ ≤ B + 3R + 5ν` mit t₃ = dim(T ∩ I), über jedem Körper `2t + t₃ ≤ B + R + 3ν`. Wegen `t − t₃ ≤ s − i` ist das eine untere Schranke für s − i. Sie braucht keine Voraussetzung an die Länge des Verfahrens.
4. **Nebenbefund (§3.4).** Z2 gibt bei 2 ≠ 0 einen zweiten Weg zu 606/125, der den quadratischen Zeugen nicht benutzt: `6m + 5g + 48e + 19h* + 2ν + 6R ≤ 25x`. Im LP ersetzt Z2 die quadratischen Zeilen vollständig (§4.3).
5. **Weitere Zeilen (§3.5, §3.6).** Eine Verschärfung von LPQ bei 2 ≠ 0 (2e_Ω statt 3e_Ω), eine lineare Fassung, ein kubischer Zeuge auf K₃(T) und die dritte Turmstufe Z3. Z3 enthält eine neue Größe ε₂, den Rang der Fehler zweiter Stufe auf T ∩ J₄.
6. **LP (§4).** Exakt rational mit primalem und dualem Zertifikat. Beide Grenzprofile, volle Optimierung, bedingte Szenarien.
7. **Charakteristik 2 (§5).** Die Kettenzeile bezahlt δ_T nicht. Fehlerfreie tiefe Vektoren aus T erzeugen im Gegenteil Diagonalrelationen: `δ_T ≥ 2t₃ − 2R − 2ε₂′`.
8. **Nächste fehlende Ungleichung (§6).** Eine Schranke für ε₂ durch R und ν. Ihr Wert im LP ist klein: höchstens 4,8506 statt 4,848.
9. **Einschränkung der Empirie (§3.7).** In allen 670 gemessenen Verfahren ist t = 0. Die Zeilen über T und E sind dort nur trivial erfüllt. Nichttrivial nachgerechnet sind die Kettenidentitäten und die vier algebraischen Identitäten, auf denen die Herleitungen ruhen.

### Offenlegung

- Gelesen: `CLAUDE.md`; der Auftrag; `versuche/README.md`, `V-M3-…`, `V-Q1-…`, `V-Q2-…`, `V-R9-…`, `V-S1-…`, `V-S2-…` ganz. Von den übrigen Dateien unter `versuche/` (`s2-…`, `s4-…`, `s5-…`) habe ich nur drei Dateianfänge angesehen und einmal nach Stichwörtern gesucht. Das weicht von „alle Dateien“ im Auftrag ab.
- `erkundung/chatgpt-wegekarte-steigung-fuenf.md`: Zeilen 42 bis 231 und 432 bis 500. Das sind §1.1 bis §2.1 und §6.1, §6.2, also mehr als die genannten §1.2, §1.4, §2.1, §6.2.
- `quadratisch/chatgpt-grenzanalyse-steigung.md`: Prosa und Anhang A ganz; die Rohausgabe und Anhang B nur überflogen.
- `quadratisch/chatgpt-8-rangschranke.md` B.6, B.7; `quadratisch/fable-rangschranke.md` §0 bis §2.6; `quadratisch/antigravity-empirie-rangschranke.md` §0, Teile von §1, §3, Anfang von §4; `quadratisch/antigravity-kurzverfahren-tlambda.md` §1, §5; `quadratisch/claudecode-606-char2.md` §0 bis §3.
- Skripte: `antigravity-empirie-core.py` und `antigravity-empirie-testlauf.py` in Teilen gelesen; alle vier Skripte (`-testlauf`, `-suche-rangschranke`, `antigravity-kurzverfahren-kompakt`, `-flips`) unverändert ausgeführt.
- Nicht geöffnet: `pruefung-*.md`, `LOG.md`, `STATUS.md`, `erkundung/lage-n2m.md`. In einer Verzeichnisliste mit Dateigrößen sind die Namen einiger `pruefung-*.md` erschienen; geöffnet habe ich keine.
- Rechenblöcke: drei. Block 1: Kettenmessung, erster Lauf (358 s). Block 2: LP (jeder Lauf rund 3 s; fünf Läufe, weil ich Zeilen und Szenarien ergänzt habe). Block 3: Kettenmessung, zweiter Lauf mit zwei zusätzlichen Identitätsproben und den endgültigen Konstanten (417 s). Die Rohausgabe im Anhang stammt vom jeweils letzten Lauf. Zwischen den Läufen habe ich die Konstanten von Z2 verschärft (zuerst 6R + 13ν, dann 3R + 5ν); im ersten Lauf waren beide Fassungen ohne Abweichung.
- `scipy` und `sympy` habe ich per `pip` nachinstalliert.
- Eingeblendetes Projektgedächtnis: keines.

## 1. Rahmen und Bezeichnungen

**übernommen (Quelle)** — Bezeichnungen wie in `fable-rangschranke.md` §1 und GA §0 (GA = `chatgpt-grenzanalyse-steigung.md`, R8 = `chatgpt-8-rangschranke.md`, CC = `claudecode-606-char2.md`, AG = `antigravity-empirie-rangschranke.md`). Ein Verfahren der Länge r für ⟨3,2,m⟩, x = 5r − 24m, bewegter Rahmen über F = F₀(z): a₀ = 1, a_i = A_i(z)/D, b_i = B_i/D, c_i = b_i − a_ib₀ = ∂a_i, J = im q_z, π(q_zξ) = pξ, K′ = D⁻¹ ker W_out, S = JP₁. Ω sind die Summanden mit Rang-2-Eingabeform, Y die übrigen; auf Y ist c_i = 0. U = K′ ∩ F^Ω, U_S = S ∩ U. Benutzt werden:

```text
(F1)  a_i J ⊂ K′,   b_i j − a_i π(j) ∈ K′,   b_i π(j) ∈ K′        (j ∈ J, i = 0,1,2)
(F2)  Θ(j) = Σ b_i j_i = c₁j₁ + c₂j₂ für Syzygien Σ a_i j_i = 0;  Θ injektiv,  Z ∩ K′ = 0 mit Z = Θ(Syz)
(F3)  c-Paar:  h₁, h₂ ∈ H und c₁h₁ + c₂h₂ ∈ K′  ⟹  h₁ = h₂ = 0
(F4)  ψ(h) = (π(h) + b₀h)|_Ω,   E = ker ψ|_H,   B = dim ψ(H),   N = n − B,   T = W ∩ E,   t = dim T
(F5)  u_l(h) = π(a_l h) − a_l π(h) + c_l h ∈ K′ ∩ S für h ∈ H;
      (14):  ψ(a_l h) = a_l ψ(h) + u_l(h) − c_l h   auf Ω
(F6)  u_B(j) = Σ_i (b_i j_i − a_i π(j_i)) ∈ K′ für Syzygien j;   q_Y = dim u_B(Syz)|_Y;
      u_l(h) = u_B(−a_l h, h an der Stelle l),  also EE = u₁(E) + u₂(E) ⊂ u_B(Syz)
(F7)  Ein Vektor aus K′, der auf Y verschwindet, liegt in U.
```

(F3) folgt aus (F2), weil (−a₁h₁ − a₂h₂, h₁, h₂) eine Syzygie mit Θ = c₁h₁ + c₂h₂ ist (CC §2.3, dort `c_comb_Kprime`). Die Kette ist J_j = {f ∈ J : P_j(a)f ⊂ J}, also J₁ = H, J₂ = W, J₃ = I, und J_{j+1} = {h ∈ J_j : a₁h, a₂h ∈ J_j}. n, s, i sind die Dimensionen von H, W, I, v = n − s.

**übernommen (Quelle)** — Rangschranken der guten Richtung: R ist der gerichtete Rang von u_λ auf E, ν der gerichtete Y-Rang, ε der gerichtete Rang auf H_λ. Ich benutze sie in der Form

```text
rk(u_l | E) ≤ R,      rk(h ↦ u_l(h)|_Y auf H) ≤ ν,      rk(u_l | H) ≤ ε        (l = 1, 2).
```

Die mittlere Aussage steht so in CC §2.3 (Tabelle zu R43). Die beiden anderen folgen aus der Halbstetigkeit des Rangs im Büschel u₁ + Tu₂, wenn die gute Richtung generisch gewählt ist; so lese ich „gute Richtung“ in GA §0.

**hergeleitet (Prosa)** — Neue Bezeichnungen dieses Berichts: i₄ = dim J₄, δ_j = dim J_j/J_{j+1} (δ₁ = v, δ₂ = s − i, δ₃ = i − i₄), t_j = dim(T ∩ J_j) für j ≥ 3 (t₂ = t), L₃ = dim HP₃. Für x ∈ J schreibe ψ̂(x) = π(x) + b₀x auf allen Koordinaten; ψ ist die Einschränkung auf Ω. Zweimaliges Anwenden von (14) gibt für h ∈ W

```text
(14₂)   ψ̂(a_k a_l h) = a_k a_l ψ̂(h) + a_k u_l(h) + u_k(a_l h) − ∂(a_k a_l) h,      ∂(a_k a_l) = a_k c_l + c_k a_l,
```

und für h ∈ I entsprechend mit drei Faktoren und den Fehlern a_ka_lu_m(h) + a_ku_l(a_mh) + u_k(a_la_mh). (14) und (14₂) gelten sogar auf allen Koordinaten mit ψ̂; sie sind reine Umformungen der Definition von u_l.

## 2. Teil 1: die Zeile der Wegekarte

### 2.1 Nachrechnung

**hergeleitet (Prosa)** — Eingaben sind fünf Zeilen aus GA §1 und die Identität zu k₂ = 0 aus AG §3.2:

```text
LPQ    6(n − B) ≤ L + q_Y + 3e_Ω + δ_T
       e_Ω ≤ EE ≤ 2R
Q19    B + R + ν ≤ 2g + 4d
Q20    q_Y ≤ h* + 4ν
K2     L = n + 5v − 3(s − i) − h₂
DIM1   x = v + g + 2d + 2e + h*
DIM2   5s = 3m − 8x + 10g + 15d + 15e + 5h*        (in der Form des LP-Skripts von GA)
```

Aus LPQ, 3e_Ω ≤ 6R und Q19 mal sechs folgt 6n ≤ L + 12g + 24d − 6ν + q_Y + δ_T. Mit Q20 und K2:

```text
(★)    5s + 3(s − i) + h₂ ≤ 12g + 24d + h* − 2ν + δ_T.
```

DIM2 eingesetzt: 3m + 15e + 4h* + 2ν + 3(s − i) + h₂ ≤ 8x + 2g + 9d + δ_T. Mit 9d = (9/2)(x − v − g − 2e − h*) aus DIM1 und nach Verdoppeln:

```text
6m + 9v + 5g + 48e + 17h* + 4ν + 6(s − i) + 2h₂ ≤ 25x + 2δ_T.
```

Das ist die Zeile der Wegekarte §6.2, Koeffizient für Koeffizient.

### 2.2 Abgleich mit R8 §B.6 und §B.7

**übernommen (Quelle)** — R8 notiert `dim HP₁ = n + 2v − Δ_H` und `L = n + 5v − 3Δ_H − χ` mit Δ_H, χ ≥ 0 und die Zeile Q23 `6m + 9v + 5g + 48e + 17h* + 4ν + 6Δ_H + 2χ ≤ 25x` bei 2 ≠ 0 (zitiert in GA §1.4).

**hergeleitet (Prosa)** — Mit K1 und K2 aus §3.1 ist

```text
Δ_H = (s − i) + h₁,        χ = h₂ − 3h₁,        6Δ_H + 2χ = 6(s − i) + 2h₂.
```

Die Zeile der Wegekarte ist bei δ_T = 0 also Q23. Neu an ihr ist die Zerlegung von Δ_H und χ in Kettengrößen und der Verlustterm 2δ_T für Charakteristik 2. Dass χ ≥ 0 ist, folgt so: Der Kern der Multiplikation K₁(H) ⊗ P₁ → K₂(H) besteht aus den schiefsymmetrischen Tripeln (h₀₁, h₀₂, h₁₂) = (a₂w, −a₁w, w) mit w ∈ W, hat also Dimension s. Damit ist dim P₁K₁(H) = 3(3s − i + h₁) − s, und χ = dim K₂(H) − dim P₁K₁(H) zählt die quadratischen Syzygien von H, die nicht von linearen erzeugt werden.

**hergeleitet (Prosa)** — B.6 (m = 10, r = 49): (v, n, s) = (3, 4, 1), Δ_H = 1, χ = 0. In Kettengrößen ist das i = 0, h₁ = h₂ = 0. Der Kettenterm trägt 6 von 125: 60 + 27 + 4 + 6 = 97 ≤ 125.

**hergeleitet (Prosa)** — B.7 (Polynommodell mit Parameter D): n = C(D+2, 2), v = D + 1, s = C(D+1, 2), also i = C(D, 2), s − i = D = Δ_H, h₁ = h₂ = 0. Der Kettenterm 6D wächst linear in D, m quadratisch. Sein Anteil geht gegen null. Im Modell ist (s − i)/v = D/(D + 1). Echte Verfahren mit diesen Kettenzahlen gibt es für kleine Tiefe: Antigravitys Monomketten haben (n, s, i, i₄) = (3, 1, 0, 0) und (6, 3, 1, 0), allerdings bei r/m ≈ 9,75 (§3.7).

## 3. Teil 2: neue Zeilen

### 3.1 Kettenidentitäten bis zur kubischen Stufe

**hergeleitet (Prosa)** — Sei K_k(H) = ker(H ⊗ P_k → HP_k). Mit ℓ₁ = X₁ − a₁X₀, ℓ₂ = X₂ − a₂X₀, ℓ₃ = a₁X₂ − a₂X₁ sei

```text
D_k : (W ⊗ P_{k−1})³ → K_k(H),      D_k(F, G, K) = F·ℓ₁ + G·ℓ₂ + K·ℓ₃.
```

Die Koeffizienten des Bildes liegen in H, weil a_lW ⊂ H. Der Kern von D_k ist für k ≤ 3

```text
ker D_k = { (a₂K′ − X₂M, −a₁K′ + X₁M, K′ − X₀M) :  K′ ∈ I ⊗ P_{k−1},  M ∈ W ⊗ P_{k−2} },
dim ker D_k = C(k+1, 2)·i + C(k, 2)·s.
```

Für k = 1, 2 steht das in GA §5.2 und AG §3.2 (k₂ = 0). Mit h_k := dim K_k(H) − dim im D_k ≥ 0 folgt

```text
(K1)   dim HP₁ = 3v + i − h₁
(K2)   dim HP₂ = n + 5v − 3(s − i) − h₂
(K3)   dim HP₃ = n + 9v − 6(s − i) − h₃                                   (neu)
allgemein für k ≤ 3:   dim HP_k = C(k+2, 2)·v − ((k+2)(k−1)/2)·(s − i) + i − h_k.
```

**hergeleitet (Prosa)** — Herleitung des Kerns für k = 3. Sei F·ℓ₁ + G·ℓ₂ + K·ℓ₃ = 0. Wegen ℓ₃ = a₁ℓ₂ − a₂ℓ₁ ist (F − a₂K)ℓ₁ + (G + a₁K)ℓ₂ = 0. Koordinatenweise sind ℓ₁ und ℓ₂ teilerfremd, also F − a₂K = −ℓ₂M und G + a₁K = ℓ₁M mit M = Σμ_iX_i, μ_i ∈ F^r. Setze K′ = K + X₀M. Dann ist F = a₂K′ − X₂M, G = −a₁K′ + X₁M, K = K′ − X₀M. Koeffizientenvergleich (K′_{ik} zum Monom X_iX_k) gibt folgende Elemente von W:

```text
aus F:   a₂K′₀₀,  a₂K′₀₁,  a₂K′₀₂ − μ₀,  a₂K′₁₁,  a₂K′₁₂ − μ₁,  a₂K′₂₂ − μ₂
aus G:   a₁K′₀₀,  a₁K′₀₁ − μ₀,  a₁K′₀₂,  a₁K′₁₁ − μ₁,  a₁K′₁₂ − μ₂,  a₁K′₂₂
aus K:   K′₀₀ − μ₀,  K′₀₁ − μ₁,  K′₀₂ − μ₂,  K′₁₁,  K′₁₂,  K′₂₂
```

(i) K′₁₁, K′₂₂ ∈ W, also μ₁ ∈ a₁W + W ⊂ H und μ₂ ∈ H. (ii) μ₀ ≡ a₁K′₀₁ ≡ a₁μ₁ modulo H, also μ₀ ∈ J. Aus a_lK′₀₀ ∈ W und K′₀₀ ≡ μ₀ modulo W folgt a_lμ₀ ∈ H. Ein Vektor aus J mit a_lμ₀ ∈ J liegt in H, mit a_lμ₀ ∈ H in W. Also μ₀ ∈ W. (iii) a₁μ₁ ≡ a₁K′₀₁ ≡ μ₀ ≡ 0 modulo H und a₂μ₁ ≡ a₂K′₀₁ ≡ 0 modulo H, also μ₁ ∈ W; ebenso μ₂ ∈ W. (iv) Jetzt liegen alle K′_{ik} in W und nach den ersten beiden Listen alle a_lK′_{ik} in W, also K′_{ik} ∈ I. Die Summe der beiden Anteile ist direkt: aus K′ = X₀M und a₂K′ = X₂M folgt ℓ₂M = 0. Die Dimension ist 6i + 3s.

**hergeleitet (Prosa)** — Die Inklusionen H ⊆ HP₁ ⊆ HP₂ ⊆ HP₃ geben

```text
(Ka)   (s − i) + h₁ ≤ 2v
(Kb)   2(s − i) + h₂ − h₁ ≤ 3v,     gleichwertig  2Δ_H + χ ≤ 3v
(Kd)   3(s − i) + h₃ − h₂ ≤ 4v
```

Aus (Kb) folgt `6(s − i) + 2h₂ = 6Δ_H + 2χ ≤ 9v − χ`. Dieselbe Rechnung eine Stufe tiefer (J_j, J_{j+1}, J_{j+2} statt H, W, I) gibt `δ_{j+1} ≤ (3/2)·δ_j` für alle j ≥ 1. Für die Kette T ∩ J_j gilt `t_j − t_{j+1} ≤ δ_j`, weil (T ∩ J_j)/(T ∩ J_{j+1}) in J_j/J_{j+1} einbettet; insbesondere

```text
(KT)   t − t₃ ≤ s − i.
```

**offen** — Für k ≥ 4 habe ich den Kern von D_k nicht nachgerechnet. Gälte die allgemeine Formel mit h_k ≥ 0 für alle k, so gäbe HP_{k−1} ⊆ HP_k die Zeile `k(s − i) + h_k − h_{k−1} ≤ (k + 1)v`. Wäre außerdem h_k ≥ h_{k−1}, so folgte s − i ≤ v. In den Messungen ist immer h₃ ≥ h₂ und (s − i) ≤ (2/3)v.

### 3.2 Folgerung für die Suche nach einer unteren Schranke

**hergeleitet (Prosa)** — Der Kettenterm der Wegekarte ist durch v gedeckelt: `6(s − i) + 2h₂ ≤ 9v − χ`. Die verfeinerte Zeile kann den Koeffizienten von v höchstens von 9 auf 18 heben. Eine untere Schranke für s − i durch Größen, die in den Grenzprofilen groß sind, ist dasselbe wie eine untere Schranke `v ≥ (2/3)·(…)`. Beide Grenzprofile haben v = 0 und damit zwangsläufig s = i und h₁ = h₂ = 0.

**hergeleitet (Prosa)** — Eine lineare Schranke `s − i ≥ c·n` kann für echte Verfahren nicht gelten, wenn c nicht mit der Tiefe fällt: Die gemessene Kette (n, s, i, i₄) = (6, 3, 1, 0) hat (s − i)/n = 1/3, das Polynommodell der Tiefe D hat (s − i)/n = 2D/((D+1)(D+2)). Die rechte Seite einer gültigen Zeile muss deshalb Größen der Kernseite enthalten (T, E, Fehlerränge). Genau dort schweigen die verfügbaren Verfahren, weil überall t = 0 ist.

**übernommen (Quelle)** — Fables Trägerbedingung T1/T2 (`fable-rangschranke.md` §2.5) sagt, dass die Kette abbricht. Das ist eine affine Aussage (n ≥ 1 ⇒ v ≥ 1), keine lineare Zeile.

**hergeleitet (Prosa)** — Trägerfassung, eine kleine Ergänzung zu T1: Für h ∈ F^r ist dim P_k(a)h höchstens die Zahl der a-Fasern im Träger von h. In den kurzen Verfahren in Charakteristik 2 (r/m zwischen 5 und 5,4) liegt der Träger von H auf genau neun Fasern, und dort ist dim HP₃ = 9n statt 10n. Der kubische Defekt h₃ = n, der in 257 Messungen auftritt, ist dieser Trägereffekt (Zeile „h3 gegen Faserzahl“ in B.2). Eine lineare Zeile folgt daraus nicht.

### 3.3 Die Turm-Zeile Z2: eine untere Schranke für s − i

**hergeleitet (Prosa)** — Aussage. Sei t₃ = dim(T ∩ I). Dann gilt

```text
(Z2)       2t + 3t₃ ≤ B + 3R + 5ν          (2 ≠ 0)
(Z2all)    2t +  t₃ ≤ B +  R + 3ν          (jeder Körper)
```

Mit (KT) folgt `3(s − i) ≥ 5t − B − 3R − 5ν` bei 2 ≠ 0 und `s − i ≥ 3t − B − R − 3ν` über jedem Körper. Die bekannte Zeile `2t ≤ B + 2ν` ist der Fall t₃ = 0. Die Herleitung benutzt nur (F3), (F5), (F7) und die Rangschranken aus §1, keine Annahme über die Länge.

**hergeleitet (Prosa)** — Herleitung bei 2 ≠ 0. Wähle Teilräume

```text
X_l  = { x ∈ T : u_l(x)|_Y = 0 }                               (l = 1, 2),   Kodimension ≤ ν
G₁₁ = { h ∈ T ∩ I : u₁(h) = 0,  u₁(a₁h)|_Y = 0 }                              Kodimension ≤ R + ν
G₁₂ = { h ∈ T ∩ I : u₂(h) = 0,  u₁(a₂h)|_Y = 0 }                              Kodimension ≤ R + ν
G₂₂ = { h ∈ T ∩ I : u₂(h) = 0,  u₂(a₂h)|_Y = 0 }                              Kodimension ≤ R + ν
```

und die Abbildung Φ: X₁ ⊕ X₂ ⊕ G₁₁ ⊕ G₁₂ ⊕ G₂₂ → F^Ω,

```text
Φ(x₁, x₂, h₁₁, h₁₂, h₂₂) = c₁y₁ + c₂y₂,     y₁ = x₁ + 2a₁h₁₁ + a₂h₁₂,     y₂ = x₂ + a₁h₁₂ + 2a₂h₂₂.
```

Das ist Σ ∂(Monom)·(Koeffizient) für die Monome a₁, a₂, a₁², a₁a₂, a₂². Die y_l liegen in H.

Schritt A, das Bild liegt in ψ(H) + U. Für x ∈ X_l gibt (14) mit ψ(x) = 0: c_lx = u_l(x) − ψ(a_lx) auf Ω, und u_l(x) liegt in K′, verschwindet auf Y, liegt also in U (F7). Für h ∈ G₁₁ gibt (14₂) mit ψ(h) = 0 und u₁(h) = 0: 2a₁c₁h = u₁(a₁h) − ψ(a₁²h) auf Ω; a₁²h liegt in H, weil h ∈ I, und u₁(a₁h) ∈ U. Ebenso (a₁c₂ + c₁a₂)h = u₁(a₂h) − ψ(a₁a₂h) für h ∈ G₁₂ und 2a₂c₂h = u₂(a₂h) − ψ(a₂²h) für h ∈ G₂₂.

Schritt B, Φ ist modulo U injektiv. Liegt Φ(…) in U ⊂ K′, so ist y₁ = y₂ = 0 nach (F3). Wende ψ auf y₁ = 0 an: 0 = 2ψ(a₁h₁₁) + ψ(a₂h₁₂) = −(2c₁h₁₁ + c₂h₁₂) auf Ω, weil u₁(h₁₁) = 0 und u₂(h₁₂) = 0. Nach (F3) ist 2h₁₁ = 0 und h₁₂ = 0, also h₁₁ = 0 und dann x₁ = 0. Aus y₂ = 0 wird x₂ + 2a₂h₂₂ = 0, und ψ gibt 2c₂h₂₂ = 0, also h₂₂ = 0 und x₂ = 0.

Zählung: 2(t − ν) + 3(t₃ − R − ν) ≤ dim (ψ(H) + U)/U ≤ B.

**hergeleitet (Prosa)** — Über jedem Körper bleibt nur das gemischte Monom, weil ∂(a_l²) = 2a_lc_l in Charakteristik 2 verschwindet: Φ(x₁, x₂, h₁₂) = c₁(x₁ + a₂h₁₂) + c₂(x₂ + a₁h₁₂) auf X₁ ⊕ X₂ ⊕ G₁₂. Schritt A und B gehen wörtlich durch. Das gibt (Z2all).

### 3.4 Nebenbefund: ein zweiter Weg zu 606/125 bei 2 ≠ 0

**hergeleitet (Prosa)** — Z2 mal zwei plus (KT) mal sechs plus (Kb) in der Form 6(s − i) ≤ 9v:

```text
10t = (4t + 6t₃) + 6(t − t₃) ≤ 2B + 6R + 10ν + 9v.
```

Mit s ≤ t + B und dem charakteristikfreien Q19 in der Form 12(B + R) ≤ 24g + 48d − 12ν:

```text
10s ≤ 12B + 6R + 10ν + 9v ≤ 24g + 48d − 2ν − 6R + 9v.
```

DIM1 und DIM2 wie in §2.1:

```text
(ZQ)    6m + 5g + 48e + 19h* + 2ν + 6R ≤ 25x          (2 ≠ 0).
```

Zum Vergleich Q21: `6m + 9v + 5g + 48e + 17h* + 4ν ≤ 25x`. Beide geben x ≥ 6m/25. (ZQ) benutzt weder LPQ noch den quadratischen Zeugen Q17/Q18 noch L4. Die Zwei geht nur über ∂(a_l²) = 2a_lc_l ein. Im LP bestätigt sich das: Streicht man im ungeraden System alle quadratischen Zeilen, bleibt mit Z2 der Wert 606/125, ohne Z2 fällt er auf 591/122 (§4.3). An HK(3,2,3) mit den Zahlen aus GA §3.1 (h* = 3, x = 3, sonst null) ist (ZQ) mit Gleichheit erfüllt: 18 + 57 = 75.

**offen** — (ZQ) selbst habe ich nicht eigens an den 670 Verfahren ausgewertet, weil die Messausgabe g, d, e, h* nicht enthält. Ihre Bausteine Z2, (KT), (Kb) sind dort ohne Abweichung, Z2 allerdings nur trivial (§3.7).

### 3.5 Schärfere quadratische Zeile LPQ′ und lineare Zeile LPL

**hergeleitet (Prosa)** — Symmetrische Zeugenidentität. Sei M eine symmetrische 3×3-Matrix mit Einträgen in H und aᵀMa = 0, G = Ma (eine Syzygie), f_i = u₁(M_{i1}) + u₂(M_{i2}). Dann gilt auf allen Koordinaten

```text
(S)    u_B(G) = 2Θ(G) − Σ_i a_i f_i − Σ_{i,k} a_i a_k ψ̂(M_ik).
```

Das ist Q2 der Quellen (CC §1.1, P1), hier mit ψ̂ ausgeschrieben; nachgemessen an 30 Relationen. Für x ∈ K₂(E) setze M_ii = 2x_ii, M_ik = x_ik. Auf Ω fällt die letzte Summe weg.

**hergeleitet (Prosa)** — Aussage und Herleitung von LPQ′ bei 2 ≠ 0:

```text
(LPQ′)    dim K₂(E) ≤ q_Y + 2e_Ω,     also     6(n − B) ≤ L + q_Y + 2e_Ω.
```

Betrachte den Zeugen x ↦ (f₁|_Ω, f₂|_Ω, (u_B(G) + f₀)|_Y). Die ersten beiden Komponenten liegen in EE|_Ω. Die dritte liegt in u_B(Syz)|_Y, weil f₀ = u₁(M₀₁) + u₂(M₀₂) nach (F6) selbst ein Wert von u_B ist. Der Rang ist also höchstens 2e_Ω + q_Y. Im Kern liegt u_B(G) + f₀ in K′ und verschwindet auf Y, also in U; nach (S) ist 2Θ(G) = u_B(G) + f₀ auf Ω, also Θ(G) ∈ U ∩ Z = 0 und G = 0. Die Zeilen 1 und 2 von G = 0 geben unter ψ: c₁M_{i1} + c₂M_{i2} = f_i|_Ω = 0, also M₁₁ = M₁₂ = M₂₂ = 0 nach (F3). Dann ist G₁ = M₀₁ und G₂ = M₀₂, also auch diese null, und x₀₀ = 0 aus der Relation. Der Unterschied zu Q18 (3e_Ω) ist, dass der Fehler der Zeile 0 nicht mit einem a_i multipliziert wird und deshalb in K′ bleibt.

**hergeleitet (Prosa)** — Folge: In (★) und in der Zeile der Wegekarte darf man bei 2 ≠ 0 rechts 2R abziehen, also `6m + 9v + 5g + 48e + 17h* + 4ν + 4R + 6(s − i) + 2h₂ ≤ 25x`. Am tabellierten ungeraden Grenzprofil von GA (R = 3) ist LPQ′ verletzt; auf derselben Seitenfläche liegt aber ein Punkt mit R = 0 (§4.2).

**hergeleitet (Prosa)** — Lineare Fassung, jeder Körper. Für eine lineare Syzygie x₀ + a₁x₁ + a₂x₂ = 0 mit x_i ∈ E gibt ψ: c₁x₁ + c₂x₂ = (u₁(x₁) + u₂(x₂))|_Ω. Die Abbildung K₁(E) → EE|_Ω ∩ (c₁H + c₂H) ist nach (F3) injektiv. Mit η = dim(EE|_Ω ∩ Z_H) aus GA und (K1):

```text
(LPL)    3(n − B) ≤ dim EP₁ + η ≤ 3v + i − h₁ + η.
```

### 3.6 Kubischer Zeuge C3′ und dritte Turmstufe Z3

**hergeleitet (Prosa)** — Kubische Zeugenidentität. Sei f = Σ_{|α|=3} x_α X^α mit x_α ∈ W und f(a) = 0, f_k = ∂f/∂X_k mit Koeffizienten y_{kβ}, G = (f₀(a), f₁(a), f₂(a)) (eine Syzygie nach Euler) und E_k = Σ_β ε_β(y_{kβ}) mit ε_{il}(y) = a_iu_l(y) + u_i(a_ly) (u₀ = 0). Dann gilt auf allen Koordinaten

```text
(C)    u_B(G) = 3Θ(G) − Σ_k a_k E_k − 3 Σ_α a^α ψ̂(x_α).
```

Herleitung: π(a^βy) = a^βπ(y) + ε_β(y) − ∂(a^β)y nach (14₂); Σ_k a_k Σ_β ∂(a^β)y_{kβ} = Σ_m c_m Σ_k a_k f_{mk}(a) = 2Θ(G) nach Euler für die f_m; Σ_k a_k f_k^π(a) = 3f^π(a). Nachgemessen an sechs Relationen von K₃(W) in drei Verfahren.

**hergeleitet (Prosa)** — Aussage, Charakteristik ungleich 2 und 3:

```text
(C3′)    10t ≤ L + 2u_S + 3q_Y + 20R + 4ν.
```

Herleitung. dim TP₃ ≤ L, weil P₃(a)T ⊂ P₂(a)H; also dim K₃(T) ≥ 10t − L. Sei T° = T ∩ ker u₁ ∩ ker u₂ (Kodimension ≤ 2R); der Übergang zu K₃(T°) kostet höchstens 20R. Auf T° ist ε_{il}(y) = u_i(a_ly) ∈ K′ ∩ S, und (C) lautet auf Ω: 3Θ(G) = (u_B(G) + E₀) + a₁E₁ + a₂E₂. Erster Zeuge: (E₁|_Ω, E₂|_Ω, (u_B(G) + E₀)|_Y). Der Raum der Fehler zweiter Stufe liegt in u₁(H) + u₂(H); sein Y-Rang ist ≤ 2ν, und was auf Y verschwindet, liegt in U_S. Also dim ≤ u_S + 2ν je Komponente, zusammen 2u_S + 4ν + q_Y. Im Kern ist Θ(G) ∈ U ∩ Z = 0, also f_k(a) = 0 für k = 0, 1, 2. Das sind quadratische Relationen mit Koeffizienten in T°. Zweiter Zeuge: u_B(Γ_k)|_Y für k = 1, 2 mit Γ_k = Gradient von f_k bei a; Rang ≤ 2q_Y. Im Kern ist nach §3.5 (alle f_i dort null) f₁ = f₂ = 0 als Formen, also x_α = 0 für alle α außer X₀³, und dieser Koeffizient ist f(a) = 0.

**hergeleitet (Prosa)** — Dritte Turmstufe. Sei ε₂ das Maximum über l ≤ m der Ränge von h ↦ u_l(a_mh) auf T ∩ J₄ ∩ ker u_m. Dann gilt bei Charakteristik ungleich 2 und 3

```text
(Z3)    2t + 3t₃ + 4t₄ ≤ B + 7R + 9ν + 4ε₂.
```

Herleitung wie Z2 mit den vier kubischen Monomen: y₁ erhält zusätzlich 3a₁²h₁₁₁ + 2a₁a₂h₁₁₂ + a₂²h₁₂₂, y₂ erhält a₁²h₁₁₂ + 2a₁a₂h₁₂₂ + 3a₂²h₂₂₂. Jede der vier Kopien von T ∩ J₄ braucht u_m(h) = 0 (Kosten R), u_l(a_mh) = 0 (Kosten ε₂) und u_k(a_la_mh)|_Y = 0 (Kosten ν); die Reihenfolgen sind (1,1,1), (1,1,2), (1,2,2), (2,2,2). In Schritt B gibt ψ auf y₁ = 0 nach (F3) zwei Gleichungen in H, 2h₁₁ + 6a₁h₁₁₁ + 2a₂h₁₁₂ = 0 und h₁₂ + 2a₁h₁₁₂ + 2a₂h₁₂₂ = 0; nochmaliges Anwenden von ψ gibt 6h₁₁₁ = 2h₁₁₂ = 0 und 2h₁₂₂ = 0. Der Rest wie in §3.3.

**offen** — ε₂ ist keine Größe des bisherigen LP. Die Vektoren a_mh liegen in H, aber nicht in E (ψ(a_mh) = −c_mh ≠ 0), deshalb beschränkt R ihre Fehler nicht. Die einzige bekannte Schranke ist ε₂ ≤ min(t₄, ε). Mit ε₂ = t₄ ist Z3 leer.

### 3.7 Nachrechnung an echten Verfahren

**hergeleitet (Prosa)** — Skript `fable_kette_empirie.py` (Anhang B). Es führt die vier Skripte von Antigravity unverändert aus und hängt an jeden Aufruf von `analyze_algorithm` eine eigene Kettenmessung. Dazu kommen fünf Monomketten aus `build_monom_chain` mit anderen Monommengen. Gemessen: 670 Verfahren in den Charakteristiken 0, 2, 3, 5, 10007, 10009, 1000000007; davon 370 mit n > 0, acht mit s > 0, zwei mit i > 0. Die Ketten (n, s, i) sind (1), (2), (3,1), (4,1), (5,2), (6,3,1). Über Q(z) (zehn Verfahren) werden nur die Zeilen (Ka), (Kb) und Δ_H, χ ausgewertet.

**hergeleitet (Prosa)** — Ohne Abweichung in allen Verfahren: Δ_H = (s − i) + h₁, χ = h₂ − 3h₁ ≥ 0, (Ka), (Kb), (Kd), h₃ ≥ 0 in (K3), (KT), u_B(Syz) ⊂ K′, (LPL), (LPQ′), (Z2), (Z2all), (C3′). Identitäten: (14) an 490 Vektoren, (14₂) an 13 Vektoren aus W, der Dreieckszeuge (8) aus CC §2.2 und die symmetrische Identität (S) an je 30 Relationen aus K₂(H), die kubische Identität (C) an sechs Relationen aus K₃(W). h₁ = 1, h₂ = 3, h₃ = 6 tritt in vier Verfahren auf, sonst ist h₁ = h₂ = 0.

**offen** — In allen 370 Verfahren mit n > 0 ist t = 0 und R = 0, und K₁(E), K₂(E), K₃(T) sind null. (Z2), (Z2all), (LPQ′), (LPL) und (C3′) sind dort also nur trivial erfüllt. Die Messung stützt die Algebra, auf der die Herleitungen ruhen, nicht die Zeilen selbst. Ein Verfahren mit T ≠ 0 kenne ich nicht.

## 4. Teil 3: LP

### 4.1 Modell

**übernommen (Quelle)** — Das Grundmodell ist Zeile für Zeile das Skript aus GA Anhang A (Normierung m = 1, minimiert wird x, r/m = (24 + x)/5; drei Systeme `all`, `odd`, `two`). Abschnitt 0 der Rohausgabe gibt die Werte 27/122, 6/25, 27/122 wieder.

**hergeleitet (Prosa)** — Neue Variablen: i, i₄, i₅, i₆, h₁, h₂, h₃, L₃, t₃ bis t₆, ε₂ (`e2z`) und eine zweite Fehlergröße `e2c` für eine Variante von C3′. Neue Zeilen in allen Systemen: K2 und K3 als Gleichungen, (Ka), (Kb), χ ≥ 0, (Kd), δ_{j+1} ≤ (3/2)δ_j bis j = 5, t_j ≤ min(t_{j−1}, dim J_j), t_j − t_{j+1} ≤ δ_j, (LPL), (Z2all), ε₂ ≤ min(t₄, ε). Zusätzlich im System `odd`: (LPQ′), (Z2), (C3′), (Z3) und die Variante `10t ≤ L + 3q_Y + 20R + 10·e2c`. (C3′), (Z3) und die Variante setzen Charakteristik ungleich 3 voraus; Abschnitt 2b der Rohausgabe rechnet `odd` ohne sie.

### 4.2 Die beiden Grenzprofile

**hergeleitet (Prosa)** — Ich setze die Profile aus GA §2.1 mit flacher Kette fort (i = i₄ = … = s, h₁ = h₂ = h₃ = 0, t₃ = … = t) und werte alle Zeilen exakt aus (Abschnitt 1 der Rohausgabe).

| Profil | Ergebnis |
|---|---|
| alle/zwei, m = 122: n = s = 72, t = 18, B = 54, R = ν = 0, δ_T = 36 | zulässig. (Z2all) ist scharf: 2·18 + 18 = 54. |
| ungerade, m = 125, Ecke aus GA: t = 15, B = 57, R = 3, EE = e_Ω = 6 | verletzt (LPQ′) um 6 und (Z2) um 9: 72 > 66 und 75 > 66. |
| ungerade, m = 125, zweiter Punkt derselben Seitenfläche: t = 12, B = 60, R = EE = e_Ω = 0, κ = 36, sonst wie die Ecke | zulässig. (LPQ′): 72 ≤ 72. (Z2): 60 ≤ 60. (C3′): 120 ≤ 132. |

Die tabellierte ungerade Ecke fällt also weg, die Seitenfläche x = 6m/25 nicht. Nach der Regel des Auftrags ist das Ergebnis damit entschieden: Die neuen Zeilen lassen beide Grenzwerte mit i = s und h₂ = 0 zu.

### 4.3 Volle Optimierung

**hergeleitet (Prosa)** — Abschnitt 2 der Rohausgabe. Die Optima sind unverändert:

| System | x/m | r/m | duales Zertifikat |
|---|---:|---:|---|
| `all` | 27/122 | 591/122 | 732x = 162m + 260v + 1410e + 570h* + 25ν + 90a″_S + 115ℓ + Schlupf |
| `odd` | 6/25 | 606/125 | 75x = 18m + 27v + 15g + 144e + 51h* + Schlupf (wie GA §2.2) |
| `two` | 27/122 | 591/122 | wie `all` |

Kein Zertifikat benutzt eine der neuen Zeilen. Die primalen Punkte haben flache Kette; im System `odd` ist es der Punkt mit R = 0 aus §4.2. Zusammen mit (9) bleiben die Werte von GA ebenfalls stehen: 165/34 und 39/8 (Abschnitt 3).

**hergeleitet (Prosa)** — Zweiter Weg (Abschnitt 7). Im System `odd` ohne LPQ, LPQ′, die neue Kernzeile, FPall, FP6a, FP6b, C3′, C3, Z3 bleibt der Wert 606/125, mit dem Zertifikat

```text
25x = 6m + 5g + 48e + 19h* + 6R + 2ν + h₃ + Schlupf,
```

gebildet aus DIM1, DIM2, K3, s ≤ t + B, B + R ≤ ε + σ, ε ≤ g + 2d, ν + σ ≤ g + 2d, n ≤ L, (Kd), (KT) und (Z2). Das ist (ZQ) aus §3.4. Streicht man auch (Z2), ist der Wert 591/122.

### 4.4 Bedingte Szenarien

**offen** — Keine der folgenden Zusatzzeilen ist hergeleitet. Die Tabelle zeigt, was eine Zeile dieser Art wert wäre (Abschnitte 4 bis 8 der Rohausgabe, jeweils mit primalem und dualem Zertifikat).

| Zusatzannahme | `all` | `odd` |
|---|---:|---:|
| keine | 591/122 = 4,84426 | 606/125 = 4,848 |
| i = 0 (Kettentiefe zwei) | 258/53 = 4,86792 | 39/8 = 4,875 |
| i₄ = 0 (Kettentiefe drei) | 2220/457 = 4,85777 | 4470/919 = 4,86398 |
| s − i ≥ s/4 | 2257/465 = 4,85376 | 3144/647 = 4,85935 |
| s − i ≥ s/2 | 11514/2369 = 4,86028 | 1932/397 = 4,86650 |
| t₃ = 0 | 11766/2425 = 4,85196 | 17682/3643 = 4,85369 |
| v ≥ t/2 | 354/73 = 4,84932 | 228/47 = 4,85106 |
| v ≥ n/10 | 417/86 = 4,84884 | 2130/439 = 4,85194 |
| ε₂ = 0 in (Z3) allein | | 196170/40447 = 4,85005 |
| ε₂ ≤ R + ν (beide Fehlergrößen) | | 2130966/439361 = 4,85015 |
| beide Fehlergrößen zweiter Stufe null | | 43214/8909 = 4,85060 |
| alle höheren Fehler auf T null bis J₆ | | 196170/40447 = 4,85005 |
| dasselbe und δ_{j+1} ≤ δ_j | | 5433/1120 = 4,85089 |
| dasselbe und (9) statt des Abfalls | | 5475/1123 = 4,87533 |
| (Z2) hypothetisch im System `all` | 606/125 | |
| δ_T = 0 im System `all` | 606/125 | |
| δ_T ≤ N im System `all` | 63/13 = 4,84615 | |

**hergeleitet (Prosa)** — Lesart. (a) Die Annahmen i = 0 und i₄ = 0 sind als allgemeine Zeilen falsch: Die Monomkette (6, 3, 1) hat i = 1. (b) Die Turmstufen jenseits der dritten bringen im LP nichts, weil δ_{j+1} ≤ (3/2)δ_j einen geometrisch wachsenden Abfall zulässt: Ein kleines v genügt, um t₄ auf null zu drücken. (c) Selbst die vollständige Kontrolle der Fehler zweiter Stufe hebt 4,848 nur auf rund 4,8506. Der Weg über (9) bleibt mit 39/8 der deutlich größere Hebel.

## 5. Charakteristik 2: bezahlt die Kette δ_T?

**hergeleitet (Prosa)** — Nein. Die charakteristikfreien Kettenzeilen ändern das System `two` nicht (591/122, Zertifikat ohne neue Zeile, δ_T = 2N an der Ecke). Der Grund ist an beiden Wegen derselbe: Die Quadrate a₁², a₂² haben in Charakteristik 2 die Ableitung null. Im quadratischen Zeugen erzeugt das den Diagonalkern δ_T, im Turm fällt das Gewicht vor t₃ von 3 auf 1.

**hergeleitet (Prosa)** — Die Kette nährt δ_T sogar. Sei 2 = 0 und h ∈ T ∩ I mit u_l(h) = 0 und u_l(a_lh) = 0. Nach (14₂) ist ψ(a_l²h) = a_lu_l(h) + u_l(a_lh) = 0, also a_l²h ∈ E. Für solche h₁ (zu l = 1) und h₂ (zu l = 2) ist

```text
x₀₀ = a₁²h₁ + a₂²h₂,    x₁₁ = h₁,    x₂₂ = h₂,    x₀₁ = x₀₂ = x₁₂ = 0
```

eine Diagonalrelation in K₂(E). Sie liegt im Kern des Dreieckszeugen aus CC §2.2: f₀ = 0, f₁ = u₁(h₁)|_Ω = 0, f₂ = u₂(h₂)|_Ω = 0, und j = (x₀₀, a₁h₁, a₂h₂) ist die Summe der Koszul-Syzygien von a₁h₁ und a₂h₂, also u_B(j) = u₁(a₁h₁) + u₂(a₂h₂) = 0. Mit ε₂′ = max_l rk(h ↦ u_l(a_lh) auf T ∩ I ∩ ker u_l) folgt

```text
(D2)    δ_T ≥ 2t₃ − 2R − 2ε₂′          (2 = 0).
```

Am Grenzprofil `two` ist t₃ = t = N = 18, R = 0 und δ_T = 36 = 2t₃. Der dort angesetzte Verlust ist also genau der, den ein fehlerfreier flacher Turm über T erzeugt. Eine untere Schranke für δ_T schneidet im LP nichts ab, weil δ_T nur als Verlust auf der rechten Seite von LPQ steht.

**übernommen (Quelle)** — Die Trägerbedingung T1 schließt aus, dass E unter a₁² und a₂² stabil ist (in Charakteristik 2 trennt (a₁², a₂²) die Fasern wie (a₁, a₂)). Das verbietet δ_T = 2N nur um einen festen Betrag, nicht linear.

**offen** — Was fehlt, ist an beiden Wegen dieselbe Aussage: eine Schranke für die Diagonalrelationen x + a₁²h₁ + a₂²h₂ = 0 in E. Erste Ableitungen sehen sie nicht. Die zweite Hasse-Ableitung gibt ∂^[2](a_l²) = c_l²; nötig wäre eine Injektivität des Paares (h₁, h₂) ↦ c₁²h₁ + c₂²h₂ modulo einem Raum zweiter Ordnung und ein Ersatz für ψ auf dieser Ordnung. Das habe ich nicht gefunden.

**offen** — Was eine solche Aussage wert wäre (Abschnitt 6 der Rohausgabe, hypothetisch): Mit Gewicht c vor t₃ in `2t + c·t₃ ≤ B + 3R + 5ν` gibt das System `two` für c = 3/2, 2, 5/2, 3 die Werte 1158/239 = 4,84519, 63/13 = 4,84615, 1110/229 = 4,84716 und 606/125. Der Turm könnte den Diagonalverlust also vollständig ersetzen, δ_T würde dann nicht mehr gebraucht. Eine kubische Stufe ohne Quadrate, `2t + t₃ + 4t₄ ≤ B + 5R + 7ν` (die vier kubischen Monome haben auch bei 2 = 0 eine Ableitung ungleich null), gäbe 159279/32858 = 4,84750. Ihre Herleitung scheitert an derselben Stelle: In Schritt B bleibt x₁ + a₁²h₁₁₁ + a₂²h₁₂₂ = 0 stehen, wieder eine Diagonalrelation.

## 6. Warum keine Verbesserung entsteht, und die nächste fehlende Ungleichung

**hergeleitet (Prosa)** — Bei 2 ≠ 0 sind beide Wege, der quadratische und der Turm, am selben Punkt scharf (Zahlen mal m = 125):

```text
x = 30, d = 15, v = g = e = h* = 0;   n = s = i = 72;   t = N = 12, B = 60;   R = ν = EE = 0;
ε = σ = 30, κ = 36, u = u_S = 30, L = L₃ = 72.
```

Gelesen als Struktur: E = T, T liegt in jeder Kettenstufe, und H hat die Dimension von T ⊕ a₁T ⊕ a₂T ⊕ a₁²T ⊕ a₁a₂T ⊕ a₂²T (6t = n, 5t = B). Die ersten Fehler verschwinden auf T, haben auf H aber Rang 30. (Z3) erzwingt an diesem Punkt ε₂ ≥ (9t − B)/4 = 12 = t: Die Fehler zweiter Stufe müssen auf T injektiv sein. Der Punkt lebt also davon, dass die Fehler genau eine Stufe oberhalb von T einsetzen.

**offen** — Nächste fehlende Ungleichung, Fassung für 2 ≠ 0:

```text
(E2)    rk( h ↦ u_l(a_m h)  auf  T ∩ J₄ ∩ ker u_m )  ≤  c·(R + ν)      für l ≤ m,
```

also die Aussage, dass Fehler zweiter Stufe auf dem Turm über T nicht größer sind als die Fehler erster Stufe. Mit c = 1 gibt das LP 2130966/439361 ≈ 4,85015, mit c = 0 und derselben Aussage für die kubische Variante 43214/8909 ≈ 4,85060. Ein Ansatzpunkt: Für h = q_zξ ∈ ker u_m ist u_l(a_mh) = q_zζ′ − a_la_mq_zξ′ mit a_la_mh = q_zζ, symmetrisch in l und m, sobald auch u_l(h) = 0 ist. Es ist der Fehler des quadratischen Monoms a_la_m an h. Ob er sich durch R und ν beschränken lässt, weiß ich nicht.

**offen** — Der Ertrag wäre klein (rund 0,0026 in r/m). Der Kettenweg ist nach dieser Rechnung nicht der Hebel für 39/8 oder mehr. Größer wäre der Ertrag einer extensiven Aussage über die Kettentiefe (i₄ = 0 gäbe 4,864), die aber echte Verfahren mit r/m weit über 5 zulassen müsste, und der von (9).

**offen** — Für 2 = 0 fehlt die Schranke für Diagonalrelationen aus §5. Sie würde nicht nur δ_T begrenzen, sondern über den Turm 606/125 auch ohne quadratischen Zeugen liefern.

## Anhang A. LP

### A.1 Skript `fable_kette_lp.py`

**hergeleitet (Prosa)** — Python 3.13.18, SymPy 1.14.0, SciPy 1.18.1, Aufruf `python3 -I -B fable_kette_lp.py`. Das Grundmodell und die Funktion `solve` sind aus GA Anhang A übernommen; HiGHS schlägt nur die Träger vor, primale und duale Lösung werden exakt rational rekonstruiert und nachgerechnet.

```python
#!/usr/bin/env python3
"""Exact LP of the Grenzanalyse (Anhang A) with the chain variables and the new chain lines.

The base model is copied line by line from chatgpt-grenzanalyse-steigung.md, Anhang A.
SciPy/HiGHS only proposes the supports; primal and dual solutions are reconstructed and
checked in exact rational arithmetic (as in the source).
"""
from sympy import Matrix, Rational as Q, ilcm
from scipy.optimize import linprog

V0 = 'x v g d e h n s t B R EE eps sig nu dT kap u dO q us ell0 DS aS L qY eO eta tl p aU ell'.split()
VN = 'iI i4 i5 i6 h1 h2 h3 L3 t3 t4 t5 t6 e2z e2c'.split()
SHOW_TIGHT = [True]
V = V0 + VN


def row(**kw):
    assert set(kw) <= set(V), kw
    return [Q(kw.get(k, 0)) for k in V]


def model(char, extra=(), chain=True, drop=()):
    E = []; A = []
    def eq(name, b=0, **kw): E.append((name, row(**kw), Q(b)))
    def le(name, **kw):
        if name not in drop:
            A.append((name, row(**kw), Q(0)))
    # ---------- base model, Grenzanalyse Anhang A (unchanged) ----------
    eq('DIM1', x=1, v=-1, g=-1, d=-2, e=-2, h=-1)
    eq('DIM2', 3, s=5, x=8, g=-10, d=-15, e=-15, h=-5)
    eq('n=s+v', n=1, s=-1, v=-1)
    eq('ell0', ell0=1, g=-1, dO=-1, q=-1, u=1)
    eq('ell', ell=1, g=-1, d=-1, q=-1, u=1)
    le('s-t-B', s=1, t=-1, B=-1)
    le('2t-B-EE', t=2, B=-1, EE=-1)
    le('2t-B-2nu', t=2, B=-1, nu=-2)
    le('2t-B-2R', t=2, B=-1, R=-2)
    le('EE-d', EE=1, d=-1)
    le('EE-2R', EE=1, R=-2)
    le('R-EE', R=1, EE=-1)
    le('B+R-eps-sig', B=1, R=1, eps=-1, sig=-1)
    le('eps-g-2d', eps=1, g=-1, d=-2)
    le('nu+sig-g-2d', nu=1, sig=1, g=-1, d=-2)
    le('nu-eps', nu=1, eps=-1)
    le('t-s', t=1, s=-1)
    le('t+B-n', t=1, B=1, n=-1)
    le('B+R-n', B=1, R=1, n=-1)
    le('R-eps', R=1, eps=-1)
    le('R43', s=1, t=-1, kap=-3, nu=-4)
    le('kap-B', kap=1, B=-1)
    le('B-2t-kap', B=1, t=-2, kap=-1)
    le('kap+2t-B-EE', kap=1, t=2, B=-1, EE=-1)
    le('s-3g-6d', s=1, g=-3, d=-6)
    le('s-2pair', s=1, eps=-2, sig=-2)
    le('dO-d', dO=1, d=-1)
    le('q-g-d', q=1, g=-1, d=-1)
    le('us-u', us=1, u=-1)
    le('u-us-g', u=1, us=-1, g=-1)
    le('us+nu-d-q', us=1, nu=1, d=-1, q=-1)
    le('sig-us', sig=1, us=-1)
    le('eps-nu-us', eps=1, nu=-1, us=-1)
    le('sig-d-p', sig=1, d=-1, p=-1)
    le('sig-dO-p', sig=1, dO=-1, p=-1)
    le('p-q', p=1, q=-1)
    le('p-sig', p=1, sig=-1)
    le('aU-dO', aU=1, dO=-1)
    le('aU-us', aU=1, us=-1)
    le('d-aU-ell', d=1, aU=-1, ell=-1)
    le('p+aU-us', p=1, aU=1, us=-1)
    le('sig-p-aU', sig=1, p=-1, aU=-1)
    le('eps+sig-DS', eps=1, sig=1, DS=-1)
    le('DS-u-us-ell0', DS=1, u=-1, us=-1, ell0=-1)
    le('DS-u-d-q', DS=1, u=-1, d=-1, q=-1)
    le('u+us+qY-DS', u=1, us=1, qY=1, DS=-1)
    le('R-aS', R=1, aS=-1)
    le('aS-d', aS=1, d=-1)
    le('N0', s=2, B=1, R=1, aS=2, DS=-3, us=-1, nu=-3)
    le('nu-qY', nu=1, qY=-1)
    le('qY-ell0', qY=1, ell0=-1)
    le('Q20', qY=1, nu=-4, h=-1)
    le('Q24', qY=1, nu=-2, v=-1, h=-1)
    le('L-n-5v', L=1, n=-1, v=-5)
    le('n-L', n=1, L=-1)
    le('n-m', n=-2, x=-3, g=5, d=5, e=5)
    le('L-dimS', L=1, n=-3, x=-2, g=4, d=3, e=3)
    le('eO-EE', eO=1, EE=-1)
    le('eta-eO', eta=1, eO=-1)
    le('eta-2nu', eta=1, nu=-2)
    le('EE-eO-2nu', EE=1, eO=-1, nu=-2)
    le('2t-B-eO', t=2, B=-1, eO=-1)
    le('LPQ', n=6, B=-6, L=-1, qY=-1, eO=-3, dT=-1)
    le('new-kernel', n=6, B=-9, L=-1, h=-1, eta=-3, s=1)
    le('dT-h-v-B', dT=1, h=-1, v=-1, B=-1)
    le('dT-2v-B', dT=1, v=-2, B=-1)
    le('dT-2N', dT=1, n=-2, B=2)
    le('dT-2(N-t)-B', dT=1, n=-2, B=1, t=2)
    le('tl-dO-g', tl=1, dO=-1, g=-1)
    le('tl-q', tl=1, q=-1)
    le('eps-dO-tl', eps=1, dO=-1, tl=-1)
    if char == 'odd':
        eq('dT=0', dT=1)
        le('sig-eps+nu', sig=1, eps=-1, nu=1)
        le('p-tl', p=1, tl=-1)
        le('global-pair', eps=1, sig=1, qY=1, dO=-2, q=-2)
        le('FPall', n=6, L=-1, dO=-12, q=-12, qY=5)
        le('FP6a', n=6, L=-1, dO=-12, tl=-12, h=-1, nu=2)
        le('FP6b', n=6, L=-1, dO=-12, tl=-6, p=-6, h=-1, nu=-4)
    # ---------- chain variables and new lines (this report, sections 2 and 3) ----------
    # iI = dim J_3 (= i), i4, i5, i6 = dim J_4, J_5, J_6; t3..t6 = dim(T cap J_3..J_6)
    if chain:
        eq('K2', L=1, n=-1, v=-5, s=3, iI=-3, h2=1)            # L = n+5v-3(s-i)-h2
        eq('K3', L3=1, n=-1, v=-9, s=6, iI=-6, h3=1)           # dim HP_3 = n+9v-6(s-i)-h3
        le('i-s', iI=1, s=-1)
        le('i4-i', i4=1, iI=-1)
        le('i5-i4', i5=1, i4=-1)
        le('i6-i5', i6=1, i5=-1)
        le('Ka', s=1, iI=-1, h1=1, v=-2)                       # H in HP_1
        le('Kb', s=2, iI=-2, h2=1, h1=-1, v=-3)                # HP_1 in HP_2
        le('chi', h1=3, h2=-1)                                 # chi = h2-3h1 >= 0
        le('Kd', L=1, L3=-1)                                   # HP_2 in HP_3
        le('Ke4', iI=5, i4=-2, s=-3)                           # 2(i-i4) <= 3(s-i), Kb one level down
        le('Ke5', i4=5, i5=-2, iI=-3)
        le('Ke6', i5=5, i6=-2, i4=-3)
        le('t3-t', t3=1, t=-1)
        le('t4-t3', t4=1, t3=-1)
        le('t5-t4', t5=1, t4=-1)
        le('t6-t5', t6=1, t5=-1)
        le('t3-i', t3=1, iI=-1)
        le('t4-i4', t4=1, i4=-1)
        le('t5-i5', t5=1, i5=-1)
        le('t6-i6', t6=1, i6=-1)
        le('KT3', t=1, t3=-1, s=-1, iI=1)                      # T/(T cap J_3) injects into W/I
        le('KT4', t3=1, t4=-1, iI=-1, i4=1)
        le('KT5', t4=1, t5=-1, i4=-1, i5=1)
        le('KT6', t5=1, t6=-1, i5=-1, i6=1)
        le('LPL', n=3, B=-3, v=-3, iI=-1, h1=1, eta=-1)        # 3N <= dim HP_1 + eta
        le('Z2all', t=2, t3=1, B=-1, R=-1, nu=-3)
        le('e2z-t4', e2z=1, t4=-1)
        le('e2z-eps', e2z=1, eps=-1)
        le('e2c-t', e2c=1, t=-1)
        le('e2c-3eps', e2c=1, eps=-3)
        if char == 'odd':
            le("LPQ'", n=6, B=-6, L=-1, qY=-1, eO=-2)
            le('Z2odd', t=2, t3=3, B=-1, R=-3, nu=-5)
            le("C3'", t=10, L=-1, us=-2, qY=-3, R=-20, nu=-4)  # needs char not 2, 3
            le('Z3', t=2, t3=3, t4=4, B=-1, R=-7, nu=-9, e2z=-4)  # needs char not 2, 3
            le('C3', t=10, R=-20, e2c=-10, L=-1, qY=-3)        # needs char not 2, 3
    for name, kw in extra: le(name, **kw)
    return E, A


def solve(char, extra=(), objective=None, verbose=True, chain=True, drop=(), label=None):
    E, A = model(char, extra, chain, drop); c = Matrix(row(x=1) if objective is None else row(**objective))
    G = Matrix([r for _, r, _ in E]); H = Matrix([b for _, _, b in E]); M = Matrix([r for _, r, _ in A]); b = Matrix([b for _, _, b in A])
    f = linprog(list(c), A_ub=M.tolist(), b_ub=list(b), A_eq=G.tolist(), b_eq=list(H), bounds=(0, None), method='highs')
    if not f.success: raise ValueError(f.message)
    J = [i for i, w in enumerate(f.x) if abs(w) > 1e-8]; I = [i for i, w in enumerate(f.ineqlin.residual) if abs(w) < 1e-8]
    K = G.col_join(M[I, :]); bb = H.col_join(b[I, :]); sol, pars = K[:, J].gauss_jordan_solve(bb); assert not pars
    z = Matrix.zeros(len(V), 1)
    for i, w in zip(J, sol): z[i] = w
    assert G * z == H and all(w >= 0 for w in z) and all(w >= 0 for w in b - M * z)
    C = Matrix.hstack(G.T, -M.T, Matrix.eye(len(V)))
    weights = list(f.eqlin.marginals) + list(-f.ineqlin.marginals) + list(f.lower.marginals)
    J = [i for i, w in enumerate(weights) if abs(w) > 1e-8]; sol, pars = C[:, J].gauss_jordan_solve(c); assert not pars
    w = Matrix.zeros(C.cols, 1)
    for i, a in zip(J, sol): w[i] = a
    lam = w[:len(E), 0]; y = w[len(E):len(E) + len(A), 0]; rest = w[len(E) + len(A):, 0]
    assert all(a >= 0 for a in y) and all(a >= 0 for a in rest) and C * w == c
    val = (c.T * z)[0]; assert (H.T * lam - b.T * y)[0] == val
    D = ilcm(*[a.q for a in w], 1)
    if verbose:
        print(char, label if label is not None else [name for name, _ in extra], 'chain' if chain else 'base', 'drop', list(drop),
              'objective=', val, 'r/m=', (24 + z[V.index('x')]) / 5)
        print('primal', {k: str(a) for k, a in zip(V, z) if a})
        if SHOW_TIGHT[0]:
            print('tight', [name for (name, _, _), a in zip(A, b - M * z) if not a])
        print('dual denominator', D, 'eq', {name: int(a * D) for (name, _, _), a in zip(E, lam) if a},
              'subtract', {name: int(a * D) for (name, _, _), a in zip(A, y) if a}, 'nonneg', {k: int(a * D) for k, a in zip(V, rest) if a})
    return val, z


def check_point(char, pt, label):
    """Exact check of a given point (m normalised to 1) against the chain model."""
    E, A = model(char)
    z = Matrix([Q(pt.get(k, 0)) for k in V])
    bad_eq = [name for name, r, b in E if (Matrix([r]) * z)[0] != b]
    bad = [(name, str((Matrix([r]) * z)[0])) for name, r, b in A if (Matrix([r]) * z)[0] > b]
    neg = [k for k, w in zip(V, z) if w < 0]
    print('check', label, char, 'x=', z[0], '| violated equations', bad_eq, '| violated lines (lhs>0)', bad, '| negative', neg)
    return not (bad_eq or bad or neg)


def flat(pt, mm, **over):
    """Scale an integer profile by 1/mm and extend it by a flat chain: i=i4=s, t3=t4=t, defects 0."""
    p = {k: Q(w, mm) for k, w in pt.items()}
    p.update(iI=p['s'], i4=p['s'], i5=p['s'], i6=p['s'], h1=0, h2=0, h3=0, L3=p['n'] + 9 * p.get('v', 0),
             t3=p['t'], t4=p['t'], t5=p['t'], t6=p['t'], e2z=min(p['t'], p.get('eps', 0)), e2c=p['t'])
    p.update({k: Q(w, mm) if not isinstance(w, type(Q(1))) else w for k, w in over.items()})
    return p


if __name__ == '__main__':
    print('### 0. Kontrolle: Basismodell ohne Kettenzeilen (muss 27/122, 6/25, 27/122 geben)')
    for char in ['all', 'odd', 'two']:
        val, _ = solve(char, chain=False)
        assert val == {'all': Q(27, 122), 'odd': Q(6, 25), 'two': Q(27, 122)}[char]
    print('\n### 1. Die beiden Grenzprofile der Grenzanalyse §2.1 mit flacher Kette (i=s, h2=0, t3=t4=t)')
    P_all = dict(x=27, g=3, d=12, n=72, s=72, t=18, B=54, eps=27, sig=27, dT=36, kap=18, u=30, dO=12, q=15, us=27, DS=57,
                 L=72, tl=15, p=15, aU=12)
    P_odd = dict(x=30, d=15, n=72, s=72, t=15, B=57, R=3, EE=6, eps=30, sig=30, kap=27, u=30, dO=15, q=15, us=30, DS=60, aS=3,
                 L=72, eO=6, tl=15, p=15, aU=15)
    check_point('all', flat(P_all, 122), 'GA-Ecke alle/zwei, m=122')
    check_point('two', flat(P_all, 122), 'GA-Ecke alle/zwei, m=122')
    check_point('odd', flat(P_odd, 125), 'GA-Ecke ungerade, m=125 (R=3)')
    # second point of the old optimal face in odd characteristic: R = EE = e_Omega = 0
    P_odd0 = dict(x=30, d=15, n=72, s=72, t=12, B=60, eps=30, sig=30, kap=36, u=30, dO=15, q=15, us=30, DS=60,
                  L=72, tl=15, p=15, aU=15)
    check_point('odd', flat(P_odd0, 125), 'ungerade, m=125, Punkt mit R=0')
    print('\n### 2. Volle Optimierung mit allen neuen Zeilen')
    for char in ['all', 'odd', 'two']:
        solve(char)
    print('\n### 2b. ungerade ohne die Zeilen, die Charakteristik 3 ausschliessen (C3\', Z3, C3)')
    solve('odd', drop=("C3'", 'Z3', 'C3'))
    print('\n### 3. Zusammen mit (9)')
    nine = ('9', dict(tl=4, dO=4, d=-5, g=-3))
    for char in ['all', 'odd']:
        solve(char, [nine], chain=False)
        solve(char, [nine])
    print('\n### 4. Bedingte Szenarien (keine hergeleiteten Zeilen); ab hier ohne die Liste der scharfen Zeilen')
    SHOW_TIGHT[0] = False
    Zh4 = ('Zh4', dict(t=2, t3=3, t4=4, B=-1, R=-7, nu=-9))
    Zh5 = ('Zh5', dict(t=2, t3=3, t4=4, t5=5, B=-1, R=-12, nu=-14))
    Zh6 = ('Zh6', dict(t=2, t3=3, t4=4, t5=5, t6=6, B=-1, R=-18, nu=-20))
    scen = [
        ('i=0 (Kettentiefe zwei)', [('i=0', dict(iI=1))], 'ao'),
        ('i4=0 (Kettentiefe drei)', [('i4=0', dict(i4=1))], 'ao'),
        ('s-i >= s/4', [('decay 1/4', dict(s=Q(1, 4) - 1, iI=1))], 'ao'),
        ('s-i >= s/2', [('decay 1/2', dict(s=Q(1, 2) - 1, iI=1))], 'ao'),
        ('t3=0 (T cap I = 0)', [('t3=0', dict(t3=1))], 'ao'),
        ('v >= t/2', [('v>=t/2', dict(t=Q(1, 2), v=-1))], 'ao'),
        ('v >= n/10', [('v>=n/10', dict(n=Q(1, 10), v=-1))], 'ao'),
        ('zweite Fehlerstufe null (e2z=e2c=0)', [('e2z=0', dict(e2z=1)), ('e2c=0', dict(e2c=1))], 'o'),
        ('zweite Fehlerstufe <= R', [('e2z<=R', dict(e2z=1, R=-1)), ('e2c<=R', dict(e2c=1, R=-1))], 'o'),
        ('zweite Fehlerstufe <= R+nu', [('e2z<=R+nu', dict(e2z=1, R=-1, nu=-1)), ('e2c<=R+nu', dict(e2c=1, R=-1, nu=-1))], 'o'),
        ('zweite Fehlerstufe <= EE', [('e2z<=EE', dict(e2z=1, EE=-1)), ('e2c<=EE', dict(e2c=1, EE=-1))], 'o'),
        ('nur Z3 mit e2z=0', [('e2z=0', dict(e2z=1))], 'o'),
        ('hoehere Fehler auf T null bis J_4', [Zh4], 'o'),
        ('hoehere Fehler auf T null bis J_5', [Zh4, Zh5], 'o'),
        ('hoehere Fehler auf T null bis J_6', [Zh4, Zh5, Zh6], 'o'),
        ('hoehere Fehler auf T null bis J_6 und (9)', [Zh4, Zh5, Zh6, nine], 'o'),
    ]
    for label, ex, where in scen:
        for char in ['all', 'odd']:
            if char[0] in where:
                solve(char, ex, label=label)
    print('\n### 5. Hypothetisch: Zeilen des ungeraden Systems im charakteristikfreien System, Kappen fuer dT')
    z2o = ('Z2odd', dict(t=2, t3=3, B=-1, R=-3, nu=-5))
    solve('all', [z2o], label='Z2odd in all')
    solve('all', [z2o, ('dT<=N', dict(dT=1, n=-1, B=1))], label='Z2odd und dT<=N in all')
    solve('all', [('dT<=N', dict(dT=1, n=-1, B=1))], label='dT<=N in all')
    solve('all', [('dT=0', dict(dT=1))], label='dT=0 in all')
    solve('all', [('dT=0', dict(dT=1)), z2o, ("LPQ'", dict(n=6, B=-6, L=-1, qY=-1, eO=-2))], label="dT=0, Z2odd, LPQ' in all")
    print('\n### 6. Charakteristik zwei, hypothetisch: Gewicht c vor t3 in der Z-Zeile, kubische Stufe ohne Quadrate')
    for cc in [Q(3, 2), Q(2), Q(5, 2), Q(3)]:
        solve('two', [('Z2c', dict(t=2, t3=cc, B=-1, R=-3, nu=-5))], label=f'two: 2t+({cc})t3 <= B+3R+5nu')
    solve('two', [('Z3two', dict(t=2, t3=1, t4=4, B=-1, R=-5, nu=-7))], label='two: 2t+t3+4t4 <= B+5R+7nu')
    print('\n### 7. Ungerade: zweiter Weg ohne quadratischen Zeugen (LPQ, LPQ\', FP6a, FP6b, FPall, C3\', C3 gestrichen)')
    solve('odd', drop=('LPQ', "LPQ'", 'new-kernel', 'FPall', 'FP6a', 'FP6b', "C3'", 'C3', 'Z3'), label='odd ohne quadratische Zeilen')
    solve('odd', drop=('LPQ', "LPQ'", 'new-kernel', 'FPall', 'FP6a', 'FP6b', "C3'", 'C3', 'Z3', 'Z2odd'), label='odd ohne quadratische Zeilen und ohne Z2odd')
    print('\n### 8. Hypothetisch: nicht wachsender Kettenabfall (delta_{j+1} <= delta_j) zusammen mit Abschnitt 4')
    mono = [('mono2', dict(s=1, iI=-1, v=-1)), ('mono3', dict(iI=2, i4=-1, s=-1)), ('mono4', dict(i4=2, i5=-1, iI=-1)),
            ('mono5', dict(i5=2, i6=-1, i4=-1))]
    solve('odd', mono, label='Abfall nicht wachsend')
    solve('odd', mono + [Zh4, Zh5, Zh6], label='Abfall nicht wachsend, hoehere Fehler auf T null bis J_6')
    solve('odd', mono + [Zh4, Zh5, Zh6, ('i6=0', dict(i6=1))], label='dasselbe und J_6 = 0')
```

### A.2 Rohausgabe

**hergeleitet (Prosa)** — Ungekürzt. `subtract` sind die Gewichte der Ungleichungen, `eq` die der Gleichungen, `nonneg` die Schlupfkoeffizienten der Variablen, alles mal `dual denominator`.

```text
### 0. Kontrolle: Basismodell ohne Kettenzeilen (muss 27/122, 6/25, 27/122 geben)
all [] base drop [] objective= 27/122 r/m= 591/122
primal {'x': '27/122', 'g': '3/122', 'd': '6/61', 'n': '36/61', 's': '36/61', 't': '9/61', 'B': '27/61', 'eps': '27/122', 'sig': '27/122', 'dT': '18/61', 'kap': '9/61', 'u': '15/61', 'dO': '6/61', 'q': '15/122', 'us': '27/122', 'DS': '57/122', 'L': '36/61', 'tl': '15/122', 'p': '15/122', 'aU': '6/61'}
tight ['s-t-B', 'EE-2R', 'R-EE', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 't+B-n', 'R43', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'N0', 'nu-qY', 'qY-ell0', 'Q20', 'Q24', 'L-n-5v', 'n-L', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'dT-2N', 'tl-dO-g', 'tl-q', 'eps-dO-tl']
dual denominator 244 eq {'DIM1': 100, 'DIM2': 18, 'ell0': -45} subtract {'s-t-B': 50, 'EE-2R': 30, 'B+R-eps-sig': 65, 'eps-g-2d': 65, 'nu+sig-g-2d': 65, 'R43': 10, 'kap+2t-B-EE': 30, 'dO-d': 45, 'q-g-d': 105, 'us+nu-d-q': 60, 'DS-u-us-ell0': 45, 'N0': 15} nonneg {'v': 100, 'e': 470, 'h': 190, 'R': 20, 'nu': 40, 'aS': 30}
odd [] base drop [] objective= 6/25 r/m= 606/125
primal {'x': '6/25', 'd': '3/25', 'n': '72/125', 's': '72/125', 't': '3/25', 'B': '57/125', 'R': '3/125', 'EE': '6/125', 'eps': '6/25', 'sig': '6/25', 'kap': '27/125', 'u': '6/25', 'dO': '3/25', 'q': '3/25', 'us': '6/25', 'DS': '12/25', 'aS': '3/125', 'L': '72/125', 'eO': '6/125', 'tl': '3/25', 'p': '3/25', 'aU': '3/25'}
tight ['s-t-B', 'EE-2R', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 't+B-n', 'B-2t-kap', 'dO-d', 'q-g-d', 'us-u', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'eps+sig-DS', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'N0', 'nu-qY', 'qY-ell0', 'Q20', 'Q24', 'L-n-5v', 'n-L', 'eO-EE', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'tl-dO-g', 'tl-q', 'eps-dO-tl', 'sig-eps+nu', 'p-tl', 'global-pair', 'FPall', 'FP6a', 'FP6b']
dual denominator 75 eq {'DIM1': 27, 'DIM2': 6, 'n=s+v': 30} subtract {'dO-d': 144, 'L-n-5v': 6, 'tl-dO-g': 72, 'p-tl': 12, 'FP6a': 4, 'FP6b': 2} nonneg {'v': 27, 'g': 15, 'e': 144, 'h': 51}
two [] base drop [] objective= 27/122 r/m= 591/122
primal {'x': '27/122', 'g': '3/122', 'd': '6/61', 'n': '36/61', 's': '36/61', 't': '9/61', 'B': '27/61', 'eps': '27/122', 'sig': '27/122', 'dT': '18/61', 'kap': '9/61', 'u': '15/61', 'dO': '6/61', 'q': '15/122', 'us': '27/122', 'DS': '57/122', 'L': '36/61', 'tl': '15/122', 'p': '15/122', 'aU': '6/61'}
tight ['s-t-B', 'EE-2R', 'R-EE', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 't+B-n', 'R43', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'N0', 'nu-qY', 'qY-ell0', 'Q20', 'Q24', 'L-n-5v', 'n-L', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'dT-2N', 'tl-dO-g', 'tl-q', 'eps-dO-tl']
dual denominator 244 eq {'DIM1': 100, 'DIM2': 18, 'ell0': -45} subtract {'s-t-B': 50, 'EE-2R': 30, 'B+R-eps-sig': 65, 'eps-g-2d': 65, 'nu+sig-g-2d': 65, 'R43': 10, 'kap+2t-B-EE': 30, 'dO-d': 45, 'q-g-d': 105, 'us+nu-d-q': 60, 'DS-u-us-ell0': 45, 'N0': 15} nonneg {'v': 100, 'e': 470, 'h': 190, 'R': 20, 'nu': 40, 'aS': 30}

### 1. Die beiden Grenzprofile der Grenzanalyse §2.1 mit flacher Kette (i=s, h2=0, t3=t4=t)
check GA-Ecke alle/zwei, m=122 all x= 27/122 | violated equations [] | violated lines (lhs>0) [] | negative []
check GA-Ecke alle/zwei, m=122 two x= 27/122 | violated equations [] | violated lines (lhs>0) [] | negative []
check GA-Ecke ungerade, m=125 (R=3) odd x= 6/25 | violated equations [] | violated lines (lhs>0) [("LPQ'", '6/125'), ('Z2odd', '9/125')] | negative []
check ungerade, m=125, Punkt mit R=0 odd x= 6/25 | violated equations [] | violated lines (lhs>0) [] | negative []

### 2. Volle Optimierung mit allen neuen Zeilen
all [] chain drop [] objective= 27/122 r/m= 591/122
primal {'x': '27/122', 'g': '3/122', 'd': '6/61', 'n': '36/61', 's': '36/61', 't': '9/61', 'B': '27/61', 'eps': '27/122', 'sig': '27/122', 'dT': '18/61', 'kap': '9/61', 'u': '15/61', 'dO': '6/61', 'q': '15/122', 'us': '27/122', 'DS': '57/122', 'L': '36/61', 'tl': '15/122', 'p': '15/122', 'aU': '6/61', 'iI': '36/61', 'i4': '36/61', 'i5': '36/61', 'i6': '36/61', 'L3': '36/61', 't3': '9/61', 't4': '9/61', 't5': '9/61', 't6': '9/61'}
tight ['s-t-B', 'EE-2R', 'R-EE', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 't+B-n', 'R43', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'N0', 'nu-qY', 'qY-ell0', 'Q20', 'Q24', 'L-n-5v', 'n-L', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'dT-2N', 'tl-dO-g', 'tl-q', 'eps-dO-tl', 'i-s', 'i4-i', 'i5-i4', 'i6-i5', 'Ka', 'Kb', 'chi', 'Kd', 'Ke4', 'Ke5', 'Ke6', 't3-t', 't4-t3', 't5-t4', 't6-t5', 'KT3', 'KT4', 'KT5', 'KT6', 'Z2all']
dual denominator 732 eq {'DIM1': 300, 'DIM2': 54, 'n=s+v': 60, 'ell0': -20, 'ell': -115} subtract {'s-t-B': 100, 'EE-2R': 120, 'B+R-eps-sig': 195, 'eps-g-2d': 195, 'nu+sig-g-2d': 195, 'R43': 20, 'kap+2t-B-EE': 60, 'dO-d': 20, 'q-g-d': 315, 'us+nu-d-q': 45, 'DS-u-d-q': 135, 'N0': 45, 'qY-ell0': 20, 'L-n-5v': 20, 'eO-EE': 60, 'LPQ': 20, 'dT-2N': 20} nonneg {'v': 260, 'e': 1410, 'h': 570, 'nu': 25, 'aS': 90, 'ell': 115}
odd [] chain drop [] objective= 6/25 r/m= 606/125
primal {'x': '6/25', 'd': '3/25', 'n': '72/125', 's': '72/125', 't': '12/125', 'B': '12/25', 'eps': '6/25', 'sig': '6/25', 'kap': '36/125', 'u': '6/25', 'dO': '3/25', 'q': '3/25', 'us': '6/25', 'DS': '12/25', 'L': '72/125', 'tl': '3/25', 'p': '3/25', 'aU': '3/25', 'iI': '72/125', 'i4': '72/125', 'i5': '72/125', 'i6': '72/125', 'L3': '72/125', 't3': '12/125', 't4': '12/125', 't5': '12/125', 't6': '12/125', 'e2z': '12/125', 'e2c': '24/625'}
tight ['s-t-B', 'EE-2R', 'R-EE', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 't+B-n', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'us-u', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'eps+sig-DS', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'nu-qY', 'qY-ell0', 'Q20', 'Q24', 'L-n-5v', 'n-L', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'tl-dO-g', 'tl-q', 'eps-dO-tl', 'sig-eps+nu', 'p-tl', 'global-pair', 'FPall', 'FP6a', 'FP6b', 'i-s', 'i4-i', 'i5-i4', 'i6-i5', 'Ka', 'Kb', 'chi', 'Kd', 'Ke4', 'Ke5', 'Ke6', 't3-t', 't4-t3', 't5-t4', 't6-t5', 'KT3', 'KT4', 'KT5', 'KT6', 'e2z-t4', "LPQ'", 'Z2odd', 'Z3', 'C3']
dual denominator 75 eq {'DIM1': 27, 'DIM2': 6, 'n=s+v': 30} subtract {'dO-d': 144, 'L-n-5v': 6, 'tl-dO-g': 72, 'p-tl': 12, 'FP6a': 4, 'FP6b': 2} nonneg {'v': 27, 'g': 15, 'e': 144, 'h': 51}
two [] chain drop [] objective= 27/122 r/m= 591/122
primal {'x': '27/122', 'g': '3/122', 'd': '6/61', 'n': '36/61', 's': '36/61', 't': '9/61', 'B': '27/61', 'eps': '27/122', 'sig': '27/122', 'dT': '18/61', 'kap': '9/61', 'u': '15/61', 'dO': '6/61', 'q': '15/122', 'us': '27/122', 'DS': '57/122', 'L': '36/61', 'tl': '15/122', 'p': '15/122', 'aU': '6/61', 'iI': '36/61', 'i4': '36/61', 'i5': '36/61', 'i6': '36/61', 'L3': '36/61', 't3': '9/61', 't4': '9/61', 't5': '9/61', 't6': '9/61'}
tight ['s-t-B', 'EE-2R', 'R-EE', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 't+B-n', 'R43', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'N0', 'nu-qY', 'qY-ell0', 'Q20', 'Q24', 'L-n-5v', 'n-L', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'dT-2N', 'tl-dO-g', 'tl-q', 'eps-dO-tl', 'i-s', 'i4-i', 'i5-i4', 'i6-i5', 'Ka', 'Kb', 'chi', 'Kd', 'Ke4', 'Ke5', 'Ke6', 't3-t', 't4-t3', 't5-t4', 't6-t5', 'KT3', 'KT4', 'KT5', 'KT6', 'Z2all']
dual denominator 732 eq {'DIM1': 300, 'DIM2': 54, 'n=s+v': 60, 'ell0': -20, 'ell': -115} subtract {'s-t-B': 100, 'EE-2R': 120, 'B+R-eps-sig': 195, 'eps-g-2d': 195, 'nu+sig-g-2d': 195, 'R43': 20, 'kap+2t-B-EE': 60, 'dO-d': 20, 'q-g-d': 315, 'us+nu-d-q': 45, 'DS-u-d-q': 135, 'N0': 45, 'qY-ell0': 20, 'L-n-5v': 20, 'eO-EE': 60, 'LPQ': 20, 'dT-2N': 20} nonneg {'v': 260, 'e': 1410, 'h': 570, 'nu': 25, 'aS': 90, 'ell': 115}

### 2b. ungerade ohne die Zeilen, die Charakteristik 3 ausschliessen (C3', Z3, C3)
odd [] chain drop ["C3'", 'Z3', 'C3'] objective= 6/25 r/m= 606/125
primal {'x': '6/25', 'd': '3/25', 'n': '72/125', 's': '72/125', 't': '12/125', 'B': '12/25', 'eps': '6/25', 'sig': '6/25', 'kap': '36/125', 'u': '6/25', 'dO': '3/25', 'q': '3/25', 'us': '6/25', 'DS': '12/25', 'L': '72/125', 'tl': '3/25', 'p': '3/25', 'aU': '3/25', 'iI': '72/125', 'i4': '72/125', 'i5': '72/125', 'i6': '72/125', 'L3': '72/125', 't3': '12/125', 't4': '12/125', 't5': '12/125', 't6': '12/125'}
tight ['s-t-B', 'EE-2R', 'R-EE', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 't+B-n', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'us-u', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'eps+sig-DS', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'nu-qY', 'qY-ell0', 'Q20', 'Q24', 'L-n-5v', 'n-L', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'tl-dO-g', 'tl-q', 'eps-dO-tl', 'sig-eps+nu', 'p-tl', 'global-pair', 'FPall', 'FP6a', 'FP6b', 'i-s', 'i4-i', 'i5-i4', 'i6-i5', 'Ka', 'Kb', 'chi', 'Kd', 'Ke4', 'Ke5', 'Ke6', 't3-t', 't4-t3', 't5-t4', 't6-t5', 'KT3', 'KT4', 'KT5', 'KT6', "LPQ'", 'Z2odd']
dual denominator 75 eq {'DIM1': 27, 'DIM2': 6, 'n=s+v': 30} subtract {'dO-d': 144, 'L-n-5v': 6, 'tl-dO-g': 72, 'p-tl': 12, 'FP6a': 4, 'FP6b': 2} nonneg {'v': 27, 'g': 15, 'e': 144, 'h': 51}

### 3. Zusammen mit (9)
all ['9'] base drop [] objective= 9/34 r/m= 165/34
primal {'x': '9/34', 'd': '9/68', 'n': '39/68', 's': '39/68', 't': '39/272', 'B': '117/272', 'eps': '45/272', 'sig': '9/34', 'dT': '39/136', 'kap': '39/272', 'u': '9/34', 'dO': '9/68', 'q': '9/68', 'us': '9/34', 'DS': '9/17', 'L': '39/68', 'tl': '9/272', 'p': '9/68', 'aU': '9/68'}
tight ['s-t-B', 'EE-2R', 'R-EE', 'B+R-eps-sig', 'nu+sig-g-2d', 't+B-n', 'R43', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'us-u', 'u-us-g', 'us+nu-d-q', 'sig-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'nu-qY', 'qY-ell0', 'Q20', 'Q24', 'L-n-5v', 'n-L', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'dT-2N', 'eps-dO-tl', '9']
dual denominator 68 eq {'DIM1': 20, 'DIM2': 6} subtract {'s-t-B': 25, 'EE-2R': 15, 'B+R-eps-sig': 40, 'nu+sig-g-2d': 40, 'R43': 5, 'kap+2t-B-EE': 15, 'eps-dO-tl': 40, '9': 10} nonneg {'v': 20, 'g': 10, 'e': 130, 'h': 50, 'R': 10, 'nu': 20}
all ['9'] chain drop [] objective= 9/34 r/m= 165/34
primal {'x': '9/34', 'd': '9/68', 'n': '39/68', 's': '39/68', 't': '39/272', 'B': '117/272', 'eps': '45/272', 'sig': '9/34', 'dT': '39/136', 'kap': '39/272', 'u': '9/34', 'dO': '9/68', 'q': '9/68', 'us': '9/34', 'DS': '9/17', 'L': '39/68', 'tl': '9/272', 'p': '9/68', 'aU': '9/68', 'iI': '39/68', 'i4': '39/68', 'i5': '39/68', 'i6': '39/68', 'L3': '39/68', 't3': '39/272', 't4': '39/272', 't5': '39/272', 't6': '39/272'}
tight ['s-t-B', 'EE-2R', 'R-EE', 'B+R-eps-sig', 'nu+sig-g-2d', 't+B-n', 'R43', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'us-u', 'u-us-g', 'us+nu-d-q', 'sig-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'nu-qY', 'qY-ell0', 'Q20', 'Q24', 'L-n-5v', 'n-L', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'dT-2N', 'eps-dO-tl', 'i-s', 'i4-i', 'i5-i4', 'i6-i5', 'Ka', 'Kb', 'chi', 'Kd', 'Ke4', 'Ke5', 'Ke6', 't3-t', 't4-t3', 't5-t4', 't6-t5', 'KT3', 'KT4', 'KT5', 'KT6', 'Z2all', '9']
dual denominator 238 eq {'DIM1': 70, 'DIM2': 21, 'n=s+v': 15, 'ell': -35, 'K3': -5} subtract {'s-t-B': 90, 'EE-2R': 15, 'B+R-eps-sig': 140, 'nu+sig-g-2d': 100, 'q-g-d': 40, 'us-u': 35, 'sig-us': 35, 'sig-d-p': 5, 'p-q': 5, 'Q24': 5, 'eO-EE': 15, 'LPQ': 5, 'dT-2N': 5, 'eps-dO-tl': 140, 'Kd': 5, 'KT3': 30, 'Z2all': 30, '9': 35} nonneg {'v': 35, 'e': 455, 'h': 170, 'R': 80, 'ell': 35, 'h3': 5}
odd ['9'] base drop [] objective= 3/8 r/m= 39/8
primal {'x': '3/8', 'v': '7/24', 'd': '1/24', 'n': '5/12', 's': '1/8', 't': '3/80', 'B': '5/48', 'eps': '5/96', 'sig': '5/96', 'kap': '7/240', 'u': '5/96', 'dO': '1/24', 'q': '1/96', 'us': '5/96', 'DS': '5/48', 'L': '15/8', 'tl': '1/96', 'p': '1/96', 'aU': '1/24'}
tight ['EE-2R', 'R-EE', 'B+R-eps-sig', 'R43', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'us-u', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'eps+sig-DS', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'nu-qY', 'qY-ell0', 'Q20', 'L-n-5v', 'L-dimS', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'tl-q', 'eps-dO-tl', 'sig-eps+nu', 'p-tl', 'global-pair', 'FPall', 'FP6a', 'FP6b', '9']
dual denominator 8 eq {'DIM2': 1, 'n=s+v': 5} subtract {'L-n-5v': 1, 'FP6a': 1, '9': 3} nonneg {'g': 1, 'e': 15, 'h': 4, 'nu': 2}
odd ['9'] chain drop [] objective= 3/8 r/m= 39/8
primal {'x': '3/8', 'v': '7/24', 'd': '1/24', 'n': '5/12', 's': '1/8', 't': '1/48', 'B': '5/48', 'eps': '5/96', 'sig': '5/96', 'kap': '1/16', 'u': '5/96', 'dO': '1/24', 'q': '1/96', 'us': '5/96', 'DS': '5/48', 'L': '15/8', 'tl': '1/96', 'p': '1/96', 'aU': '1/24', 'iI': '1/8', 'i4': '1/8', 'i5': '1/8', 'i6': '1/8', 'L3': '73/24', 't3': '1/48', 't4': '1/48', 't5': '1/48', 't6': '1/48', 'e2z': '1/48'}
tight ['s-t-B', 'EE-2R', 'R-EE', 'B+R-eps-sig', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'us-u', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'eps+sig-DS', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'nu-qY', 'qY-ell0', 'Q20', 'L-n-5v', 'L-dimS', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'tl-q', 'eps-dO-tl', 'sig-eps+nu', 'p-tl', 'global-pair', 'FPall', 'FP6a', 'FP6b', 'i-s', 'i4-i', 'i5-i4', 'i6-i5', 'chi', 'Ke4', 'Ke5', 'Ke6', 't3-t', 't4-t3', 't5-t4', 't6-t5', 'KT3', 'KT4', 'KT5', 'KT6', 'e2z-t4', "LPQ'", 'Z2odd', 'Z3', '9']
dual denominator 8 eq {'DIM2': 1, 'n=s+v': 5} subtract {'L-n-5v': 1, 'FP6a': 1, '9': 3} nonneg {'g': 1, 'e': 15, 'h': 4, 'nu': 2}

### 4. Bedingte Szenarien (keine hergeleiteten Zeilen); ab hier ohne die Liste der scharfen Zeilen
all i=0 (Kettentiefe zwei) chain drop [] objective= 18/53 r/m= 258/53
primal {'x': '18/53', 'v': '12/53', 'd': '3/53', 'n': '24/53', 's': '12/53', 't': '24/265', 'B': '12/53', 'eps': '6/53', 'sig': '6/53', 'dT': '24/53', 'kap': '12/265', 'u': '6/53', 'dO': '3/53', 'q': '3/53', 'us': '6/53', 'DS': '12/53', 'L': '48/53', 'tl': '3/53', 'p': '3/53', 'aU': '3/53', 'L3': '60/53'}
dual denominator 318 eq {'DIM1': 30, 'DIM2': 36, 'n=s+v': 95, 'ell': -75, 'K2': -25} subtract {'EE-2R': 45, 'B+R-eps-sig': 150, 'nu+sig-g-2d': 60, 'dO-d': 150, 'q-g-d': 165, 'sig-us': 15, 'eps+sig-DS': 75, 'DS-u-d-q': 90, 'u+us+qY-DS': 15, 'eO-EE': 45, 'eta-2nu': 30, 'LPQ': 15, 'new-kernel': 10, 'dT-2N': 15, 'tl-dO-g': 75, 'eps-dO-tl': 75, 'chi': 25, 'i=0': 75} nonneg {'g': 15, 'e': 600, 'h': 200, 'R': 60, 'ell': 75, 'h1': 75}
odd i=0 (Kettentiefe zwei) chain drop [] objective= 3/8 r/m= 39/8
primal {'x': '3/8', 'v': '1/3', 'd': '1/48', 'n': '19/48', 's': '1/16', 't': '3/80', 'B': '1/12', 'eps': '1/24', 'sig': '1/24', 'kap': '1/120', 'u': '1/24', 'dO': '1/48', 'q': '1/48', 'us': '1/24', 'DS': '1/12', 'L': '15/8', 'tl': '1/48', 'p': '1/48', 'aU': '1/48', 'L3': '145/48'}
dual denominator 64 eq {'DIM2': 8, 'n=s+v': 25, 'K2': -5} subtract {'dO-d': 120, 'tl-dO-g': 60, 'FP6a': 5, 'chi': 5, 'i=0': 15} nonneg {'g': 20, 'e': 120, 'h': 35, 'nu': 10, 'h1': 15}
all i4=0 (Kettentiefe drei) chain drop [] objective= 132/457 r/m= 2220/457
primal {'x': '132/457', 'v': '54/457', 'd': '39/457', 'n': '234/457', 's': '180/457', 't': '252/2285', 'B': '144/457', 'R': '12/457', 'EE': '24/457', 'eps': '78/457', 'sig': '78/457', 'dT': '180/457', 'kap': '216/2285', 'u': '78/457', 'dO': '39/457', 'q': '39/457', 'us': '78/457', 'DS': '156/457', 'aS': '12/457', 'L': '288/457', 'eO': '24/457', 'tl': '39/457', 'p': '39/457', 'aU': '39/457', 'iI': '108/457', 'L3': '288/457'}
dual denominator 32904 eq {'DIM1': 7560, 'DIM2': 3168, 'n=s+v': 10730, 'ell0': -1545, 'ell': -6375, 'K2': -2605, 'K3': -585} subtract {'EE-2R': 7830, 'B+R-eps-sig': 15660, 'eps-g-2d': 7740, 'nu+sig-g-2d': 7740, 'dO-d': 1545, 'q-g-d': 15840, 'eps+sig-DS': 7920, 'DS-u-d-q': 7920, 'qY-ell0': 1545, 'Q20': 1065, 'eO-EE': 7830, 'eta-2nu': 1740, 'LPQ': 2610, 'new-kernel': 580, 'dT-2N': 2610, 'chi': 2605, 'Kd': 585, 'Ke4': 2265, 'i4=0': 4530} nonneg {'e': 62640, 'h': 21755, 'ell': 6375, 'h1': 7815, 'h3': 585}
odd i4=0 (Kettentiefe drei) chain drop [] objective= 294/919 r/m= 4470/919
primal {'x': '294/919', 'v': '108/919', 'd': '93/919', 'n': '468/919', 's': '360/919', 't': '474/4595', 'B': '372/919', 'eps': '186/919', 'sig': '186/919', 'kap': '912/4595', 'u': '186/919', 'dO': '93/919', 'q': '93/919', 'us': '186/919', 'DS': '372/919', 'L': '576/919', 'tl': '93/919', 'p': '93/919', 'aU': '93/919', 'iI': '216/919', 'L3': '576/919', 'e2c': '186/4595'}
dual denominator 11028 eq {'DIM1': 1620, 'DIM2': 1176, 'n=s+v': 4350, 'K2': -465, 'K3': -405} subtract {'dO-d': 20880, 'tl-dO-g': 10440, 'p-tl': 1740, 'FP6a': 580, 'FP6b': 290, 'chi': 465, 'Kd': 405, 'Ke4': 765, 'i4=0': 1530} nonneg {'g': 2940, 'e': 20880, 'h': 6630, 'h1': 1395, 'h3': 405}
all s-i >= s/4 chain drop [] objective= 25/93 r/m= 2257/465
primal {'x': '25/93', 'v': '13/155', 'd': '43/465', 'n': '247/465', 's': '208/465', 't': '287/2325', 'B': '11/31', 'R': '7/465', 'EE': '14/465', 'eps': '86/465', 'sig': '86/465', 'dT': '164/465', 'kap': '251/2325', 'u': '86/465', 'dO': '43/465', 'q': '43/465', 'us': '86/465', 'DS': '172/465', 'aS': '7/465', 'L': '286/465', 'eO': '14/465', 'tl': '43/465', 'p': '43/465', 'aU': '43/465', 'iI': '52/155', 'i4': '26/155', 'L3': '286/465', 't3': '9/775'}
dual denominator 2232 eq {'DIM1': 632, 'DIM2': 200, 'n=s+v': 492, 'ell0': -125, 'ell': -375, 'K2': -88, 'K3': -76} subtract {'EE-2R': 492, 'B+R-eps-sig': 492, 'eps-g-2d': 492, 'nu+sig-g-2d': 492, 'dO-d': 125, 'q-g-d': 1148, 'us-u': 8, 'us+nu-d-q': 156, 'DS-u-d-q': 492, 'R-aS': 328, 'N0': 164, 'qY-ell0': 125, 'Q20': 39, 'eO-EE': 492, 'LPQ': 164, 'dT-2N': 164, 'chi': 88, 'Kd': 76, 'decay 1/4': 720} nonneg {'e': 4264, 'h': 1593, 'ell': 375, 'h1': 264, 'h3': 76}
odd s-i >= s/4 chain drop [] objective= 192/647 r/m= 3144/647
primal {'x': '192/647', 'v': '54/647', 'd': '69/647', 'n': '342/647', 's': '288/647', 't': '66/647', 'B': '276/647', 'eps': '138/647', 'sig': '138/647', 'kap': '144/647', 'u': '138/647', 'dO': '69/647', 'q': '69/647', 'us': '138/647', 'DS': '276/647', 'L': '396/647', 'tl': '69/647', 'p': '69/647', 'aU': '69/647', 'iI': '216/647', 'i4': '108/647', 'L3': '396/647', 'e2c': '132/3235'}
dual denominator 7764 eq {'DIM1': 1620, 'DIM2': 768, 'n=s+v': 3075, 'K2': -210, 'K3': -405} subtract {'dO-d': 14760, 'tl-dO-g': 7380, 'p-tl': 1230, 'FP6a': 410, 'FP6b': 205, 'chi': 210, 'Kd': 405, 'decay 1/4': 3060} nonneg {'g': 1920, 'e': 14760, 'h': 4845, 'h1': 630, 'h3': 405}
all s-i >= s/2 chain drop [] objective= 714/2369 r/m= 11514/2369
primal {'x': '714/2369', 'v': '324/2369', 'd': '195/2369', 'n': '1188/2369', 's': '864/2369', 't': '1296/11845', 'B': '720/2369', 'R': '60/2369', 'EE': '120/2369', 'eps': '390/2369', 'sig': '390/2369', 'dT': '936/2369', 'kap': '1008/11845', 'u': '390/2369', 'dO': '195/2369', 'q': '195/2369', 'us': '390/2369', 'DS': '780/2369', 'aS': '60/2369', 'L': '1512/2369', 'eO': '120/2369', 'tl': '195/2369', 'p': '195/2369', 'aU': '195/2369', 'iI': '432/2369', 'L3': '1512/2369'}
dual denominator 14214 eq {'DIM1': 2790, 'DIM2': 1428, 'n=s+v': 4625, 'ell0': -1125, 'K2': -1240, 'K3': -135} subtract {'EE-2R': 3375, 'B+R-eps-sig': 6750, 'eps-g-2d': 5625, 'nu+sig-g-2d': 5625, 'dO-d': 1125, 'q-g-d': 2250, 'eps+sig-DS': 1125, 'DS-u-d-q': 1125, 'qY-ell0': 1125, 'eO-EE': 3375, 'eta-2nu': 750, 'LPQ': 1125, 'new-kernel': 250, 'dT-2N': 1125, 'chi': 1240, 'Kd': 135, 'decay 1/2': 4530} nonneg {'g': 2445, 'e': 27000, 'h': 9680, 'nu': 4125, 'h1': 3720, 'h3': 135}
odd s-i >= s/2 chain drop [] objective= 132/397 r/m= 1932/397
primal {'x': '132/397', 'v': '54/397', 'd': '39/397', 'n': '198/397', 's': '144/397', 't': '204/1985', 'B': '156/397', 'eps': '78/397', 'sig': '78/397', 'kap': '372/1985', 'u': '78/397', 'dO': '39/397', 'q': '39/397', 'us': '78/397', 'DS': '156/397', 'L': '252/397', 'tl': '39/397', 'p': '39/397', 'aU': '39/397', 'iI': '72/397', 'L3': '252/397', 'e2c': '78/1985'}
dual denominator 4764 eq {'DIM1': 540, 'DIM2': 528, 'n=s+v': 1875, 'K2': -240, 'K3': -135} subtract {'dO-d': 9000, 'tl-dO-g': 4500, 'p-tl': 750, 'FP6a': 250, 'FP6b': 125, 'chi': 240, 'Kd': 135, 'decay 1/2': 1530} nonneg {'g': 1320, 'e': 9000, 'h': 2805, 'h1': 720, 'h3': 135}
all t3=0 (T cap I = 0) chain drop [] objective= 126/485 r/m= 11766/2425
primal {'x': '126/485', 'v': '144/2425', 'd': '243/2425', 'n': '264/485', 's': '1176/2425', 't': '204/2425', 'B': '972/2425', 'eps': '486/2425', 'sig': '486/2425', 'dT': '696/2425', 'kap': '564/2425', 'u': '486/2425', 'dO': '243/2425', 'q': '243/2425', 'us': '486/2425', 'DS': '972/2425', 'L': '1392/2425', 'tl': '243/2425', 'p': '243/2425', 'aU': '243/2425', 'iI': '972/2425', 'i4': '666/2425', 'i5': '207/2425', 'i6': '207/2425', 'h1': '12/2425', 'h2': '36/2425', 'L3': '1392/2425'}
dual denominator 485 eq {'DIM1': 149, 'DIM2': 42, 'n=s+v': 66, 'ell0': -22, 'ell': -83, 'K2': 2, 'K3': -24} subtract {'s-t-B': 144, 'EE-2R': 66, 'B+R-eps-sig': 232, 'eps-g-2d': 127, 'nu+sig-g-2d': 127, 'dO-d': 22, 'q-g-d': 210, 'eps+sig-DS': 105, 'DS-u-d-q': 105, 'qY-ell0': 22, 'eO-EE': 66, 'LPQ': 22, 'dT-2N': 22, 'Kb': 3, 'chi': 1, 'Kd': 24, 'KT3': 144, 't3=0': 144} nonneg {'e': 928, 'h': 359, 'R': 100, 'nu': 127, 'ell': 83, 'h3': 24}
odd t3=0 (T cap I = 0) chain drop [] objective= 978/3643 r/m= 17682/3643
primal {'x': '978/3643', 'v': '144/3643', 'd': '417/3643', 'n': '2016/3643', 's': '1872/3643', 't': '204/3643', 'B': '1668/3643', 'eps': '834/3643', 'sig': '834/3643', 'kap': '1260/3643', 'u': '834/3643', 'dO': '417/3643', 'q': '417/3643', 'us': '834/3643', 'DS': '1668/3643', 'L': '2088/3643', 'tl': '417/3643', 'p': '417/3643', 'aU': '417/3643', 'iI': '1668/3643', 'i4': '1362/3643', 'i5': '903/3643', 'i6': '903/3643', 'h1': '12/3643', 'h2': '36/3643', 'L3': '2088/3643'}
dual denominator 10929 eq {'DIM1': 3105, 'DIM2': 978, 'n=s+v': 1650, 'K2': 210, 'K3': -540} subtract {'s-t-B': 3240, 'B+R-eps-sig': 3240, 'dO-d': 17640, 'sig-d-p': 3240, 'tl-dO-g': 10440, 'eps-dO-tl': 3240, 'p-tl': 3900, 'FP6a': 220, 'FP6b': 110, 'Kb': 315, 'chi': 105, 'Kd': 540, 'KT3': 3240, 't3=0': 3240} nonneg {'g': 2445, 'e': 20880, 'h': 7665, 'R': 3240, 'h3': 540}
all v >= t/2 chain drop [] objective= 18/73 r/m= 354/73
primal {'x': '18/73', 'v': '9/146', 'g': '3/146', 'd': '6/73', 'n': '81/146', 's': '36/73', 't': '9/73', 'B': '27/73', 'eps': '27/146', 'sig': '27/146', 'dT': '27/73', 'kap': '9/73', 'u': '15/73', 'dO': '6/73', 'q': '15/146', 'us': '27/146', 'DS': '57/146', 'L': '54/73', 'tl': '15/146', 'p': '15/146', 'aU': '6/73', 'iI': '33/73', 'i4': '57/146', 'i5': '87/292', 'i6': '93/584', 'L3': '63/73', 't3': '6/73', 't4': '3/146'}
dual denominator 292 eq {'DIM1': 100, 'DIM2': 24, 'ell': -60} subtract {'s-t-B': 75, 'EE-2R': 15, 'B+R-eps-sig': 70, 'nu+sig-g-2d': 70, 'R43': 5, 'kap+2t-B-EE': 15, 'dO-d': 140, 'q-g-d': 140, 'us+nu-d-q': 10, 'DS-u-d-q': 70, 'u+us+qY-DS': 10, 'N0': 20, 'tl-dO-g': 70, 'eps-dO-tl': 70, 'v>=t/2': 100} nonneg {'e': 560, 'h': 220, 'R': 60, 'aS': 40, 'qY': 10, 'ell': 60}
odd v >= t/2 chain drop [] objective= 12/47 r/m= 228/47
primal {'x': '12/47', 'v': '2/47', 'd': '5/47', 'n': '26/47', 's': '24/47', 't': '4/47', 'B': '20/47', 'eps': '10/47', 'sig': '10/47', 'kap': '12/47', 'u': '10/47', 'dO': '5/47', 'q': '5/47', 'us': '10/47', 'DS': '20/47', 'L': '36/47', 'tl': '5/47', 'p': '5/47', 'aU': '5/47', 'iI': '24/47', 'i4': '24/47', 'i5': '24/47', 'i6': '24/47', 'L3': '44/47', 't3': '4/47', 't4': '4/47', 't5': '4/47', 't6': '4/47', 'e2z': '4/47', 'e2c': '2/235'}
dual denominator 564 eq {'DIM1': 180, 'DIM2': 48, 'n=s+v': 150, 'K2': -30} subtract {'s-t-B': 90, 'EE-2R': 50, 'B+R-eps-sig': 240, 'eps-g-2d': 240, 'nu+sig-g-2d': 240, 'dO-d': 60, 'q-g-d': 60, 'eO-EE': 50, 'FPall': 5, 'i5-i4': 40, 'chi': 30, 'Ke4': 30, 'Ke5': 20, "LPQ'": 25, 'v>=t/2': 180} nonneg {'g': 120, 'e': 1080, 'h': 420, 'R': 140, 'nu': 240, 'h1': 90}
all v >= n/10 chain drop [] objective= 21/86 r/m= 417/86
primal {'x': '21/86', 'v': '12/215', 'g': '9/430', 'd': '18/215', 'n': '24/43', 's': '108/215', 't': '27/215', 'B': '81/215', 'eps': '81/430', 'sig': '81/430', 'dT': '78/215', 'kap': '27/215', 'u': '9/43', 'dO': '18/215', 'q': '9/86', 'us': '81/430', 'DS': '171/430', 'L': '156/215', 'tl': '9/86', 'p': '9/86', 'aU': '18/215', 'iI': '20/43', 'i4': '88/215', 'i5': '14/43', 'i6': '1/5', 'L3': '36/43', 't3': '19/215', 't4': '7/215'}
dual denominator 516 eq {'DIM1': 180, 'DIM2': 42, 'n=s+v': 20, 'ell0': -105} subtract {'s-t-B': 100, 'EE-2R': 60, 'B+R-eps-sig': 125, 'nu+sig-g-2d': 45, 'R43': 20, 'kap+2t-B-EE': 60, 'dO-d': 355, 'q-g-d': 325, 'us+nu-d-q': 140, 'sig-d-p': 80, 'p-q': 80, 'DS-u-us-ell0': 105, 'N0': 35, 'tl-dO-g': 125, 'eps-dO-tl': 125, 'v>=n/10': 200} nonneg {'e': 990, 'h': 390, 'R': 40, 'aS': 70}
odd v >= n/10 chain drop [] objective= 114/439 r/m= 2130/439
primal {'x': '114/439', 'v': '24/439', 'd': '45/439', 'n': '240/439', 's': '216/439', 't': '36/439', 'B': '180/439', 'eps': '90/439', 'sig': '90/439', 'kap': '108/439', 'u': '90/439', 'dO': '45/439', 'q': '45/439', 'us': '90/439', 'DS': '180/439', 'L': '360/439', 'tl': '45/439', 'p': '45/439', 'aU': '45/439', 'iI': '216/439', 'i4': '216/439', 'i5': '216/439', 'i6': '216/439', 'L3': '456/439', 't3': '36/439', 't4': '36/439', 't5': '36/439', 't6': '36/439', 'e2z': '36/439'}
dual denominator 2634 eq {'DIM1': 810, 'DIM2': 228, 'n=s+v': 1140, 'K2': -210} subtract {'EE-2R': 350, 'B+R-eps-sig': 1050, 'eps-g-2d': 1050, 'nu+sig-g-2d': 1050, 'dO-d': 420, 'q-g-d': 420, 'eO-EE': 350, 'FPall': 35, 'i5-i4': 280, 'chi': 210, 'Ke4': 210, 'Ke5': 140, "LPQ'": 175, 'v>=n/10': 900} nonneg {'g': 570, 'e': 5040, 'h': 1950, 'R': 350, 'nu': 1050, 'h1': 630}
odd zweite Fehlerstufe null (e2z=e2c=0) chain drop [] objective= 2254/8909 r/m= 43214/8909
primal {'x': '2254/8909', 'v': '624/44545', 'd': '5323/44545', 'n': '25288/44545', 's': '24664/44545', 't': '4184/44545', 'B': '4096/8909', 'R': '812/44545', 'EE': '1624/44545', 'eps': '10646/44545', 'sig': '10646/44545', 'kap': '12112/44545', 'u': '10646/44545', 'dO': '5323/44545', 'q': '5323/44545', 'us': '10646/44545', 'DS': '21292/44545', 'aS': '812/44545', 'L': '5120/8909', 'eO': '1624/44545', 'tl': '5323/44545', 'p': '5323/44545', 'aU': '5323/44545', 'iI': '4756/8909', 'i4': '22454/44545', 'i5': '4093/8909', 'i6': '34963/89090', 'h1': '52/44545', 'h2': '156/44545', 'L3': '5120/8909', 't3': '660/8909', 't4': '1974/44545'}
dual denominator 26727 eq {'DIM1': 8695, 'DIM2': 2254, 'n=s+v': 2820, 'K2': 370, 'K3': -1300} subtract {'s-t-B': 8450, 'EE-2R': 1250, 'B+R-eps-sig': 12800, 'dO-d': 42260, 'q-g-d': 3080, 'sig-d-p': 5860, 'eO-EE': 1250, 'tl-dO-g': 22520, 'eps-dO-tl': 16660, 'sig-eps+nu': 5400, 'p-tl': 5860, 'global-pair': 1540, 'Kb': 555, 'chi': 185, 'Kd': 1300, 'Ke4': 1200, 'KT3': 4200, 'KT4': 2400, "LPQ'": 625, 'Z3': 600, 'C3': 305, 'e2z=0': 2400, 'e2c=0': 3050} nonneg {'g': 5635, 'e': 51200, 'h': 19965, 'h3': 1300}
odd zweite Fehlerstufe <= R chain drop [] objective= 110166/439361 r/m= 2130966/439361
primal {'x': '110166/439361', 'v': '5472/439361', 'd': '52347/439361', 'n': '249864/439361', 's': '244392/439361', 't': '39876/439361', 'B': '15732/33797', 'R': '4872/439361', 'EE': '9744/439361', 'eps': '104694/439361', 'sig': '104694/439361', 'kap': '124764/439361', 'u': '104694/439361', 'dO': '52347/439361', 'q': '52347/439361', 'us': '104694/439361', 'DS': '209388/439361', 'aS': '4872/439361', 'L': '252600/439361', 'eO': '9744/439361', 'tl': '52347/439361', 'p': '52347/439361', 'aU': '52347/439361', 'iI': '236640/439361', 'i4': '225012/439361', 'i5': '207570/439361', 'i6': '181407/439361', 'h1': '456/439361', 'h2': '1368/439361', 'L3': '252600/439361', 't3': '32124/439361', 't4': '20496/439361', 't5': '3054/439361', 'e2z': '4872/439361', 'e2c': '4872/439361'}
dual denominator 439361 eq {'DIM1': 145585, 'DIM2': 36722, 'n=s+v': 72110, 'K2': 9210, 'K3': -24700} subtract {'s-t-B': 111500, 'EE-2R': 29200, 'B+R-eps-sig': 210500, 'dO-d': 716830, 'q-g-d': 34540, 'sig-d-p': 90630, 'eO-EE': 29200, 'tl-dO-g': 386460, 'eps-dO-tl': 295830, 'sig-eps+nu': 102600, 'p-tl': 90630, 'global-pair': 17270, 'Kb': 13815, 'chi': 4605, 'Kd': 24700, 'Ke4': 22800, 'KT3': 79800, 'KT4': 45600, "LPQ'": 14600, 'Z3': 11400, 'C3': 890, 'e2z<=R': 45600, 'e2c<=R': 8900} nonneg {'g': 91805, 'e': 842000, 'h': 329195, 'h3': 24700}
odd zweite Fehlerstufe <= R+nu chain drop [] objective= 110166/439361 r/m= 2130966/439361
primal {'x': '110166/439361', 'v': '5472/439361', 'd': '52347/439361', 'n': '249864/439361', 's': '244392/439361', 't': '39876/439361', 'B': '15732/33797', 'R': '4872/439361', 'EE': '9744/439361', 'eps': '104694/439361', 'sig': '104694/439361', 'kap': '124764/439361', 'u': '104694/439361', 'dO': '52347/439361', 'q': '52347/439361', 'us': '104694/439361', 'DS': '209388/439361', 'aS': '4872/439361', 'L': '252600/439361', 'eO': '9744/439361', 'tl': '52347/439361', 'p': '52347/439361', 'aU': '52347/439361', 'iI': '236640/439361', 'i4': '225012/439361', 'i5': '207570/439361', 'i6': '181407/439361', 'h1': '456/439361', 'h2': '1368/439361', 'L3': '252600/439361', 't3': '32124/439361', 't4': '20496/439361', 't5': '3054/439361', 'e2z': '4872/439361', 'e2c': '4872/439361'}
dual denominator 439361 eq {'DIM1': 145585, 'DIM2': 36722, 'n=s+v': 72110, 'K2': 9210, 'K3': -24700} subtract {'s-t-B': 111500, 'EE-2R': 29200, 'B+R-eps-sig': 210500, 'dO-d': 771330, 'q-g-d': 34540, 'sig-d-p': 36130, 'eO-EE': 29200, 'tl-dO-g': 386460, 'eps-dO-tl': 350330, 'sig-eps+nu': 157100, 'p-tl': 36130, 'global-pair': 17270, 'Kb': 13815, 'chi': 4605, 'Kd': 24700, 'Ke4': 22800, 'KT3': 79800, 'KT4': 45600, "LPQ'": 14600, 'Z3': 11400, 'C3': 890, 'e2z<=R+nu': 45600, 'e2c<=R+nu': 8900} nonneg {'g': 91805, 'e': 842000, 'h': 329195, 'h3': 24700}
odd zweite Fehlerstufe <= EE chain drop [] objective= 18606/74981 r/m= 363630/74981
primal {'x': '18606/74981', 'v': '288/74981', 'd': '9159/74981', 'n': '42984/74981', 's': '42696/74981', 't': '8580/74981', 'B': '34116/74981', 'R': '2520/74981', 'EE': '5040/74981', 'eps': '18318/74981', 'sig': '18318/74981', 'kap': '16956/74981', 'u': '18318/74981', 'dO': '9159/74981', 'q': '9159/74981', 'us': '18318/74981', 'DS': '36636/74981', 'aS': '2520/74981', 'L': '43128/74981', 'eO': '5040/74981', 'tl': '9159/74981', 'p': '9159/74981', 'aU': '9159/74981', 'iI': '42288/74981', 'i4': '41676/74981', 'i5': '40758/74981', 'i6': '39381/74981', 'h1': '24/74981', 'h2': '72/74981', 'L3': '43128/74981', 't3': '8172/74981', 't4': '7560/74981', 't5': '6642/74981', 't6': '5265/74981', 'e2z': '5040/74981'}
dual denominator 74981 eq {'DIM1': 25365, 'DIM2': 6202, 'n=s+v': 10350, 'K2': 2010, 'K3': -4080} subtract {'s-t-B': 20660, 'EE-2R': 10500, 'B+R-eps-sig': 35940, 'dO-d': 136760, 'sig-d-p': 7000, 'Q20': 2070, 'eO-EE': 4140, 'tl-dO-g': 71880, 'eps-dO-tl': 64880, 'sig-eps+nu': 28940, 'p-tl': 7000, 'Kb': 3015, 'chi': 1005, 'Kd': 4080, 'Ke4': 3180, 'KT3': 14940, 'KT4': 6360, "LPQ'": 2070, 'Z2odd': 1270, 'Z3': 1590, 'e2z<=EE': 6360} nonneg {'g': 15505, 'e': 143760, 'h': 54305, 'h3': 4080}
odd nur Z3 mit e2z=0 chain drop [] objective= 10122/40447 r/m= 196170/40447
primal {'x': '10122/40447', 'v': '576/40447', 'd': '4773/40447', 'n': '2088/3677', 's': '22392/40447', 't': '300/3677', 'B': '19092/40447', 'eps': '9546/40447', 'sig': '9546/40447', 'kap': '12492/40447', 'u': '9546/40447', 'dO': '4773/40447', 'q': '4773/40447', 'us': '9546/40447', 'DS': '19092/40447', 'L': '23256/40447', 'tl': '4773/40447', 'p': '4773/40447', 'aU': '4773/40447', 'iI': '21576/40447', 'i4': '20352/40447', 'i5': '18516/40447', 'i6': '15762/40447', 'h1': '48/40447', 'h2': '144/40447', 'L3': '23256/40447', 't3': '2484/40447', 't4': '1260/40447', 'e2c': '4872/202235'}
dual denominator 121341 eq {'DIM1': 40365, 'DIM2': 10122, 'n=s+v': 21450, 'K2': 2730, 'K3': -7020} subtract {'s-t-B': 29160, 'B+R-eps-sig': 32400, 'dO-d': 232560, 'tl-dO-g': 116280, 'eps-dO-tl': 64800, 'sig-eps+nu': 32400, 'p-tl': 11820, 'FP6a': 2320, 'FP6b': 1970, 'Kb': 4095, 'chi': 1365, 'Kd': 7020, 'Ke4': 6480, 'KT3': 22680, 'KT4': 12960, 'Z3': 3240, 'e2z=0': 12960} nonneg {'g': 25305, 'e': 232560, 'h': 86685, 'R': 9720, 'h3': 7020}
odd hoehere Fehler auf T null bis J_4 chain drop [] objective= 10122/40447 r/m= 196170/40447
primal {'x': '10122/40447', 'v': '576/40447', 'd': '4773/40447', 'n': '2088/3677', 's': '22392/40447', 't': '300/3677', 'B': '19092/40447', 'eps': '9546/40447', 'sig': '9546/40447', 'kap': '12492/40447', 'u': '9546/40447', 'dO': '4773/40447', 'q': '4773/40447', 'us': '9546/40447', 'DS': '19092/40447', 'L': '23256/40447', 'tl': '4773/40447', 'p': '4773/40447', 'aU': '4773/40447', 'iI': '21576/40447', 'i4': '20352/40447', 'i5': '18516/40447', 'i6': '15762/40447', 'h1': '48/40447', 'h2': '144/40447', 'L3': '23256/40447', 't3': '2484/40447', 't4': '1260/40447', 'e2c': '4872/202235'}
dual denominator 40447 eq {'DIM1': 13455, 'DIM2': 3374, 'n=s+v': 7150, 'K2': 910, 'K3': -2340} subtract {'s-t-B': 9720, 'B+R-eps-sig': 10800, 'dO-d': 73580, 'sig-d-p': 3940, 'tl-dO-g': 38760, 'eps-dO-tl': 17660, 'sig-eps+nu': 6860, 'p-tl': 3940, 'FP6a': 1430, 'Kb': 1365, 'chi': 455, 'Kd': 2340, 'Ke4': 2160, 'KT3': 7560, 'KT4': 4320, 'Zh4': 1080} nonneg {'g': 8435, 'e': 77520, 'h': 28895, 'R': 3240, 'h3': 2340}
odd hoehere Fehler auf T null bis J_5 chain drop [] objective= 10122/40447 r/m= 196170/40447
primal {'x': '10122/40447', 'v': '576/40447', 'd': '4773/40447', 'n': '2088/3677', 's': '22392/40447', 't': '300/3677', 'B': '19092/40447', 'eps': '9546/40447', 'sig': '9546/40447', 'kap': '12492/40447', 'u': '9546/40447', 'dO': '4773/40447', 'q': '4773/40447', 'us': '9546/40447', 'DS': '19092/40447', 'L': '23256/40447', 'tl': '4773/40447', 'p': '4773/40447', 'aU': '4773/40447', 'iI': '21576/40447', 'i4': '20352/40447', 'i5': '18516/40447', 'i6': '15762/40447', 'h1': '48/40447', 'h2': '144/40447', 'L3': '23256/40447', 't3': '2484/40447', 't4': '1260/40447', 'e2c': '4872/202235'}
dual denominator 121341 eq {'DIM1': 40365, 'DIM2': 10122, 'n=s+v': 21450, 'K2': 2730, 'K3': -7020} subtract {'s-t-B': 29160, 'B+R-eps-sig': 32400, 'nu+sig-g-2d': 32400, 'dO-d': 167760, 'tl-dO-g': 83880, 'eps-dO-tl': 32400, 'p-tl': 11820, 'FP6a': 2320, 'FP6b': 1970, 'Kb': 4095, 'chi': 1365, 'Kd': 7020, 'Ke4': 6480, 'KT3': 22680, 'KT4': 12960, 'Zh4': 3240} nonneg {'g': 25305, 'e': 232560, 'h': 86685, 'R': 9720, 'h3': 7020}
odd hoehere Fehler auf T null bis J_6 chain drop [] objective= 10122/40447 r/m= 196170/40447
primal {'x': '10122/40447', 'v': '576/40447', 'd': '4773/40447', 'n': '2088/3677', 's': '22392/40447', 't': '300/3677', 'B': '19092/40447', 'eps': '9546/40447', 'sig': '9546/40447', 'kap': '12492/40447', 'u': '9546/40447', 'dO': '4773/40447', 'q': '4773/40447', 'us': '9546/40447', 'DS': '19092/40447', 'L': '23256/40447', 'tl': '4773/40447', 'p': '4773/40447', 'aU': '4773/40447', 'iI': '21576/40447', 'i4': '20352/40447', 'i5': '18516/40447', 'i6': '15762/40447', 'h1': '48/40447', 'h2': '144/40447', 'L3': '23256/40447', 't3': '2484/40447', 't4': '1260/40447', 'e2c': '4872/202235'}
dual denominator 40447 eq {'DIM1': 13455, 'DIM2': 3374, 'n=s+v': 7150, 'ell': -3940, 'K2': 910, 'K3': -2340} subtract {'s-t-B': 9720, 'B+R-eps-sig': 10800, 'nu+sig-g-2d': 6860, 'dO-d': 48040, 'q-g-d': 7880, 'eps+sig-DS': 3940, 'DS-u-d-q': 3940, 'tl-dO-g': 24020, 'eps-dO-tl': 6860, 'FP6a': 1430, 'Kb': 1365, 'chi': 455, 'Kd': 2340, 'Ke4': 2160, 'KT3': 7560, 'KT4': 4320, 'Zh4': 1080} nonneg {'g': 4495, 'e': 77520, 'h': 28895, 'R': 3240, 'ell': 3940, 'h3': 2340}
odd hoehere Fehler auf T null bis J_6 und (9) chain drop [] objective= 423/1123 r/m= 5475/1123
primal {'x': '423/1123', 'v': '331/1123', 'd': '46/1123', 'n': '466/1123', 's': '135/1123', 't': '20/1123', 'B': '115/1123', 'eps': '115/2246', 'sig': '115/2246', 'kap': '75/1123', 'u': '115/2246', 'dO': '46/1123', 'q': '23/2246', 'us': '115/2246', 'DS': '115/1123', 'L': '2106/1123', 'tl': '23/2246', 'p': '23/2246', 'aU': '46/1123', 'iI': '130/1123', 'i4': '245/2246', 'i5': '445/4492', 'i6': '755/8984', 'L3': '3415/1123', 't3': '15/1123', 't4': '15/2246'}
dual denominator 13476 eq {'DIM1': -180, 'DIM2': 1692, 'n=s+v': 6030, 'K2': -1170} subtract {'s-t-B': 2430, 'B+R-eps-sig': 2700, 'sig-dO-p': 2700, 'L-dimS': 60, 'eps-dO-tl': 2700, 'p-tl': 2730, 'FP6a': 1225, 'FP6b': 5, 'chi': 1170, 'Ke4': 540, 'KT3': 1890, 'KT4': 1080, 'Zh4': 270, '9': 5040} nonneg {'g': 1860, 'e': 25200, 'h': 7050, 'R': 810, 'h1': 3510}

### 5. Hypothetisch: Zeilen des ungeraden Systems im charakteristikfreien System, Kappen fuer dT
all Z2odd in all chain drop [] objective= 6/25 r/m= 606/125
primal {'x': '6/25', 'd': '3/25', 'n': '72/125', 's': '72/125', 't': '12/125', 'B': '12/25', 'eps': '6/25', 'sig': '6/25', 'kap': '36/125', 'u': '6/25', 'dO': '3/25', 'q': '3/25', 'us': '6/25', 'DS': '12/25', 'L': '72/125', 'tl': '3/25', 'p': '3/25', 'aU': '3/25', 'iI': '72/125', 'i4': '72/125', 'i5': '72/125', 'i6': '72/125', 'L3': '72/125', 't3': '12/125', 't4': '12/125', 't5': '12/125', 't6': '12/125'}
dual denominator 25 eq {'DIM1': 9, 'DIM2': 2, 'ell': -2, 'K3': -1} subtract {'s-t-B': 10, 'B+R-eps-sig': 12, 'eps-g-2d': 10, 'nu+sig-g-2d': 10, 'q-g-d': 4, 'eps+sig-DS': 2, 'DS-u-d-q': 2, 'n-L': 1, 'Kd': 1, 'KT3': 6, 'Z2odd': 2} nonneg {'g': 3, 'e': 48, 'h': 19, 'R': 6, 'ell': 2, 'h3': 1}
all Z2odd und dT<=N in all chain drop [] objective= 6/25 r/m= 606/125
primal {'x': '6/25', 'd': '3/25', 'n': '72/125', 's': '72/125', 't': '12/125', 'B': '12/25', 'eps': '6/25', 'sig': '6/25', 'kap': '36/125', 'u': '6/25', 'dO': '3/25', 'q': '3/25', 'us': '6/25', 'DS': '12/25', 'L': '72/125', 'tl': '3/25', 'p': '3/25', 'aU': '3/25', 'iI': '72/125', 'i4': '72/125', 'i5': '72/125', 'i6': '72/125', 'L3': '72/125', 't3': '12/125', 't4': '12/125', 't5': '12/125', 't6': '12/125'}
dual denominator 25 eq {'DIM1': 9, 'DIM2': 2, 'K3': -1} subtract {'s-t-B': 10, 'B+R-eps-sig': 12, 'eps-g-2d': 12, 'nu+sig-g-2d': 12, 'n-L': 1, 'Kd': 1, 'KT3': 6, 'Z2odd': 2} nonneg {'g': 5, 'e': 48, 'h': 19, 'R': 6, 'nu': 2, 'h3': 1}
all dT<=N in all chain drop [] objective= 3/13 r/m= 63/13
primal {'x': '3/13', 'd': '3/26', 'n': '15/26', 's': '15/26', 't': '3/26', 'B': '6/13', 'eps': '3/13', 'sig': '3/13', 'dT': '3/26', 'kap': '3/13', 'u': '3/13', 'dO': '3/26', 'q': '3/26', 'us': '3/13', 'DS': '6/13', 'L': '15/26', 'tl': '3/26', 'p': '3/26', 'aU': '3/26', 'iI': '15/26', 'i4': '15/26', 'i5': '15/26', 'i6': '15/26', 'L3': '15/26', 't3': '3/26', 't4': '3/26', 't5': '3/26', 't6': '3/26'}
dual denominator 208 eq {'DIM1': 80, 'DIM2': 16, 'n=s+v': 60, 'ell': -40} subtract {'EE-2R': 45, 'B+R-eps-sig': 65, 'eps-g-2d': 65, 'nu+sig-g-2d': 65, 'q-g-d': 70, 'us-u': 10, 'DS-u-d-q': 30, 'R-aS': 15, 'N0': 10, 'Q24': 15, 'L-n-5v': 15, 'eO-EE': 45, 'LPQ': 15, 'dT<=N': 15} nonneg {'v': 50, 'e': 400, 'h': 145, 'nu': 5, 'aS': 5, 'ell': 40}
all dT=0 in all chain drop [] objective= 6/25 r/m= 606/125
primal {'x': '6/25', 'd': '3/25', 'n': '72/125', 's': '72/125', 't': '12/125', 'B': '12/25', 'eps': '6/25', 'sig': '6/25', 'kap': '36/125', 'u': '6/25', 'dO': '3/25', 'q': '3/25', 'us': '6/25', 'DS': '12/25', 'L': '72/125', 'tl': '3/25', 'p': '3/25', 'aU': '3/25', 'iI': '72/125', 'i4': '72/125', 'i5': '72/125', 'i6': '72/125', 'L3': '72/125', 't3': '12/125', 't4': '12/125', 't5': '12/125', 't6': '12/125'}
dual denominator 25 eq {'DIM1': 9, 'DIM2': 2, 'n=s+v': 10, 'ell': -5} subtract {'EE-2R': 6, 'B+R-eps-sig': 12, 'eps-g-2d': 7, 'nu+sig-g-2d': 7, 'q-g-d': 10, 'eps+sig-DS': 5, 'DS-u-d-q': 5, 'Q24': 2, 'L-n-5v': 2, 'eO-EE': 6, 'LPQ': 2, 'dT=0': 2} nonneg {'v': 7, 'e': 48, 'h': 17, 'nu': 3, 'ell': 5}
all dT=0, Z2odd, LPQ' in all chain drop [] objective= 6/25 r/m= 606/125
primal {'x': '6/25', 'd': '3/25', 'n': '72/125', 's': '72/125', 't': '12/125', 'B': '12/25', 'eps': '6/25', 'sig': '6/25', 'kap': '36/125', 'u': '6/25', 'dO': '3/25', 'q': '3/25', 'us': '6/25', 'DS': '12/25', 'L': '72/125', 'tl': '3/25', 'p': '3/25', 'aU': '3/25', 'iI': '72/125', 'i4': '72/125', 'i5': '72/125', 'i6': '72/125', 'L3': '72/125', 't3': '12/125', 't4': '12/125', 't5': '12/125', 't6': '12/125'}
dual denominator 25 eq {'DIM1': 9, 'DIM2': 2, 'n=s+v': 10, 'ell': -5} subtract {'EE-2R': 6, 'B+R-eps-sig': 12, 'eps-g-2d': 7, 'nu+sig-g-2d': 7, 'q-g-d': 10, 'eps+sig-DS': 5, 'DS-u-d-q': 5, 'Q24': 2, 'L-n-5v': 2, 'eO-EE': 6, 'LPQ': 2, 'dT=0': 2} nonneg {'v': 7, 'e': 48, 'h': 17, 'nu': 3, 'ell': 5}

### 6. Charakteristik zwei, hypothetisch: Gewicht c vor t3 in der Z-Zeile, kubische Stufe ohne Quadrate
two two: 2t+(3/2)t3 <= B+3R+5nu chain drop [] objective= 54/239 r/m= 1158/239
primal {'x': '54/239', 'g': '3/239', 'd': '51/478', 'n': '279/478', 's': '279/478', 't': '36/239', 'B': '207/478', 'eps': '54/239', 'sig': '99/478', 'nu': '9/478', 'dT': '72/239', 'kap': '63/478', 'u': '105/478', 'dO': '51/478', 'q': '57/478', 'us': '99/478', 'ell0': '9/478', 'DS': '213/478', 'L': '279/478', 'qY': '9/478', 'tl': '57/478', 'p': '57/478', 'aU': '21/239', 'ell': '9/478', 'iI': '279/478', 'i4': '279/478', 'i5': '279/478', 'i6': '279/478', 'L3': '279/478', 't3': '36/239', 't4': '36/239', 't5': '36/239', 't6': '36/239'}
dual denominator 956 eq {'DIM1': 380, 'DIM2': 72, 'n=s+v': 30, 'ell0': -180, 'K3': -15} subtract {'s-t-B': 210, 'EE-2R': 30, 'B+R-eps-sig': 250, 'eps-g-2d': 250, 'nu+sig-g-2d': 250, 'dO-d': 180, 'q-g-d': 420, 'us+nu-d-q': 230, 'DS-u-us-ell0': 180, 'DS-u-d-q': 10, 'u+us+qY-DS': 10, 'N0': 60, 'n-L': 5, 'eO-EE': 30, 'LPQ': 10, 'dT-2N': 10, 'Kd': 15, 'KT3': 90, 'Z2c': 60} nonneg {'v': 275, 'e': 1840, 'h': 740, 'R': 70, 'aS': 120, 'h3': 15}
two two: 2t+(2)t3 <= B+3R+5nu chain drop [] objective= 3/13 r/m= 63/13
primal {'x': '3/13', 'd': '3/26', 'n': '15/26', 's': '15/26', 't': '3/26', 'B': '6/13', 'eps': '3/13', 'sig': '3/13', 'dT': '3/26', 'kap': '3/13', 'u': '3/13', 'dO': '3/26', 'q': '3/26', 'us': '3/13', 'DS': '6/13', 'L': '15/26', 'tl': '3/26', 'p': '3/26', 'aU': '3/26', 'iI': '15/26', 'i4': '15/26', 'i5': '15/26', 'i6': '15/26', 'L3': '15/26', 't3': '3/26', 't4': '3/26', 't5': '3/26', 't6': '3/26'}
dual denominator 156 eq {'DIM1': 60, 'DIM2': 12, 'K3': -5} subtract {'s-t-B': 60, 'B+R-eps-sig': 75, 'eps-g-2d': 75, 'nu+sig-g-2d': 75, 'n-L': 5, 'Kd': 5, 'KT3': 30, 'Z2c': 15} nonneg {'v': 15, 'g': 30, 'e': 300, 'h': 120, 'R': 30, 'h3': 5}
two two: 2t+(5/2)t3 <= B+3R+5nu chain drop [] objective= 54/229 r/m= 1110/229
primal {'x': '54/229', 'd': '27/229', 'n': '132/229', 's': '132/229', 't': '24/229', 'B': '108/229', 'eps': '54/229', 'sig': '54/229', 'dT': '12/229', 'kap': '60/229', 'u': '54/229', 'dO': '27/229', 'q': '27/229', 'us': '54/229', 'DS': '108/229', 'L': '132/229', 'tl': '27/229', 'p': '27/229', 'aU': '27/229', 'iI': '132/229', 'i4': '132/229', 'i5': '132/229', 'i6': '132/229', 'L3': '132/229', 't3': '24/229', 't4': '24/229', 't5': '24/229', 't6': '24/229'}
dual denominator 687 eq {'DIM1': 255, 'DIM2': 54, 'ell': -30, 'K3': -25} subtract {'s-t-B': 270, 'B+R-eps-sig': 330, 'eps-g-2d': 300, 'nu+sig-g-2d': 300, 'q-g-d': 60, 'eps+sig-DS': 30, 'DS-u-d-q': 30, 'n-L': 25, 'Kd': 25, 'KT3': 150, 'Z2c': 60} nonneg {'v': 30, 'g': 105, 'e': 1320, 'h': 525, 'R': 150, 'ell': 30, 'h3': 25}
two two: 2t+(3)t3 <= B+3R+5nu chain drop [] objective= 6/25 r/m= 606/125
primal {'x': '6/25', 'd': '3/25', 'n': '72/125', 's': '72/125', 't': '12/125', 'B': '12/25', 'eps': '6/25', 'sig': '6/25', 'kap': '36/125', 'u': '6/25', 'dO': '3/25', 'q': '3/25', 'us': '6/25', 'DS': '12/25', 'L': '72/125', 'tl': '3/25', 'p': '3/25', 'aU': '3/25', 'iI': '72/125', 'i4': '72/125', 'i5': '72/125', 'i6': '72/125', 'L3': '72/125', 't3': '12/125', 't4': '12/125', 't5': '12/125', 't6': '12/125'}
dual denominator 25 eq {'DIM1': 9, 'DIM2': 2, 'ell': -2, 'K3': -1} subtract {'s-t-B': 10, 'B+R-eps-sig': 12, 'eps-g-2d': 10, 'nu+sig-g-2d': 10, 'q-g-d': 4, 'eps+sig-DS': 2, 'DS-u-d-q': 2, 'n-L': 1, 'Kd': 1, 'KT3': 6, 'Z2c': 2} nonneg {'g': 3, 'e': 48, 'h': 19, 'R': 6, 'ell': 2, 'h3': 1}
two two: 2t+t3+4t4 <= B+5R+7nu chain drop [] objective= 7803/32858 r/m= 159279/32858
primal {'x': '7803/32858', 'v': '432/16429', 'g': '291/32858', 'd': '1662/16429', 'n': '1332/2347', 's': '8892/16429', 't': '279/2347', 'B': '6939/16429', 'eps': '6939/32858', 'sig': '6939/32858', 'dT': '4770/16429', 'kap': '3033/16429', 'u': '3615/16429', 'dO': '1662/16429', 'q': '3615/32858', 'us': '6939/32858', 'DS': '14169/32858', 'L': '9540/16429', 'tl': '3615/32858', 'p': '3615/32858', 'aU': '1662/16429', 'iI': '8280/16429', 'i4': '7362/16429', 'i5': '855/2347', 'i6': '7839/32858', 'h1': '36/16429', 'h2': '108/16429', 'L3': '9540/16429', 't3': '1341/16429', 't4': '423/16429'}
dual denominator 65716 eq {'DIM1': 24100, 'DIM2': 5202, 'n=s+v': 4740, 'ell0': -13005, 'K2': 1720, 'K3': -3300} subtract {'s-t-B': 12600, 'EE-2R': 10195, 'B+R-eps-sig': 16385, 'eps-g-2d': 16385, 'nu+sig-g-2d': 16385, 'dO-d': 13005, 'q-g-d': 30345, 'us+nu-d-q': 17340, 'DS-u-us-ell0': 13005, 'R-aS': 8670, 'N0': 4335, 'Q20': 1580, 'eO-EE': 4740, 'LPQ': 1580, 'dT-2N': 1580, 'Kb': 2580, 'chi': 860, 'Kd': 3300, 'Ke4': 3600, 'KT3': 9000, 'KT4': 7200, 'Z3two': 1800} nonneg {'e': 126230, 'h': 48530, 'EE': 5455, 'nu': 1800, 'h3': 3300}

### 7. Ungerade: zweiter Weg ohne quadratischen Zeugen (LPQ, LPQ', FP6a, FP6b, FPall, C3', C3 gestrichen)
odd odd ohne quadratische Zeilen chain drop ['LPQ', "LPQ'", 'new-kernel', 'FPall', 'FP6a', 'FP6b', "C3'", 'C3', 'Z3'] objective= 6/25 r/m= 606/125
primal {'x': '6/25', 'd': '3/25', 'n': '72/125', 's': '72/125', 't': '12/125', 'B': '12/25', 'eps': '6/25', 'sig': '6/25', 'kap': '36/125', 'u': '6/25', 'dO': '3/25', 'q': '3/25', 'us': '6/25', 'DS': '12/25', 'L': '72/125', 'tl': '3/25', 'p': '3/25', 'aU': '3/25', 'iI': '72/125', 'i4': '72/125', 'i5': '72/125', 'i6': '72/125', 'L3': '72/125', 't3': '12/125', 't4': '12/125', 't5': '12/125', 't6': '12/125'}
dual denominator 25 eq {'DIM1': 9, 'DIM2': 2, 'K3': -1} subtract {'s-t-B': 10, 'B+R-eps-sig': 12, 'eps-g-2d': 12, 'nu+sig-g-2d': 12, 'n-L': 1, 'Kd': 1, 'KT3': 6, 'Z2odd': 2} nonneg {'g': 5, 'e': 48, 'h': 19, 'R': 6, 'nu': 2, 'h3': 1}
odd odd ohne quadratische Zeilen und ohne Z2odd chain drop ['LPQ', "LPQ'", 'new-kernel', 'FPall', 'FP6a', 'FP6b', "C3'", 'C3', 'Z3', 'Z2odd'] objective= 27/122 r/m= 591/122
primal {'x': '27/122', 'g': '3/122', 'd': '6/61', 'n': '36/61', 's': '36/61', 't': '9/61', 'B': '27/61', 'eps': '27/122', 'sig': '27/122', 'kap': '9/61', 'u': '15/61', 'dO': '6/61', 'q': '15/122', 'us': '27/122', 'DS': '57/122', 'L': '36/61', 'tl': '15/122', 'p': '15/122', 'aU': '6/61', 'iI': '36/61', 'i4': '36/61', 'i5': '36/61', 'i6': '36/61', 'L3': '36/61', 't3': '9/61', 't4': '9/61', 't5': '9/61', 't6': '9/61'}
dual denominator 732 eq {'DIM1': 300, 'DIM2': 54, 'ell0': -75, 'ell': -60, 'K3': -10} subtract {'s-t-B': 180, 'B+R-eps-sig': 195, 'eps-g-2d': 195, 'nu+sig-g-2d': 195, 'dO-d': 75, 'q-g-d': 315, 'us+nu-d-q': 120, 'DS-u-us-ell0': 75, 'DS-u-d-q': 60, 'N0': 45, 'n-L': 10, 'Kd': 10, 'KT3': 60, 'Z2all': 60} nonneg {'v': 210, 'e': 1410, 'h': 570, 'R': 180, 'aS': 90, 'ell': 60, 'h3': 10}

### 8. Hypothetisch: nicht wachsender Kettenabfall (delta_{j+1} <= delta_j) zusammen mit Abschnitt 4
odd Abfall nicht wachsend chain drop [] objective= 6/25 r/m= 606/125
primal {'x': '6/25', 'd': '3/25', 'n': '72/125', 's': '72/125', 't': '12/125', 'B': '12/25', 'eps': '6/25', 'sig': '6/25', 'kap': '36/125', 'u': '6/25', 'dO': '3/25', 'q': '3/25', 'us': '6/25', 'DS': '12/25', 'L': '72/125', 'tl': '3/25', 'p': '3/25', 'aU': '3/25', 'iI': '72/125', 'i4': '72/125', 'i5': '72/125', 'i6': '72/125', 'L3': '72/125', 't3': '12/125', 't4': '12/125', 't5': '12/125', 't6': '12/125', 'e2z': '12/125', 'e2c': '24/625'}
dual denominator 75 eq {'DIM1': 27, 'DIM2': 6, 'n=s+v': 30} subtract {'dO-d': 144, 'L-n-5v': 6, 'tl-dO-g': 72, 'p-tl': 12, 'FP6a': 4, 'FP6b': 2} nonneg {'v': 27, 'g': 15, 'e': 144, 'h': 51}
odd Abfall nicht wachsend, hoehere Fehler auf T null bis J_6 chain drop [] objective= 57/224 r/m= 5433/1120
primal {'x': '57/224', 'v': '27/1120', 'd': '129/1120', 'n': '9/16', 's': '603/1120', 't': '87/1120', 'B': '129/280', 'eps': '129/560', 'sig': '129/560', 'kap': '171/560', 'u': '129/560', 'dO': '129/1120', 'q': '129/1120', 'us': '129/560', 'DS': '129/280', 'L': '171/280', 'tl': '129/1120', 'p': '129/1120', 'aU': '129/1120', 'iI': '18/35', 'i4': '549/1120', 'i5': '261/560', 'i6': '99/224', 'L3': '711/1120', 't3': '3/56', 't4': '33/1120', 't5': '3/560', 'e2c': '93/5600'}
dual denominator 1792 eq {'DIM1': 576, 'DIM2': 152, 'n=s+v': 340, 'K2': -68} subtract {'s-t-B': 420, 'B+R-eps-sig': 450, 'nu+sig-g-2d': 450, 'dO-d': 2532, 'tl-dO-g': 1266, 'eps-dO-tl': 450, 'FP6a': 68, 'chi': 68, 'KT3': 360, 'KT4': 270, 'KT5': 150, 'mono2': 576, 'mono3': 420, 'mono4': 150, 'Zh5': 15, 'Zh6': 15} nonneg {'g': 380, 'e': 3432, 'h': 1268, 'nu': 76, 'h1': 204, 't6': 90}
odd dasselbe und J_6 = 0 chain drop [] objective= 42/139 r/m= 3378/695
primal {'x': '42/139', 'v': '72/695', 'd': '69/695', 'n': '72/139', 's': '288/695', 't': '252/3475', 'B': '276/695', 'eps': '138/695', 'sig': '138/695', 'kap': '876/3475', 'u': '138/695', 'dO': '69/695', 'q': '69/695', 'us': '138/695', 'DS': '276/695', 'L': '504/695', 'tl': '69/695', 'p': '69/695', 'aU': '69/695', 'iI': '216/695', 'i4': '144/695', 'i5': '72/695', 'L3': '576/695'}
dual denominator 139 eq {'DIM1': 27, 'DIM2': 14, 'n=s+v': 55, 'K2': -11} subtract {'dO-d': 264, 'tl-dO-g': 132, 'FP6a': 11, 'chi': 11, 'mono2': 27, 'mono3': 45, 'mono4': 30, 'mono5': 15, 'i6=0': 15} nonneg {'g': 35, 'e': 264, 'h': 86, 'nu': 22, 'h1': 33}
```

## Anhang B. Kettenmessung

### B.1 Skript `fable_kette_empirie.py`

**hergeleitet (Prosa)** — Aufruf `python3 -I -B fable_kette_empirie.py <Pfad zu quadratisch/> all`. Das Skript lädt eine Kopie von `antigravity-empirie-core.py`, in der vor dem `return` von `analyze_algorithm` die lokalen Variablen mitgegeben werden; sonst ist der Kern unverändert.

```python
#!/usr/bin/env python3
"""Chain measurements on the procedures of Antigravity's four scripts.

Wraps analyze_algorithm of antigravity-empirie-core.py: every procedure that the
scripts analyse (after their own Brent/SC/FE checks) is additionally measured for
the inner chain J_j, the Koszul defects, the E-chain and the new candidate lines.
Run: python3 -I -B fable_kette_empirie.py <repo>/erkundung/steigung-150-31/quadratisch
"""
import importlib.util
import io
import os
import sys
import time
import contextlib
from collections import Counter

QDIR = sys.argv[1]
MODE = sys.argv[2] if len(sys.argv) > 2 else "all"
SRC = open(os.path.join(QDIR, "antigravity-empirie-core.py")).read()
OLD = '    return {\n        "field": F.name,'
assert SRC.count(OLD) == 1
SRC = SRC.replace(OLD, '    _LOC = dict(locals())\n    return {\n        "_loc": _LOC,\n        "field": F.name,')
spec = importlib.util.spec_from_loader("antigravity-empirie-core", loader=None)
core = importlib.util.module_from_spec(spec)
core.__file__ = os.path.join(QDIR, "antigravity-empirie-core.py")
exec(compile(SRC, core.__file__, "exec"), core.__dict__)
sys.modules["antigravity-empirie-core"] = core
sys.path.insert(0, QDIR)

ROWS = []
OUT = sys.__stdout__
_orig = core.analyze_algorithm


def span_dim(vecs, r, F):
    return core.mat_rank(vecs, r, F) if vecs else 0


def kette(res):
    L = res["_loc"]
    F, r, m = L["F"], L["r"], L["m"]
    a, b, c = L["a"], L["b"], L["c"]
    Om, Y = L["Omega"], L["Y"]
    H, W, I = L["H_basis"], L["W_basis"], L["I_basis"]
    E, T = L["E_basis"], L["T_basis"]
    n, s, i, v = L["n"], L["s"], L["i_dim"], L["v"]
    h1, h2, Ld, HP1 = L["h_1"], L["h_2"], L["L_dim"], L["dim_HP1"]
    out = {"char": F.char, "m": m, "r": r, "n": n, "s": s, "i": i, "v": v, "h1": h1, "h2": h2,
           "L": Ld, "B": L["B_dim"], "N": L["N_dim"], "t": L["t_dim"], "R": L["R_dir"],
           "nu": L["nu_lam"], "EE": L["EE_dim"], "uS": L["u_S"], "g": L["g"], "d": L["d"],
           "x": L["x"], "hst": L["h_star"], "e": L["e"]}
    viol = []
    # --- full chain ---
    dims = [m, n, s, i]
    cur = I
    while cur:
        cur = core._compute_inner_step(cur, a[1], a[2], r, F)
        dims.append(len(cur))
    while dims and dims[-1] == 0:
        dims.pop()
    out["chain"] = tuple(dims)
    # --- comparison with R8 B.6/B.7 ---
    DH = n + 2 * v - HP1
    chi = n + 5 * v - 3 * DH - Ld
    out["DH"], out["chi"] = DH, chi
    if DH != (s - i) + h1:
        viol.append("DH")
    if chi != h2 - 3 * h1 or chi < 0:
        viol.append("chi")
    if (s - i) + h1 > 2 * v:
        viol.append("Ka")
    if 2 * (s - i) + h2 - h1 > 3 * v:
        viol.append("Kb")
    if 3 * (s - i) + h2 > 5 * v:
        viol.append("Kc")
    if n == 0 or isinstance(F, core.RatQField):
        out["viol"] = viol
        return out
    vm = lambda p, q: core.vmul(p, q, F)
    # --- cubic Koszul identity: dim HP_3 = 10n - 15s + 6i - h3 ---
    mons3 = [a[0], a[1], a[2], vm(a[1], a[1]), vm(a[1], a[2]), vm(a[2], a[2]),
             vm(a[1], vm(a[1], a[1])), vm(a[1], vm(a[1], a[2])), vm(a[1], vm(a[2], a[2])), vm(a[2], vm(a[2], a[2]))]
    L3 = span_dim([vm(p, h) for p in mons3 for h in H], r, F)
    h3 = 10 * n - 15 * s + 6 * i - L3
    out["L3"], out["h3"] = L3, h3
    if h3 < 0:
        viol.append("h3")
    if 3 * (s - i) + h3 - h2 > 4 * v:
        viol.append("Kd")
    # --- E-chain ---
    t3 = len(core.intersect_spaces(T, I, r, F)) if (T and I) else 0
    J4 = core._compute_inner_step(I, a[1], a[2], r, F) if I else []
    t4 = len(core.intersect_spaces(T, J4, r, F)) if (T and J4) else 0
    out["t3"], out["t4"] = t3, t4
    if out["t"] - t3 > s - i:
        viol.append("t-t3")
    u1E, u2E = L["u1_E"], L["u2_E"]
    eO = span_dim([[w[t_] for t_ in Om] for w in u1E + u2E], len(Om), F) if (E and Om) else 0
    out["eO"] = eO
    # --- q_Y = rk(u_B(Syz)|_Y), u_B(j) = sum_i (b_i j_i - a_i pi(j_i)) ---
    piC, vecC = L["pi_of_coords"], L["vec_of_coords"]
    uB = []
    for sv in L["syz_ns"]:
        w = [F.zero] * r
        for ii in range(3):
            xi = sv[ii * m:(ii + 1) * m]
            j = vecC(xi)
            pj = piC(xi)
            for t_ in range(r):
                w[t_] = F.add(w[t_], F.sub(F.mul(b[ii][t_], j[t_]), F.mul(a[ii][t_], pj[t_])))
        uB.append(w)
    k = L["k"]
    if uB and span_dim(L["Kp"] + uB, r, F) != k:
        viol.append("uB-not-in-K'")
    qY = span_dim([[w[t_] for t_ in Y] for w in uB], len(Y), F) if (uB and Y) else 0
    out["qY"] = qY
    # --- relations among E ---
    N = L["N_dim"]
    mons2 = mons3[:6]
    K1E = 3 * N - span_dim([vm(p, h) for p in mons3[:3] for h in E], r, F)
    K2E = 6 * N - span_dim([vm(p, h) for p in mons2 for h in E], r, F)
    K3T = 10 * out["t"] - span_dim([vm(p, h) for p in mons3 for h in T], r, F)
    out["K1E"], out["K2E"], out["K3T"] = K1E, K2E, K3T
    ZH = [[F.mul(c[l][t_], h[t_]) for t_ in Om] for l in (1, 2) for h in H] if Om else []
    EEO = [[w[t_] for t_ in Om] for w in u1E + u2E] if (E and Om) else []
    eta = (eO + span_dim(ZH, len(Om), F) - span_dim(EEO + ZH, len(Om), F)) if EEO else 0
    out["eta"] = eta
    out["fib"] = len({(repr(a[1][t_]), repr(a[2][t_])) for t_ in range(r) if any(not F.is_zero(h[t_]) for h in H)})
    if K1E > eta:
        viol.append("LPL")
    R, nu, B, t, uS = out["R"], out["nu"], out["B"], out["t"], out["uS"]
    if F.char != 2:
        if K2E > qY + 2 * eO:
            viol.append("LPQ'")
        if 2 * t + 3 * t3 > B + 3 * R + 5 * nu:
            viol.append("Z2odd")
        if F.char != 3 and 10 * t > Ld + 2 * uS + 3 * qY + 20 * R + 4 * nu:
            viol.append("C3'")
    if 2 * t + t3 > B + R + 3 * nu:
        viol.append("Z2all")
    # --- identity (14) and its second level on Omega ---
    qz = L["qzcol"]

    def pi_vec(vec):
        return piC(core.coords_in_basis([vec], qz, r, F)[0])

    def psi(vec):
        pv = pi_vec(vec)
        return [F.add(pv[t_], F.mul(b[0][t_], vec[t_])) for t_ in Om]

    def u_err(l, vec):  # u_l(vec) = pi(a_l vec) - a_l pi(vec) + c_l vec, vec in H
        pa = pi_vec(vm(a[l], vec))
        pv = pi_vec(vec)
        return [F.add(F.sub(pa[t_], F.mul(a[l][t_], pv[t_])), F.mul(c[l][t_], vec[t_])) for t_ in range(r)]

    ok14 = True
    for h in H[:4]:
        ph = psi(h)
        for l in (1, 2):
            lhs = psi(vm(a[l], h))
            ul = u_err(l, h)
            for idx, t_ in enumerate(Om):
                rhs = F.sub(F.add(F.mul(a[l][t_], ph[idx]), ul[t_]), F.mul(c[l][t_], h[t_]))
                if not F.is_zero(F.sub(lhs[idx], rhs)):
                    ok14 = False
    if not ok14:
        viol.append("(14)")
    ok2 = True
    for h in W[:3]:
        ph = psi(h)
        for kk in (1, 2):
            for l in (1, 2):
                alh = vm(a[l], h)
                lhs = psi(vm(a[kk], alh))
                ul = u_err(l, h)
                uk = u_err(kk, alh)
                for idx, t_ in enumerate(Om):
                    der = F.add(F.mul(a[kk][t_], c[l][t_]), F.mul(c[kk][t_], a[l][t_]))
                    rhs = F.add(F.mul(F.mul(a[kk][t_], a[l][t_]), ph[idx]), F.mul(a[kk][t_], ul[t_]))
                    rhs = F.sub(F.add(rhs, uk[t_]), F.mul(der, h[t_]))
                    if not F.is_zero(F.sub(lhs[idx], rhs)):
                        ok2 = False
    if not ok2:
        viol.append("level2")
    out["id14"] = len(H[:4])
    out["id2"] = len(W[:3])
    # --- witness identity on K_2(H): u_B(j) = Theta(G) - sum a_i f_i - sum a_i a_k psi(x_ik) on Omega ---
    pairs = [(0, 0), (0, 1), (0, 2), (1, 1), (1, 2), (2, 2)]
    eqs = [[F.mul(mons2[p][t_], H[q][t_]) for p in range(6) for q in range(n)] for t_ in range(r)]
    K2H = core.nullspace(eqs, 6 * n, F)
    out["K2H"] = len(K2H)
    if len(K2H) != 6 * n - Ld:
        viol.append("K2H-dim")
    okW = True
    for kv in K2H[:3]:
        xs = {}
        for p, (i_, k_) in enumerate(pairs):
            w = [F.zero] * r
            for q in range(n):
                cf = kv[p * n + q]
                if not F.is_zero(cf):
                    for t_ in range(r):
                        w[t_] = F.add(w[t_], F.mul(cf, H[q][t_]))
            xs[(i_, k_)] = w
        rel = [F.zero] * r
        for (i_, k_), w in xs.items():
            rel = core.vadd(rel, vm(vm(a[i_], a[k_]), w), F)
        assert all(F.is_zero(z_) for z_ in rel)
        jj = [core.vadd(core.vadd(xs[(0, 0)], vm(a[1], xs[(0, 1)]), F), vm(a[2], xs[(0, 2)]), F),
              core.vadd(vm(a[1], xs[(1, 1)]), vm(a[2], xs[(1, 2)]), F),
              vm(a[2], xs[(2, 2)])]
        uBj = [F.zero] * r
        for ii in range(3):
            pj = pi_vec(jj[ii])
            for t_ in range(r):
                uBj[t_] = F.add(uBj[t_], F.sub(F.mul(b[ii][t_], jj[ii][t_]), F.mul(a[ii][t_], pj[t_])))
        if span_dim(L["Kp"] + [uBj], r, F) != k:
            okW = False
        f = [core.vadd(u_err(1, xs[(0, 1)]), u_err(2, xs[(0, 2)]), F),
             core.vadd(u_err(1, xs[(1, 1)]), u_err(2, xs[(1, 2)]), F),
             u_err(2, xs[(2, 2)])]
        psis = {key: psi(w) for key, w in xs.items()}
        for idx, t_ in enumerate(Om):
            th = F.zero
            for (i_, k_), w in xs.items():
                der = F.add(F.mul(c[i_][t_], a[k_][t_]), F.mul(a[i_][t_], c[k_][t_]))
                th = F.add(th, F.mul(der, w[t_]))
            rhs = th
            for ii in range(3):
                rhs = F.sub(rhs, F.mul(a[ii][t_], f[ii][t_]))
            for (i_, k_), pw in psis.items():
                rhs = F.sub(rhs, F.mul(F.mul(a[i_][t_], a[k_][t_]), pw[idx]))
            if not F.is_zero(F.sub(uBj[t_], rhs)):
                okW = False
    if not okW:
        viol.append("witness-id")
    out["idW"] = len(K2H[:3])

    def imul(k_, vec):
        w = [F.zero] * r
        for _ in range(k_):
            w = core.vadd(w, vec, F)
        return w

    def psihat(vec):  # pi + b_0 on all coordinates, vec in J
        pv = pi_vec(vec)
        return [F.add(pv[t_], F.mul(b[0][t_], vec[t_])) for t_ in range(r)]

    def u_B(G):
        w = [F.zero] * r
        for ii in range(3):
            pj = pi_vec(G[ii])
            for t_ in range(r):
                w[t_] = F.add(w[t_], F.sub(F.mul(b[ii][t_], G[ii][t_]), F.mul(a[ii][t_], pj[t_])))
        return w

    def theta(G):
        return core.vadd(vm(c[1], G[1]), vm(c[2], G[2]), F)

    zero = [F.zero] * r
    # --- symmetric witness on K_2(H): u_B(G) = 2 Theta(G) - sum a_i f_i - sum a_i a_k psihat(M_ik), G = M a ---
    okS = True
    for kv in K2H[:3]:
        M = {}
        for p, (i_, k_) in enumerate(pairs):
            w = [F.zero] * r
            for q in range(n):
                cf = kv[p * n + q]
                if not F.is_zero(cf):
                    w = core.vadd(w, [F.mul(cf, H[q][t_]) for t_ in range(r)], F)
            M[(i_, k_)] = imul(2, w) if i_ == k_ else w
            M[(k_, i_)] = M[(i_, k_)]
        G = [zero, zero, zero]
        for i_ in range(3):
            for k_ in range(3):
                G[i_] = core.vadd(G[i_], vm(a[k_], M[(i_, k_)]), F)
        lhs = u_B(G)
        rhs = imul(2, theta(G))
        for i_ in range(3):
            fi = core.vadd(u_err(1, M[(i_, 1)]), u_err(2, M[(i_, 2)]), F)
            rhs = [F.sub(x_, y_) for x_, y_ in zip(rhs, vm(a[i_], fi))]
            for k_ in range(3):
                rhs = [F.sub(x_, y_) for x_, y_ in zip(rhs, vm(vm(a[i_], a[k_]), psihat(M[(i_, k_)])))]
        if any(not F.is_zero(F.sub(x_, y_)) for x_, y_ in zip(lhs, rhs)):
            okS = False
    if not okS:
        viol.append("sym-witness-id")
    out["idS"] = len(K2H[:3])
    # --- cubic witness on K_3(W): u_B(G) = 3 Theta(G) - sum a_k E_k - 3 sum a^alpha psihat(x_alpha), G = grad f(a) ---
    out["idC"] = 0
    out["K3W"] = 0
    if W:
        al3 = [(e0, e1, 3 - e0 - e1) for e0 in range(4) for e1 in range(4 - e0)]
        be2 = [(e0, e1, 2 - e0 - e1) for e0 in range(3) for e1 in range(3 - e0)]

        def amon(ex):
            w = [F.one] * r if hasattr(F, "one") else [F.div(a[0][t_], a[0][t_]) for t_ in range(r)]
            for ii in range(3):
                for _ in range(ex[ii]):
                    w = vm(w, a[ii])
            return w

        sW = len(W)
        A3 = [amon(ex) for ex in al3]
        eqs3 = [[F.mul(A3[p][t_], W[q][t_]) for p in range(10) for q in range(sW)] for t_ in range(r)]
        K3W = core.nullspace(eqs3, 10 * sW, F)
        out["K3W"] = len(K3W)
        okC = True
        for kv in K3W[:2]:
            x = {}
            for p, ex in enumerate(al3):
                w = [F.zero] * r
                for q in range(sW):
                    cf = kv[p * sW + q]
                    if not F.is_zero(cf):
                        w = core.vadd(w, [F.mul(cf, W[q][t_]) for t_ in range(r)], F)
                x[ex] = w
            G, Ek = [], []
            for k_ in range(3):
                gk, ek = zero, zero
                for be in be2:
                    ex = tuple(be[ii] + (1 if ii == k_ else 0) for ii in range(3))
                    y = imul(be[k_] + 1, x[ex])
                    gk = core.vadd(gk, vm(amon(be), y), F)
                    idx = [ii for ii in range(3) for _ in range(be[ii])]  # (i, l) with i <= l
                    i_, l_ = idx
                    if l_ == 0:
                        continue
                    if i_ == 0:
                        ek = core.vadd(ek, u_err(l_, y), F)
                    else:
                        ek = core.vadd(ek, core.vadd(vm(a[i_], u_err(l_, y)), u_err(i_, vm(a[l_], y)), F), F)
                G.append(gk)
                Ek.append(ek)
            rel = zero
            for k_ in range(3):
                rel = core.vadd(rel, vm(a[k_], G[k_]), F)
            assert all(F.is_zero(z_) for z_ in rel)
            lhs = u_B(G)
            rhs = imul(3, theta(G))
            for k_ in range(3):
                rhs = [F.sub(x_, y_) for x_, y_ in zip(rhs, vm(a[k_], Ek[k_]))]
            for ex in al3:
                rhs = [F.sub(x_, y_) for x_, y_ in zip(rhs, imul(3, vm(amon(ex), psihat(x[ex]))))]
            if any(not F.is_zero(F.sub(x_, y_)) for x_, y_ in zip(lhs, rhs)):
                okC = False
            if span_dim(L["Kp"] + [lhs], r, F) != k:
                okC = False
        if not okC:
            viol.append("cubic-witness-id")
        out["idC"] = len(K3W[:2])
    out["viol"] = viol
    return out


def wrapped(*args, **kw):
    res = _orig(*args, **kw)
    t0 = time.time()
    row = kette(res)
    row["dt"] = time.time() - t0
    row["src"] = CUR[0]
    ROWS.append(row)
    if row["n"] > 0:
        keys = ["char", "m", "r", "chain", "v", "h1", "h2", "DH", "chi", "L", "L3", "h3", "B", "N", "t", "t3", "t4",
                "R", "nu", "EE", "eO", "eta", "qY", "uS", "fib", "K1E", "K2E", "K3T", "K2H", "K3W", "id14", "id2", "idW", "idS", "idC"]
        OUT.write(f"[{CUR[0]}] " + " ".join(f"{k_}={row.get(k_)}" for k_ in keys) + f" viol={row['viol']}\n")
        OUT.flush()
    res.pop("_loc")
    return res


core.analyze_algorithm = wrapped
CUR = ["-"]


def run_script(name):
    CUR[0] = name
    spec_ = importlib.util.spec_from_file_location("ag_" + name.replace("-", "_"), os.path.join(QDIR, name + ".py"))
    mod = importlib.util.module_from_spec(spec_)
    sys.modules[spec_.name] = mod
    buf = io.StringIO()
    t0 = time.time()
    with contextlib.redirect_stdout(buf):
        spec_.loader.exec_module(mod)
        mod.main()
    OUT.write(f"== {name}: main() done in {time.time() - t0:.1f}s, {sum(1 for r_ in ROWS if r_['src'] == name)} procedures\n")
    OUT.flush()
    return mod


def extra_chains(tl):
    import random
    CUR[0] = "fable-extra"
    F10007 = core.PrimeField(10007)
    F212 = core.GF2ExtField(12, 0x1053)
    rng = random.Random(20261207)
    mon_d3 = [(a0, a1, 3 - a0 - a1) for a0 in range(4) for a1 in range(4 - a0)]
    jobs = [
        ("D=3 ohne a2^3", [mm for mm in mon_d3 if mm != (0, 0, 3)], F10007, dict(deg_f=1, extra_r=6)),
        ("D=3 ohne a1a2^2,a2^3", [mm for mm in mon_d3 if mm not in ((0, 0, 3), (0, 1, 2))], F10007, dict(deg_f=1, extra_r=6)),
        ("D=3 ohne a1^2a2", [mm for mm in mon_d3 if mm != (0, 2, 1)], F10007, dict(deg_f=1, extra_r=6)),
        ("D=3 deg_f=0", mon_d3, F10007, dict(deg_f=0, extra_r=6)),
        ("D=3 voll, zweite Saat", mon_d3, F10007, dict(deg_f=1, r_override=390)),
        ("D=2 deg_f=2", [(2, 0, 0), (1, 1, 0), (1, 0, 1), (0, 2, 0), (0, 1, 1), (0, 0, 2)], F10007, dict(deg_f=2, extra_r=6)),
        ("D=3 ohne a2^3, F_2^12", [mm for mm in mon_d3 if mm != (0, 0, 3)], F212, dict(deg_f=0, extra_r=6)),
    ]
    for label, mons, F, kw in jobs:
        t0 = time.time()
        alg = tl.build_monom_chain(mons, F, rng, **kw)
        if alg is None:
            OUT.write(f"[fable-extra] {label}: keine Loesung der Brent-Gleichungen\n")
            continue
        OUT.write(f"[fable-extra] {label}: m={alg[0]} r={len(alg[1])} ({time.time() - t0:.0f}s Aufbau)\n")
        OUT.flush()
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            core.analyze_algorithm(*alg, F, rng, compute_kappa_p=False, check_second_dir=False)


def summary():
    OUT.write("\n== ZUSAMMENFASSUNG ==\n")
    OUT.write(f"Verfahren gesamt: {len(ROWS)}; mit n>0: {sum(1 for r_ in ROWS if r_['n'] > 0)}; "
              f"mit s>0: {sum(1 for r_ in ROWS if r_['s'] > 0)}; mit i>0: {sum(1 for r_ in ROWS if r_['i'] > 0)}\n")
    OUT.write(f"je Quelle: {dict(Counter(r_['src'] for r_ in ROWS))}\n")
    OUT.write(f"Charakteristik: {dict(Counter(r_['char'] for r_ in ROWS))}\n")
    OUT.write(f"Ketten (m,n,s,i,...) ohne m, Haeufigkeit: {dict(Counter(r_['chain'][1:] for r_ in ROWS))}\n")
    for key in ["h1", "h2", "chi", "DH", "h3", "t", "t3", "t4", "N", "K1E", "K2E", "K3T", "eO", "qY", "R", "nu"]:
        OUT.write(f"Verteilung {key}: {dict(sorted(Counter(r_.get(key) for r_ in ROWS if r_['n'] > 0 and key in r_).items()))}\n")
    OUT.write(f"min r/m: {min(r_['r'] / r_['m'] for r_ in ROWS):.3f}; min r/m bei n>0: "
              f"{min((r_['r'] / r_['m'] for r_ in ROWS if r_['n'] > 0), default=None)}\n")
    OUT.write(f"max n/m: {max(r_['n'] / r_['m'] for r_ in ROWS):.3f}; max (s-i)/v bei v>0: "
              f"{max(((r_['s'] - r_['i']) / r_['v'] for r_ in ROWS if r_['v'] > 0), default=None)}\n")
    allv = Counter(vv for r_ in ROWS for vv in r_["viol"])
    OUT.write(f"Verletzungen/Abweichungen je Zeile: {dict(allv)}\n")
    OUT.write(f"gepruefte Identitaeten: (14) an {sum(r_.get('id14', 0) for r_ in ROWS)} Vektoren, Stufe 2 an "
              f"{sum(r_.get('id2', 0) for r_ in ROWS)} Vektoren, Dreieckszeuge an {sum(r_.get('idW', 0) for r_ in ROWS)}, symmetrischer Zeuge an {sum(r_.get('idS', 0) for r_ in ROWS)}, kubischer Zeuge an {sum(r_.get('idC', 0) for r_ in ROWS)} Relationen\n")
    OUT.write(f"h3 gegen Faserzahl: {dict(Counter((r_['n'], r_.get('L3'), r_.get('fib')) for r_ in ROWS if r_['n'] > 0 and r_.get('h3')))} (n, dim HP_3, Fasern im Traeger von H)\n")
    OUT.write(f"Zusatzrechenzeit der Kettenmessung: {sum(r_['dt'] for r_ in ROWS):.1f}s\n")


if __name__ == "__main__":
    T0 = time.time()
    if MODE in ("all", "quick"):
        tl = run_script("antigravity-empirie-testlauf")
        extra_chains(tl)
    if MODE == "all":
        run_script("antigravity-empirie-suche-rangschranke")
        run_script("antigravity-kurzverfahren-kompakt")
        run_script("antigravity-kurzverfahren-flips")
    summary()
    OUT.write(f"Gesamtlaufzeit: {time.time() - T0:.1f}s\n")
```

### B.2 Rohausgabe

**hergeleitet (Prosa)** — Zuerst alle Zeilen außer den Messzeilen, ungekürzt (Fortschritt, Zusammenfassung). Danach die Messzeilen, zeilengleiche zusammengefasst mit `sort | uniq -c`; die Zahl vorn ist die Vielfachheit. `chain` ist (m, n, s, i, …) ohne abschließende Nullen, `fib` die Zahl der a-Fasern im Träger von H, `id14`, `id2`, `idW`, `idS`, `idC` die Zahl der Vektoren oder Relationen, an denen die jeweilige Identität nachgerechnet wurde, `viol` die Liste der verletzten Zeilen.

```text
== antigravity-empirie-testlauf: main() done in 162.4s, 108 procedures
[fable-extra] D=3 ohne a2^3: m=36 r=354 (6s Aufbau)
[fable-extra] D=3 ohne a1a2^2,a2^3: m=32 r=318 (3s Aufbau)
[fable-extra] D=3 ohne a1^2a2: m=36 r=360 (5s Aufbau)
[fable-extra] D=3 deg_f=0: keine Loesung der Brent-Gleichungen
[fable-extra] D=3 voll, zweite Saat: m=40 r=390 (5s Aufbau)
[fable-extra] D=2 deg_f=2: m=24 r=240 (1s Aufbau)
[fable-extra] D=3 ohne a2^3, F_2^12: keine Loesung der Brent-Gleichungen
== antigravity-empirie-suche-rangschranke: main() done in 6.7s, 67 procedures
== antigravity-kurzverfahren-kompakt: main() done in 35.7s, 32 procedures
== antigravity-kurzverfahren-flips: main() done in 48.6s, 458 procedures

== ZUSAMMENFASSUNG ==
Verfahren gesamt: 670; mit n>0: 370; mit s>0: 8; mit i>0: 2
je Quelle: {'antigravity-empirie-testlauf': 108, 'fable-extra': 5, 'antigravity-empirie-suche-rangschranke': 67, 'antigravity-kurzverfahren-kompakt': 32, 'antigravity-kurzverfahren-flips': 458}
Charakteristik: {0: 10, 5: 44, 10007: 240, 1000000007: 20, 2: 308, 10009: 6, 3: 42}
Ketten (m,n,s,i,...) ohne m, Haeufigkeit: {(): 300, (1,): 262, (2,): 100, (3, 1): 3, (6, 3, 1): 2, (5, 2): 1, (4, 1): 2}
Verteilung h1: {0: 366, 1: 4}
Verteilung h2: {0: 366, 3: 4}
Verteilung chi: {0: 370}
Verteilung DH: {0: 360, 1: 5, 2: 5}
Verteilung h3: {0: 108, 1: 161, 2: 96, 6: 4}
Verteilung t: {0: 370}
Verteilung t3: {0: 369}
Verteilung t4: {0: 369}
Verteilung N: {0: 113, 1: 161, 2: 96}
Verteilung K1E: {0: 369}
Verteilung K2E: {0: 369}
Verteilung K3T: {0: 369}
Verteilung eO: {0: 369}
Verteilung qY: {0: 319, 1: 5, 3: 33, 6: 4, 8: 3, 11: 1, 12: 1, 13: 1, 15: 2}
Verteilung R: {0: 370}
Verteilung nu: {0: 320, 1: 38, 2: 4, 3: 3, 4: 2, 5: 1, 6: 2}
min r/m: 5.000; min r/m bei n>0: 5.0
max n/m: 0.333; max (s-i)/v bei v>0: 0.6666666666666666
Verletzungen/Abweichungen je Zeile: {}
gepruefte Identitaeten: (14) an 490 Vektoren, Stufe 2 an 13 Vektoren, Dreieckszeuge an 30, symmetrischer Zeuge an 30, kubischer Zeuge an 6 Relationen
h3 gegen Faserzahl: {(1, 9, 9): 161, (2, 18, 9): 96, (2, 14, 150): 2, (4, 19, 318): 1, (4, 19, 360): 1} (n, dim HP_3, Fasern im Traeger von H)
Zusatzrechenzeit der Kettenmessung: 86.5s
Gesamtlaufzeit: 416.6s
```

```text
     48 [antigravity-kurzverfahren-flips] char=2 m=7 r=37 chain=(7, 1) v=1 h1=0 h2=0 DH=0 chi=0 L=6 L3=9 h3=1 B=0 N=1 t=0 t3=0 t4=0 R=0 nu=0 EE=0 eO=0 eta=0 qY=0 uS=0 fib=9 K1E=0 K2E=0 K3T=0 K2H=0 K3W=0 id14=1 id2=0 idW=0 idS=0 idC=0 viol=[]
     48 [antigravity-kurzverfahren-flips] char=2 m=8 r=41 chain=(8, 2) v=2 h1=0 h2=0 DH=0 chi=0 L=12 L3=18 h3=2 B=0 N=2 t=0 t3=0 t4=0 R=0 nu=0 EE=0 eO=0 eta=0 qY=0 uS=0 fib=9 K1E=0 K2E=0 K3T=0 K2H=0 K3W=0 id14=2 id2=0 idW=0 idS=0 idC=0 viol=[]
     47 [antigravity-kurzverfahren-flips] char=2 m=6 r=30 chain=(6, 2) v=2 h1=0 h2=0 DH=0 chi=0 L=12 L3=18 h3=2 B=0 N=2 t=0 t3=0 t4=0 R=0 nu=0 EE=0 eO=0 eta=0 qY=0 uS=0 fib=9 K1E=0 K2E=0 K3T=0 K2H=0 K3W=0 id14=2 id2=0 idW=0 idS=0 idC=0 viol=[]
     43 [antigravity-kurzverfahren-flips] char=2 m=6 r=32 chain=(6, 1) v=1 h1=0 h2=0 DH=0 chi=0 L=6 L3=9 h3=1 B=0 N=1 t=0 t3=0 t4=0 R=0 nu=0 EE=0 eO=0 eta=0 qY=0 uS=0 fib=9 K1E=0 K2E=0 K3T=0 K2H=0 K3W=0 id14=1 id2=0 idW=0 idS=0 idC=0 viol=[]
     42 [antigravity-kurzverfahren-flips] char=2 m=5 r=26 chain=(5, 1) v=1 h1=0 h2=0 DH=0 chi=0 L=6 L3=9 h3=1 B=0 N=1 t=0 t3=0 t4=0 R=0 nu=0 EE=0 eO=0 eta=0 qY=0 uS=0 fib=9 K1E=0 K2E=0 K3T=0 K2H=0 K3W=0 id14=1 id2=0 idW=0 idS=0 idC=0 viol=[]
     40 [antigravity-kurzverfahren-flips] char=10007 m=4 r=29 chain=(4, 1) v=1 h1=0 h2=0 DH=0 chi=0 L=6 L3=10 h3=0 B=1 N=0 t=0 t3=0 t4=0 R=0 nu=0 EE=0 eO=0 eta=0 qY=0 uS=4 fib=19 K1E=0 K2E=0 K3T=0 K2H=0 K3W=0 id14=1 id2=0 idW=0 idS=0 idC=0 viol=[]
     25 [antigravity-kurzverfahren-flips] char=2 m=3 r=15 chain=(3, 1) v=1 h1=0 h2=0 DH=0 chi=0 L=6 L3=9 h3=1 B=0 N=1 t=0 t3=0 t4=0 R=0 nu=0 EE=0 eO=0 eta=0 qY=0 uS=0 fib=9 K1E=0 K2E=0 K3T=0 K2H=0 K3W=0 id14=1 id2=0 idW=0 idS=0 idC=0 viol=[]
      5 [antigravity-empirie-suche-rangschranke] char=10007 m=15 r=151 chain=(15, 1) v=1 h1=0 h2=0 DH=0 chi=0 L=6 L3=10 h3=0 B=1 N=0 t=0 t3=0 t4=0 R=0 nu=1 EE=0 eO=0 eta=0 qY=3 uS=0 fib=97 K1E=0 K2E=0 K3T=0 K2H=0 K3W=0 id14=1 id2=0 idW=0 idS=0 idC=0 viol=[]
      4 [antigravity-empirie-testlauf] char=10007 m=15 r=151 chain=(15, 1) v=1 h1=0 h2=0 DH=0 chi=0 L=6 L3=10 h3=0 B=1 N=0 t=0 t3=0 t4=0 R=0 nu=1 EE=0 eO=0 eta=0 qY=3 uS=0 fib=97 K1E=0 K2E=0 K3T=0 K2H=0 K3W=0 id14=1 id2=0 idW=0 idS=0 idC=0 viol=[]
      3 [antigravity-kurzverfahren-kompakt] char=10007 m=4 r=29 chain=(4, 1) v=1 h1=0 h2=0 DH=0 chi=0 L=6 L3=10 h3=0 B=1 N=0 t=0 t3=0 t4=0 R=0 nu=0 EE=0 eO=0 eta=0 qY=0 uS=4 fib=19 K1E=0 K2E=0 K3T=0 K2H=0 K3W=0 id14=1 id2=0 idW=0 idS=0 idC=0 viol=[]
      2 [antigravity-empirie-testlauf] char=2 m=3 r=15 chain=(3, 1) v=1 h1=0 h2=0 DH=0 chi=0 L=6 L3=9 h3=1 B=0 N=1 t=0 t3=0 t4=0 R=0 nu=0 EE=0 eO=0 eta=0 qY=0 uS=0 fib=9 K1E=0 K2E=0 K3T=0 K2H=0 K3W=0 id14=1 id2=0 idW=0 idS=0 idC=0 viol=[]
      2 [antigravity-kurzverfahren-kompakt] char=1000000007 m=4 r=29 chain=(4, 1) v=1 h1=0 h2=0 DH=0 chi=0 L=6 L3=10 h3=0 B=1 N=0 t=0 t3=0 t4=0 R=0 nu=0 EE=0 eO=0 eta=0 qY=0 uS=4 fib=19 K1E=0 K2E=0 K3T=0 K2H=0 K3W=0 id14=1 id2=0 idW=0 idS=0 idC=0 viol=[]
      2 [antigravity-kurzverfahren-kompakt] char=10007 m=15 r=123 chain=(15, 1) v=1 h1=0 h2=0 DH=0 chi=0 L=6 L3=10 h3=0 B=1 N=0 t=0 t3=0 t4=0 R=0 nu=1 EE=0 eO=0 eta=0 qY=3 uS=0 fib=69 K1E=0 K2E=0 K3T=0 K2H=0 K3W=0 id14=1 id2=0 idW=0 idS=0 idC=0 viol=[]
      2 [antigravity-kurzverfahren-kompakt] char=10007 m=15 r=151 chain=(15, 1) v=1 h1=0 h2=0 DH=0 chi=0 L=6 L3=10 h3=0 B=1 N=0 t=0 t3=0 t4=0 R=0 nu=1 EE=0 eO=0 eta=0 qY=3 uS=0 fib=97 K1E=0 K2E=0 K3T=0 K2H=0 K3W=0 id14=1 id2=0 idW=0 idS=0 idC=0 viol=[]
      2 [antigravity-kurzverfahren-kompakt] char=10007 m=24 r=241 chain=(24, 1) v=1 h1=0 h2=0 DH=0 chi=0 L=6 L3=10 h3=0 B=1 N=0 t=0 t3=0 t4=0 R=0 nu=1 EE=0 eO=0 eta=0 qY=3 uS=0 fib=151 K1E=0 K2E=0 K3T=0 K2H=0 K3W=0 id14=1 id2=0 idW=0 idS=0 idC=0 viol=[]
      2 [antigravity-kurzverfahren-kompakt] char=10007 m=4 r=29 chain=(4, 1) v=1 h1=0 h2=0 DH=0 chi=0 L=6 L3=10 h3=0 B=1 N=0 t=0 t3=0 t4=0 R=0 nu=0 EE=0 eO=0 eta=0 qY=0 uS=4 fib=20 K1E=0 K2E=0 K3T=0 K2H=0 K3W=0 id14=1 id2=0 idW=0 idS=0 idC=0 viol=[]
      2 [antigravity-kurzverfahren-kompakt] char=10007 m=4 r=30 chain=(4, 1) v=1 h1=0 h2=0 DH=0 chi=0 L=6 L3=10 h3=0 B=1 N=0 t=0 t3=0 t4=0 R=0 nu=0 EE=0 eO=0 eta=0 qY=0 uS=4 fib=19 K1E=0 K2E=0 K3T=0 K2H=0 K3W=0 id14=1 id2=0 idW=0 idS=0 idC=0 viol=[]
      2 [antigravity-kurzverfahren-kompakt] char=10007 m=4 r=30 chain=(4, 1) v=1 h1=0 h2=0 DH=0 chi=0 L=6 L3=10 h3=0 B=1 N=0 t=0 t3=0 t4=0 R=0 nu=0 EE=0 eO=0 eta=0 qY=0 uS=4 fib=21 K1E=0 K2E=0 K3T=0 K2H=0 K3W=0 id14=1 id2=0 idW=0 idS=0 idC=0 viol=[]
      2 [antigravity-kurzverfahren-kompakt] char=10007 m=4 r=31 chain=(4, 1) v=1 h1=0 h2=0 DH=0 chi=0 L=6 L3=10 h3=0 B=1 N=0 t=0 t3=0 t4=0 R=0 nu=0 EE=0 eO=0 eta=0 qY=0 uS=4 fib=22 K1E=0 K2E=0 K3T=0 K2H=0 K3W=0 id14=1 id2=0 idW=0 idS=0 idC=0 viol=[]
      2 [antigravity-kurzverfahren-kompakt] char=10007 m=5 r=36 chain=(5, 1) v=1 h1=0 h2=0 DH=0 chi=0 L=6 L3=10 h3=0 B=1 N=0 t=0 t3=0 t4=0 R=0 nu=0 EE=0 eO=0 eta=0 qY=0 uS=4 fib=20 K1E=0 K2E=0 K3T=0 K2H=0 K3W=0 id14=1 id2=0 idW=0 idS=0 idC=0 viol=[]
      2 [antigravity-kurzverfahren-kompakt] char=10007 m=6 r=45 chain=(6, 1) v=1 h1=0 h2=0 DH=0 chi=0 L=6 L3=10 h3=0 B=1 N=0 t=0 t3=0 t4=0 R=0 nu=1 EE=0 eO=0 eta=0 qY=1 uS=4 fib=27 K1E=0 K2E=0 K3T=0 K2H=0 K3W=0 id14=1 id2=0 idW=0 idS=0 idC=0 viol=[]
      2 [antigravity-kurzverfahren-kompakt] char=10009 m=4 r=29 chain=(4, 1) v=1 h1=0 h2=0 DH=0 chi=0 L=6 L3=10 h3=0 B=1 N=0 t=0 t3=0 t4=0 R=0 nu=0 EE=0 eO=0 eta=0 qY=0 uS=4 fib=19 K1E=0 K2E=0 K3T=0 K2H=0 K3W=0 id14=1 id2=0 idW=0 idS=0 idC=0 viol=[]
      2 [antigravity-kurzverfahren-kompakt] char=10009 m=6 r=45 chain=(6, 1) v=1 h1=0 h2=0 DH=0 chi=0 L=6 L3=10 h3=0 B=1 N=0 t=0 t3=0 t4=0 R=0 nu=1 EE=0 eO=0 eta=0 qY=1 uS=5 fib=27 K1E=0 K2E=0 K3T=0 K2H=0 K3W=0 id14=1 id2=0 idW=0 idS=0 idC=0 viol=[]
      2 [antigravity-kurzverfahren-kompakt] char=10009 m=8 r=70 chain=(8, 1) v=1 h1=0 h2=0 DH=0 chi=0 L=6 L3=10 h3=0 B=1 N=0 t=0 t3=0 t4=0 R=0 nu=0 EE=0 eO=0 eta=0 qY=0 uS=9 fib=46 K1E=0 K2E=0 K3T=0 K2H=0 K3W=0 id14=1 id2=0 idW=0 idS=0 idC=0 viol=[]
      1 [antigravity-empirie-suche-rangschranke] char=10007 m=20 r=179 chain=(20, 1) v=1 h1=0 h2=0 DH=0 chi=0 L=6 L3=10 h3=0 B=1 N=0 t=0 t3=0 t4=0 R=0 nu=1 EE=0 eO=0 eta=0 qY=3 uS=0 fib=95 K1E=0 K2E=0 K3T=0 K2H=0 K3W=0 id14=1 id2=0 idW=0 idS=0 idC=0 viol=[]
      1 [antigravity-empirie-suche-rangschranke] char=10007 m=22 r=193 chain=(22, 1) v=1 h1=0 h2=0 DH=0 chi=0 L=6 L3=10 h3=0 B=1 N=0 t=0 t3=0 t4=0 R=0 nu=1 EE=0 eO=0 eta=0 qY=3 uS=0 fib=97 K1E=0 K2E=0 K3T=0 K2H=0 K3W=0 id14=1 id2=0 idW=0 idS=0 idC=0 viol=[]
      1 [antigravity-empirie-suche-rangschranke] char=10007 m=24 r=207 chain=(24, 1) v=1 h1=0 h2=0 DH=0 chi=0 L=6 L3=10 h3=0 B=1 N=0 t=0 t3=0 t4=0 R=0 nu=1 EE=0 eO=0 eta=0 qY=3 uS=0 fib=99 K1E=0 K2E=0 K3T=0 K2H=0 K3W=0 id14=1 id2=0 idW=0 idS=0 idC=0 viol=[]
      1 [antigravity-empirie-suche-rangschranke] char=10007 m=24 r=241 chain=(24, 1) v=1 h1=0 h2=0 DH=0 chi=0 L=6 L3=10 h3=0 B=1 N=0 t=0 t3=0 t4=0 R=0 nu=1 EE=0 eO=0 eta=0 qY=3 uS=0 fib=151 K1E=0 K2E=0 K3T=0 K2H=0 K3W=0 id14=1 id2=0 idW=0 idS=0 idC=0 viol=[]
      1 [antigravity-empirie-suche-rangschranke] char=10007 m=28 r=269 chain=(28, 1) v=1 h1=0 h2=0 DH=0 chi=0 L=6 L3=10 h3=0 B=1 N=0 t=0 t3=0 t4=0 R=0 nu=1 EE=0 eO=0 eta=0 qY=3 uS=0 fib=155 K1E=0 K2E=0 K3T=0 K2H=0 K3W=0 id14=1 id2=0 idW=0 idS=0 idC=0 viol=[]
      1 [antigravity-empirie-suche-rangschranke] char=10007 m=31 r=290 chain=(31, 1) v=1 h1=0 h2=0 DH=0 chi=0 L=6 L3=10 h3=0 B=1 N=0 t=0 t3=0 t4=0 R=0 nu=1 EE=0 eO=0 eta=0 qY=3 uS=0 fib=158 K1E=0 K2E=0 K3T=0 K2H=0 K3W=0 id14=1 id2=0 idW=0 idS=0 idC=0 viol=[]
      1 [antigravity-empirie-testlauf] char=1000000007 m=15 r=151 chain=(15, 1) v=1 h1=0 h2=0 DH=0 chi=0 L=6 L3=10 h3=0 B=1 N=0 t=0 t3=0 t4=0 R=0 nu=1 EE=0 eO=0 eta=0 qY=3 uS=0 fib=97 K1E=0 K2E=0 K3T=0 K2H=0 K3W=0 id14=1 id2=0 idW=0 idS=0 idC=0 viol=[]
      1 [antigravity-empirie-testlauf] char=10007 m=11 r=123 chain=(11, 1) v=1 h1=0 h2=0 DH=0 chi=0 L=6 L3=10 h3=0 B=1 N=0 t=0 t3=0 t4=0 R=0 nu=1 EE=0 eO=0 eta=0 qY=3 uS=0 fib=93 K1E=0 K2E=0 K3T=0 K2H=0 K3W=0 id14=1 id2=0 idW=0 idS=0 idC=0 viol=[]
      1 [antigravity-empirie-testlauf] char=10007 m=15 r=150 chain=(15, 2) v=2 h1=1 h2=3 DH=1 chi=0 L=9 L3=14 h3=6 B=2 N=0 t=0 t3=0 t4=0 R=0 nu=2 EE=0 eO=0 eta=0 qY=6 uS=13 fib=150 K1E=0 K2E=0 K3T=0 K2H=3 K3W=0 id14=2 id2=0 idW=3 idS=3 idC=0 viol=[]
      1 [antigravity-empirie-testlauf] char=10007 m=16 r=158 chain=(16, 1) v=1 h1=0 h2=0 DH=0 chi=0 L=6 L3=10 h3=0 B=1 N=0 t=0 t3=0 t4=0 R=0 nu=1 EE=0 eO=0 eta=0 qY=3 uS=0 fib=98 K1E=0 K2E=0 K3T=0 K2H=0 K3W=0 id14=1 id2=0 idW=0 idS=0 idC=0 viol=[]
      1 [antigravity-empirie-testlauf] char=10007 m=17 r=162 chain=(17, 1) v=1 h1=0 h2=0 DH=0 chi=0 L=6 L3=10 h3=0 B=1 N=0 t=0 t3=0 t4=0 R=0 nu=1 EE=0 eO=0 eta=0 qY=3 uS=0 fib=97 K1E=0 K2E=0 K3T=0 K2H=0 K3W=0 id14=1 id2=0 idW=0 idS=0 idC=0 viol=[]
      1 [antigravity-empirie-testlauf] char=10007 m=18 r=166 chain=(18, 1) v=1 h1=0 h2=0 DH=0 chi=0 L=6 L3=10 h3=0 B=1 N=0 t=0 t3=0 t4=0 R=0 nu=1 EE=0 eO=0 eta=0 qY=3 uS=0 fib=97 K1E=0 K2E=0 K3T=0 K2H=0 K3W=0 id14=1 id2=0 idW=0 idS=0 idC=0 viol=[]
      1 [antigravity-empirie-testlauf] char=10007 m=18 r=172 chain=(18, 1) v=1 h1=0 h2=0 DH=0 chi=0 L=6 L3=10 h3=0 B=1 N=0 t=0 t3=0 t4=0 R=0 nu=1 EE=0 eO=0 eta=0 qY=3 uS=0 fib=100 K1E=0 K2E=0 K3T=0 K2H=0 K3W=0 id14=1 id2=0 idW=0 idS=0 idC=0 viol=[]
      1 [antigravity-empirie-testlauf] char=10007 m=18 r=176 chain=(18, 3, 1) v=2 h1=0 h2=0 DH=1 chi=0 L=10 L3=15 h3=0 B=3 N=0 t=0 t3=0 t4=0 R=0 nu=3 EE=0 eO=0 eta=0 qY=8 uS=18 fib=176 K1E=0 K2E=0 K3T=0 K2H=8 K3W=0 id14=3 id2=1 idW=3 idS=3 idC=0 viol=[]
      1 [antigravity-empirie-testlauf] char=10007 m=30 r=302 chain=(30, 2) v=2 h1=0 h2=0 DH=0 chi=0 L=12 L3=20 h3=0 B=2 N=0 t=0 t3=0 t4=0 R=0 nu=2 EE=0 eO=0 eta=0 qY=6 uS=0 fib=194 K1E=0 K2E=0 K3T=0 K2H=0 K3W=0 id14=2 id2=0 idW=0 idS=0 idC=0 viol=[]
      1 [antigravity-empirie-testlauf] char=10007 m=30 r=302 chain=(30, 2) v=2 h1=0 h2=0 DH=0 chi=0 L=12 L3=20 h3=0 B=2 N=0 t=0 t3=0 t4=0 R=0 nu=2 EE=0 eO=0 eta=0 qY=6 uS=0 fib=97 K1E=0 K2E=0 K3T=0 K2H=0 K3W=0 id14=2 id2=0 idW=0 idS=0 idC=0 viol=[]
      1 [antigravity-empirie-testlauf] char=10007 m=40 r=390 chain=(40, 6, 3, 1) v=3 h1=0 h2=0 DH=2 chi=0 L=15 L3=21 h3=0 B=6 N=0 t=0 t3=0 t4=0 R=0 nu=6 EE=0 eO=0 eta=0 qY=15 uS=0 fib=390 K1E=0 K2E=0 K3T=0 K2H=21 K3W=15 id14=4 id2=3 idW=3 idS=3 idC=2 viol=[]
      1 [antigravity-empirie-testlauf] char=10007 m=6 r=60 chain=(6, 1) v=1 h1=0 h2=0 DH=0 chi=0 L=6 L3=10 h3=0 B=1 N=0 t=0 t3=0 t4=0 R=0 nu=1 EE=0 eO=0 eta=0 qY=3 uS=7 fib=60 K1E=0 K2E=0 K3T=0 K2H=0 K3W=0 id14=1 id2=0 idW=0 idS=0 idC=0 viol=[]
      1 [antigravity-empirie-testlauf] char=10007 m=7 r=95 chain=(7, 1) v=1 h1=0 h2=0 DH=0 chi=0 L=6 L3=10 h3=0 B=1 N=0 t=0 t3=0 t4=0 R=0 nu=1 EE=0 eO=0 eta=0 qY=3 uS=0 fib=89 K1E=0 K2E=0 K3T=0 K2H=0 K3W=0 id14=1 id2=0 idW=0 idS=0 idC=0 viol=[]
      1 [antigravity-empirie-testlauf] char=2 m=15 r=150 chain=(15, 2) v=2 h1=1 h2=3 DH=1 chi=0 L=9 L3=14 h3=6 B=2 N=0 t=0 t3=0 t4=0 R=0 nu=2 EE=0 eO=0 eta=0 qY=6 uS=13 fib=150 K1E=0 K2E=0 K3T=0 K2H=3 K3W=0 id14=2 id2=0 idW=3 idS=3 idC=0 viol=[]
      1 [antigravity-empirie-testlauf] char=2 m=15 r=151 chain=(15, 1) v=1 h1=0 h2=0 DH=0 chi=0 L=6 L3=10 h3=0 B=1 N=0 t=0 t3=0 t4=0 R=0 nu=1 EE=0 eO=0 eta=0 qY=3 uS=0 fib=97 K1E=0 K2E=0 K3T=0 K2H=0 K3W=0 id14=1 id2=0 idW=0 idS=0 idC=0 viol=[]
      1 [antigravity-empirie-testlauf] char=2 m=17 r=162 chain=(17, 1) v=1 h1=0 h2=0 DH=0 chi=0 L=6 L3=10 h3=0 B=1 N=0 t=0 t3=0 t4=0 R=0 nu=1 EE=0 eO=0 eta=0 qY=3 uS=0 fib=97 K1E=0 K2E=0 K3T=0 K2H=0 K3W=0 id14=1 id2=0 idW=0 idS=0 idC=0 viol=[]
      1 [antigravity-empirie-testlauf] char=2 m=18 r=176 chain=(18, 3, 1) v=2 h1=0 h2=0 DH=1 chi=0 L=10 L3=15 h3=0 B=3 N=0 t=0 t3=0 t4=0 R=0 nu=3 EE=0 eO=0 eta=0 qY=8 uS=18 fib=176 K1E=0 K2E=0 K3T=0 K2H=8 K3W=0 id14=3 id2=1 idW=3 idS=3 idC=0 viol=[]
      1 [antigravity-empirie-testlauf] char=2 m=5 r=26 chain=(5, 1) v=1 h1=0 h2=0 DH=0 chi=0 L=6 L3=9 h3=1 B=0 N=1 t=0 t3=0 t4=0 R=0 nu=0 EE=0 eO=0 eta=0 qY=0 uS=0 fib=9 K1E=0 K2E=0 K3T=0 K2H=0 K3W=0 id14=1 id2=0 idW=0 idS=0 idC=0 viol=[]
      1 [antigravity-empirie-testlauf] char=2 m=6 r=30 chain=(6, 2) v=2 h1=0 h2=0 DH=0 chi=0 L=12 L3=18 h3=2 B=0 N=2 t=0 t3=0 t4=0 R=0 nu=0 EE=0 eO=0 eta=0 qY=0 uS=0 fib=9 K1E=0 K2E=0 K3T=0 K2H=0 K3W=0 id14=2 id2=0 idW=0 idS=0 idC=0 viol=[]
      1 [antigravity-empirie-testlauf] char=2 m=6 r=60 chain=(6, 1) v=1 h1=0 h2=0 DH=0 chi=0 L=6 L3=10 h3=0 B=1 N=0 t=0 t3=0 t4=0 R=0 nu=1 EE=0 eO=0 eta=0 qY=3 uS=7 fib=60 K1E=0 K2E=0 K3T=0 K2H=0 K3W=0 id14=1 id2=0 idW=0 idS=0 idC=0 viol=[]
      1 [antigravity-empirie-testlauf] char=5 m=15 r=151 chain=(15, 1) v=1 h1=0 h2=0 DH=0 chi=0 L=6 L3=10 h3=0 B=1 N=0 t=0 t3=0 t4=0 R=0 nu=1 EE=0 eO=0 eta=0 qY=3 uS=0 fib=75 K1E=0 K2E=0 K3T=0 K2H=0 K3W=0 id14=1 id2=0 idW=0 idS=0 idC=0 viol=[]
      1 [antigravity-kurzverfahren-flips] char=10007 m=3 r=22 chain=(3, 1) v=1 h1=0 h2=0 DH=0 chi=0 L=6 L3=10 h3=0 B=1 N=0 t=0 t3=0 t4=0 R=0 nu=0 EE=0 eO=0 eta=0 qY=0 uS=4 fib=18 K1E=0 K2E=0 K3T=0 K2H=0 K3W=0 id14=1 id2=0 idW=0 idS=0 idC=0 viol=[]
      1 [antigravity-kurzverfahren-flips] char=10007 m=4 r=29 chain=(4, 1) v=1 h1=0 h2=0 DH=0 chi=0 L=6 L3=10 h3=0 B=1 N=0 t=0 t3=0 t4=0 R=0 nu=0 EE=0 eO=0 eta=0 qY=0 uS=5 fib=19 K1E=0 K2E=0 K3T=0 K2H=0 K3W=0 id14=1 id2=0 idW=0 idS=0 idC=0 viol=[]
      1 [antigravity-kurzverfahren-kompakt] char=0 m=4 r=29 chain=(4, 1) v=1 h1=0 h2=0 DH=0 chi=0 L=6 L3=None h3=None B=1 N=0 t=0 t3=None t4=None R=0 nu=0 EE=0 eO=None eta=None qY=None uS=4 fib=None K1E=None K2E=None K3T=None K2H=None K3W=None id14=None id2=None idW=None idS=None idC=None viol=[]
      1 [antigravity-kurzverfahren-kompakt] char=10007 m=3 r=22 chain=(3, 1) v=1 h1=0 h2=0 DH=0 chi=0 L=6 L3=10 h3=0 B=1 N=0 t=0 t3=0 t4=0 R=0 nu=0 EE=0 eO=0 eta=0 qY=0 uS=4 fib=18 K1E=0 K2E=0 K3T=0 K2H=0 K3W=0 id14=1 id2=0 idW=0 idS=0 idC=0 viol=[]
      1 [antigravity-kurzverfahren-kompakt] char=10007 m=6 r=54 chain=(6, 1) v=1 h1=0 h2=0 DH=0 chi=0 L=6 L3=10 h3=0 B=1 N=0 t=0 t3=0 t4=0 R=0 nu=1 EE=0 eO=0 eta=0 qY=1 uS=3 fib=35 K1E=0 K2E=0 K3T=0 K2H=0 K3W=0 id14=1 id2=0 idW=0 idS=0 idC=0 viol=[]
      1 [fable-extra] char=10007 m=24 r=240 chain=(24, 3, 1) v=2 h1=0 h2=0 DH=1 chi=0 L=10 L3=15 h3=0 B=3 N=0 t=0 t3=0 t4=0 R=0 nu=3 EE=0 eO=0 eta=0 qY=8 uS=20 fib=240 K1E=0 K2E=0 K3T=0 K2H=8 K3W=0 id14=3 id2=1 idW=3 idS=3 idC=0 viol=[]
      1 [fable-extra] char=10007 m=32 r=318 chain=(32, 4, 1) v=3 h1=1 h2=3 DH=2 chi=0 L=13 L3=19 h3=6 B=4 N=0 t=0 t3=0 t4=0 R=0 nu=4 EE=0 eO=0 eta=0 qY=11 uS=27 fib=318 K1E=0 K2E=0 K3T=0 K2H=11 K3W=0 id14=4 id2=1 idW=3 idS=3 idC=0 viol=[]
      1 [fable-extra] char=10007 m=36 r=354 chain=(36, 5, 2) v=3 h1=0 h2=0 DH=2 chi=0 L=14 L3=20 h3=0 B=5 N=0 t=0 t3=0 t4=0 R=0 nu=5 EE=0 eO=0 eta=0 qY=13 uS=33 fib=354 K1E=0 K2E=0 K3T=0 K2H=16 K3W=6 id14=4 id2=2 idW=3 idS=3 idC=2 viol=[]
      1 [fable-extra] char=10007 m=36 r=360 chain=(36, 4, 1) v=3 h1=1 h2=3 DH=2 chi=0 L=13 L3=19 h3=6 B=4 N=0 t=0 t3=0 t4=0 R=0 nu=4 EE=0 eO=0 eta=0 qY=12 uS=28 fib=360 K1E=0 K2E=0 K3T=0 K2H=11 K3W=0 id14=4 id2=1 idW=3 idS=3 idC=0 viol=[]
      1 [fable-extra] char=10007 m=40 r=390 chain=(40, 6, 3, 1) v=3 h1=0 h2=0 DH=2 chi=0 L=15 L3=21 h3=0 B=6 N=0 t=0 t3=0 t4=0 R=0 nu=6 EE=0 eO=0 eta=0 qY=15 uS=0 fib=390 K1E=0 K2E=0 K3T=0 K2H=21 K3W=15 id14=4 id2=3 idW=3 idS=3 idC=2 viol=[]
```

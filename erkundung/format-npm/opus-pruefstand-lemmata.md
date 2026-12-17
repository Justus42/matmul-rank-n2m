Außerhalb der Stufen, ungeprüft, kein Status.

# Prüfstand der tragenden Lemmata an echten Verfahren

Auftrag: `erkundung/format-npm/auftrag-opus-pruefstand-lemmata.md`. Autor: Claude Code (Opus 5.5), Sitzung vom 17.12.2026. Lesestand: `main` bei Commit `7c9618a364341ca618d88885c5fe4eef95c76241` (Merge von Pull Request #1511). (hergeleitet)

**Gelesen.** `CLAUDE.md`; den Auftrag; `PROTOKOLL.md` § 11.3 (Lizenzregel). Für die Definitionen: S1 = `chatgpt-stapleton-plus-eins.md` §§ 3–5; S2 = `chatgpt-stapleton-plus-zwei.md` §§ 1–3 ((DG), (Q-out)); AG = `antigravity-stapleton-potential.md` § 2.1 bis § 2.1.2 ((KD), (BLOCK), (K-DG)); L2 = `chatgpt-l2-restprofile.md` §§ 1–2 ((MS4)); MD = `chatgpt-mehrschnitt-delta-eins.md` §§ 1–2 ((MM), (M)); SR = `chatgpt-schwellenrand.md` §§ 1–4 ((Z), (Q)); dazu `opus-plus-zwei-ueberall.md`, `opus-gegenlesung-l4-ms4.md` (Anhang A als Vergleichswert) und den Kopf von `erkundung/s10-05-n4-laenge-6m1.md`. Alle Pfade ohne Ordnerangabe liegen unter `erkundung/format-npm/`. `STATUS.md` und `LOG.md` habe ich nicht gelesen; der Auftrag braucht sie nicht. (hergeleitet)

**Verbrauch.** Ein Rechenblock, 18:25 bis 18:50 UTC. Keine Subagenten, keine Fremdmodell-Anfragen, kein Lean. (hergeleitet)

**Offenlegung.** Aus dem Projektgedächtnis wurde mir nichts zu Prüfurteilen oder Befunden eingeblendet. Ich habe nur diese Datei angelegt. (hergeleitet)

## Ergebnis

Keine Verletzung. An 13 Zerlegungen, 49 Orientierungen mit p ≥ 3 und zwei Körpern (GF(2³¹ − 1) und GF(2²⁰)) gab es 4 949 Einzelprüfungen. Alle hielten. Weitere 167 waren als nicht anwendbar markiert, mit Grund. Die Abbruchregel kam nicht zur Anwendung. Weil es kein Gegenbeispiel gab, entfiel die unabhängige Nachprüfung. (gerechnet)

**Grenze der Aussagekraft.** Echte Verfahren liegen weit weg von den Restprofilen, auf die die Lemmata zielen. Überall ist e ≫ d, also r weit über (n+p)m + d. Δ = 0 gilt in 97 von 98 Fällen (Orientierung × Körper), δ = 0 in allen. Darum ist (Z) nirgends im eigentlichen Sinn anwendbar. Die außergewöhnlichen Blöcke von (MM) kommen nur einmal vor. (Q) mit dim H_η ≥ 2 kommt nur über spezielle Richtungen x oder einen nichtleeren Rückkehrkern D_R zustande. Wo ein Lemma echt geprüft wurde, steht das in der Tabelle. „hält“ heißt nur, dass an echten Zerlegungen keine Verletzung auftrat. Es ist kein Beleg für die Allgemeinheit. (hergeleitet)

## Tabelle: Lemma × Verfahren

Verfahren (Quelle: Katalog `solven-eu/matmulcatalog_schemes`, Commit `f484a112df6795ae20f479075ef1819ba624c990`, Lizenz CC BY 4.0, nur gelesen, nichts ins Repo kopiert; V1 selbst gebaut). Jede Zerlegung ist vor der Rechnung mit der Brent-Identität geprüft: exakt über ℤ, mod 2³¹ − 1 und mod 2. Alle bestanden. (gerechnet)

| Nr. | Verfahren | Format, r | Orientierungen |
|---|---|---|---|
| V1 | Strassen ⊗ Strassen (wie `opus-gegenlesung-l4-ms4.md` Anhang A) | ⟨4,4,4⟩, 49 | 1 |
| V2 | `known/section4/4x4x4-r49-alphatensor_Z-b8bfafa.json` | ⟨4,4,4⟩, 49 | 1 |
| V3 | `known/section5/3x4x5-r47-alphatensor_Z-6bc7fbe.json` | ⟨3,4,5⟩, 47 | 6 |
| V4 | `known/section6/3x4x6-r54-perminov_ZT-7a45d75.json` | ⟨3,4,6⟩, 54 | 6 |
| V5 | `known/section5/4x4x5-r61-perminov_c452_ZT-efdf6db.json` | ⟨4,4,5⟩, 61 | 3 |
| V6 | `known/section5/3x5x5-r58-alphatensor_Z-263818a.json` | ⟨3,5,5⟩, 58 | 3 |
| V7 | `known/section7/3x7x7-r111-perminov_Z-1e6a476.json` | ⟨3,7,7⟩, 111 (n ≥ 7) | 3 |
| V8 | V1, Produkt 0 in β aufgespalten | ⟨4,4,4⟩, 50 | 1 |
| V9 | V1, drei Produkte in α aufgespalten | ⟨4,4,4⟩, 52 | 1 |
| V10 | V3, Produkt 5 in γ aufgespalten | ⟨3,4,5⟩, 48 | 6 |
| V11 | `known/section8/3x4x8-r73-perminov_Z-89c37df.json` | ⟨3,4,8⟩, 73 | 6 |
| V12 | `known/section8/3x6x8-r113-perminov_ZT-35c8086.json` | ⟨3,6,8⟩, 113 | 6 |
| V13 | `derived/section7/5x6x7-r157-derived-14108f8.json` | ⟨5,6,7⟩, 157 | 6 |

V11 bis V13 habe ich per Suchlauf über den Katalog ausgewählt (Anhang B, `scan.py`). Gesucht waren Zerlegungen mit s > 0, Δ > 0 oder ρ < b bei n ≥ 4. Bei Formaten mit einer Dimension 3 enthalten die Orientierungen auch n = 3. Diese habe ich mitgerechnet, sie liegen aber außerhalb von n ≥ 4. Jede Orientierung lief in beiden Körpern. (gerechnet)

Zählweise: „hält (k)“ heißt, alle Einzelprüfungen der Gruppe hielten in k Fällen (Orientierung × Körper). „n. a.“ steht mit Grund.

| Lemma | V1 | V2 | V3 | V4 | V5 | V6 | V7 |
|---|---|---|---|---|---|---|---|
| S1: (5), dim 𝓡 = am + l, 0 ≤ Δ ≤ σ_w, B_* ≥ 0 | hält (2) | hält (2) | hält (12) | hält (12) | hält (6) | hält (6) | hält (6) |
| (KD)/(BLOCK) | hält (2) | hält (2) | hält (12); j = 0 in 4 | hält (12); j = 0 in 8 | hält (6); j = 0 in 2 | hält (6); j = 0 in 2 | hält (6); j = 0 in 4 |
| (MS4) | hält (2) | hält (2) | hält (10); n. a. (2): a > n | hält (8); n. a. (4): a > n | hält (6) | hält (4); n. a. (2): a > n | hält (4); n. a. (2): a > n |
| (MM), (M), E_ν | hält (2), nur gewöhnliche Blöcke | hält (2), ebenso | hält (12), ebenso | hält (12), ebenso | hält (6), ebenso | hält (6), ebenso | hält (6), ebenso |
| (Q), (SN) | hält (2); nur dim H = 1 | hält (2); nur dim H = 1 | hält (12); dim H ≤ 3, nichttrivial in 12 | hält (12); dim H ≤ 4 (D_R, Char. 2), nichttrivial in 6 | hält (6); dim H ≤ 3 | hält (6); dim H ≤ 3 | hält (6); dim H ≤ 3 |
| (Z) | n. a.: δ = 0 | n. a.: δ = 0 | n. a.: δ = 0 | n. a.: δ = 0 | n. a.: δ = 0 | n. a.: δ = 0 | n. a.: δ = 0 |

| Lemma | V8 | V9 | V10 | V11 | V12 | V13 |
|---|---|---|---|---|---|---|
| S1: (5), dim 𝓡 = am + l, 0 ≤ Δ ≤ σ_w, B_* ≥ 0 | hält (2) | hält (2) | hält (12) | hält (12) | hält (12) | hält (12) |
| (KD)/(BLOCK) | hält (2) | hält (2) | hält (12); j = 0 in 6 | hält (12); j = 0 in 2 | hält (12); j = 0 in 6; **Δ = 1 bei ⟨8,3,6⟩, Char. p** | hält (12); j = 0 in 8 |
| (MS4) | hält (2) | hält (2) | hält (10); n. a. (2): a > n | hält (8); n. a. (4): a > n | hält (5); n. a. (6): a > n; n. a. (1): Δ = 1 | hält (10); n. a. (2): a > n |
| (MM), (M), E_ν | hält (2), nur gewöhnliche Blöcke | hält (2), ebenso | hält (12), ebenso | hält (12), ebenso | hält (12); **ein außergewöhnlicher Block** bei ⟨8,3,6⟩ | hält (12), nur gewöhnliche Blöcke |
| (Q), (SN) | hält (2); nur dim H = 1 | hält (2); nur dim H = 1 | hält (12); dim H ≤ 3 | hält (12); dim H ≤ 4 = n bei ⟨4,3,8⟩ (D_R) | hält (12); dim H ≤ 2 | hält (12); dim H = 5 = n bei ⟨5,7,6⟩ (D_R) |
| (Z) | n. a.: δ = 0 | n. a.: δ = 0 | n. a.: δ = 0 | n. a.: δ = 0 | n. a.: δ = 0 | n. a.: δ = 0 |

(gerechnet; Einzelwerte in Abschnitt 3 und Anhang C)

**Warum (Z) nirgends anwendbar ist.** In allen 98 Fällen gilt δ = 0. Nach S1 (1) folgt k ≤ ρ, also N = ker f₁ = 0 in U′. Dann gibt es weder die Zielhyperebene D′ noch N′. Die „allgemeine Zählung“ ist leer. Ersatzweise habe ich dieselbe Zählung mit einer speziellen Richtung x₁ = e_k gerechnet, deren F_x einen Kern hat (Variante, kein Lemma aus SR). Ergebnis in Abschnitt 6. (hergeleitet, gerechnet)

## 1. Verfahren der Rechnung

**Modell des generischen Punkts.** F = K(z₁, …, z_a) wird durch einen zufälligen Punkt z ∈ GF(P)^a mit P = 2³¹ − 1 ersetzt, ebenso x₀ (mit u = A_{x₀} überall ≠ 0) und die Basis x₁, …, x_d. „Konstant“ (über K definiert) heißt im Modell: unabhängig von z gewählt, mit Einträgen im Primkörper. Ein Rangabfall an einem Zufallspunkt hat Wahrscheinlichkeit von der Größenordnung Grad/P. Jede Orientierung wurde an zwei unabhängigen Punkten ausgewertet. Die Profile (b, l, ρ, s, k, δ, q, h, dim D^∨, j, Δ, w, σ_w, B_*) stimmten in allen 98 Fällen überein. (hergeleitet, gerechnet)

**Charakteristik 2.** Alle 13 Zerlegungen haben ganzzahlige Koeffizienten und erfüllen die Brent-Identität mod 2. Sie leben also über GF(2). Gerechnet wurde über GF(2²⁰) (Polynom x²⁰ + x³ + 1, primitiv geprüft) mit allen Prüfungen, nicht nur (Q). Die Profile hängen teils von der Charakteristik ab, etwa V4 ⟨4,3,6⟩: Char. p ρ = 12, s = 0; Char. 2 ρ = 11, s = 1. (gerechnet)

**Größen.** A_x = (α_t(xP₀))_t, B_η = (β_t(Σ v_i y_iᵀ))_t mit v_i = e_i − z_i e₀, q_x = A_x/u, 𝒜 = q_X, B = B(U), 𝒦 = ker Ŵ mit Ŵ = W₀ diag(u), P = 𝒜B, l = dim P − b, F_x: U → F^r/B, ρ = rk F_{x₁}, D_R = ∩ ker F_i, N = ker F₁ (mod D_R), δ = dim Σ_{i≥2} F_i(N), q = l − ρ, h = Rang der alternierenden Augmentation H: ⊕_{i<j} U → (F^r/B)^d (Block (i,j): ξ ↦ (F_j ξ, −F_i ξ)), D^∨ = (𝒜𝒦)^⊥, G = 𝒜D^∨, j = dim G, Δ = j − dim D^∨, w = j − m, σ_w = j − (m − de + h), B_* = b + l − aj, R = (Ŵ*)^{−1}G durch Lösen von W₀ᵀφ = g/u. Alles wie in S1 §§ 3–4.3 und AG § 2.1. (übernommen (S1, AG); gerechnet)

**Kontrolle gegen einen bekannten Wert.** Für V1 ergibt die Rechnung b = 12, l = 21, j = 9, Δ = 0, B_* = 6, rk 𝓡 = 33, dim D_E = 9. Das sind dieselben Zahlen wie in `opus-gegenlesung-l4-ms4.md` Anhang A. (gerechnet; Vergleichswert übernommen (dort))

## 2. S1-Größen und (5)

**Geprüft je Fall.** S1 (5) als R^{⊕a} ⊆ row M (jede Form φ ∈ R, in Kanal i eingesetzt, liegt im Zeilenraum der r × (n·am)-Matrix M); rk M = am + l; 0 ≤ Δ ≤ σ_w; B_* ≥ 0; dim 𝒦 = b + m + e; dim 𝒜 = n; B ⊆ P ⊆ 𝒦. Zusätzlich die Folgerungen S1 (1) ρ ≥ d und ρ ≤ k ≤ ρ + (d−1)δ, (2) Sternbudget, (3), (4), (6), (7) im passenden Zweig, (10) wo s ≥ 2, (Q-out) wo s > 0, (DG) für jedes zulässige v und (K-DG) wo 0 ≤ Δ ≤ d − 1 und w < d − Δ. Alle hielten. (gerechnet)

**Wo die Folgerungen echt etwas prüfen.** Wegen e ≫ d sind (4), (6) und (12) bei allen Verfahren mit großem Spielraum erfüllt. Schärfer sind die Prüfungen mit kleinem Abstand: (K-DG) und (DG) in je 88 Fällen, (7) im Zweig j ≤ m + d − 1 ebenfalls in 88 Fällen, im Zweig j ≥ m + d (l ≥ ad) in 10 Fällen, (Q-out) in 16 Fällen mit s > 0 und (10) in 6 Fällen mit s ≥ 2 (alle mit n = 3). (gerechnet)

**Beispielprofile, Char. p** (n, p, m; e, b, l, ρ, s, δ, h, j, Δ, B_*): ⟨4,4,4⟩ V1 (17, 12, 21, 12, 0, 0, 35, 9, 0, 6); ⟨4,3,5⟩ V3 (12, 10, 17, 10, 0, 0, 30, 5, 0, 17); ⟨4,3,8⟩ V11 (17, 16, 25, 15, 1, 0, 43, 12, 0, 17); ⟨7,3,7⟩ V7 (41, 14, 48, 14, 0, 0, 206, 1, 0, 60); ⟨8,3,6⟩ V12 (47, 12, 53, 12, 0, 0, 252, 5, 1, 55). Die vollständige Liste steht in Anhang C. (gerechnet)

## 3. (KD)/(BLOCK)

**Geprüft.** Stab(G) ⊂ F^S (S = Träger von G) als Lösungsraum von L_G·diag(g)·c = 0 für eine Basis g von G; die Partition aus den Werten eines Zufallselements; 1_{I_ν} ∈ Stab(G) und dim Stab(G) = Zahl der Blöcke; G = ⊕ G_ν mit Σ j_ν = j; Σ(d_ν − 1) ≤ Δ; b_ν ≥ d_ν; die Mirandola–Zémor-Ungleichung j_ν ≥ d_ν + dim 1_{I_ν}D^∨ − 1. Bei Δ = 0 zusätzlich: D^∨ = ⊕(D^∨ ∩ F^{I_ν}), S′ = R ist an zwei unabhängigen Punkten derselbe Raum, und jede Form eines Blocks hat Rang 1 (Bemerkung in AG § 2.1.1). Alles hielt. In 42 der 98 Fälle ist j = 0. Dort ist (KD) leer. (gerechnet)

**Der Fall Δ = 1.** V12 in Orientierung ⟨8,3,6⟩, nur in Char. p (in Char. 2 ist dort Δ = 0, j = 4): dim D^∨ = 4, j = 5, drei Blöcke mit (d_ν, j_ν, dim 1_{I_ν}D^∨) = (2, 3, 2), (1, 1, 1), (1, 1, 1). Σ(d_ν − 1) = 1 = Δ, die Schranke ist hier scharf. Mirandola–Zémor im großen Block: 3 ≥ 2 + 2 − 1, ebenfalls scharf. (gerechnet)

## 4. (MS4)

**Geprüft bei Δ = 0 und n ≥ a.** Für drei zufällige konstante E mit dim E = a: a·m − dim D_E ≤ a·B_* mit D_E = R|_{E⊗Y}; die Spur-1-Zeilen A_t(p₀) ⊗ B_t(v) mit p₀v = 1 spannen (E⊗Y)*; die Schnittschranke dim span_t[A_t(p) ⊗ B_t(v)] mod D_E ≤ B_* an sechs Punkten p (generisch, (1,0,…,0), (0,1,0,…), (0,…,0,1), (1,1,0,…), (0,z)) für ein zufälliges v ∈ p^⊥ und alle Basisvektoren von p^⊥, außerdem die volle T*-Fassung (Zeilen L_t(p)|_E ⊗ B_t|_{p^⊥} modulo D_E ⊗ T*). Alles hielt in 73 Fällen. (gerechnet)

**Nicht anwendbar** in 25 Fällen. In 24 davon ist a > n, also dim E = a > dim X, und der Kernschritt dim V* > dim E* aus L2 § 2 ist nicht möglich. Hinzu kommt V12 ⟨8,3,6⟩ in Char. p wegen Δ = 1. Dort greift (MM). (hergeleitet)

**Abstand zur Schranke.** Bei V1 ist am − dim D_E = 3 bei aB_* = 18, an p = (1,0,0,0) ist der Schnittrang 2 ≤ 6. Die volle T*-Fassung erreicht am generischen Punkt genau B_* = 6, also Gleichheit. Das stimmt mit rk 𝓡 = am + l und R^{⊕a} ⊆ 𝓡 überein. (gerechnet)

## 5. (MM) und (M)

**Geprüft in allen 98 Fällen.** Für jeden Block: S′_ν ⊆ H_ν ⊗ F mit H_ν = {φ : φ(C_t) = 0 für t ∉ I_ν}; Gleichheit bei gewöhnlichen Blöcken; dim S_ord = j − Σ_{außergewöhnlich} b_ν; der konstante Annullator E_ν mit dim E_ν ≥ n − d_ν. Für c = 1, …, min(a, n): v = (v₀, …, v_{a−1}, 1) zufällig; c Punkte p_j = (1, z^{(j)}, −(v₀ + Σ v_i z_i^{(j)})) ∈ v^⊥, je für sich generisch; R an jedem p_j neu berechnet (transportierte Kopien); D = Σ_j R_j|_{E⊗Y}; geprüft wurden cm − dim D ≤ cB_*, B_* an allen p_j gleich, jeder Schnitt [A_t(p_j) ⊗ B_t(v)] mod D ≤ B_*, Erzeugung durch die Spur-1-Zeilen und die Kostenschranke (M). Alles hielt. (gerechnet)

**Der Fall mit außergewöhnlichem Block (V12 ⟨8,3,6⟩, Char. p, a = 2, m = 6, B_* = 55).** E_I hat Dimension 6 = n − d_I, die Schranke ist scharf. Ergebnisse:

| c | E | dim D | cm − dim D ≤ cB_* | (M)-Schranke | max. Schnittrang mod D |
|---|---|---|---|---|---|
| 1 | zufällig | 4 | 2 ≤ 55 | 5 | 2 |
| 1 | in E_I | 2 | 4 ≤ 55 | 2 (J = {I}) | 4 |
| 2 | zufällig | 5 | 7 ≤ 110 | 8 | 7 |
| 2 | in E_I | 2 | 10 ≤ 110 | 2 (J = {I}) | 10 |

Bei E ⊂ E_I ist (M) mit Gleichheit erfüllt: Der außergewöhnliche Block wird unsichtbar, übrig bleiben die beiden gewöhnlichen Blöcke der Dimension 1. Das ist genau der Mechanismus aus MD § 3. (gerechnet)

## 6. (Q), (SN) und (Z)

**(Q), Auswahl der η.** Nichttriviale H_η = {x : q_x B_η ∈ B} entstehen bei echten Verfahren kaum generisch: Meist ist ρ = b, also F_x für generisches x injektiv. Ich habe deshalb η so gezogen: (i) aus ker F_x für 1, 2, … zufällige x; (ii) aus ker F_{e_k} für Koordinatenrichtungen und aus ker F_{e_k} ∩ ker F_{e_l}; (iii) aus D_R, wo s > 0 (dann H_η = X); (iv) Einheitsvektoren η. Für jedes η ≠ 0 wurde H_η berechnet und dann dim 𝒜_H² B_η = C(dim H + 1, 2), 𝒜_H² B_η ⊆ P und (SN) geprüft, also die Injektivität von E_η, gleichbedeutend mit dim q_H B_η = dim H. Dazu kam (SN) für zufällige Paare und für Koordinatenrichtungen x in beiden Richtungen. Alles hielt. (gerechnet)

**Reichweite von (Q).** Bei n ≥ 4 gab es nichttriviale H_η (dim ≥ 2) in 16 von 37 Orientierungen (Char. p) und 18 von 37 (Char. 2), zusammen 151 solche η. Die größten Fälle: dim H = n = 5 bei V13 ⟨5,7,6⟩ über D_R (C(6,2) = 15 Quadriken, beide Körper); dim H = n = 4 bei V11 ⟨4,3,8⟩ (beide Körper) und bei V4 ⟨4,3,6⟩ nur in Char. 2 (s = 1), jeweils C(5,2) = 10. Damit ist die Quadrikeninjektivität auch in Charakteristik 2 auf vollem H = X nachgerechnet. Bei n = 3 kommen weitere Fälle mit dim H = 3 hinzu. (gerechnet)

**(Z).** Wegen δ = 0 überall nicht anwendbar (siehe oben). Variante mit x₁ = e_k, wo ker F_{e_k} ⊋ D_R: dim N′ ≥ dim N − (d − 1) hielt in allen 108 Einzelprüfungen (54 je Körper, je zwei Zufallshyperebenen D′). In 42 davon (alle mit n = 3) war N′ ≠ 0. Dort hielten auch dim H_η ≥ n − (δ′ − 1) und (Q) für zufällige η ∈ N′. Bei n ≥ 4 war N′ = 0 in U′, ein Test von H_η war dort nicht möglich. Die Kette aus SR § 4 (Verkürzung, C(dim H_η + 1, 2) ≤ dim P − dim N′ + 1) ist im Skript als `check_Z` angelegt. Sie kam mangels δ ≥ 1 nicht zur Anwendung. (gerechnet, offen)

## 7. Ein Fehler im Prüfskript, behoben

Im ersten Lauf meldete die (Z)-Variante Fehlschläge. Ursache: Bei dim N′ = 0 zog das Skript η = 0 und prüfte (Q) für den Nullvektor; dort ist H_η = X und 𝒜²B_η = 0. (Q) und (Z) sagen über η = 0 nichts. Nach der Korrektur (η = 0 wird übersprungen) hielten alle Prüfungen. Es war keine Verletzung eines Lemmas. Die Ausgabe des fehlerhaften Laufs habe ich durchgesehen: Andere Fehlschläge gab es nicht. (gerechnet)

## 8. Was offen bleibt

- (Z) und der Verkürzungsschritt aus SR § 4 sind an echten Verfahren nicht prüfbar, solange kein Verfahren mit δ ≥ 1 gefunden ist. Der Katalogsuchlauf (Anhang B: 957 Orientierungen mit n ≥ 4, p ≥ 3, r ≤ 160 in Char. p; 490 Dateien mit nicht ganzzahligen Koeffizienten oder anderem Format übersprungen; nach etwa 15 Minuten durch die Zeitgrenze beendet, also nicht vollständig) fand keins. (offen)
- (MM) mit Δ = 2 (zwei Zweierblöcke oder ein Dreierblock) kam nicht vor. Δ = 1 kam einmal vor. (offen)
- Die Rechnung am Zufallspunkt ersetzt den generischen Punkt nur mit hoher Wahrscheinlichkeit. Über GF(2²⁰) ist die Fehlerwahrscheinlichkeit größer als über GF(2³¹ − 1). Beide Punkte je Fall stimmten überein. (hergeleitet)
- Die Skripte sind nicht unabhängig gegengelesen. Die Übereinstimmung mit Anhang A der L4/MS4-Gegenlesung ist der einzige äußere Abgleich. (offen)

## Anhang A: Skripte

Python 3.13, numpy 2.5. Die Katalogdateien lagen nur im Arbeitsverzeichnis der Sitzung (`git clone --depth 1` von `solven-eu/matmulcatalog_schemes`, Commit `f484a112df6795ae20f479075ef1819ba624c990`); der Pfad `CAT` ist anzupassen. Aufruf: `python3 full.py p` (GF(2³¹ − 1), Saat 11) und `python3 full.py 2` (GF(2²⁰), Saat 11); `python3 summ.py p 2` erzeugt die Übersicht in Anhang C. Laufzeit je Körper etwa 4 Minuten. (gerechnet)

### `ff.py`

```python
# Finite-field linear algebra (prime field GF(P) and GF(2^k)), numpy-based.
import numpy as np

class PrimeField:
    def __init__(self, P=2147483647, seed=1):
        self.P = P; self.char = P; self.rng = np.random.default_rng(seed)
        self.name = f"GF({P})"
    def arr(self, a): return np.asarray(a, dtype=np.int64) % self.P
    def add(self, a, b): return (a + b) % self.P
    def sub(self, a, b): return (a - b) % self.P
    def neg(self, a): return (-a) % self.P
    def mul(self, a, b): return (a * b) % self.P
    def inv(self, a): return pow(int(a), self.P - 2, self.P)
    def rand(self, *shape): return self.rng.integers(1, self.P, size=shape, dtype=np.int64)
    def from_int(self, A): return np.asarray(A, dtype=np.int64) % self.P
    def dot(self, A, B):
        # exact matrix product mod P, via splitting into 16-bit halves
        A = np.asarray(A, dtype=np.int64); B = np.asarray(B, dtype=np.int64)
        Al, Ah = A & 0xFFFF, A >> 16
        res = np.zeros((A.shape[0], B.shape[1]), dtype=np.int64)
        for blk in range(0, A.shape[1], 1024):
            sl = slice(blk, blk + 1024)
            lo = (Al[:, sl] @ B[sl, :]) % self.P   # < 2^16*2^31*1024 = 2^57
            hi = (Ah[:, sl] @ B[sl, :]) % self.P
            res = (res + lo + (hi * 65536) % self.P) % self.P
        return res

class GF2k:
    # GF(2^k) via log/exp tables, k <= 22
    POLYS = {16: 0x1100B, 20: 0x100009, 18: 0x40009}
    def __init__(self, k=20, seed=1):
        self.k = k; self.q = 1 << k; self.char = 2; self.rng = np.random.default_rng(seed)
        self.name = f"GF(2^{k})"
        poly = self.POLYS[k]
        exp = np.zeros(2 * self.q, dtype=np.int64); log = np.zeros(self.q, dtype=np.int64)
        x = 1
        for i in range(self.q - 1):
            exp[i] = x; log[x] = i
            x <<= 1
            if x & self.q: x ^= poly
        assert x == 1, "polynomial not primitive"
        for i in range(self.q - 1, 2 * self.q): exp[i] = exp[i - (self.q - 1)]
        self.exp, self.log = exp, log
    def arr(self, a): return np.asarray(a, dtype=np.int64)
    def add(self, a, b): return np.bitwise_xor(a, b)
    sub = add
    def neg(self, a): return a
    def mul(self, a, b):
        a = np.asarray(a, dtype=np.int64); b = np.asarray(b, dtype=np.int64)
        r = self.exp[self.log[a] + self.log[b]]
        return np.where((a == 0) | (b == 0), 0, r)
    def inv(self, a):
        a = int(a); assert a != 0
        return int(self.exp[(self.q - 1 - self.log[a]) % (self.q - 1)])
    def rand(self, *shape): return self.rng.integers(1, self.q, size=shape, dtype=np.int64)
    def from_int(self, A): return np.asarray(A, dtype=np.int64) & 1   # Z -> GF(2) subfield
    def dot(self, A, B):
        A = np.asarray(A, dtype=np.int64); B = np.asarray(B, dtype=np.int64)
        res = np.zeros((A.shape[0], B.shape[1]), dtype=np.int64)
        for k in range(A.shape[1]):
            res ^= self.mul(A[:, k:k+1], B[k:k+1, :])
        return res

def rref(F, M):
    M = np.array(M, dtype=np.int64, copy=True)
    rows, cols = M.shape
    piv = []; r = 0
    for c in range(cols):
        if r >= rows: break
        nz = np.nonzero(M[r:, c])[0]
        if len(nz) == 0: continue
        p = r + nz[0]
        if p != r: M[[r, p]] = M[[p, r]]
        iv = F.inv(M[r, c]); M[r] = F.mul(M[r], iv)
        col = M[:, c].copy(); col[r] = 0
        nzr = np.nonzero(col)[0]
        if len(nzr):
            M[nzr] = F.sub(M[nzr], F.mul(col[nzr][:, None], M[r][None, :]))
        piv.append(c); r += 1
    return M[:r], piv

def rank(F, M):
    M = np.asarray(M)
    if M.size == 0: return 0
    return len(rref(F, M)[1])

def nullspace(F, M):
    """basis (as columns) of {x : M x = 0}"""
    M = np.asarray(M, dtype=np.int64)
    cols = M.shape[1]
    if M.shape[0] == 0: return np.eye(cols, dtype=np.int64)
    R, piv = rref(F, M)
    free = [c for c in range(cols) if c not in set(piv)]
    N = np.zeros((cols, len(free)), dtype=np.int64)
    for j, f in enumerate(free):
        N[f, j] = 1
        for i, pc in enumerate(piv):
            N[pc, j] = F.neg(R[i, f])
    return N

def colbasis(F, M):
    """basis of column space (as columns)"""
    M = np.asarray(M, dtype=np.int64)
    if M.shape[1] == 0: return M
    R, piv = rref(F, M.T)
    return R.T

def annihilator(F, M):
    """rows spanning {y : y^T M = 0} (left null space), as rows"""
    return nullspace(F, np.asarray(M).T).T

def intersect(F, A, B):
    """intersection of column spaces of A and B, returned as columns"""
    if A.shape[1] == 0 or B.shape[1] == 0: return np.zeros((A.shape[0], 0), dtype=np.int64)
    N = nullspace(F, np.hstack([A, F.neg(B)]))
    return colbasis(F, F.dot(A, N[:A.shape[1]]))

def in_span(F, A, v):
    return rank(F, np.hstack([A, v])) == rank(F, A)
```

### `decomp.py`

```python
# Decompositions in trace form: T = sum_t a_t (x) b_t (x) c_t with
#   sum_t a_t[i,j] b_t[j',k] c_t[k',i'] = [j=j'][k=k'][i=i']
# a_t: n x p, b_t: p x m, c_t: m x n.  Then AB = sum_t <a_t,A><b_t,B> c_t^T.
import json, itertools
import numpy as np

class Dec:
    def __init__(self, n, p, m, a, b, c, name=""):
        self.n, self.p, self.m = n, p, m
        self.a = np.asarray(a, dtype=np.int64).reshape(-1, n, p)
        self.b = np.asarray(b, dtype=np.int64).reshape(-1, p, m)
        self.c = np.asarray(c, dtype=np.int64).reshape(-1, m, n)
        self.r = self.a.shape[0]; self.name = name
    def brent_int(self):
        n, p, m = self.n, self.p, self.m
        T = np.einsum('tij,tjk,tkl->ijkl', self.a, self.b, self.c, optimize=True) if False else None
        # full 6-index check
        T = np.einsum('tab,tcd,tef->abcdef', self.a, self.b, self.c, optimize=True)
        ok = True
        for i, j, j2, k, k2, i2 in itertools.product(range(n), range(p), range(p), range(m), range(m), range(n)):
            want = 1 if (j == j2 and k == k2 and i == i2) else 0
            if T[i, j, j2, k, k2, i2] != want: return False
        return True
    def brent_mod(self, F):
        A = F.from_int(self.a); B = F.from_int(self.b); C = F.from_int(self.c)
        n, p, m = self.n, self.p, self.m
        T = F.dot(F.mul(A.reshape(self.r, -1)[:, :, None], B.reshape(self.r, -1)[:, None, :]).reshape(self.r, -1).T, C.reshape(self.r, -1))
        T = T.reshape(n, p, p, m, m, n)
        E = np.einsum('jJ,kK,iI->ijJkKI', np.eye(p, dtype=np.int64), np.eye(m, dtype=np.int64), np.eye(n, dtype=np.int64))
        return bool(np.all(T == F.from_int(E)))
    def cyc(self):   # <n,p,m> -> <p,m,n>
        return Dec(self.p, self.m, self.n, self.b, self.c, self.a, self.name)
    def tr(self):    # <n,p,m> -> <m,p,n>
        return Dec(self.m, self.p, self.n, self.b.transpose(0, 2, 1), self.a.transpose(0, 2, 1), self.c.transpose(0, 2, 1), self.name)
    def orientations(self):
        out = []; D = self
        for _ in range(3):
            out.append(D); out.append(D.tr()); D = D.cyc()
        seen = {}; res = []
        for D in out:
            key = (D.n, D.p, D.m)
            if key not in seen: seen[key] = 1; res.append(D)
        return res
    def drop_zero(self):
        keep = [t for t in range(self.r) if self.a[t].any() and self.b[t].any() and self.c[t].any()]
        return Dec(self.n, self.p, self.m, self.a[keep], self.b[keep], self.c[keep], self.name)

def load_catalog(path):
    d = json.load(open(path))
    n, p, m = d['n']; r = d['m']
    u = np.array([[int(x) for x in row] for row in d['u']]).reshape(r, n, p)
    v = np.array([[int(x) for x in row] for row in d['v']]).reshape(r, p, m)
    w = np.array([[int(x) for x in row] for row in d['w']])
    # try w as C (n x m, row major) -> c_t = C^T ; or as c directly (m x n)
    D1 = Dec(n, p, m, u, v, w.reshape(r, n, m).transpose(0, 2, 1), path.split('/')[-1])
    if D1.brent_int(): return D1
    D2 = Dec(n, p, m, u, v, w.reshape(r, m, n), path.split('/')[-1])
    if D2.brent_int(): return D2
    raise ValueError("Brent fails for " + path)

def strassen():
    # Strassen <2,2,2> in AB = sum <a,A><b,B> C_t form
    E = lambda i, j: np.eye(2, dtype=np.int64)[[i]].T @ np.eye(2, dtype=np.int64)[[j]]
    A = lambda i, j: E(i, j)
    prods = [
        (A(0,0)+A(1,1), A(0,0)+A(1,1), E(0,0)+E(1,1)),
        (A(1,0)+A(1,1), A(0,0), E(1,0)-E(1,1)),
        (A(0,0), A(0,1)-A(1,1), E(0,1)+E(1,1)),
        (A(1,1), A(1,0)-A(0,0), E(0,0)+E(1,0)),
        (A(0,0)+A(0,1), A(1,1), -E(0,0)+E(0,1)),
        (A(1,0)-A(0,0), A(0,0)+A(0,1), E(1,1)),
        (A(0,1)-A(1,1), A(1,0)+A(1,1), E(0,0)),
    ]
    a = [x for x, _, _ in prods]; b = [y for _, y, _ in prods]; c = [z.T for _, _, z in prods]
    return Dec(2, 2, 2, a, b, c, "strassen")

def kron(D1, D2, name):
    a = [np.kron(x, y) for x in D1.a for y in D2.a]
    b = [np.kron(x, y) for x in D1.b for y in D2.b]
    c = [np.kron(x, y) for x in D1.c for y in D2.c]
    return Dec(D1.n * D2.n, D1.p * D2.p, D1.m * D2.m, a, b, c, name)

def split(D, t, which, delta):
    """split product t into two: factor 'which' in {a,b,c} = (f - delta) + delta"""
    a, b, c = list(D.a), list(D.b), list(D.c)
    f = {'a': a, 'b': b, 'c': c}[which]
    orig = f[t].copy(); f[t] = orig - delta
    a.append(D.a[t].copy()); b.append(D.b[t].copy()); c.append(D.c[t].copy())
    {'a': a, 'b': b, 'c': c}[which][-1] = delta
    return Dec(D.n, D.p, D.m, a, b, c, D.name + f"+split{which}{t}")
```

### `s1.py`

```python
# S1 normal form quantities and lemma checks at a random ("generic") point.
import numpy as np
from math import comb
from ff import rref, rank, nullspace, colbasis, annihilator, intersect, in_span

class Point:
    """S1 normal form of decomposition D (format <n,p,m>, p>=3) at inner row P0=(1,z)."""
    def __init__(self, F, D, z=None, x0=None):
        self.F, self.D = F, D
        n, p, m, r = D.n, D.p, D.m, D.r
        a = p - 1; d = n - 1
        self.n, self.p, self.m, self.r, self.a, self.d = n, p, m, r, a, d
        self.e = r - (n + p) * m
        if z is None: z = F.rand(a)
        self.z = z
        P0 = np.concatenate([[1], z]).astype(np.int64)
        self.P0 = P0
        Aa = F.from_int(D.a); Bb = F.from_int(D.b); Cc = F.from_int(D.c)
        self.Aa, self.Bb, self.Cc = Aa, Bb, Cc
        # A_x = (alpha_t(x P0))_t : Amat[t,i] = sum_j a_t[i,j] P0[j]
        self.Amat = F.dot(Aa.reshape(r * n, p), P0[:, None]).reshape(r, n)
        # inner columns v_i = e_i - z_i e_0 (i=1..a)
        V = np.zeros((p, a), dtype=np.int64)
        for i in range(a):
            V[i + 1, i] = 1; V[0, i] = F.neg(z[i])
        self.V = V
        # B_eta, eta=(y_1..y_a): Bmat[t,(i,k)] = beta_t(v_i e_k^T) = sum_j b_t[j,k] V[j,i]
        Bm = np.zeros((r, a, m), dtype=np.int64)
        for t in range(r):
            Bm[t] = F.dot(V.T, Bb[t])
        self.Bmat = Bm.reshape(r, a * m)
        # W0 : K^r -> X(x)Y, column t = C_t = c_t^T flattened (n*m)
        self.W0 = np.stack([Cc[t].T.reshape(-1) for t in range(r)], axis=1)
        # x0 with u = A_{x0} nowhere zero
        while True:
            if x0 is None: x0c = F.rand(n)
            else: x0c = x0
            u = F.dot(self.Amat, x0c[:, None])[:, 0]
            if np.all(u != 0): break
            x0 = None
        self.x0, self.u = x0c, u
        uinv = np.array([F.inv(x) for x in u], dtype=np.int64)
        self.uinv = uinv
        self.Q = F.mul(self.Amat, uinv[:, None])            # q_x = A_x / u  (r x n)
        self.compute()

    def qx(self, x):
        return self.F.dot(self.Q, np.asarray(x)[:, None])[:, 0]

    def compute(self):
        F = self.F; r, n, m, a, d = self.r, self.n, self.m, self.a, self.d
        Q, Bmat = self.Q, self.Bmat
        self.dimA = rank(F, Q)
        self.b = rank(F, Bmat)
        self.Bbasis = colbasis(F, Bmat)
        self.Lb = annihilator(F, self.Bbasis)               # rows kill B
        # K = ker What, What = W0 diag(u):  K = u^{-1} ker W0
        K0 = nullspace(F, self.W0)
        self.K = F.mul(K0, self.uinv[:, None])
        self.dimK = self.K.shape[1]
        # P = A B, M : X(x)U -> F^r
        cols = [F.mul(Q[:, k:k+1], Bmat) for k in range(n)]
        self.Mmat = np.hstack(cols)                          # r x (n*a*m), column (k,(i,c))
        self.dimP = rank(F, self.Mmat)
        self.Pbasis = colbasis(F, self.Mmat)
        self.l = self.dimP - self.b
        # basis x0, x1 (random), x2..xd random
        X = [self.x0] + [F.rand(n) for _ in range(d)]
        self.X = np.stack(X, axis=1)
        assert rank(F, self.X) == n
        self.Fi = [None] + [F.dot(self.Lb, F.mul(self.qx(self.X[:, i])[:, None], Bmat)) for i in range(1, n)]
        self.rho = rank(F, self.Fi[1])
        # D_R
        stack = np.vstack(self.Fi[1:])
        self.DR = nullspace(F, stack)
        self.s = self.DR.shape[1]
        self.k = self.b - self.s
        self.kerF1 = nullspace(F, self.Fi[1])                 # in U, contains D_R
        dimN = self.kerF1.shape[1] - self.s
        self.dimN = dimN
        if d >= 2:
            imgs = np.hstack([F.dot(self.Fi[i], self.kerF1) for i in range(2, n)])
            self.Dsum = colbasis(F, imgs)
            self.delta = self.Dsum.shape[1]
        else:
            self.Dsum = np.zeros((self.Lb.shape[0], 0), dtype=np.int64); self.delta = 0
        self.qq = self.l - self.rho
        # alternating augmentation H : (+)_{i<j} U -> (F^r/B)^d
        R0 = self.Lb.shape[0]; am = a * m
        pairs = [(i, j) for i in range(1, n) for j in range(i + 1, n)]
        if pairs:
            H = np.zeros((d * R0, len(pairs) * am), dtype=np.int64)
            for c, (i, j) in enumerate(pairs):
                H[(i-1)*R0:i*R0, c*am:(c+1)*am] = self.Fi[j]
                H[(j-1)*R0:j*R0, c*am:(c+1)*am] = F.neg(self.Fi[i])
            self.h = rank(F, H)
        else:
            self.h = 0
        # D^vee = (A K)^perp, G = A D^vee
        AK = np.hstack([F.mul(Q[:, k:k+1], self.K) for k in range(n)])
        self.dimAK = rank(F, AK)
        self.Dv = nullspace(F, AK.T)                         # columns y with y^T (AK) = 0
        self.dimDv = self.Dv.shape[1]
        G = np.hstack([F.mul(Q[:, k:k+1], self.Dv) for k in range(n)]) if self.dimDv else self.Dv
        self.G = colbasis(F, G)
        self.j = self.G.shape[1]
        self.Delta = self.j - self.dimDv
        self.w = self.j - self.m
        self.sigma_w = self.j - (m - d * self.e + self.h)
        self.Bstar = self.b + self.l - a * self.j
        # R = (What^*)^{-1} G : What^* phi = u * (W0^T phi) ; solve W0^T phi = G / u
        self.R = self.solve_R(self.G)

    def solve_R(self, G):
        F = self.F
        rhs = F.mul(G, self.uinv[:, None])
        Wt = self.W0.T                                       # r x nm
        sol = []
        for c in range(rhs.shape[1]):
            aug = np.hstack([Wt, rhs[:, c:c+1]])
            Rr, piv = rref(F, aug)
            assert Wt.shape[1] not in piv, "G not in im What^*"
            phi = np.zeros(Wt.shape[1], dtype=np.int64)
            for i, pc in enumerate(piv): phi[pc] = Rr[i, -1]
            sol.append(phi)
        return np.stack(sol, axis=1) if sol else np.zeros((Wt.shape[1], 0), dtype=np.int64)

    def forms_XU(self, Rcols):
        """R^{(+)a}: each phi (n x m) and channel i gives a form on X(x)U (index (k,(i,c)))"""
        n, m, a = self.n, self.m, self.a
        out = []
        for c in range(Rcols.shape[1]):
            phi = Rcols[:, c].reshape(n, m)
            for i in range(a):
                f = np.zeros((n, a, m), dtype=np.int64); f[:, i, :] = phi
                out.append(f.reshape(-1))
        return np.stack(out, axis=1) if out else np.zeros((n * a * m, 0), dtype=np.int64)

    def profile(self):
        return dict(n=self.n, p=self.p, m=self.m, r=self.r, e=self.e, b=self.b, l=self.l,
                    rho=self.rho, s=self.s, k=self.k, delta=self.delta, q=self.qq, h=self.h,
                    dimDv=self.dimDv, j=self.j, Delta=self.Delta, w=self.w, sigma_w=self.sigma_w,
                    Bstar=self.Bstar, dimA=self.dimA, dimK=self.dimK)
```

### `checks.py`

```python
import numpy as np
from math import comb
from ff import rref, rank, nullspace, colbasis, annihilator, intersect, in_span
from s1 import Point

def same_space(F, A, B):
    ra, rb = rank(F, A), rank(F, B)
    return ra == rb == rank(F, np.hstack([A, B]))

# ---------------------------------------------------------------- 1. S1
def check_S1(Pt):
    F = Pt.F; out = []
    n, m, a, d, e = Pt.n, Pt.m, Pt.a, Pt.d, Pt.e
    forms = Pt.forms_XU(Pt.R)
    rM = rank(F, Pt.Mmat.T)
    incl = (rank(F, np.hstack([Pt.Mmat.T, forms])) == rM) if forms.shape[1] else True
    out.append(("S1(5) R^a in row M", incl, f"rank rowM={rM}, |R|={Pt.j}"))
    out.append(("dim rowM = am+l", rM == a * m + Pt.l, f"{rM} vs {a*m}+{Pt.l}"))
    out.append(("0<=Delta<=sigma_w", 0 <= Pt.Delta <= Pt.sigma_w, f"Delta={Pt.Delta}, sigma_w={Pt.sigma_w}"))
    out.append(("B_*>=0", Pt.Bstar >= 0, f"B_*={Pt.Bstar}"))
    out.append(("dimK=b+m+e", Pt.dimK == Pt.b + m + e and Pt.b == a * m, f"dimK={Pt.dimK}, b={Pt.b}"))
    out.append(("dim A = n", Pt.dimA == n, f"{Pt.dimA}"))
    # P subset K, B subset P
    PK = rank(F, np.hstack([Pt.K, Pt.Pbasis])) == Pt.dimK
    out.append(("B<P<K", PK and rank(F, np.hstack([Pt.Pbasis, Pt.Bbasis])) == Pt.dimP, ""))
    # S1 (1),(2),(3),(4),(6)
    out.append(("(1) rho>=d", Pt.rho >= d, f"rho={Pt.rho}"))
    out.append(("(1) rho<=k<=rho+(d-1)delta", Pt.rho <= Pt.k <= Pt.rho + (d - 1) * Pt.delta,
                f"k={Pt.k}, rho={Pt.rho}, delta={Pt.delta}"))
    out.append(("(2) star", 2 * Pt.h >= 2 * (d - 1) * Pt.rho + 2 * Pt.delta + (d - 2) * Pt.qq,
                f"h={Pt.h}"))
    out.append(("(3) dim AK <= b+n(m+e)-h", Pt.dimAK <= Pt.b + n * (m + e) - Pt.h, f"{Pt.dimAK}"))
    out.append(("(4) j>=dimDv>=m-de+h", Pt.j >= Pt.dimDv >= m - d * e + Pt.h, ""))
    out.append(("(6) ade>=ah-l", a * d * e >= a * Pt.h - Pt.l, ""))
    if Pt.j <= m + d - 1:
        out.append(("(7) j+B*>=m+d+a-1", Pt.j + Pt.Bstar >= m + d + a - 1, f"j={Pt.j}"))
    else:
        out.append(("(7) branch j>=m+d: l>=ad", Pt.l >= a * d, f"l={Pt.l}"))
    if Pt.s >= 2:
        out.append(("(10) s>=2 => k>=2d-1", Pt.k >= 2 * d - 1, f"s={Pt.s}, k={Pt.k}"))
    if Pt.s > 0:
        out.append(("(Q-out) s>0 => k+l>=d(d+3)/2", Pt.k + Pt.l >= d * (d + 3) // 2, ""))
    # (DG) for all admissible v
    w = Pt.w
    for v in range(1, m + 1):
        if w + v >= 0 and v * (w + v) <= d:
            out.append((f"(DG) v={v}", Pt.l >= d + (a - v) * (w + v), f"l={Pt.l}, w={w}"))
    # (K-DG)
    if 0 <= Pt.Delta <= d - 1 and w < d - Pt.Delta:
        out.append(("(K-DG)", Pt.l >= min(a * (d - Pt.Delta), d - Pt.Delta + (a - 1) * Pt.j), ""))
    return out

# ---------------------------------------------------------------- 2. KD/BLOCK
def blocks(Pt):
    F = Pt.F; G = Pt.G; r = Pt.r
    S = [t for t in range(r) if np.any(G[t] != 0)]
    if Pt.j == 0: return S, [], None
    Lg = annihilator(F, G)                                   # rows kill G
    Ssz = len(S)
    eqs = []
    for c in range(G.shape[1]):
        g = G[S, c]
        eqs.append(F.mul(Lg[:, S], g[None, :]))              # Lg diag(g) c_S = 0
    Stab = nullspace(F, np.vstack(eqs))                      # basis of Stab(G) in F^S
    coef = F.rand(Stab.shape[1])
    cgen = F.dot(Stab, coef[:, None])[:, 0]
    classes = {}
    for idx, t in enumerate(S):
        classes.setdefault(int(cgen[idx]), []).append(t)
    I = list(classes.values())
    return S, I, Stab

def check_KD(Pt, Pt2=None):
    F = Pt.F; out = []; info = {}
    S, I, Stab = blocks(Pt)
    if Pt.j == 0:
        out.append(("KD: j=0", True, "no blocks")); return out, info
    # each 1_I in Stab
    okstab = True
    for Iv in I:
        ind = np.array([1 if t in Iv else 0 for t in S], dtype=np.int64)
        if not in_span(F, Stab, ind[:, None]): okstab = False
    out.append(("BLOCK: 1_I in Stab(G), dim Stab = #blocks", okstab and Stab.shape[1] == len(I),
                f"#blocks={len(I)}, dimStab={Stab.shape[1]}"))
    js, ds, Dvs = [], [], []
    for Iv in I:
        mask = np.zeros((Pt.r, 1), dtype=np.int64); mask[Iv] = 1
        Gv = colbasis(F, F.mul(Pt.G, mask)); js.append(Gv.shape[1])
        ds.append(rank(F, Pt.Q[Iv]))
        Dvs.append(rank(F, F.mul(Pt.Dv, mask)))
    out.append(("BLOCK: G = (+) G_nu (sum j_nu = j)", sum(js) == Pt.j, f"j_nu={js}"))
    sumd = sum(x - 1 for x in ds)
    out.append(("BLOCK: sum(d_nu-1) <= Delta", sumd <= Pt.Delta, f"d_nu={ds}, Delta={Pt.Delta}"))
    out.append(("BLOCK: b_nu >= d_nu", all(jj >= dd for jj, dd in zip(js, ds)), ""))
    out.append(("BLOCK: MZ j_nu >= d_nu+dim D_nu-1",
                all(jj >= dd + dv - 1 for jj, dd, dv in zip(js, ds, Dvs)), f"dimD_nu={Dvs}"))
    info.update(I=I, js=js, ds=ds)
    # KD remark: at Delta=0 each block of R consists of rank-one forms
    if Pt.Delta == 0:
        r1 = True; mx = 0
        for Iv in I:
            mask = np.zeros((Pt.r, 1), dtype=np.int64); mask[Iv] = 1
            Gv = colbasis(F, F.mul(Pt.G, mask)); Rv = Pt.solve_R(Gv)
            for _ in range(2):
                phi = F.dot(Rv, F.rand(Rv.shape[1])[:, None])[:, 0].reshape(Pt.n, Pt.m)
                rk = rank(F, phi); mx = max(mx, rk)
                if rk != 1: r1 = False
        out.append(("KD: Delta=0 block forms have rank one", r1, f"max rank={mx}"))
    if Pt.Delta == 0:
        # D^vee splits along blocks; G = D^vee
        split_ok = sum(Dvs) == Pt.dimDv
        out.append(("KD: Delta=0 => D^vee = (+) D^vee cap F^I", split_ok, ""))
        if Pt2 is not None:
            out.append(("KD: S' constant at two independent points", same_space(F, Pt.R, Pt2.R),
                        f"dim={Pt.R.shape[1]}, {Pt2.R.shape[1]}"))
    return out, info

# ---------------------------------------------------------------- 3. MS4
def rows_cut(Pt, p, v, E):
    """rows [A_t(p) (x) B_t(v)] in (E (x) Y)^*, A_t(p)=alpha_t(. p)|_E, B_t(v)(y)=beta_t(v y^T)"""
    F = Pt.F; r, n, m = Pt.r, Pt.n, Pt.m
    Lp = F.dot(Pt.Aa.reshape(r * n, Pt.p), np.asarray(p)[:, None]).reshape(r, n)   # alpha_t(x p) coeff in x
    AtE = F.dot(Lp, E)                                                         # r x c
    Bv = np.stack([F.dot(np.asarray(v)[None, :], Pt.Bb[t])[0] for t in range(r)])  # r x m
    rows = F.mul(AtE[:, :, None], Bv[:, None, :]).reshape(r, -1)
    return rows                                                                # r x (c*m)

def restrict(Pt, Rcols, E):
    F = Pt.F; out = []
    for c in range(Rcols.shape[1]):
        phi = Rcols[:, c].reshape(Pt.n, Pt.m)
        out.append(F.dot(E.T, phi).reshape(-1))
    return np.stack(out, axis=1) if out else np.zeros((E.shape[1] * Pt.m, 0), dtype=np.int64)

def quot_rank(F, rows, Dsp):
    """dim span(rows) mod span(Dsp columns); rows given as matrix whose rows are vectors"""
    base = rank(F, Dsp) if Dsp.shape[1] else 0
    return rank(F, np.hstack([Dsp, rows.T])) - base

def check_MS4(Pt, Pt2):
    F = Pt.F; out = []
    a, m, n, p = Pt.a, Pt.m, Pt.n, Pt.p
    if Pt.Delta != 0:
        return [("MS4", None, "not applicable: Delta>0")]
    if n < a:
        return [("MS4", None, f"not applicable: dim E = a = {a} > n = {n}")]
    const = same_space(F, Pt.R, Pt2.R)
    if not const:
        return [("MS4 (S' not constant)", False, "")]
    for trial in range(3):
        E = F.rand(n, a)
        DE = colbasis(F, restrict(Pt, Pt.R, E))
        dimDE = DE.shape[1]
        out.append((f"MS4 trial{trial}: am - dim D_E <= a B_*", a * m - dimDE <= a * Pt.Bstar,
                    f"am={a*m}, dimD_E={dimDE}, aB*={a*Pt.Bstar}"))
        # generation: p0 v = 1
        v = F.rand(p); p0 = np.zeros(p, dtype=np.int64)
        # p0 with p0.v = 1: p0 = e_0 / v_0
        p0[0] = F.inv(v[0])
        rows = rows_cut(Pt, p0, v, E)
        out.append((f"MS4 trial{trial}: trace-1 rows span (E(x)Y)^*", rank(F, rows) == a * m, ""))
        # cuts at generic and special points
        specials = []
        specials.append(("generic", np.concatenate([[1], F.rand(p - 1)])))
        specials.append(("p=(1,0,..,0)", np.eye(p, dtype=np.int64)[0]))
        specials.append(("p=(0,1,0,..)", np.eye(p, dtype=np.int64)[1]))
        specials.append(("p=(0,..,0,1)", np.eye(p, dtype=np.int64)[p - 1]))
        pp = np.zeros(p, dtype=np.int64); pp[0] = 1; pp[1] = 1
        specials.append(("p=(1,1,0,..)", pp))
        specials.append(("p=(0,z,..)", np.concatenate([[0], F.rand(p - 1)])))
        for nm_, pv in specials:
            T = nullspace(F, pv[None, :])                     # basis of p^perp (p x a)
            worst = 0
            vs = [F.dot(T, F.rand(a)[:, None])[:, 0]] + [T[:, i] for i in range(T.shape[1])]
            for vv in vs:
                rk = quot_rank(F, rows_cut(Pt, pv, vv, E), DE)
                worst = max(worst, rk)
            # full T^* version: rows L_t(p)|_E (x) B_t|_T mod D_E (x) T^*
            full = np.hstack([rows_cut(Pt, pv, T[:, i], E) for i in range(T.shape[1])])
            DT = []
            for i in range(T.shape[1]):
                Z = np.zeros((DE.shape[0] * T.shape[1], DE.shape[1]), dtype=np.int64)
                # layout of full: blocks by i, each block (c*m)
                Z[i * DE.shape[0]:(i + 1) * DE.shape[0]] = DE
                DT.append(Z)
            DT = np.hstack(DT) if DE.shape[1] else np.zeros((DE.shape[0] * T.shape[1], 0), dtype=np.int64)
            rkfull = quot_rank(F, full, DT)
            out.append((f"MS4 trial{trial}: cut {nm_}", worst <= Pt.Bstar and rkfull <= Pt.Bstar,
                        f"max_v={worst}, fullT*={rkfull}, B*={Pt.Bstar}"))
        if trial == 0:
            out[-1] = out[-1]  # keep
    return out

# ---------------------------------------------------------------- 4. MM / M
def H_nu(Pt, Iv):
    """H_nu = {phi : phi(C_t) = 0 for t notin I_nu}  (over K)"""
    F = Pt.F
    rest = [t for t in range(Pt.r) if t not in set(Iv)]
    if not rest: return np.eye(Pt.n * Pt.m, dtype=np.int64)
    return nullspace(F, Pt.W0[:, rest].T)

def check_MM(Pt, info, maxc=None):
    F = Pt.F; out = []
    a, m, n, p = Pt.a, Pt.m, Pt.n, Pt.p
    I, js, ds = info.get('I', []), info.get('js', []), info.get('ds', [])
    # E_nu and S'_nu in H_nu
    exc = [i for i, dd in enumerate(ds) if dd > 1]
    ok_sub, ok_eq, ok_E = True, True, True; Edims = []
    Enus = {}
    for idx, Iv in enumerate(I):
        Hn = H_nu(Pt, Iv)
        mask = np.zeros((Pt.r, 1), dtype=np.int64); mask[Iv] = 1
        Gv = colbasis(F, F.mul(Pt.G, mask))
        Sv = Pt.solve_R(Gv)
        if Hn.shape[1] == 0 or rank(F, np.hstack([Hn, Sv])) != rank(F, Hn): ok_sub = False
        if ds[idx] == 1 and rank(F, Hn) != Sv.shape[1]: ok_eq = False
        # E_nu = {x : x^T phi = 0 for all phi in H_nu}
        rowsE = np.vstack([Hn[:, c].reshape(n, m).T for c in range(Hn.shape[1])]) if Hn.shape[1] else np.zeros((0, n), dtype=np.int64)
        En = nullspace(F, rowsE)
        Enus[idx] = En
        Edims.append(En.shape[1])
        if En.shape[1] < n - ds[idx]: ok_E = False
    out.append(("MM: S'_nu in H_nu (x) F", ok_sub, ""))
    out.append(("MM: S'_nu = H_nu for ordinary blocks", ok_eq, ""))
    out.append(("MM: dim E_nu >= n - d_nu", ok_E, f"exceptional blocks: {[(ds[i], js[i], Edims[i]) for i in exc]}"))
    ordsum = sum(js[i] for i in range(len(I)) if ds[i] == 1)
    out.append(("MM: dim S_ord = j - sum_exc b_nu", ordsum == Pt.j - sum(js[i] for i in exc), ""))
    # (MM) with c cuts: v=(v_0..v_{a-1},1), p_j=(1, z^{(j)}, -(v0+sum v_i z_i))
    cmax = min(a, n) if maxc is None else maxc
    for c in range(1, cmax + 1):
        for mode in ["random E"] + (["E in E_nu"] if exc else []):
            v = np.concatenate([F.rand(p - 1), [1]])
            if mode == "random E":
                E = F.rand(n, c)
            else:
                big = max(exc, key=lambda i: js[i])
                En = Enus[big]
                if En.shape[1] < c: continue
                E = F.dot(En, F.rand(En.shape[1], c))
            pts = []
            for jj in range(c):
                zz = F.rand(p - 2)
                last = F.neg(F.add(v[0], F.dot(zz[None, :], v[1:p-1][:, None])[0, 0])) if p > 2 else F.neg(v[0])
                pj = np.concatenate([[1], zz, [last]]).astype(np.int64)
                pts.append(pj)
            Ps = [Point(F, Pt.D, z=pj[1:]) for pj in pts]
            Bst = [P_.Bstar for P_ in Ps]
            Dsp = colbasis(F, np.hstack([restrict(Pt, P_.R, E) for P_ in Ps]))
            dimD = Dsp.shape[1]
            ok = c * m - dimD <= c * Pt.Bstar and len(set(Bst + [Pt.Bstar])) == 1
            # each cut bound mod D
            cut_ok = True; worst = 0
            for pj in pts:
                for _ in range(2):
                    T = nullspace(F, pj[None, :])
                    vv = v  # v in p_j^perp
                    rk = quot_rank(F, rows_cut(Pt, pj, vv, E), Dsp); worst = max(worst, rk)
                    if rk > Pt.Bstar: cut_ok = False
            # generation by trace-1 row p0 v = 1
            p0 = np.zeros(p, dtype=np.int64); p0[-1] = 1           # v_last = 1
            gen = rank(F, rows_cut(Pt, p0, v, E)) == c * m
            # (M) cost bound with J = exceptional blocks whose H_nu vanish on E(x)Y
            J = []
            for i in exc:
                Hn = H_nu(Pt, I[i])
                if Hn.shape[1] == 0 or not np.any(restrict(Pt, Hn, E)): J.append(i)
            bound = Pt.j - sum(js[i] for i in exc) + c * sum(js[i] for i in exc if i not in J)
            out.append((f"MM c={c} ({mode}): cm-dimD<=cB*, cuts<=B*, gen, (M)",
                        ok and cut_ok and gen and dimD <= bound,
                        f"cm={c*m}, dimD={dimD}, cB*={c*Pt.Bstar}, maxcut={worst}, gen={gen}, (M) bound={bound}, J={J}, B*s={Bst}"))
    return out

# ---------------------------------------------------------------- 5. (Q), (SN)
def H_of(Pt, eta):
    F = Pt.F
    Beta = F.dot(Pt.Bmat, eta[:, None])[:, 0]
    Mx = F.dot(Pt.Lb, F.mul(Pt.Q, Beta[:, None]))           # x -> Lb (q_x o B_eta)
    return nullspace(F, Mx), Beta

def check_Q_eta(Pt, eta, label):
    F = Pt.F
    H, Beta = H_of(Pt, eta)
    h = H.shape[1]
    qH = F.dot(Pt.Q, H)                                      # r x h
    prods = [F.mul(F.mul(qH[:, i], qH[:, j]), Beta) for i in range(h) for j in range(i, h)]
    dimQ = rank(F, np.stack(prods, axis=1)) if prods else 0
    # SN: E_eta injective <=> q_h o B_eta independent
    lin = rank(F, F.mul(qH, Beta[:, None]))
    # A_H^2 B_eta subset P
    inP = rank(F, np.hstack([Pt.Pbasis, np.stack(prods, axis=1)])) == Pt.dimP if prods else True
    return h, dimQ, lin, inP

def check_Q(Pt, rng_tries=4, extra_etas=()):
    F = Pt.F; out = []; n = Pt.n
    cases = list(extra_etas)
    # eta in ker F_x for 1..t random x (incl. generic intersections)
    for t in range(1, n):
        xs = [F.rand(n) for _ in range(t)]
        Ms = [F.dot(Pt.Lb, F.mul(Pt.qx(x)[:, None], Pt.Bmat)) for x in xs]
        Ker = nullspace(F, np.vstack(Ms))
        if Ker.shape[1] == 0: break
        for _ in range(2):
            cases.append((f"ker of {t} random F_x", F.dot(Ker, F.rand(Ker.shape[1])[:, None])[:, 0]))
    # special x: coordinate vectors
    for k in range(n):
        x = np.eye(n, dtype=np.int64)[k]
        Mk = F.dot(Pt.Lb, F.mul(Pt.qx(x)[:, None], Pt.Bmat))
        Ker = nullspace(F, Mk)
        if Ker.shape[1]:
            cases.append((f"ker F_e{k}", F.dot(Ker, F.rand(Ker.shape[1])[:, None])[:, 0]))
        # intersections of coordinate kernels
    for k1 in range(n):
        for k2 in range(k1 + 1, n):
            Ms = [F.dot(Pt.Lb, F.mul(Pt.qx(np.eye(n, dtype=np.int64)[k])[:, None], Pt.Bmat)) for k in (k1, k2)]
            Ker = nullspace(F, np.vstack(Ms))
            if Ker.shape[1]:
                cases.append((f"ker F_e{k1} cap F_e{k2}", F.dot(Ker, F.rand(Ker.shape[1])[:, None])[:, 0]))
    if Pt.s > 0:
        cases.append(("D_R", F.dot(Pt.DR, F.rand(Pt.s)[:, None])[:, 0]))
    # unit basis vectors eta (special, not generic)
    for c in range(min(3, Pt.Bmat.shape[1])):
        e_ = np.zeros(Pt.Bmat.shape[1], dtype=np.int64); e_[c] = 1
        cases.append((f"eta=unit{c}", e_))
    res = []; allok = True; snok = True; maxh = 0; nontriv = 0
    for label, eta in cases:
        if not np.any(eta): continue
        h, dimQ, lin, inP = check_Q_eta(Pt, eta, label)
        ok = (dimQ == comb(h + 1, 2)) and inP
        if h >= 2: nontriv += 1
        maxh = max(maxh, h)
        if not ok: allok = False; res.append((label, h, dimQ, inP))
        if lin != h: snok = False; res.append(("SN " + label, h, lin))
    out.append(("(Q) dim A_H^2 B_eta = C(dim H+1,2), in P", allok, f"cases={len(cases)}, nontrivial(dimH>=2)={nontriv}, max dimH={maxh}, fails={res[:3]}"))
    out.append(("(SN) E_eta injective", snok, ""))
    # SN random pairs and coordinate pairs
    ok = True
    for _ in range(5):
        eta = F.rand(Pt.Bmat.shape[1])
        Beta = F.dot(Pt.Bmat, eta[:, None])[:, 0]
        if rank(F, F.mul(Pt.Q, Beta[:, None])) != n: ok = False
        x = F.rand(n)
        if rank(F, F.mul(Pt.qx(x)[:, None], Pt.Bmat)) != Pt.Bmat.shape[1]: ok = False
    for k in range(n):
        x = np.eye(n, dtype=np.int64)[k]
        if rank(F, F.mul(Pt.qx(x)[:, None], Pt.Bmat)) != Pt.Bmat.shape[1]: ok = False
    out.append(("(SN) x->A_xB_eta and eta->A_xB_eta injective (random & coordinate x)", ok, ""))
    return out

# ---------------------------------------------------------------- 6. (Z)
def check_Z(Pt, trials=3):
    F = Pt.F; out = []
    d, n = Pt.d, Pt.n
    if Pt.delta == 0:
        return [("(Z)", None, f"not applicable: delta=0 (N={Pt.dimN})")]
    for tr in range(trials):
        Dsum = Pt.Dsum
        # random hyperplane D' in D
        Dp = F.dot(Dsum, F.rand(Dsum.shape[1], Dsum.shape[1] - 1)) if Dsum.shape[1] > 1 else np.zeros((Dsum.shape[0], 0), dtype=np.int64)
        AnnDp = annihilator(F, Dp) if Dp.shape[1] else np.eye(Dsum.shape[0], dtype=np.int64)
        # N' = {eta in ker F1 : F_i eta in D' for i>=2}
        K1 = Pt.kerF1
        conds = [F.dot(AnnDp, F.dot(Pt.Fi[i], K1)) for i in range(2, n)]
        C = nullspace(F, np.vstack(conds))
        Np = F.dot(K1, C)
        dimNpU = rank(F, Np)
        dimNp = dimNpU - Pt.s                                  # in U' (N' contains D_R)
        okZ = dimNp >= Pt.dimN - (d - 1)
        # H_eta for random eta in N'
        hmin = 10**9
        for _ in range(3):
            eta = F.dot(Np, F.rand(Np.shape[1])[:, None])[:, 0]
            H, _ = H_of(Pt, eta); hmin = min(hmin, H.shape[1])
        okH = hmin >= d + 2 - Pt.delta
        # shortening (section 4): choose dimNpU-1 coordinates independent on B(N'), eta vanishing there
        BN = F.dot(Pt.Bmat, Np)                                 # r x .
        BN = colbasis(F, BN)
        _, piv = rref(F, BN.T)                                  # pivot coordinates
        coords = piv[:BN.shape[1] - 1]
        sub = BN[coords]
        cvec = nullspace(F, sub)
        etaB = F.dot(BN, cvec[:, :1])[:, 0]
        # recover eta in U
        sol = nullspace(F, np.hstack([Pt.Bmat, etaB[:, None]]))
        eta = None
        for c in range(sol.shape[1]):
            if sol[-1, c] != 0:
                sc = F.inv(F.neg(sol[-1, c])) if Pt.F.char != 2 else F.inv(sol[-1, c])
                eta = F.mul(sol[:-1, c], sc); break
        H, Beta = H_of(Pt, eta)
        h = H.shape[1]
        qH = F.dot(Pt.Q, H)
        prods = np.stack([F.mul(F.mul(qH[:, i], qH[:, j]), Beta) for i in range(h) for j in range(i, h)], axis=1)
        vanish = not np.any(prods[coords])
        dimQ = rank(F, prods)
        budget = Pt.dimP - (BN.shape[1] - 1)
        ok4 = vanish and dimQ == comb(h + 1, 2) and dimQ <= budget
        out.append((f"(Z) trial{tr}: dim N' >= dim N-(d-1); dim H_eta >= d+2-delta; shortening count",
                    okZ and okH and ok4,
                    f"dimN={Pt.dimN}, dimN'={dimNp} (>= {Pt.dimN-(d-1)}), min dimH={hmin} (>= {d+2-Pt.delta}), "
                    f"chosen eta: dimH={h}, quadrics={dimQ} <= dimP-(dimN'_U-1)={budget}"))
    return out

def check_Z_variant(Pt):
    """(Z) counting with x_1 replaced by a special x (coordinate vector) whose F_x has a kernel."""
    F = Pt.F; out = []; n, d = Pt.n, Pt.d
    best = None
    for k in range(n):
        x = np.eye(n, dtype=np.int64)[k]
        Fx = F.dot(Pt.Lb, F.mul(Pt.qx(x)[:, None], Pt.Bmat))
        dimker = Pt.Bmat.shape[1] - rank(F, Fx)
        if dimker > Pt.s and (best is None or dimker > best[0]): best = (dimker, k, Fx)
    if best is None:
        return [("(Z) variant", None, "no coordinate x with ker F_x larger than D_R")]
    _, k, Fx1 = best
    x1 = np.eye(n, dtype=np.int64)[k]
    others = [F.rand(n) for _ in range(d - 1)]
    Fo = [F.dot(Pt.Lb, F.mul(Pt.qx(x)[:, None], Pt.Bmat)) for x in others]
    K1 = nullspace(F, Fx1)
    # D_R relative to this basis (x0, x1, others)
    DR = nullspace(F, np.vstack([Fx1] + Fo)); s = DR.shape[1]
    dimN = K1.shape[1] - s
    Dsum = colbasis(F, np.hstack([F.dot(Fi, K1) for Fi in Fo]))
    dl = Dsum.shape[1]
    if dl == 0:
        return [("(Z) variant", None, f"x1=e{k}: delta'=0")]
    for tr in range(2):
        Dp = F.dot(Dsum, F.rand(dl, dl - 1)) if dl > 1 else np.zeros((Dsum.shape[0], 0), dtype=np.int64)
        AnnDp = annihilator(F, Dp) if Dp.shape[1] else np.eye(Dsum.shape[0], dtype=np.int64)
        C = nullspace(F, np.vstack([F.dot(AnnDp, F.dot(Fi, K1)) for Fi in Fo]))
        Np = F.dot(K1, C); dimNpU = rank(F, Np); dimNp = dimNpU - s
        hmin = 10**9; qok = True
        if dimNp <= 0:
            out.append((f"(Z) variant x1=e{k} trial{tr}", dimNp >= dimN - (d - 1),
                        f"dimN={dimN}, delta'={dl}, dimN'={dimNp} (>= {dimN-(d-1)}); N' = 0 in U', no eta to test"))
            continue
        for _ in range(3):
            eta = F.dot(Np, F.rand(Np.shape[1])[:, None])[:, 0]
            if not np.any(eta): continue
            H, Beta = H_of(Pt, eta); hmin = min(hmin, H.shape[1])
            h, dimQ, lin, inP = check_Q_eta(Pt, eta, "")
            if dimQ != comb(h + 1, 2) or lin != h or not inP: qok = False
        ok = dimNp >= dimN - (d - 1) and hmin >= n - (dl - 1) and qok
        out.append((f"(Z) variant x1=e{k} trial{tr}", ok,
                    f"dimN={dimN}, delta'={dl}, dimN'={dimNp} (>= {dimN-(d-1)}), min dimH={hmin} (>= {n-(dl-1)}), (Q) on these eta ok={qok}"))
    return out
```

### `run.py`

```python
import sys, time, json
import numpy as np
from ff import PrimeField, GF2k
from decomp import Dec, load_catalog, strassen, kron, split
from s1 import Point
from checks import check_S1, check_KD, check_MS4, check_MM, check_Q, check_Z, check_Z_variant

def analyse(F, D, only=None, verbose=True):
    res = {}
    Pt = Point(F, D); Pt2 = Point(F, D)
    prof = Pt.profile(); prof2 = Pt2.profile()
    same = {k: prof[k] == prof2[k] for k in prof}
    out = []
    out += check_S1(Pt)
    kd, info = check_KD(Pt, Pt2); out += kd
    if only is None or 'MS4' in only: out += check_MS4(Pt, Pt2)
    if only is None or 'MM' in only: out += check_MM(Pt, info)
    if only is None or 'Q' in only: out += check_Q(Pt)
    if only is None or 'Z' in only: out += check_Z(Pt); out += check_Z_variant(Pt)
    return prof, all(same.values()), out

if __name__ == "__main__":
    pass
```

### `full.py`

```python
import sys, time, json
import numpy as np
from run import *
CAT = "/tmp/claude-0/s/718530848369/scratchpad/data/cat/schemes/"
def decomps():
    S = strassen(); S2 = kron(S, S, "strassen(x)strassen 4x4x4-r49")
    L = [S2]
    for f in ["known/section4/4x4x4-r49-alphatensor_Z-b8bfafa.json",
              "known/section5/3x4x5-r47-alphatensor_Z-6bc7fbe.json",
              "known/section6/3x4x6-r54-perminov_ZT-7a45d75.json",
              "known/section5/4x4x5-r61-perminov_c452_ZT-efdf6db.json",
              "known/section5/3x5x5-r58-alphatensor_Z-263818a.json",
              "known/section7/3x7x7-r111-perminov_Z-1e6a476.json"]:
        L.append(load_catalog(CAT + f))
    # artificially extended
    rng = np.random.default_rng(5)
    E1 = split(S2, 0, 'b', S2.b[0] * 0 + np.eye(4, dtype=np.int64)[[0]].T @ np.eye(4, dtype=np.int64)[[1]])
    E1.name = "S2 + split beta of product 0 (r=50)"
    E2 = S2
    for t in (3, 11, 20):
        E2 = split(E2, t, 'a', np.eye(4, dtype=np.int64)[[t % 4]].T @ np.eye(4, dtype=np.int64)[[(t+1) % 4]])
    E2.name = "S2 + 3 alpha-splits (r=52)"
    E3 = split(L[2], 5, 'c', np.eye(5, dtype=np.int64)[[0]].T @ np.eye(3, dtype=np.int64)[[0]])
    E3.name = "3x4x5-r47 + split gamma of product 5 (r=48)"
    L += [E1, E2, E3]
    for f in ["known/section8/3x4x8-r73-perminov_Z-89c37df.json",
              "known/section8/3x6x8-r113-perminov_ZT-35c8086.json",
              "derived/section7/5x6x7-r157-derived-14108f8.json"]:
        L.append(load_catalog(CAT + f))
    return L
if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "p"
    F = PrimeField(seed=11) if which == "p" else GF2k(20, seed=11)
    REC = []
    sel = [int(x) for x in sys.argv[2].split(",")] if len(sys.argv) > 2 else None
    for idx, D in enumerate(decomps()):
        if sel and idx not in sel: continue
        D = D.drop_zero()
        print("=" * 80); print(idx, D.name, (D.n, D.p, D.m), "r=", D.r, "brent_int", D.brent_int(), "brent_mod", D.brent_mod(F), flush=True)
        for O in D.orientations():
            if O.p < 3: continue
            t = time.time()
            prof, stable, out = analyse(F, O)
            bad = [o for o in out if o[1] is False]
            na = [o for o in out if o[1] is None]
            print(f"  <{O.n},{O.p},{O.m}> {json.dumps(prof)} stable={stable} t={time.time()-t:.1f}s checks={len(out)} FAIL={len(bad)}", flush=True)
            REC.append(dict(idx=idx, name=D.name, orient=[O.n, O.p, O.m], prof=prof, stable=stable,
                            checks=[[o[0], o[1], str(o[2])] for o in out]))
            json.dump(REC, open(f"res_{which}.json", "w"))
            for o in out:
                if o[1] is not True or o[0].startswith(("(Q)", "(Z)", "MM c", "BLOCK: sum", "KD: S'", "MS4 trial0: am")):
                    print("     ", o, flush=True)
```

### `summ.py`

```python
import json, sys
G = [("S1", ("S1(5)", "dim rowM", "0<=Delta", "B_*", "dimK", "dim A", "B<P<K", "(1)", "(2)", "(3)", "(4)", "(6)", "(7)", "(10)", "(Q-out)", "(DG)", "(K-DG)")),
     ("KD", ("BLOCK", "KD")), ("MS4", ("MS4",)), ("MM", ("MM",)), ("Q", ("(Q)", "(SN)")), ("Z", ("(Z)",))]
def grp(name):
    for g, pre in G:
        if name.startswith(pre): return g
    return "?"
tot = {}
for ch in sys.argv[1:]:
    R = json.load(open(f"res_{ch}.json"))
    print(f"### {ch}: {len(R)} orientations")
    for rec in R:
        st = {}
        for nm, ok, det in rec["checks"]:
            g = grp(nm)
            st.setdefault(g, []).append(ok)
            tot.setdefault((ch, g, ok), 0); tot[(ch, g, ok)] += 1
        def fmt(g):
            v = st.get(g, [])
            if any(x is False for x in v): return "VERLETZT"
            if any(x is True for x in v): return f"hält ({sum(1 for x in v if x)})"
            return "n.a."
        p = rec["prof"]
        print(rec["idx"], "<%d,%d,%d>" % tuple(rec["orient"]), f"e={p['e']} b={p['b']} l={p['l']} rho={p['rho']} s={p['s']} delta={p['delta']} j={p['j']} Delta={p['Delta']} B*={p['Bstar']}",
              " | ".join(f"{g}:{fmt(g)}" for g, _ in G), "stable" if rec["stable"] else "UNSTABLE")
for k in sorted(tot, key=str): print(k, tot[k])
```

## Anhang B: Suchlauf über den Katalog

Nur zur Auswahl von V11 bis V13 benutzt, Char. p, Saat 3. (gerechnet)

```python
import os, re, json, sys, time
import numpy as np
from ff import PrimeField
from decomp import load_catalog
from s1 import Point
CAT = "/tmp/claude-0/s/718530848369/scratchpad/data/cat/schemes/"
F = PrimeField(seed=3)
files = []
for root, _, fs in os.walk(CAT):
    for f in fs:
        mm = re.match(r"(\d+)x(\d+)x(\d+)-r(\d+)-", f)
        if not mm or not f.endswith(".json"): continue
        dims = sorted(int(x) for x in mm.groups()[:3]); r = int(mm.group(4))
        if dims[0] >= 3 and dims[2] >= 4 and r <= 160:
            files.append(os.path.join(root, f))
files.sort()
print(len(files), flush=True)
t0 = time.time()
for f in files:
    if time.time() - t0 > 900: print("TIMEOUT"); break
    try:
        D = load_catalog(f).drop_zero()
    except Exception as ex:
        print("SKIP", f.split('/')[-1], str(ex)[:60], flush=True); continue
    for O in D.orientations():
        if O.p < 3 or O.n < 4: continue
        Pt = Point(F, O)
        pr = Pt.profile()
        flag = []
        if pr['s'] > 0: flag.append('s>0')
        if pr['delta'] > 0: flag.append('delta>0')
        if pr['Delta'] > 0: flag.append('Delta>0')
        if pr['rho'] < pr['b']: flag.append('rho<b')
        print(f.replace(CAT, ''), (O.n, O.p, O.m), json.dumps(pr), " ".join(flag), flush=True)
```

## Anhang C: Übersicht je Orientierung

Ausgabe von `python3 summ.py p 2`. Spalten: Verfahren (Index 0–12 = V1–V13), Orientierung, Profil, Zahl der gehaltenen Einzelprüfungen je Gruppe. „stable“: Profil an zwei unabhängigen Punkten gleich. In der Spalte S1 stehen auch die Folgerungen (1) bis (K-DG). „Z: hält“ betrifft nur die Variante mit speziellem x₁ aus Abschnitt 6; (Z) selbst ist überall nicht anwendbar (δ = 0). Die Endzeilen zählen die Einzelprüfungen je Körper, Gruppe und Ergebnis (None = nicht anwendbar). (gerechnet)

```text
### p: 49 orientations
0 <4,4,4> e=17 b=12 l=21 rho=12 s=0 delta=0 j=9 Delta=0 B*=6 S1:hält (14) | KD:hält (8) | MS4:hält (24) | MM:hält (7) | Q:hält (3) | Z:n.a. stable
1 <4,4,4> e=17 b=12 l=21 rho=12 s=0 delta=0 j=2 Delta=0 B*=27 S1:hält (17) | KD:hält (8) | MS4:hält (24) | MM:hält (7) | Q:hält (3) | Z:n.a. stable
2 <3,4,5> e=12 b=15 l=17 rho=15 s=0 delta=0 j=1 Delta=0 B*=29 S1:hält (16) | KD:hält (8) | MS4:hält (24) | MM:hält (7) | Q:hält (3) | Z:hält (2) stable
2 <5,4,3> e=20 b=9 l=23 rho=9 s=0 delta=0 j=0 Delta=0 B*=32 S1:hält (16) | KD:hält (1) | MS4:hält (24) | MM:hält (7) | Q:hält (3) | Z:hält (2) stable
2 <4,5,3> e=20 b=12 l=23 rho=12 s=0 delta=0 j=0 Delta=0 B*=35 S1:hält (16) | KD:hält (1) | MS4:hält (24) | MM:hält (8) | Q:hält (3) | Z:hält (2) stable
2 <3,5,4> e=15 b=16 l=19 rho=16 s=0 delta=0 j=1 Delta=0 B*=31 S1:hält (16) | KD:hält (8) | MS4:n.a. | MM:hält (7) | Q:hält (3) | Z:hält (2) stable
2 <5,3,4> e=15 b=8 l=19 rho=8 s=0 delta=0 j=3 Delta=0 B*=21 S1:hält (17) | KD:hält (8) | MS4:hält (24) | MM:hält (6) | Q:hält (3) | Z:hält (2) stable
2 <4,3,5> e=12 b=10 l=17 rho=10 s=0 delta=0 j=5 Delta=0 B*=17 S1:hält (16) | KD:hält (8) | MS4:hält (24) | MM:hält (6) | Q:hält (3) | Z:hält (2) stable
3 <3,4,6> e=12 b=18 l=18 rho=16 s=2 delta=0 j=1 Delta=0 B*=33 S1:hält (18) | KD:hält (8) | MS4:hält (24) | MM:hält (7) | Q:hält (3) | Z:hält (2) stable
3 <6,4,3> e=24 b=9 l=27 rho=9 s=0 delta=0 j=0 Delta=0 B*=36 S1:hält (16) | KD:hält (1) | MS4:hält (24) | MM:hält (7) | Q:hält (3) | Z:n.a. stable
3 <4,6,3> e=24 b=15 l=27 rho=15 s=0 delta=0 j=0 Delta=0 B*=42 S1:hält (16) | KD:hält (1) | MS4:n.a. | MM:hält (8) | Q:hält (3) | Z:n.a. stable
3 <3,6,4> e=18 b=20 l=22 rho=20 s=0 delta=0 j=0 Delta=0 B*=42 S1:hält (16) | KD:hält (1) | MS4:n.a. | MM:hält (7) | Q:hält (3) | Z:hält (2) stable
3 <6,3,4> e=18 b=8 l=22 rho=8 s=0 delta=0 j=0 Delta=0 B*=30 S1:hält (16) | KD:hält (1) | MS4:hält (24) | MM:hält (6) | Q:hält (3) | Z:n.a. stable
3 <4,3,6> e=12 b=12 l=18 rho=12 s=0 delta=0 j=9 Delta=0 B*=12 S1:hält (14) | KD:hält (8) | MS4:hält (24) | MM:hält (6) | Q:hält (3) | Z:hält (2) stable
4 <4,4,5> e=21 b=15 l=26 rho=15 s=0 delta=0 j=1 Delta=0 B*=38 S1:hält (16) | KD:hält (8) | MS4:hält (24) | MM:hält (7) | Q:hält (3) | Z:hält (2) stable
4 <5,4,4> e=25 b=12 l=29 rho=12 s=0 delta=0 j=5 Delta=0 B*=26 S1:hält (16) | KD:hält (8) | MS4:hält (24) | MM:hält (7) | Q:hält (3) | Z:n.a. stable
4 <4,5,4> e=25 b=16 l=29 rho=16 s=0 delta=0 j=0 Delta=0 B*=45 S1:hält (16) | KD:hält (1) | MS4:hält (24) | MM:hält (8) | Q:hält (3) | Z:hält (2) stable
5 <3,5,5> e=18 b=20 l=23 rho=20 s=0 delta=0 j=2 Delta=0 B*=35 S1:hält (16) | KD:hält (8) | MS4:n.a. | MM:hält (7) | Q:hält (3) | Z:hält (2) stable
5 <5,5,3> e=28 b=12 l=31 rho=12 s=0 delta=0 j=0 Delta=0 B*=43 S1:hält (16) | KD:hält (1) | MS4:hält (24) | MM:hält (8) | Q:hält (3) | Z:n.a. stable
5 <5,3,5> e=18 b=10 l=23 rho=10 s=0 delta=0 j=4 Delta=0 B*=25 S1:hält (17) | KD:hält (8) | MS4:hält (24) | MM:hält (6) | Q:hält (3) | Z:hält (2) stable
6 <3,7,7> e=41 b=42 l=48 rho=41 s=1 delta=0 j=0 Delta=0 B*=90 S1:hält (17) | KD:hält (1) | MS4:n.a. | MM:hält (7) | Q:hält (3) | Z:hält (2) stable
6 <7,7,3> e=69 b=18 l=72 rho=18 s=0 delta=0 j=0 Delta=0 B*=90 S1:hält (16) | KD:hält (1) | MS4:hält (24) | MM:hält (10) | Q:hält (3) | Z:n.a. stable
6 <7,3,7> e=41 b=14 l=48 rho=14 s=0 delta=0 j=1 Delta=0 B*=60 S1:hält (16) | KD:hält (8) | MS4:hält (24) | MM:hält (6) | Q:hält (3) | Z:n.a. stable
7 <4,4,4> e=18 b=12 l=22 rho=12 s=0 delta=0 j=9 Delta=0 B*=7 S1:hält (14) | KD:hält (8) | MS4:hält (24) | MM:hält (7) | Q:hält (3) | Z:n.a. stable
8 <4,4,4> e=20 b=12 l=24 rho=12 s=0 delta=0 j=7 Delta=0 B*=15 S1:hält (14) | KD:hält (8) | MS4:hält (24) | MM:hält (7) | Q:hält (3) | Z:n.a. stable
9 <3,4,5> e=13 b=15 l=17 rho=15 s=0 delta=0 j=1 Delta=0 B*=29 S1:hält (16) | KD:hält (8) | MS4:hält (24) | MM:hält (7) | Q:hält (3) | Z:hält (2) stable
9 <5,4,3> e=21 b=9 l=23 rho=9 s=0 delta=0 j=0 Delta=0 B*=32 S1:hält (16) | KD:hält (1) | MS4:hält (24) | MM:hält (7) | Q:hält (3) | Z:hält (2) stable
9 <4,5,3> e=21 b=12 l=24 rho=12 s=0 delta=0 j=0 Delta=0 B*=36 S1:hält (16) | KD:hält (1) | MS4:hält (24) | MM:hält (8) | Q:hält (3) | Z:hält (2) stable
9 <3,5,4> e=16 b=16 l=20 rho=16 s=0 delta=0 j=0 Delta=0 B*=36 S1:hält (16) | KD:hält (1) | MS4:n.a. | MM:hält (7) | Q:hält (3) | Z:hält (2) stable
9 <5,3,4> e=16 b=8 l=20 rho=8 s=0 delta=0 j=3 Delta=0 B*=22 S1:hält (17) | KD:hält (8) | MS4:hält (24) | MM:hält (6) | Q:hält (3) | Z:n.a. stable
9 <4,3,5> e=13 b=10 l=18 rho=10 s=0 delta=0 j=5 Delta=0 B*=18 S1:hält (16) | KD:hält (8) | MS4:hält (24) | MM:hält (6) | Q:hält (3) | Z:hält (2) stable
10 <3,4,8> e=17 b=24 l=25 rho=21 s=3 delta=0 j=5 Delta=0 B*=34 S1:hält (18) | KD:hält (8) | MS4:hält (24) | MM:hält (7) | Q:hält (3) | Z:hält (2) stable
10 <8,4,3> e=37 b=9 l=40 rho=9 s=0 delta=0 j=2 Delta=0 B*=43 S1:hält (18) | KD:hält (8) | MS4:hält (24) | MM:hält (7) | Q:hält (3) | Z:n.a. stable
10 <4,8,3> e=37 b=21 l=40 rho=21 s=0 delta=0 j=1 Delta=0 B*=54 S1:hält (17) | KD:hält (8) | MS4:n.a. | MM:hält (8) | Q:hält (3) | Z:n.a. stable
10 <3,8,4> e=29 b=28 l=33 rho=27 s=1 delta=0 j=0 Delta=0 B*=61 S1:hält (17) | KD:hält (1) | MS4:n.a. | MM:hält (7) | Q:hält (3) | Z:hält (2) stable
10 <8,3,4> e=29 b=8 l=33 rho=8 s=0 delta=0 j=1 Delta=0 B*=39 S1:hält (17) | KD:hält (8) | MS4:hält (24) | MM:hält (6) | Q:hält (3) | Z:n.a. stable
10 <4,3,8> e=17 b=16 l=25 rho=15 s=1 delta=0 j=12 Delta=0 B*=17 S1:hält (15) | KD:hält (8) | MS4:hält (24) | MM:hält (6) | Q:hält (3) | Z:n.a. stable
11 <3,6,8> e=41 b=40 l=49 rho=40 s=0 delta=0 j=0 Delta=0 B*=89 S1:hält (16) | KD:hält (1) | MS4:n.a. | MM:hält (7) | Q:hält (3) | Z:hält (2) stable
11 <8,6,3> e=71 b=15 l=74 rho=15 s=0 delta=0 j=0 Delta=0 B*=89 S1:hält (16) | KD:hält (1) | MS4:hält (24) | MM:hält (9) | Q:hält (3) | Z:n.a. stable
11 <6,8,3> e=71 b=21 l=74 rho=21 s=0 delta=0 j=0 Delta=0 B*=95 S1:hält (16) | KD:hält (1) | MS4:n.a. | MM:hält (10) | Q:hält (3) | Z:n.a. stable
11 <3,8,6> e=47 b=42 l=53 rho=42 s=0 delta=0 j=1 Delta=0 B*=88 S1:hält (16) | KD:hält (8) | MS4:n.a. | MM:hält (7) | Q:hält (3) | Z:hält (2) stable
11 <8,3,6> e=47 b=12 l=53 rho=12 s=0 delta=0 j=5 Delta=1 B*=55 S1:hält (18) | KD:hält (5) | MS4:n.a. | MM:hält (8) | Q:hält (3) | Z:n.a. stable
11 <6,3,8> e=41 b=16 l=49 rho=16 s=0 delta=0 j=5 Delta=0 B*=55 S1:hält (17) | KD:hält (8) | MS4:hält (24) | MM:hält (6) | Q:hält (3) | Z:n.a. stable
12 <5,6,7> e=80 b=35 l=87 rho=35 s=0 delta=0 j=0 Delta=0 B*=122 S1:hält (16) | KD:hält (1) | MS4:hält (24) | MM:hält (9) | Q:hält (3) | Z:hält (2) stable
12 <7,6,5> e=92 b=25 l=97 rho=25 s=0 delta=0 j=1 Delta=0 B*=117 S1:hält (17) | KD:hält (8) | MS4:hält (24) | MM:hält (9) | Q:hält (3) | Z:n.a. stable
12 <6,7,5> e=92 b=30 l=97 rho=30 s=0 delta=0 j=0 Delta=0 B*=127 S1:hält (16) | KD:hält (1) | MS4:hält (24) | MM:hält (10) | Q:hält (3) | Z:hält (2) stable
12 <5,7,6> e=85 b=36 l=91 rho=35 s=1 delta=0 j=0 Delta=0 B*=127 S1:hält (17) | KD:hält (1) | MS4:n.a. | MM:hält (9) | Q:hält (3) | Z:hält (2) stable
12 <7,5,6> e=85 b=24 l=91 rho=24 s=0 delta=0 j=3 Delta=0 B*=103 S1:hält (17) | KD:hält (8) | MS4:hält (24) | MM:hält (8) | Q:hält (3) | Z:n.a. stable
12 <6,5,7> e=80 b=28 l=87 rho=28 s=0 delta=0 j=0 Delta=0 B*=115 S1:hält (16) | KD:hält (1) | MS4:hält (24) | MM:hält (8) | Q:hält (3) | Z:hält (2) stable
### 2: 49 orientations
0 <4,4,4> e=17 b=12 l=21 rho=12 s=0 delta=0 j=9 Delta=0 B*=6 S1:hält (14) | KD:hält (8) | MS4:hält (24) | MM:hält (7) | Q:hält (3) | Z:n.a. stable
1 <4,4,4> e=17 b=12 l=21 rho=12 s=0 delta=0 j=2 Delta=0 B*=27 S1:hält (17) | KD:hält (8) | MS4:hält (24) | MM:hält (7) | Q:hält (3) | Z:n.a. stable
2 <3,4,5> e=12 b=15 l=17 rho=15 s=0 delta=0 j=1 Delta=0 B*=29 S1:hält (16) | KD:hält (8) | MS4:hält (24) | MM:hält (7) | Q:hält (3) | Z:hält (2) stable
2 <5,4,3> e=20 b=9 l=23 rho=9 s=0 delta=0 j=0 Delta=0 B*=32 S1:hält (16) | KD:hält (1) | MS4:hält (24) | MM:hält (7) | Q:hält (3) | Z:hält (2) stable
2 <4,5,3> e=20 b=12 l=23 rho=12 s=0 delta=0 j=0 Delta=0 B*=35 S1:hält (16) | KD:hält (1) | MS4:hält (24) | MM:hält (8) | Q:hält (3) | Z:hält (2) stable
2 <3,5,4> e=15 b=16 l=19 rho=15 s=1 delta=0 j=1 Delta=0 B*=31 S1:hält (17) | KD:hält (8) | MS4:n.a. | MM:hält (7) | Q:hält (3) | Z:hält (2) stable
2 <5,3,4> e=15 b=8 l=19 rho=8 s=0 delta=0 j=4 Delta=0 B*=19 S1:hält (17) | KD:hält (8) | MS4:hält (24) | MM:hält (6) | Q:hält (3) | Z:hält (2) stable
2 <4,3,5> e=12 b=10 l=17 rho=10 s=0 delta=0 j=6 Delta=0 B*=15 S1:hält (16) | KD:hält (8) | MS4:hält (24) | MM:hält (6) | Q:hält (3) | Z:hält (2) stable
3 <3,4,6> e=12 b=18 l=18 rho=15 s=3 delta=0 j=3 Delta=0 B*=27 S1:hält (18) | KD:hält (8) | MS4:hält (24) | MM:hält (7) | Q:hält (3) | Z:hält (2) stable
3 <6,4,3> e=24 b=9 l=27 rho=9 s=0 delta=0 j=0 Delta=0 B*=36 S1:hält (16) | KD:hält (1) | MS4:hält (24) | MM:hält (7) | Q:hält (3) | Z:n.a. stable
3 <4,6,3> e=24 b=15 l=27 rho=15 s=0 delta=0 j=0 Delta=0 B*=42 S1:hält (16) | KD:hält (1) | MS4:n.a. | MM:hält (8) | Q:hält (3) | Z:n.a. stable
3 <3,6,4> e=18 b=20 l=22 rho=15 s=5 delta=0 j=0 Delta=0 B*=42 S1:hält (18) | KD:hält (1) | MS4:n.a. | MM:hält (7) | Q:hält (3) | Z:n.a. stable
3 <6,3,4> e=18 b=8 l=22 rho=8 s=0 delta=0 j=0 Delta=0 B*=30 S1:hält (16) | KD:hält (1) | MS4:hält (24) | MM:hält (6) | Q:hält (3) | Z:n.a. stable
3 <4,3,6> e=12 b=12 l=18 rho=11 s=1 delta=0 j=9 Delta=0 B*=12 S1:hält (15) | KD:hält (8) | MS4:hält (24) | MM:hält (6) | Q:hält (3) | Z:n.a. stable
4 <4,4,5> e=21 b=15 l=26 rho=15 s=0 delta=0 j=1 Delta=0 B*=38 S1:hält (16) | KD:hält (8) | MS4:hält (24) | MM:hält (7) | Q:hält (3) | Z:hält (2) stable
4 <5,4,4> e=25 b=12 l=29 rho=12 s=0 delta=0 j=5 Delta=0 B*=26 S1:hält (16) | KD:hält (8) | MS4:hält (24) | MM:hält (7) | Q:hält (3) | Z:n.a. stable
4 <4,5,4> e=25 b=16 l=29 rho=16 s=0 delta=0 j=0 Delta=0 B*=45 S1:hält (16) | KD:hält (1) | MS4:hält (24) | MM:hält (8) | Q:hält (3) | Z:hält (2) stable
5 <3,5,5> e=18 b=20 l=23 rho=20 s=0 delta=0 j=2 Delta=0 B*=35 S1:hält (16) | KD:hält (8) | MS4:n.a. | MM:hält (7) | Q:hält (3) | Z:hält (2) stable
5 <5,5,3> e=28 b=12 l=31 rho=12 s=0 delta=0 j=0 Delta=0 B*=43 S1:hält (16) | KD:hält (1) | MS4:hält (24) | MM:hält (8) | Q:hält (3) | Z:hält (2) stable
5 <5,3,5> e=18 b=10 l=23 rho=10 s=0 delta=0 j=4 Delta=0 B*=25 S1:hält (17) | KD:hält (8) | MS4:hält (24) | MM:hält (6) | Q:hält (3) | Z:hält (2) stable
6 <3,7,7> e=41 b=42 l=48 rho=39 s=3 delta=0 j=0 Delta=0 B*=90 S1:hält (18) | KD:hält (1) | MS4:n.a. | MM:hält (7) | Q:hält (3) | Z:hält (2) stable
6 <7,7,3> e=69 b=18 l=72 rho=18 s=0 delta=0 j=0 Delta=0 B*=90 S1:hält (16) | KD:hält (1) | MS4:hält (24) | MM:hält (10) | Q:hält (3) | Z:n.a. stable
6 <7,3,7> e=41 b=14 l=48 rho=14 s=0 delta=0 j=1 Delta=0 B*=60 S1:hält (16) | KD:hält (8) | MS4:hält (24) | MM:hält (6) | Q:hält (3) | Z:n.a. stable
7 <4,4,4> e=18 b=12 l=22 rho=12 s=0 delta=0 j=9 Delta=0 B*=7 S1:hält (14) | KD:hält (8) | MS4:hält (24) | MM:hält (7) | Q:hält (3) | Z:n.a. stable
8 <4,4,4> e=20 b=12 l=24 rho=12 s=0 delta=0 j=7 Delta=0 B*=15 S1:hält (14) | KD:hält (8) | MS4:hält (24) | MM:hält (7) | Q:hält (3) | Z:n.a. stable
9 <3,4,5> e=13 b=15 l=17 rho=15 s=0 delta=0 j=1 Delta=0 B*=29 S1:hält (16) | KD:hält (8) | MS4:hält (24) | MM:hält (7) | Q:hält (3) | Z:hält (2) stable
9 <5,4,3> e=21 b=9 l=23 rho=9 s=0 delta=0 j=0 Delta=0 B*=32 S1:hält (16) | KD:hält (1) | MS4:hält (24) | MM:hält (7) | Q:hält (3) | Z:hält (2) stable
9 <4,5,3> e=21 b=12 l=24 rho=12 s=0 delta=0 j=0 Delta=0 B*=36 S1:hält (16) | KD:hält (1) | MS4:hält (24) | MM:hält (8) | Q:hält (3) | Z:hält (2) stable
9 <3,5,4> e=16 b=16 l=20 rho=15 s=1 delta=0 j=0 Delta=0 B*=36 S1:hält (17) | KD:hält (1) | MS4:n.a. | MM:hält (7) | Q:hält (3) | Z:hält (2) stable
9 <5,3,4> e=16 b=8 l=19 rho=8 s=0 delta=0 j=4 Delta=0 B*=19 S1:hält (17) | KD:hält (8) | MS4:hält (24) | MM:hält (6) | Q:hält (3) | Z:hält (2) stable
9 <4,3,5> e=13 b=10 l=18 rho=10 s=0 delta=0 j=6 Delta=0 B*=16 S1:hält (16) | KD:hält (8) | MS4:hält (24) | MM:hält (6) | Q:hält (3) | Z:hält (2) stable
10 <3,4,8> e=17 b=24 l=25 rho=20 s=4 delta=0 j=6 Delta=0 B*=31 S1:hält (18) | KD:hält (8) | MS4:hält (24) | MM:hält (7) | Q:hält (3) | Z:hält (2) stable
10 <8,4,3> e=37 b=9 l=40 rho=9 s=0 delta=0 j=3 Delta=0 B*=40 S1:hält (17) | KD:hält (8) | MS4:hält (24) | MM:hält (7) | Q:hält (3) | Z:n.a. stable
10 <4,8,3> e=37 b=21 l=40 rho=21 s=0 delta=0 j=1 Delta=0 B*=54 S1:hält (17) | KD:hält (8) | MS4:n.a. | MM:hält (8) | Q:hält (3) | Z:n.a. stable
10 <3,8,4> e=29 b=28 l=33 rho=27 s=1 delta=0 j=0 Delta=0 B*=61 S1:hält (17) | KD:hält (1) | MS4:n.a. | MM:hält (7) | Q:hält (3) | Z:hält (2) stable
10 <8,3,4> e=29 b=8 l=33 rho=8 s=0 delta=0 j=1 Delta=0 B*=39 S1:hält (17) | KD:hält (8) | MS4:hält (24) | MM:hält (6) | Q:hält (3) | Z:n.a. stable
10 <4,3,8> e=17 b=16 l=25 rho=15 s=1 delta=0 j=12 Delta=0 B*=17 S1:hält (15) | KD:hält (8) | MS4:hält (24) | MM:hält (6) | Q:hält (3) | Z:n.a. stable
11 <3,6,8> e=41 b=40 l=49 rho=40 s=0 delta=0 j=0 Delta=0 B*=89 S1:hält (16) | KD:hält (1) | MS4:n.a. | MM:hält (7) | Q:hält (3) | Z:hält (2) stable
11 <8,6,3> e=71 b=15 l=74 rho=15 s=0 delta=0 j=0 Delta=0 B*=89 S1:hält (16) | KD:hält (1) | MS4:hält (24) | MM:hält (9) | Q:hält (3) | Z:n.a. stable
11 <6,8,3> e=71 b=21 l=74 rho=21 s=0 delta=0 j=0 Delta=0 B*=95 S1:hält (16) | KD:hält (1) | MS4:n.a. | MM:hält (10) | Q:hält (3) | Z:n.a. stable
11 <3,8,6> e=47 b=42 l=53 rho=42 s=0 delta=0 j=1 Delta=0 B*=88 S1:hält (16) | KD:hält (8) | MS4:n.a. | MM:hält (7) | Q:hält (3) | Z:hält (2) stable
11 <8,3,6> e=47 b=12 l=53 rho=12 s=0 delta=0 j=4 Delta=0 B*=57 S1:hält (17) | KD:hält (8) | MS4:hält (24) | MM:hält (6) | Q:hält (3) | Z:n.a. stable
11 <6,3,8> e=41 b=16 l=49 rho=16 s=0 delta=0 j=5 Delta=0 B*=55 S1:hält (17) | KD:hält (8) | MS4:hält (24) | MM:hält (6) | Q:hält (3) | Z:n.a. stable
12 <5,6,7> e=80 b=35 l=87 rho=35 s=0 delta=0 j=0 Delta=0 B*=122 S1:hält (16) | KD:hält (1) | MS4:hält (24) | MM:hält (9) | Q:hält (3) | Z:hält (2) stable
12 <7,6,5> e=92 b=25 l=97 rho=25 s=0 delta=0 j=1 Delta=0 B*=117 S1:hält (17) | KD:hält (8) | MS4:hält (24) | MM:hält (9) | Q:hält (3) | Z:n.a. stable
12 <6,7,5> e=92 b=30 l=97 rho=30 s=0 delta=0 j=0 Delta=0 B*=127 S1:hält (16) | KD:hält (1) | MS4:hält (24) | MM:hält (10) | Q:hält (3) | Z:hält (2) stable
12 <5,7,6> e=85 b=36 l=91 rho=35 s=1 delta=0 j=0 Delta=0 B*=127 S1:hält (17) | KD:hält (1) | MS4:n.a. | MM:hält (9) | Q:hält (3) | Z:hält (2) stable
12 <7,5,6> e=85 b=24 l=91 rho=24 s=0 delta=0 j=3 Delta=0 B*=103 S1:hält (17) | KD:hält (8) | MS4:hält (24) | MM:hält (8) | Q:hält (3) | Z:n.a. stable
12 <6,5,7> e=80 b=28 l=87 rho=28 s=0 delta=0 j=0 Delta=0 B*=115 S1:hält (16) | KD:hält (1) | MS4:hält (24) | MM:hält (8) | Q:hält (3) | Z:hält (2) stable
('2', 'KD', True) 245
('2', 'MM', True) 356
('2', 'MS4', None) 12
('2', 'MS4', True) 888
('2', 'Q', True) 147
('2', 'S1', True) 799
('2', 'Z', None) 71
('2', 'Z', True) 54
('p', 'KD', True) 242
('p', 'MM', True) 358
('p', 'MS4', None) 13
('p', 'MS4', True) 864
('p', 'Q', True) 147
('p', 'S1', True) 795
('p', 'Z', None) 71
('p', 'Z', True) 54
```

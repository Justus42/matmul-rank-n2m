Außerhalb der Stufen, ungeprüft, kein Status.

# Bildraumtest mit zwei freien Richtungen am straffen Profil (0, 0, 0, 4, 6) bei m = 20

Auftrag: `erkundung/char2-allgemein/auftrag-antigravity-m20-bildraum.md`. Basis: `main` bei `e0aa30d` (Merge #2209). Keine Subagenten, keine Fremdmodell-Anfragen, kein Lean-Lauf.

Kennzeichnung: **hergeleitet** (hier schrittweise hergeleitet, nicht in Lean), **nachgerechnet** (durch `erkundung/char2-allgemein/antigravity-m20-bildraum/run.sh` reproduzierbar gerechnet), **übernommen** (aus genannter Quelle, nicht neu hergeleitet), **vermutet**. Alle Aussagen sind **behauptet** oder **vermutet**; nichts ist **geprüft**.

## Ergebnistafel

| Punkt | Ergebnis | Belegart | Geltungsbereich |
|---|---|---|---|
| Profilarithmetik m = 20, r = 98 (k = 2) | Das straffe Profil (0, 0, 0, 4, 6) hat dim J = 20, dim HP₁ = 18, dim(J/HP₁) = 2, dim HP₂ = 36, dim S = 38, dim(S/HP₂) = 2, dim C = 60, \|Ω\| = dim J³₀ = 22, \|Y\| = 76. | übernommen (`opus-werkzeug-transfer/profile.py`) / nachgerechnet (`verify.py` Teil E) | Rahmenlemmata aus m19 / 44/9-Bericht |
| Stelle des „ein freies τ“ in m = 19 | Die Annahme dim S = 6n (J = HP₁ ⊕ Fτ, S = HP₂) erzwingt W = 𝓙³₀ / Koszul_bin = P₁ (dim 3), eine einzelne Vektorquadrik Q ∈ P₂³, Eichung dim 3, dim A = 15, dim W₀ = 1 und Zielrang 21. | hergeleitet aus `chatgpt-m19-f2-kopplungspreis-abschluss.md` und Opus #1985 | Abgleich in §1 |
| Zwei-Richtungen-Fassung bei m = 20 | 𝓙³₀ steigt binär ab (dim 22, Koszul_bin dim 18); W = 𝓙³₀ / Koszul_bin ⊆ F₂² ⊗ P₁ (dim 4) zerfällt unter GL₂(F₂) × GL₃(F₂) in genau 7 Bahnen (Orbit 0–6). Jede Bahn hat dim G_W = 6, dim A_W = 18, surjektives ε : A_W → ⊕_P (ker u_P)*, dim W₀ ∈ {1, 2, 3, 4} und Zielrang 22. | hergeleitet / nachgerechnet (`verify.py` Teil B) | straffes Profil (0, 0, 0, 4, 6) |
| Strukturgesetz (adm(N)+W₀)/W₀ | Für m = 19 und für alle 7 Bahnen von m = 20 gilt auf jeder Fano-Geraden N: (adm(N) + W₀) / W₀ = ⊕_{P ∉ N} (W_P / W₀). | nachgerechnet (`verify.py` Teile A–B) | führt zur exakten (B₀, T)-Siebung |
| Fall W₀ ⊆ B (k₀ = d₀) | In m = 19 (14 288 Räume): rows = 4j − 4, aug_rk ≤ 4j − 4 ≤ 20 < 21. In allen 7 Bahnen von m = 20 (148 552 Räume): rows = 4j − 2, aug_rk ≤ 4j − 4 ≤ 20 < 22. | nachgerechnet (`exact_check.cpp` Teil 1) | alle Bildräume mit W₀ ⊆ B |
| Orbit 0 (16 785 723 Bildräume) | Projektion auf die ersten 21 Spalten liegt im m19-Zeilenraum (Rang ≤ 20), daher aug_rk ≤ 21 < 22. | hergeleitet / stichprobenhaft nachgerechnet (`verify.py` Gegenprobe 2) | vollständig ausgeschlossen |
| Orbit 5 (275 298 498 094 Bildräume) | Über (B₀, T)-Siebung (k₀ = 0, 1, 3: 0 Überlebende; k₀ = 2: 3 Räume, max 19; k₀ = 4: 218 Räume, max 20) überall aug_rk ≤ 21 < 22. | hergeleitet / nachgerechnet (`exact_check.cpp` Teil 2) | vollständig ausgeschlossen |
| Orbit 6 (275 298 498 094 Bildräume) | k₀ = 0, 1, 3, 4 haben keine Rang-22-Räume; bei k₀ = 2 überleben **genau zwei** Bildräume (CM #1, CM #2), beide mit **aug_rk = 22/22**, Koszul-N-Rang 18/18, Σ dim K_P = 4, rk(S/HP₂) = 2 und dim R_W = 0. | hergeleitet / nachgerechnet (`exact_check.cpp` Teil 2, `verify.py` Teil C) | **Bruchstelle des Bildraumtests** |
| Orbits 1–4 (k₀ < d₀) | Für k₀ = d₀ gilt aug_rk ≤ 20; für k₀ < d₀ bleiben nach (B₀, T)-Siebung zwischen 6 und 23 Paare (B₀, T) übrig (keine erschöpfende Aufzählung nötig, da Orbit 6 den Test schon widerlegt). Eine Vorabsuche fand dort höchstens Rang 21. | nachgerechnet (`exact_check.cpp` Teil 2) / Vorabsuche (nicht im `run.sh`) | Abgrenzung in §4.4 |
| Entscheidung zum straffen Profil (0, 0, 0, 4, 6) | **Der verallgemeinerte Bildraumtest schließt (0, 0, 0, 4, 6) bei m = 20 nicht aus.** Die Bruchstelle ist Orbit 6 mit den expliziten Gegenmodellen CM #1 und CM #2 (keine Behauptung einer Brent-Zerlegung). | hergeleitet / nachgerechnet | `antigravity-m20-bildraum/run.sh` (Exit 0) |

---

## 1. Wo der m19-Bildraumtest „ein freies τ“ benutzt

**Übernommen** (`chatgpt-m19-f2-kopplungspreis-abschluss.md` §§2–3, Opus' Gegenlesung #1985 §§1.2–1.4, `opus-gegenlesung-binaerer-abstieg.md` Punkte 2–4):
Bei m = 19, r = 93 (k = 2, Profil (0, 0, 0, 3, 6)) gilt dim S = 36 = 6n und damit:
- HP₂ = S, die quadratische Auswertung H ⊗ P₂ → S ist ein Isomorphismus;
- dim HP₁ = 18, dim J = 19, also J = HP₁ ⊕ Fτ (**ein** freies τ);
- für jedes i ∈ {0, 1, 2} existiert genau eine Quadrik Q_i ∈ H ⊗ P₂ mit Q_i(a) = a_i τ.

**Hergeleitet.** Genau vier Stellen im m19-Test hängen an „ein freies τ“ (bzw. dim S = 6n):

1. **Struktur von W = J³₀ / Koszul:** Bei m = 19 liegt a_i τ für alle i in HP₂. Die drei nicht-Koszul-Syzygien haben die feste Form j^(i) = e_i ⊗ τ − lift(Q_i), also W = P₁ (Dimension 3). Die Komponenten (Q_0, Q_1, Q_2) bilden eine einzige Vektorquadrik Q ∈ H ⊗ P₂³.
2. **Eichung und Punktkernbedingung:** Die Eichung τ ↦ τ + Σ_ν ℓ_ν^T B_ν verschiebt Q um X · ℓ (dim G = 3, dim A = 15). Auf Y_P erzwingt Kreuzung mit P die Parallelität P × Q_ν(P) = 0 (dim ker u_P = 2 an allen sieben Punkten), sodass W₀ Dimension 1 und jedes W_P Dimension 3 hat.
3. **Geradenbedingung und augmentierte Zeile:** Auf jeder Ω-Geraden L = span(a, b) existiert genau **eine** Linearform ℓ : L → F₂ mit Q^η(sa+tb) = (sa+tb)(sℓ(a)+tℓ(b)). Der Zielrang ist 3n + 3 = 21.
4. **Kubischer Kern:** dim(H ⊗ P₃) = 60, dim C = 57, also dim ker(H ⊗ P₃ → C) = 3, aufgespannt von X_i Q_j + X_j Q_i. (Wie Opus #1985 §1.2 zeigt, trägt diese Bedingung den m19-Ausschluss gar nicht.)

Die **übrigen** Eingänge aus m19 und dem binären Abstieg (d = 0-Fehlerfreiheiten `zero_d_brentU`, `zero_d_brentQ`, ψ = 0, s = 0, F^Ω ⊆ C, S ∩ F^Ω = 0, Θ injektiv auf J³₀, 𝓜 ⊗ F ≅ H, Direktheit der Punktkerne H_P⁰ über das Paritätsargument) hängen **nicht** an „ein freies τ“ (übernommen aus Opus #1985 §§1.2–1.3).

---

## 2. Herleitung der Fassung mit zwei freien Richtungen (m = 20)

### 2.1 Dimensionsanschluss bei (0, 0, 0, 4, 6)

**Übernommen** (`opus-werkzeug-transfer/profile.py` und `chatgpt-f2-kopplungspreis-44-9.md` mit #1977) und **nachgerechnet** (`verify.py` Teil E):
Für m = 20, r = 98 (k = 2) und (g, d, e, h*, n) = (0, 0, 0, 4, 6) gelten:
- dim J = m = 20, dim K' = dim S = 2m − k − g = 38 (also S = K'), dim C = 3m + g + d = 60;
- aus d = 0 folgt dim HP₂ = 6n = 36 ≤ dim S, die formale Auswertung H ⊗ P₂ → S ist injektiv, ebenso H ⊗ P₁ → J, also dim HP₁ = 18;
- **dim(J / HP₁) = 2** und **dim(S / HP₂) = 2**;
- dim J³₀ = 3m − dim S = 22. Aus Θ injektiv auf J³₀, F^Ω ⊆ C und S ∩ F^Ω = 0 folgt **\|Ω\| = 22**, C = S ⊕ F^Ω, F^Ω = Θ(J³₀), C\|_Y = S\|_Y (Dimension 38) und \|Y\| = 76.

**Hergeleitet (direkte Punktkerne).** Wie in m19 ist S\|_Y unter den a_i stabil und zerfällt in ⊕_P S\|_Y_P. Aus HP₂ ⊆ S und S ∩ F^Ω = 0 folgt dim(HP₂\|_Y) = 36, und HP₂\|_Y ⊆ ⊕_P H\|_Y_P ⊆ ⊕_P S\|_Y_P ergibt:
- 36 ≤ Σ_P dim H\|_Y_P ≤ 38, also Σ_P dim H_P⁰ = 42 − Σ_P dim H\|_Y_P ∈ {4, 5, 6};
- eine Relation Σ_P h_P = 0 mit h_P ∈ H_P⁰ stammt nach dem Paritätsargument von einem Φ ∈ H ⊗ P₂, dessen Auswertung in S ∩ F^Ω = 0 liegt, also Φ = 0. Die Punktkerne H_P⁰ sind weiterhin **direkt**.

### 2.2 Binärer Abstieg von J³₀ und der Raum W ⊆ F₂² ⊗ P₁

**Hergeleitet.** In den ursprünglichen binären Außen- und Innenkoordinaten (L_t, R_t) gilt 𝓜 ⊗ F ≅ H (Dimension 6 über F₂, wie in Opus' Gegenlesung des binären Abstiegs Punkt 2; setzt voraus, dass beide Originalfaktoren binär sind).

Betrachte für y = (y₀, y₁, y₂) ∈ (F₂^{20})³ das rein über F₂ definierte lineare System:
- auf Ω: L_t(X) · R_t(X)(y) = 0 als quadratisches Polynom in X = (s, t) (Koeffizienten s², st, t²);
- auf Y: P_t · R_t(X)(y) = 0 als lineares Polynom in X = (s, t) (Koeffizienten s, t).

Jedes j = (q(y₀), q(y₁), q(y₂)) ∈ J³₀ erfüllt nach Erweiterung auf F alle fünf Bedingungen: s² (bzw. Y, s) ist die Syzygienbedingung Σ a_i j_i = 0; st ist `zero_d_brentU` auf Ω; t² ist `zero_d_brentQ` auf Ω; Y, t ist `zero_d_brentU` auf Y (dort ist Θ(j) = b₀ Σ a_i j_i = 0). Umgekehrt liefert jede Lösung über F durch Auswertung bei X = v ein Element von J³₀. Da q injektiv ist, gilt für den binären Lösungsraum 𝓙³₀:
- 𝓙³₀ ⊗ F ≅ J³₀, also **dim_{F₂} 𝓙³₀ = 22**;
- der Koszul-Unterraum Koszul_bin hat Dimension 3n − s = 18, also **dim(𝓙³₀ / Koszul_bin) = 4**;
- der Komponenten-Spann 𝓙₁ = span_{F₂}{y_i : y ∈ 𝓙³₀} ⊆ F₂^{20} enthält 𝓗₁ (binäres HP₁, Dimension 18). Da J³₀ / Koszul injektiv in (J / HP₁)³ abbildet (denn J³₀ ∩ HP₁³ = Koszul), gilt dim(𝓙₁ / 𝓗₁) ≤ 2. Wäre dim(𝓙₁ / 𝓗₁) ≤ 1, so wäre dim((𝓙₁ / 𝓗₁)³) ≤ 3 < 4, unmöglich. Also **dim(𝓙₁ / 𝓗₁) = 2** und 𝓙₁ ⊗ F = J.

Wähle binäre Vertreter t₀, t₁ ∈ 𝓙₁ mit 𝓙₁ = 𝓗₁ ⊕ F₂ t₀ ⊕ F₂ t₁. Dann identifiziert sich **W := 𝓙³₀ / Koszul_bin** mit einem **4-dimensionalen Unterraum von F₂² ⊗ P₁**. Für jedes w = (U_{w,0}, U_{w,1}) ∈ W existiert genau ein Q_w = (Q_{w,1}, …, Q_{w,6}) ∈ P₂⁶ mit:
- (Ω): Σ_ν η_t(B_ν) Q_{w,ν}(L_t(X)) = U_{w,0}(L_t(X)) R_t(X)(t₀) + U_{w,1}(L_t(X)) R_t(X)(t₁) (in s², st, t²);
- (Y): Σ_ν ρ_t(B_ν)(X) Q_{w,ν}(P_t) = U_{w,0}(P_t) R_t(X)(t₀) + U_{w,1}(P_t) R_t(X)(t₁) (in s, t).

### 2.3 Eichung, Punktkernbedingung, Geradenzeilen und Bildreduktion

**Hergeleitet.**
- **Eichung:** Der Wechsel t_α ↦ t_α + Σ_ν L_{α,ν}^T B_ν (L_α ∈ P₁) verschiebt Q_{w,ν} um U_{w,0} L_{0,ν} + U_{w,1} L_{1,ν}. Der Eichraum G_W ⊆ P₂⁴ hat Dimension 6, der Quotient A_W = P₂⁴ / G_W Dimension **18**.
- **Punktkernbedingung:** Für jeden Fano-Punkt P sei u_P : W → F₂², u_P(w) = (U_{w,0}(P), U_{w,1}(P)), und K_P = {B ∈ 𝓜 : ρ_t(B) = 0 für alle t ∈ Y_P}. Die K_P summieren direkt (da K_P ⊗ F ⊆ H_P⁰). Für jedes c ∈ ker u_P verschwindet die rechte Seite von (Y) auf Y_P, also liegt Σ_ν (Σ_w c_w Q_{w,ν}(P)) B_ν in K_P. In einer an ⊕_P K_P ⊕ Komplement angepassten binären Basis liegt jedes Q_ν für ν ∈ K_P in W_P (alle ε_{P'} = 0 für P' ≠ P) und jedes Komplement-Q_ν in W₀ (alle ε_P = 0). Hierbei ist ε_P(Q) ∈ (ker u_P)* die Auswertung von Q_w(P) auf ker u_P.
- **Geradenbedingung und augmentierte Zeile:** Auf jeder Ω-Geraden L = span(a, b) mit Normale N = a × b und η ∈ F₂⁶ müssen zwei Linearformen ℓ₀, ℓ₁ : L → F₂ existieren mit
  Q_w^η(sa+tb) = U_{w,0}(sa+tb)(sℓ₀(a)+tℓ₀(b)) + U_{w,1}(sa+tb)(sℓ₁(a)+tℓ₁(b))
  für alle w ∈ W (Koeffizienten s², st, t²). Die 22-spaltige augmentierte Zeile lautet (N ⊗ η ; φ_w(η, ℓ)) mit
  φ_w(η, ℓ) = bil(Q_w^η)(b, a) + U_{w,0}(b) ℓ₀(a) + U_{w,1}(b) ℓ₁(a).
  Die 18 Koszul-Syzygien und die 4 Lifts w ∈ W spannen J³₀ auf; Injektivität von Θ verlangt **Rang 22**.
- **Bildreduktion:** Wie in m19 §3 liefert ein Basiswechsel in F₂⁶ auf dim B_Q = j ≤ 6 und 6 − j Nullkoordinaten die exakte Rangformel aug_rk(Sechsermodell) = aug_rk(B_Q) + 3(6 − j). Notwendig für Rang 22 ist also aug_rk(B_Q) ≥ 3j + 4 (für j = 6: Rang 22).
- **Kubischer Kern R_W:** Für jedes (L_w) ∈ R_W := {(L_w) ∈ P₁⁴ : Σ_w L_w U_{w,0} = Σ_w L_w U_{w,1} = 0 in P₂} liegt Σ_w L_w Q_w im formalen Kern von H ⊗ P₃ → C. Durch Lemma F muss der X₀X₁X₂-Koeffizient auf R_W injektiv sein.

**Nachgerechnet** (`verify.py` Teile A–B): Auf allen 7 Bahnen (und auf m = 19) sind Basisunabhängigkeit über alle 6 geordneten Basen aller 7 Geraden sowie die Linearität der Eichverschiebung φ(g) in N erfüllt.

---

## 3. Klassifikation der sieben GL₂(F₂) × GL₃(F₂)-Bahnen

**Nachgerechnet** (`verify.py` Teil B): Das orthogonale Komplement W^⊥ ⊆ M_{2×3}(F₂) ist ein 2-dimensionaler Unterraum; es gibt exakt 651 solche Unterräume. Unter GL₂(F₂) × GL₃(F₂) (Ordnung 6 · 168 = 1008) zerfallen sie in genau **7 Bahnen**:

| Orbit | Größe | \|Stab\| | W^⊥ (Basis) | W (Basis) | dim W₀ | dim W_P (P = 1..7) | dim R_W | eval_rk (0,1,2) | ker_l ≠ 0 |
|---:|---:|---:|---|---|---:|---|---:|---|---|
| 0 | 21 | 48 | (x₁,0), (x₀,0) | (0,x₂), (0,x₁), (0,x₀), (x₂,0) | 1 | [4,4,4,3,3,3,3] | 3 | (0,3,4) | N=4: 2 |
| 1 | 7 | 144 | (0,x₀), (x₀,0) | (0,x₂), (0,x₁), (x₂,0), (x₁,0) | 2 | [6,4,4,4,4,4,4] | 2 | (1,0,6) | – |
| 2 | 126 | 8 | (0,x₀), (x₁,0) | (0,x₂), (0,x₁), (x₂,0), (x₀,0) | 2 | [5,5,4,4,4,4,4] | 2 | (0,2,5) | – |
| 3 | 63 | 16 | (x₁,x₀), (x₀,0) | (0,x₂), (0,x₁), (x₁,x₀), (x₂,0) | 3 | [6,5,5,5,5,5,5] | 2 | (0,1,6) | – |
| 4 | 252 | 4 | (x₁,x₀), (x₂,0) | (0,x₂), (0,x₁), (x₁,x₀), (x₀,0) | 3 | [5,5,5,6,5,5,5] | 1 | (0,1,6) | – |
| 5 | 14 | 72 | (x₀,x₁), (x₀+x₁,x₀) | (0,x₂), (x₀+x₁,x₁), (x₁,x₀), (x₂,0) | 4 | [6,6,6,6,6,6,6] | 2 | (0,0,7) | – |
| 6 | 168 | 6 | (x₀,x₁), (x₂,x₀) | (0,x₂), (x₀,x₁), (x₂,x₀), (x₁,0) | 4 | [6,6,6,6,6,6,6] | 0 | (0,0,7) | – |

In allen 7 Bahnen gilt **dim G_W = 6**, **dim A_W = 18**, und ε : A_W → ⊕_P (ker u_P)* ist **surjektiv**, sodass dim W₀ = 18 − Σ_P dim(ker u_P). Zudem gilt überall die exakte Zerlegung (nachgerechnet in `verify.py` Teile A–B):

(adm(N) + W₀) / W₀ = ⊕_{P ∉ N} (W_P / W₀)   für alle 7 Fano-Geraden N.

---

## 4. Auswertung des Tests: Ausschlüsse und Bruchstelle

### 4.1 Der Fall W₀ ⊆ B (k₀ = d₀) — in allen 7 Bahnen ausgeschlossen

**Nachgerechnet** (`exact_check.cpp` Teil 1): Für jedes B mit W₀ ⊆ B (j ≤ 6) ergibt sich eine exakte Zeilenzahl (rows = 4j − 4 bei m = 19, rows = 4j − 2 bei m = 20) und **aug_rk(B) ≤ 4j − 4 ≤ 20 < 22** (bzw. ≤ 20 < 21 bei m = 19):

| Modell | d₀ | aufgezählte Räume (W₀ ⊆ B) | rows(j=6) | max_rk(j=6) | Zielrang |
|---|---:|---:|---:|---:|---:|
| m19 (Positivtest) | 1 | 14 288 | 20 | 20 | 21 |
| m20 Orbit 0 | 1 | 107 776 | 22 | 20 | 22 |
| m20 Orbit 1 | 2 | 20 296 | 22 | 20 | 22 |
| m20 Orbit 2 | 2 | 15 956 | 22 | 20 | 22 |
| m20 Orbit 3 | 3 | 2 044 | 22 | 20 | 22 |
| m20 Orbit 4 | 3 | 2 044 | 22 | 20 | 22 |
| m20 Orbit 5 | 4 | 218 | 22 | 20 | 22 |
| m20 Orbit 6 | 4 | 218 | 22 | 20 | 22 |

### 4.2 Orbit 0 — durch Projektion auf m = 19 ausgeschlossen

**Hergeleitet.** In Orbit 0 hat W die Basis (0, x₂), (0, x₁), (0, x₀), (x₂, 0). Die ersten drei Komponenten betreffen ausschließlich τ₁ und l₁, und jede Punktbedingung Q_ν ∈ W_P^{Orbit 0} erzwingt (Q₀, Q₁, Q₂)_ν ∈ W_P^{m19}. Damit liegt die Projektion jeder zulässigen Orbit-0-Zeile auf die ersten 21 Spalten (N ⊗ η ; φ₀, φ₁, φ₂) im Zeilenraum eines zulässigen m19-Modells. Nach dem gegengelesenen m19-Satz (Opus #1985) hat diese Projektion Rang höchstens 20. Die eine verbleibende Spalte φ₃ erhöht den Rang um höchstens 1, also gilt **aug_rk ≤ 21 < 22** für alle 16 785 723 Bildräume von Orbit 0. (Stichprobe nachgerechnet in `verify.py` Gegenprobe 2.)

### 4.3 Die exakte (B₀, T)-Siebung: Orbit 5 ausgeschlossen, Orbit 6 mit zwei Gegenmodellen

**Hergeleitet.** Sei B ⊆ A_W von Elementen aus ∪_P W_P erzeugt, dim B = 6, B₀ := B ∩ W₀, k₀ := dim B₀, r := 6 − k₀, und S_N := adm(N) ∩ W₀. In Orbits 1–6 gilt ker_l = 0 auf allen sieben Geraden, also dim sol(B, N) = dim(B ∩ adm(N)). Die Projektion π_N : B ∩ adm(N) → (B + W₀)/W₀ hat Kern B₀ ∩ S_N und Bild in V_N := ⊕_{P ∉ N} ((B ∩ W_P) + W₀)/W₀ (wegen der Zerlegung aus §3). Summieren über alle sieben Geraden (jeder Punkt meidet genau vier Geraden) liefert:

rows(B) = Σ_N dim(B ∩ adm(N)) ≤ U(B₀, 6) := Σ_N dim(B₀ ∩ S_N) + 4(6 − k₀).

Soll aug_rk(B) ≥ 22 gelten, so ist slack := U(B₀, 6) − 22 ≥ 0, und die Menge T := {N : im π_N ≠ V_N} erfüllt \|T\| ≤ slack. Für jedes N ∉ T und jedes P ∉ N muss dann B ∩ W_P ⊆ (adm(N) ∩ W_P) + B₀ gelten (Modulargesetz, da B₀ ⊆ W₀ ⊆ W_P). Definiert man G_P(B₀, T') := ⋂_{N ∉ T', P ∉ N} ((adm(N) ∩ W_P) + B₀) für ein T' ⊇ T der Größe slack, so ist notwendig:

Σ_P dim(G_P(B₀, T') / B₀) ≥ 6 − k₀.

**Nachgerechnet** (`exact_check.cpp` Teil 2, nach der Erzeugendenfunktion insgesamt 275 298 498 094 Bildräume je Bahn):

- **Orbit 5 (vollständig ausgeschlossen):**
  - k₀ = 0, 1, 3: **0** überlebende Paare (B₀, T');
  - k₀ = 2: **3** überlebende Paare mit slack = 0 und Σ dim(G_P/B₀) = 4, also genau 3 eindeutige Räume B; maximaler Rang **19/22**;
  - k₀ = 4: 218 Räume, maximaler Rang **20/22** (§4.1).
  - Damit gilt **aug_rk ≤ 21 < 22** für alle 275 298 498 094 Bildräume von Orbit 5.

- **Orbit 6 (vollständig klassifiziert — Bruchstelle):**
  - k₀ = 0, 1, 3: **0** überlebende Paare (B₀, T');
  - k₀ = 4: 218 Räume, maximaler Rang **20/22** (§4.1);
  - k₀ = 2: **genau zwei** überlebende Paare mit slack = 0 und Σ dim(G_P/B₀) = 4, also zwei eindeutige Räume B (**CM #1** und **CM #2**), und **beide erreichen aug_rk = 22/22**.

### 4.4 Orbits 1–4 (k₀ < d₀)

**Nachgerechnet** (`exact_check.cpp` Teil 2): Bei k₀ < d₀ verbleiben folgende Anzahlen überlebender (B₀, T')-Paare (mit max U = 23 oder 24): Orbit 1 (18 bei k₀=0, 21 bei k₀=1), Orbit 2 (17, 14), Orbit 3 (6, 23, 8), Orbit 4 (6, 21, 8). Weil Orbit 6 den Test bereits mit zwei expliziten Rang-22-Gegenmodellen widerlegt, wurde keine vollständige Unterraumaufzählung in diesen vier Bahnen mehr durchgeführt. Eine vorausgehende C++-Stichprobensuche (Simulated Annealing, 6 000 Neustarts je Bahn, nicht Teil von `run.sh`) lieferte in allen Bahnen 1–4 höchstens Rang 21/22. **Vermutet:** Auch Orbits 1–4 könnten bei vollständiger Aufzählung unter 22 bleiben; das ist jedoch nicht hergeleitet und ändert nichts am Nicht-Ausschluss durch Orbit 6.

---

## 5. Die Bruchstelle: explizite Gegenmodelle CM #1 und CM #2 in Orbit 6

In Orbit 6 gilt W = {w₀ = (0, x₂), w₁ = (x₀, x₁), w₂ = (x₂, x₀), w₃ = (x₁, 0)}, mit dim R_W = 0 (also HP₃ = C, das heißt H ⊗ P₃ ≅ C, Dimension 60 = 60). Folglich gilt HP₃\|_Y = S\|_Y = ⊕_P H\|_Y_P, was Σ_P dim H\|_Y_P = 38 und damit **Σ_P dim H_P⁰ = 4** erzwingt.

**Nachgerechnet** (`verify.py` Teil C): Die beiden einzigen Rang-22-Bildräume in Orbit 6 lauten (Quadrikkomponenten in der Reihenfolge [w₀, w₁, w₂, w₃]; Rollen: Q₀, Q₁ ∈ W₀, Q₂ ∈ W_{P₁}, Q₃ ∈ W_{P₃}, Q₄ ∈ W_{P₅}, Q₅ ∈ W_{P₇}):

**CM #1** (Kodierung `[0x24024, 0xcc0, 0x2b9, 0x880, 0x4000e0, 0x820]`):
- Q₀ ∈ W₀: `[x₂²+x₁x₂, 0, x₂²+x₁x₂, 0]`
- Q₁ ∈ W₀: `[0, x₀²+x₁²+x₀x₂+x₁x₂, 0, 0]`
- Q₂ ∈ W_{P₁}: `[x₀²+x₀x₁+x₀x₂+x₁x₂, x₁²+x₀x₁, 0, 0]`
- Q₃ ∈ W_{P₃}: `[0, x₁²+x₁x₂, 0, 0]`
- Q₄ ∈ W_{P₅}: `[x₁x₂, x₀²+x₁², 0, x₀x₂]`
- Q₅ ∈ W_{P₇}: `[x₁x₂, x₁x₂, 0, 0]`

**CM #2** (Kodierung `[0x242b0, 0xc30, 0x440440, 0xa28, 0x24000, 0xa80]`):
- Q₀ ∈ W₀: `[x₀x₂+x₁x₂, x₁²+x₀x₁, x₂²+x₁x₂, 0]`
- Q₁ ∈ W₀: `[x₀x₂+x₁x₂, x₀x₂+x₁x₂, 0, 0]`
- Q₂ ∈ W_{P₁}: `[0, x₀²+x₀x₂, 0, x₀²+x₀x₂]`
- Q₃ ∈ W_{P₃}: `[x₀x₁+x₁x₂, x₀x₁+x₁x₂, 0, 0]`
- Q₄ ∈ W_{P₅}: `[0, 0, x₂²+x₁x₂, 0]`
- Q₅ ∈ W_{P₇}: `[0, x₁²+x₀x₁+x₁x₂, 0, 0]`

Nachgerechnete Eigenschaften beider Modelle (**nachgerechnet** in `verify.py` Teil C):
- dim B = 6, dim(B ∩ W₀) = 2; die vier Punktkern-Koordinaten sitzen auf der affinen Ebene X₀ = 1 (P ∈ {1, 3, 5, 7}), also **Σ_P dim K_P = 4** (passend zu Σ_P dim H_P⁰ = 4).
- Das Bild von S/HP₂ in H/(⊕_P K_P) ≅ span{Q₀, Q₁} hat vollen Rang **2/2** (CM #1: e(i,0) = [(0,1),(0,0),(1,0)], e(i,1) = [(1,0),(0,1),(0,0)]; CM #2: e(i,0) = [(0,1),(0,0),(1,1)], e(i,1) = [(1,1),(0,1),(0,0)]), und alle W-Relationen verschwinden.
- dim R_W = 0, die kubische Kernbedingung ist leer erfüllt.
- Zulässige Zeilen je Gerade (N = 1..7): **[4, 3, 3, 3, 3, 3, 3]**, insgesamt **22 Zeilen** (alle mit η ≠ 0), formale Polynomidentität auf allen 3 Punkten jeder Geraden erfüllt, basisunabhängig über alle 6 geordneten Basen jeder Geraden.
- Koszul-N-Teil hat Rang **18/18**; voller augmentierter Rang ist **22/22** (auch nach Eichverschiebung).

**Warum der Test hier bricht (hergeleitet).** Bei m = 19 galt dim W₀ = 1, und das Unterschreiten von W₀ (k₀ = 0) reichte wegen der Starrheit von W = P₁ nicht für Rang 21. Bei m = 20 in Orbit 6 gilt dim W₀ = 4, und W₀ selbst hat zwei globale Zeilenrelationen (rows = 14, rk = 12). Beim Übergang auf den 2-dimensionalen Unterraum B₀ ⊂ W₀ (k₀ = 2) mit vier Ergänzungen auf der affinen Ebene X₀ = 1 verschwindet jeder Überschuss (U(B₀, 6) = 22, slack = 0), **zugleich brechen die beiden globalen Relationen von W₀ auf**, sodass alle 22 Zeilen unabhängig werden. Es wird **nicht behauptet**, dass CM #1 oder CM #2 von einer Brent-Zerlegung realisiert werden; sie belegen lediglich, dass die lokalen Punkt-, Linien- und Rangbedingungen des verallgemeinerten Bildraumtests keinen Widerspruch mehr erzwingen.

---

## 6. Reproduktion und Gegenproben

Verzeichnis: `erkundung/char2-allgemein/antigravity-m20-bildraum/`. Aufruf: `sh run.sh` (POSIX, Python 3 Standardbibliothek + `g++ -O3 -std=c++17`, Laufzeit unter 15 Sekunden, Rückgabecode 0, Vergleich gegen `ref/verify.txt` und `ref/exact_check.txt`).

Gegenproben in `run.sh`:
1. **Positivtest m = 19** (`verify.py` Teil A und `exact_check.cpp` Teil 1): reproduziert dim G = 3, dim A = 15, dim W₀ = 1, dim W_P = 3, aug_rk(W₀) = 0/6, aug_rk(W_{P₁}) = 8/12 und alle 14 288 Räume mit W₀ ⊆ B (max_rk = 20/21).
2. **Absichtlich verfälschte Bedingung — weggelassener `st`-Koeffizient:**
   - `verify.py` Gegenprobe 1 (m19 W₀ ohne `st`): Rang springt von 0/6 auf **6/6**, **28 Basisabweichungen**.
   - `verify.py` Gegenprobe 3 (m20 Orbit 6 W₀ ohne `st`): Rang springt von 12/16 auf **16/16**.
   - `exact_check.cpp` Teil 1: bei m19 (W₀ ⊆ B, j = 6) ergeben sich **9 198 / 9 198** falsche Rang-21-Treffer; bei m20 Orbit 5 (W₀ ⊆ B, j = 6) **196 / 196** falsche Rang-22-Treffer.
3. **Orbit-0-Projektion auf m = 19** (`verify.py` Gegenprobe 2): direkte Verifikation der Inklusion der 21-Spalten-Projektion im m19-Zeilenraum (19 ≤ 19).
4. **Eich- und Basiswechselkontrolle** (`verify.py` Teile A–C): alle 6 geordneten Basen aller 7 Geraden sowie Eichverschiebung von CM #1 und CM #2.

**Ausblick (vermutet).** Um das straffe Profil (0, 0, 0, 4, 6) bei m = 20 dennoch zu entscheiden, müsste Orbit 6 (und ggf. Orbits 1–4) mit einer Bedingung jenseits des reinen Bildraumtests angegriffen werden — etwa durch Einbeziehung der expliziten Paarungen/Brent-Gleichungen in HP₄ oder einer gezielten Auswertung der beiden Gegenmodelle CM #1 und CM #2 auf den 76 Y-Stellen.

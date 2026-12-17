Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung „Kanalzerlegung und ⟨3,3,m⟩ ≥ 6m + 3“, Leser 1 (Claude Code, Opus 5.5)

Auftrag: `erkundung/format-npm/auftrag-gegenlesung-kanalzerlegung.md`, Abschnitt „Leser 1“. Gegenstand: F = `erkundung/format-npm/fable-delta-positiv.md`, E1 = `erkundung/format-npm/chatgpt-333-plus-zwei-machbarkeit.md` §2, E2 = `erkundung/format-npm/chatgpt-333-delta-eins-ausschluss.md`.

## Urteil

| Punkt | Gegenstand | Urteil |
|---|---|---|
| 1 | (KZ), F §2: ι ≤ (a − 1)t′, κ ≤ d·ι, ρ ≥ a·d − (a − 1)t′, dazu (KZ) 5 | **trägt.** Alle fünf Teilaussagen habe ich Schritt für Schritt nachgerechnet (§1). |
| 2 | (DK): (L12), (MAC2), (K) und (AS) im einzelnen Kanal | **trägt.** Die Beweise von (GI), (L12) und (MAC2) benutzen nur einen Unterraum, zwei vertauschende Diagonaloperatoren und P^τ = J^τ + q₁J^τ + q₂J^τ. (AS) greift über C^τ_k ⊆ C_k. Die Schwelle m ≥ 24 habe ich nachgerechnet (§2). |
| 3 | (KS), F §§3–5, besonders §5.2 | **trägt.** π, M^τ(Z) = F·π, P^{τ₁} ∩ P^{τ₂} = F·π, die Formeln g^τ = ĝ + 2r_τ − 1 und g = 2ĝ + 2σ′ − 1, Schritt 1 (gemeinsamer Eigenvektor), Schritt 2 ((L12) im Quotienten) und (INV) stimmen. Die Zählung bei g ≤ 3 ist vollständig (§3). |
| 4 | E1: dünne Rückkehr und Δ = 0 mit Lemma B | **trägt**, relativ zur Grundlage (Fable: (Bil), (K), (AS), Lemma A, Lemma B). Schwellen: g ≤ 2 fällt ab m ≥ 6 (E1 sagt m ≥ 7), Δ = 0 fällt ab m ≥ 34 (§4). |
| 5 | E2: Δ = 1, Hüllenfassung von Lemma B; F §6.2 | **trägt**, relativ zur Grundlage und zum Blockbudget (BLOCK) aus (K-DG), also zu Mirandola–Zémor Thm. 3.3. Dieser Eingang steht nicht in der Grundlage des Auftrags. Die Hüllenfassung von Lemma B stimmt: Schritt 1 braucht nur S′ ⊗ T* ⊆ R und S′ ⊆ S₀ ⊗ F, die Schritte 2 bis 4 nur den konstanten Quotienten. F §6.2 rechnet dasselbe nach. Schwelle m ≤ 147 bestätigt (§5). |
| 6 | Zusammensetzung, F §6 | **trägt.** Für r = 6m + 2 und m ≥ 148 decken g ≤ 2, Δ = 0, Δ = 1 und Δ = 2 mit der Bilanz alle Fälle ab. Es fehlt keiner (§6). |
| 7 | (CH), F §7, und Nachzählung der Restprofile aus V-NPM | **trägt.** Die Herleitung stimmt, ebenso die Tabelle in F §7. Nachzählung (§7): bei n = 6, p = 3 fallen alle Restprofile (4 bei m = 6, 5 bei 7 ≤ m ≤ 20). Bei n = p = 4 fallen 9 von 12 (m = 6) bzw. 10 von 13 (7 ≤ m ≤ 20). Es bleiben drei Profile: die zwei mit w = 2, B_* = 3 und das Profil l = 7, k = 5, w = 1, B_* = 4. |

**hergeleitet (Gesamtbild).** Ich habe in keinem der sieben Punkte einen Fehler gefunden. Damit folgt R_K(⟨3,3,m⟩) ≥ 6m + 3 für jedes m ≥ 148 und jeden Körper K, relativ zu `erkundung/fable-333-plus-eins.md`, S1 §§3–7 und dem Kneser-Blockbudget aus `erkundung/format-npm/antigravity-stapleton-potential.md` §2.1 (Mirandola–Zémor). Das ist das Urteil eines Lesers, kein Status.

## 0. Lesestand, Gelesenes, Rahmen

**Lesestand.** `main` bei `66efa76` (Merge von #1481). Das ist der erste Commit auf `main`, der den Auftrag und F enthält. F kam mit `98b6f64` (Merge von #1478), der Auftrag mit `66efa76`.

**Gelesen.** `CLAUDE.md`; der Auftrag; F, E1 und E2 vollständig; `versuche/V-NPM-kneser-rest-gross-j.md`; aus der Grundlage `erkundung/fable-333-plus-eins.md` §§1, 3–6 und S1 = `erkundung/format-npm/chatgpt-stapleton-plus-eins.md` §§3–6. Für Punkt 5 und 7 außerdem: `erkundung/format-npm/antigravity-stapleton-potential.md` §2.1.1 (Blockzerlegung, (BLOCK), Blockauswahl), `erkundung/format-npm/chatgpt-stapleton-plus-zwei.md` (S2) §§1–3 und §§5.1–5.3 (die Filter der Profilabzählung) und `erkundung/format-npm/opus-gegenlesung-stapleton-kdg.md` §§1, 6, 7. Die letzte Datei habe ich nur gelesen, um die Filterliste der Abzählung abzugleichen. Ihre Urteile übernehme ich nicht.

**Nicht gelesen.** `PROTOKOLL.md`, `STATUS.md`, `LOG.md`, `pruefvermerke/`, `archiv/`. Der Auftrag liegt außerhalb der Stufen und nennt nur `CLAUDE.md`. Ebenfalls nicht gelesen: die Antwort von Leser 2, die Lesenotizen des Begleitchats und `chatgpt-333-delta-zwei-zwischenstand.md`.

**Rahmen.** Keine Fremdmodelle, keine Subagenten, kein Lean. Zwei Rechenblöcke von zusammen unter fünf Minuten (§8). Aus dem Projektgedächtnis wurde mir nichts eingeblendet. Ich habe nichts hineingeschrieben.

## 1. Punkt 1: (KZ), F §2

**hergeleitet (Teil 1).** row M ⊇ S′ ⊗ T* gibt ker M ⊆ Z ⊗ T. Die Kodimension ist a(nm − dim S′) − (a·nm − rk M) = rk M − a·dim S′ = t′. Der Kern ker M^i = {ζ : ζ ⊗ τ_i ∈ ker M} liegt in Z und ist der Kern von Z → (Z ⊗ T)/ker M. Das Ziel hat die Dimension t′, also dim P^i = nm − dim ker M^i ≤ dim S′ + t′. Das stimmt.

**hergeleitet (Teil 2).** P = Σ_i P^i, weil M(X ⊗ U) = Σ_i M^i(X ⊗ Y) ist. Also ι = Σ_i dim P^i − dim P ≤ a(dim S′ + t′) − (a·dim S′ + t′) = (a − 1)t′. Das stimmt.

**hergeleitet (Teil 3).** B = ⊕_i B^i ist direkt, weil η ↦ B_η injektiv ist. Die Zerlegung q_c B_η = Σ_i β_{c,i} mit β_{c,i} ∈ B^i ist daher eindeutig und linear in η. Das Tupel (q_c B_{η_i} − β_{c,i})_i liegt in ⊕_i P^i (B^i ⊆ P^i) und hat die Summe 0, liegt also in N_⊕. Der Kern von D_R → N_⊕^d besteht aus den η mit q_c B_{η_i} ∈ B^i für alle c und i, also aus ⊕_i D^i. Umgekehrt liegt ⊕_i D^i in D_R. Es folgen 0 ≤ κ ≤ d·ι. Das stimmt.

**hergeleitet (Teil 4).** Ψ : ⊕_i P^i/B^i → P/B ist surjektiv. Ein Element (p_i) liegt genau dann im Kern, wenn Σ p_i = β ∈ B gilt. Mit β = Σ β_i ist (p_i − β_i) ∈ N_⊕ ein Vertreter derselben Klasse. Der Kern ist also das Bild von N_⊕. Die Abbildung N_⊕ → ker Ψ hat den Kern N_⊕ ∩ ⊕_i B^i = 0, weil B direkt ist. Also dim ker Ψ = ι, und aus F_x = Ψ ∘ ⊕_i F^i_x folgt rk F_x ≥ Σ_i rk F^i_x − ι. Zu ρ_i ≥ d: B^i hat d unabhängige Koordinatenzeilen (m ≥ d). Ein x ≠ 0 über F, dessen linke Formen dort verschwinden, gibt es wegen dim X = d + 1. Nach (SN) ist q_x auf B^i injektiv, also rk F^i_x = m − dim(q_x B^i ∩ B^i) ≥ d. Die Mengen {x : rk F^i_x = ρ_i} sind nichtleer und Zariski-offen. Ihr Schnitt ist also nichtleer, und das gibt ρ ≥ Σ_i ρ_i − ι ≥ a·d − (a − 1)t′. Das stimmt.

**hergeleitet (Teil 5).** Ist ι = 0, so ist κ = 0, D_R = ⊕_i D^i und F_x = ⊕_i F^i_x. Für die Kette habe ich die Zerlegung eigens geprüft. Es gilt C_j = {v ∈ C_{j−1} : q_c v ∈ C_{j−1} für alle c}: „⊆“ zählt Monomgrade, „⊇“ ist (GI). Per Induktion folgt C_j = ⊕_i C^i_j, denn für v_i ∈ C^i_{j−1} liegt q_c v_i in B^i, und die Zerlegung in B = ⊕ B^i ist eindeutig. Bei t′ = 0 ist ker M^i = Z für jedes i. Die Abbildung φ : M^i(ζ) ↦ M^{i′}(ζ) ist ein Isomorphismus P^i → P^{i′} mit φ(B^i) = B^{i′} und φ(q_x B^i_y) = M^{i′}(x ⊗ y) = q_x φ(B^i_y). Per Induktion bildet φ dann C^i_k auf C^{i′}_k ab. Die Teilbarkeit durch a folgt. Das stimmt.

**hergeleitet (Nebenbemerkung, kein Einwand).** Der Satz „φ vertauscht mit jeder Multiplikation q_x, soweit sie in P^i bleibt“ in F (Zu 5.) ist allgemeiner, als ich ihn nachgerechnet habe. Gebraucht und nachgerechnet ist die Aussage für Elemente von B^i und für die Kette. Mehr braucht (KZ) 5 nicht.

## 2. Punkt 2: (DK)

**hergeleitet (Übertragung).** Die Kanalschichten sind V^τ_0 = P^τ/J^τ, V^τ_1 = J^τ/C^τ_0 und V^τ_j = C^τ_{j−2}/C^τ_{j−1}. Die Abbildungen t_i : V^τ_{j+1} → V^τ_j sind wohldefiniert, denn aus v ∈ C^τ_j folgt q_i v ∈ C^τ_{j−1} durch Zählen der Grade. Die Beweise in Fable §4.1 und §4.2 benutzen nur dreierlei: (GI), die Vertauschbarkeit und für (L12) die Surjektivität von J^τ ⊕ J^τ → P^τ/J^τ, (v₁, v₂) ↦ q₁v₁ + q₂v₂. Sie kommt aus P^τ = 𝒜J^τ. (GI) im Kanal ist die Definition von C^τ_k, wie F sagt. (MAC2) Schritt (a) bis (c) braucht zusätzlich nur, dass F unendlich ist. (K) folgt wie bei Fable. Es ist C^τ_k ⊆ C_k, weil J^τ ⊆ J ist, also greift (AS) mit der Schranke 2m. (L12), (MAC2), (K) und (AS) gelten damit im Kanal.

**hergeleitet (Zahlen).** Es gilt l^τ = dim P^τ − m ≤ dim S′ + t′ − m = (l + t′)/2 ≤ (m + 3)/2 und s^τ = m − (l^τ + g^τ)/2 ≥ (3m − 7)/4. Bei g^τ = 0 ist V^τ_j = 0 für j ≥ 2, also C^τ_k = C^τ_0 ≠ 0 für jedes k, gegen (AS). Bei g^τ ∈ {1, 2} ist C^τ_k ≠ 0 für k = ⌊(s^τ − 1)/g^τ⌋. Eigene Suche über (t′, l, l^τ, g^τ) (Block 2, §8): offen bleiben m ≤ 21 und m = 23, ab m = 24 ist jeder Fall geschlossen. Das gilt mit und ohne die Paritätsbedingung l ≡ t′ (mod 2). Grenzfall m = 23: l^τ = 12, g^τ = 2, s^τ = 16, k = 7 und C(10, 2) = 45 ≤ 46. Die Bemerkung C(k + 3, 2) ≤ m (Abbildung nach J^τ) stimmt ebenfalls. F benutzt sie nicht.

## 3. Punkt 3: (KS), F §§3–5

**hergeleitet ((KB)).** Es gilt l = l^{τ₁} + l^{τ₂} − ι und h = h^{τ₁} + h^{τ₂} − κ mit κ = s − s^{τ₁} − s^{τ₂}. Daraus folgt g = g^{τ₁} + g^{τ₂} − 2κ + ι. Mit (KZ) 2 und 3 bei a = d = 2 ist 0 ≤ κ ≤ 2ι und ι ≤ t′. Das stimmt.

**hergeleitet (§4, t′ = 0).** Nach (KZ) 5 ist g = 2g^τ. Aus g ≤ 4 folgt g^τ ≤ 2, und (DK) gibt m ≤ 23. Das stimmt.

**hergeleitet (§5, Aufbau).** Bei t′ = 1 ist ker M eine Hyperebene in Z ⊗ T, und Λ sowie λ sind wohldefiniert. Es gilt K_τ = ker λ_τ, weil ker M^τ ⊆ Z ist (KZ 1). Weil Z ⊗ T von den ζ ⊗ τ erzeugt wird, ist λ ≠ 0.

**hergeleitet (§5.1).** Aus M^{τ₁}(ζ₁) = M^{τ₂}(ζ₂) folgt ζ₁ ⊗ τ₁ − ζ₂ ⊗ τ₂ ∈ ker M ⊆ Z ⊗ T. Also liegen ζ₁ und ζ₂ in Z, und Λ gibt λ_{τ₁}(ζ₁) = 0. Damit ist ι = 0 und nach (KB) κ = 0, also g = g^{τ₁} + g^{τ₂}. Aus g ≤ 5 folgt min g^τ ≤ 2. Das stimmt.

**hergeleitet (§5.2, π, zu F §10 Punkt 1).** λ ist injektiv, also sind λ_{τ₁} und λ_{τ₂} unabhängig, und ζ₁, ζ₂ existieren. Es ist Λ(ζ₂ ⊗ τ₁ + ζ₁ ⊗ τ₂) = 1 − 1 = 0, also M^{τ₂}(ζ₁) = −π. Es gilt Z = Z⁺ ⊕ span(ζ₁, ζ₂), und M^{τ₁}, M^{τ₂} verschwinden auf Z⁺. Daraus folgt M^τ(Z) ⊆ F·π für jedes τ. Für τ ≠ 0 ist λ_τ ≠ 0, also K_τ ≠ Z und M^τ(Z) = F·π. Damit ist dim P^τ = 3m − dim K_τ = dim S′ + 1, und ι = 2(dim S′ + 1) − (2·dim S′ + 1) = 1 gibt P^{τ₁} ∩ P^{τ₂} = F·π für jede Basis. Die Bedingung „K_τ ≠ Z für jedes τ ≠ 0 über F“ aus F §10 ist genau die Injektivität von λ. Das stimmt.

**hergeleitet (§5.2, Z ∩ x₀ ⊗ Y = 0 und π ∉ J^τ).** Die Linearform τ ↦ λ_τ(x₀ ⊗ y) auf dem zweidimensionalen T hat eine Nullstelle τ ≠ 0. Dort ist u ⊙ b^τ(y) = 0. Weil b injektiv ist, folgt y = 0. Der Schluss auf π ∉ J^τ stimmt ebenfalls.

**hergeleitet (§5.2, die beiden Formeln, zu F §10 Punkt 2).** T_i ist eindeutig, weil Z ∩ x₀ ⊗ Y = 0 ist, und linear. ω_i ist linear in y und τ. Weiter gilt l⁰ = dim S′ − m = (l − 1)/2, und ĝ ≥ 0 folgt aus der Surjektivität von (Y/Ŷ₀)² → (X ⊗ Y)/(Z ⊕ x₀ ⊗ Y).

- Kanal: q_i u ⊙ b^τ(y) ∈ J^τ heißt x_i ⊗ y − x₀ ⊗ y′ ∈ K_τ ⊆ Z. Das ergibt y ∈ Ŷ₀, y′ = T_i y und ω_i(y, τ) = 0, und umgekehrt. Also C^τ_0 = u ⊙ b^τ(ker ρ_τ), h^τ = ĥ + r_τ, l^τ = l⁰ + 1 und g^τ = ĝ + 2r_τ − 1.
- Ganzer Schnitt: Σ_k (x_i ⊗ y_k − x₀ ⊗ y′_k) ⊗ τ_k ∈ ker M ⊆ Z ⊗ T gibt y_k ∈ Ŷ₀ und y′_k = T_i y_k. Wendet man M an, bleibt Σ_k ω_i(y_k, τ_k)·π = 0. Also ist D ≅ {(y₁, y₂) ∈ Ŷ₀² : ρ_{τ₁}(y₁) + ρ_{τ₂}(y₂) = 0}, und es folgen s = 2·dim Ŷ₀ − σ′, h = 2ĥ + σ′ und g = 2ĝ + 2σ′ − 1.
- Probe: Aus den beiden Formeln folgt κ = r_{τ₁} + r_{τ₂} − σ′. Eingesetzt in (KB) gibt das wieder g = 2ĝ + 2σ′ − 1.

**hergeleitet (Zählung).** Im nicht ausgearteten Fall ist g ungerade, und g ≤ 3 heißt g ∈ {1, 3}. Bei g = 3 ist ĝ + σ′ = 2. Die vier Zeilen der Tabelle in F decken alle Fälle ab. In den Zeilen mit ĝ = 0 erzwingt g^τ ≥ 0, dass r_τ ≥ 1 für jedes τ ≠ 0 ist. Hat ein τ den Wert r_τ = 1, greift (DK) an diesem τ. Sonst ist r_τ = 2 für jedes τ, und das ist der Sonderfall. g = 1 gibt g^τ ≤ 1. Das stimmt.

**hergeleitet (Schritt 1).** Aus r_τ = 2 folgen y mit (ω₁, ω₂) = (1, 0) und y′ mit (0, 1). Damit ist q₂π = q₁v₂ − q₂v₁ ∈ 𝒜J^τ = P^τ und ebenso q₁π = q₂v′₁ − q₁v′₂ ∈ P^τ. Das gilt für τ₁ und für τ₂, also q_iπ ∈ F·π. Das stimmt.

**hergeleitet (Schritt 2, zu F §10 Punkt 3).** F·π ist invariant, also ist F^N/F·π ein Modul unter q₁, q₂. Wegen π ∉ J^τ ist J̄^τ ≅ J^τ, und 𝒜J̄^τ = P^τ/F·π. Der Rückkehrraum: q_i u ⊙ b^τ(y) ∈ J^τ + F·π = M^τ(x₀ ⊗ Y + Z) heißt x_i ⊗ y ∈ x₀ ⊗ Y + Z + K_τ = x₀ ⊗ Y + Z, also y ∈ Ŷ₀. Die Zahlen des Quotienten sind l⁰, ĥ und ĝ. Nach (R1) ist q_i v̄ das Bild von u ⊙ b^τ(T_i y). Der zweite Kettenschritt ist also Ŷ₁ = {y ∈ Ŷ₀ : T₁y, T₂y ∈ Ŷ₀}, und (L12) gibt mit ĝ = 0 T_i(Ŷ₀) ⊆ Ŷ₀. 𝔐 ist invariant, und dim 𝔐 = dim Ŷ₀ + 1 ≥ (3m − 1)/4 + 1 ≥ 2. Das stimmt.

**hergeleitet ((INV), zu F §10 Punkt 4).** Die Klassenzerlegung durch Lagrange-Interpolation in einem trennenden q_x stimmt; sie ist dieselbe wie in Fables Lemma A. Fall 1 stimmt: x ≠ 0 mit λ_γ(x) = 0, gegen (SN). Fall 2 stimmt ebenfalls. 𝔐_γ ∩ J^τ = 0 gibt dim 𝔐_γ ≤ 1, und f, f′ haben disjunkte Träger. Daher ist c′f − cf′ ≠ 0 ein Element von J^τ mit Träger in I_γ ∪ I_γ′, und ein x ≠ 0 mit zwei linearen Bedingungen existiert wegen dim X = 3. (SN) gilt für x über F (S1 §3). Damit ist der Sonderfall für jedes m ≥ 1 ausgeschlossen. Das stimmt.

**hergeleitet ((KS)).** §4, §5.1 und §5.2 decken t′ = 0 mit g ≤ 4 und t′ = 1 mit g ≤ 3 ab, ab m ≥ 24. Im ausgearteten Fall decken sie bei t′ = 1 sogar g ≤ 5 ab. Benutzt werden nur (SN), (AS), (L12), (MAC2) und S′ ⊗ T* ⊆ R. Mit S′ = (Wᵀ)^{−1}(G) ist die Inklusion nach (N) und (Z2) aus Fable zulässig, und dann ist t′ = t₁. Das stimmt.

## 4. Punkt 4: E1

**übernommen (Fable §§3–5).** (Bil) für allgemeines e: g + 2ε₁ + 2ε₂ + t₁ = 4e, mit ε₂ = j − dim L = Δ. (K), (AS), Lemma A und Lemma B nehme ich als gegeben.

**hergeleitet (dünne Rückkehr).** Aus g ≤ 2 und l ≤ m + 2 folgen h ≤ (m + 4)/2 und s ≥ (3m − 4)/2. Mit u = ⌊m/2⌋ gibt (K) dim C_u ≥ s − 2⌊m/2⌋ ≥ (m − 4)/2 > 0 für m ≥ 5. Weiter ist C(⌊m/2⌋ + 3, 2) ≥ (m + 5)(m + 3)/8, und das ist größer als 2m genau für (m − 3)(m − 5) > 0. Der Widerspruch gilt also für m ≥ 6, nachgezählt in Block 2. E1 sagt m ≥ 7; das ist richtig und etwas vorsichtig.

**hergeleitet (Δ = 0).** Δ = 0 heißt 𝒜L = L. Lemma A gibt S₀ mit dim S₀ = dim L und S₀ ⊗ F ⊆ S. Lemma B gilt für jedes t₀, hier mit t₀ = t₁ = 8 − g − 2ε₁. Dazu kommen dim L = m − 4 + h + ε₁ und h ≤ (m + 2 + g)/2. Zusammen ergibt das (7/6)m ≤ 61 − (15/2)g − 15ε₁, und bei g ≥ 3 folgt m ≤ 33. Die Zahlen habe ich mit ganzzahligen Abrundungen nachgezählt (Block 2): Das größte nicht ausgeschlossene m ist 33. Aus der Bilanz folgen für m ≥ 34 außerdem 3 ≤ g ≤ 6 und Δ ≤ 2. Das stimmt.

**hergeleitet (Nebenbemerkung).** §3 von E1 (Restprofile und Hindernisse) ist nicht Gegenstand von Punkt 4. F benutzt aus ihm nichts Tragendes.

## 5. Punkt 5: E2 und F §6.2

**übernommen (`antigravity-stapleton-potential.md` §2.1.1, Schritte 1 und 2).** Die Stabilisatorzerlegung G = ⊕_ν G_ν und das Budget Σ_ν(d_ν − 1) ≤ Σ_ν(dim G_ν − dim L^pr_ν) ≤ Δ beruhen auf Mirandola–Zémor Lemma 2.7, 2.10 und Thm. 3.3. Diesen Satz habe ich nicht gegengelesen. Er gehört nicht zur Grundlage dieses Auftrags. Das ist der einzige Eingang von E2 außerhalb der Grundlage.

**hergeleitet (Ausnahmeblock).** L ≠ 0, sonst wäre Δ = 0. Wäre d_ν = 1 auf jedem Block, so wäre jedes f ∈ G_ν ein Element von 𝒦^⊥ mit q_x f = λ_ν(x) f, also ⟨f, q_x κ⟩ = 0 und f ∈ L. Das gäbe G = L, gegen Δ = 1. Also gibt es genau einen Block I mit d_I = 2. Beide Ungleichungen sind Gleichheiten, L = ⊕_ν L^pr_ν, und dim(L ∩ F^I) = b − 1. Das stimmt.

**hergeleitet (konstante Hülle).** Auf gewöhnlichen Blöcken gilt G_ν = 𝒦^⊥ ∩ F^{I_ν} (Rückrichtung wie eben). Die Partition in Blöcke ist eine feste Partition der Indizes, und 𝒦^⊥ = im Wᵀ ist über K definiert. Also sind G_ν und H = 𝒦^⊥ ∩ F^I Skalarerweiterungen von Räumen über K. Es ist G_I ⊆ H, also S′ = (Wᵀ)^{−1}(G) ⊆ S₀ ⊗ F mit dim S₀ = j + h_I − b. Das stimmt.

**hergeleitet (Hüllenfassung von Lemma B, zu F §6.2).** Sei Q = (X_K ⊗ Y_K)*/S₀. Der Kern von R → (Q ⊗ F) ⊗ T* ist R ∩ (S₀ ⊗ F ⊗ T*) und enthält S′ ⊗ T* (Fable (N), (Z2)), hat also mindestens die Dimension 2j. Das Bild hat höchstens die Dimension rk M − 2j = t₁. Q ist konstant, also hat die Matrix aus Fables Schritt 1 Einträge in K[z₁, z₂], und ihre Minoren der Größe t₁ + 1 sind Nullpolynome. Ab hier benutzen die Schritte 1 (Spezialisierung), 2 (sl), 3 ((BR) an Paaren mit p′v = 1) und 4 (L_t bijektiv, direkte Summe der Y_t) nur Q, die Zerlegung über K und die Zahl t₁. Die Inklusion S₀ ⊗ F ⊆ S kommt nirgends vor. Also gilt 3m − dim S₀ ≤ 8t₁ + ⌊m/3⌋. F §6.2 kommt zum selben Schluss; ich stimme ihm zu.

**hergeleitet (untere Schranke).** j = (2m + l − t₁)/2 ≤ 3m/2 + 1 − t₁/2. Mit t₁ = 6 − g − 2ε₁ ≤ 3 folgt h_I − b ≥ 7m/6 − 47/2. Das stimmt.

**hergeleitet (obere Schranke).** In der Basis 1, z von 𝒜_I kann man z nach Verschiebung um eine Konstante auf I koordinatenweise ungleich null wählen, weil F unendlich ist. Ein auf I getragenes f liegt genau dann in L, wenn f ∈ H und zf ∈ H gilt. Also dim(H ∩ z^{−1}H) = b − 1, und daraus |I| − h_I ≥ h_I − b + 1. Die Auswertung X → 𝒜_I hat den Rang 2, also gibt es ein x ≠ 0 mit q_x|_I = 0. Für dieses x gilt q_xJ = a(x) ⊙ b(U) ⊆ P ⊆ 𝒦, nach (SN) hat q_xJ die Dimension 2m, und q_xJ verschwindet auf I. Die Projektion von 𝒦 auf I hat also höchstens den Rang 3m + 2 − 2m = m + 2. Dieser Rang ist |I| − dim(𝒦^⊥ ∩ F^I) = |I| − h_I. Zusammen folgt h_I − b ≤ m + 1. Das stimmt.

**hergeleitet (Schluss).** 7m/6 − 47/2 ≤ m + 1 gibt m ≤ 147. Nachgezählt mit ganzzahligen Abrundungen über alle t₁ ≤ 3 und l ≡ t₁ (mod 2) (Block 2): Das größte nicht ausgeschlossene m ist 147.

## 6. Punkt 6: Zusammensetzung, F §6

**hergeleitet.** Sei r = 6m + 2, also nach dem Streichen von Nullprodukten e = 2. Kürzere Längen schließt Fable für m ≥ 7 aus (Grundlage). (Bil) lautet g + 2ε₁ + 2Δ + t₁ = 8.

| Fall | Werkzeug | ausgeschlossen ab |
|---|---|---|
| g ≤ 2, beliebiges Δ | E1, dünne Rückkehr | m ≥ 6 |
| g ≥ 3, Δ = 0 | E1, Lemma A und B | m ≥ 34 |
| g ≥ 3, Δ = 1 | E2 | m ≥ 148 |
| g ≥ 3, Δ = 2: (g, ε₁, t₁) ∈ {(4, 0, 0), (3, 0, 1)} | (KS) mit S′ = (Wᵀ)^{−1}(G), t′ = t₁ | m ≥ 24 |
| g ≥ 3, Δ ≥ 3 | unmöglich: 2Δ ≤ 8 − g ≤ 5 | — |

Bei Δ = 2 ist g + 2ε₁ + t₁ = 4. Mit g ≥ 3 sind (4, 0, 0) und (3, 0, 1) die einzigen Lösungen. Die erste fällt unter t′ = 0, g ≤ 4, die zweite unter t′ = 1, g ≤ 3. Die Fälle sind vollständig, und es fehlt keiner. Alle Eingänge gelten über jedem Körper. (MAC2) braucht nur, dass F = K(z₁, z₂) unendlich ist. Die Schwelle ist max(7, 6, 34, 148, 24) = 148, sie kommt allein aus Δ = 1. Die Aufzählung der Belegungen bei Δ = 1 in F §6.1 stimmt ebenfalls, ebenso die Aussage, welche davon (KS) mit abdeckt.

## 7. Punkt 7: (CH), F §7, und die Nachzählung

**hergeleitet (Herleitung).** In S1 ist B_* = b + l − a·j = l − a·w und rk M = am + l. Mit S′ = R aus S1 (5) ist t′ = B_*. (KZ) 4 gibt ρ ≥ a·d − (a − 1)B_*. Das ist gleichwertig zu l ≥ a·w + (a·d − ρ)/(a − 1). Weitere Voraussetzungen als m ≥ d gibt es nicht. S1 (12) folgt aus (2) und (6) für jedes e: a·d·e ≥ [a(d − 1) − 1]ρ + aδ + Cq. Für C ≥ 0 und e ≤ d gibt das ρ ≤ a·d²/[a(d − 1) − 1], also (a − 1)B_* ≥ a·d·[(a − 1)(d − 1) − 2]/[a(d − 1) − 1]. Ich habe die fünf Zeilen der Tabelle in F §7 einzeln nachgerechnet:

| n, p | (12) bei e = d | ρ ≤ | (CH) |
|---|---|---:|---|
| 4, 3 | 18 ≥ 3ρ + 2δ | 6 | B_* ≥ 6 − ρ |
| 5, 3 | 32 ≥ 5ρ + 2δ + q | 6 | B_* ≥ 2 |
| 6, 3 | 50 ≥ 7ρ + 2δ + 2q | 7 | B_* ≥ 3 |
| 4, 4 | 27 ≥ 5ρ + 3δ + q/2 | 5 | 2B_* ≥ 9 − ρ, also B_* ≥ 2, bei ρ = 3 B_* ≥ 3 |
| 5, 4 | 48 ≥ 8ρ + 3δ + 2q | 6 | B_* ≥ 3 |

Die Teilbarkeit bei B_* = 0 ist (KZ) 5. Bei d = 2 gibt (CH) nur ρ ≥ 4 − t′; auch das stimmt.

**hergeleitet (Nachzählung, Block 1).** Ich habe die Abzählung nach S2 §5.3 Schritt 1 bis 4 mit (K-DG) neu programmiert (Anhang A). Die Filter sind: (12+), (1), (10), (Q-out), t-Wahl mit q ≤ (d − 1)t, Stern mit d = 3-Zusatz, h ≤ ⌊(ade + l)/a⌋, (G1) bzw. l ≥ ad, (DG) für jedes zulässige v, (W), (P+), (K-DG) mit Δ = σ_w = w − (h − d²) und (HK+) mit (P-sub), (Q-inner) und HK-gen. Ein Profil ist ein Tupel (u, δ, q, k, h, w). Die Zahlen aus V-NPM kommen genau heraus: n = p = 4, m = 6 ergibt 18 vor (HK+) und 12 danach, bei m = 10 sind es 13; n = 6, p = 3 ergibt 4 bei m = 6 und 5 bei m = 10. Ergebnis mit (CH):

| Format | Restprofile | fallen durch (CH) | bleiben |
|---|---:|---:|---|
| n = 6, p = 3, m = 6 | 4 | 4 | keines |
| n = 6, p = 3, 7 ≤ m ≤ 20 | 5 | 5 | keines |
| n = p = 4, m = 6 | 12 | 9 (alle mit w = 3, B_* = 0) | 3 |
| n = p = 4, 7 ≤ m ≤ 20 | 13 | 10 (die 9 mit w = 3, l = 9, B_* = 0 und das Profil u = 1, q = 6, l = 10, w = 3, B_* = 1) | 3 |

Die drei verbleibenden Profile bei n = p = 4 sind für jedes m von 6 bis 20 dieselben:

- u = 0, δ = 2, q = 6, l = 9, k = 6, h = 11, w = 2, B_* = 3;
- u = 0, δ = 2, q = 6, l = 9, k = 7, h = 11, w = 2, B_* = 3;
- u = 0, δ = 1, q = 4, l = 7, k = 5, h = 9, w = 1, B_* = 4. Laut V-NPM erledigt S1 §7.3 dieses Profil. Das habe ich nicht geprüft.

Bei allen fallenden Profilen reicht schon die Ungleichung (CH). Die Teilbarkeit bei B_* = 0 wird nicht gebraucht.

**hergeleitet (Abgleich mit F §7).** Die Aussagen in F stimmen: Bei n = 6, p = 3 fallen alle Restprofile, bei n = p = 4 fallen die mit w = 3 und die mit w = 2 bleiben. Eine Ungenauigkeit liegt in der übernommenen Beschreibung. V-NPM sagt bei m = 10 „sämtlich mit l = 9“, aber ab m = 7 gibt es ein dreizehntes Profil mit l = 10, w = 3 und B_* = 1. Es fällt ebenfalls durch (CH) (ρ = 4 < 9 − 2). F übersieht es, das Ergebnis ändert sich dadurch nicht. F erwähnt außerdem nicht, dass das Profil l = 7, k = 5 unter (CH) stehen bleibt; F ordnet es S1 §7.3 zu.

**offen.** F folgert R_K(⟨6,3,m⟩) ≥ 9m + 6 für m ≥ 6, relativ zu S1, S2 und (K-DG). Die Nachzählung deckt nur 6 ≤ m ≤ 20. Für größere m habe ich nicht gezählt. Die Profilmenge sieht ab m = 7 unverändert aus. Das passt dazu, dass ab großem s alle Filter nicht mehr von m abhängen. Hergeleitet habe ich das nicht. Die Werte n ∈ {4, 5} bei p = 3 und den Rand s = 0 unterhalb von m₀ in anderen Formaten habe ich wie F nicht untersucht.

## 8. Rechnungen

Zwei Rechenblöcke, zusammen unter fünf Minuten, Python 3, nur ganzzahlige Buchführung. Die Skripte stehen in Anhang A und B; im Repo liegen sie nur in dieser Datei.

- **Block 1** (Punkt 7): Profilabzählung nach S2 §5.3 mit (K-DG) und (CH), für n = p = 4 und n = 6, p = 3 bei 6 ≤ m ≤ 20.
- **Block 2** (Punkte 2, 4, 5): die Schwellen. (DK): offen bleiben m ≤ 21 und m = 23, mit und ohne Paritätsbedingung. E1 dünn: m ≥ 6. E1 Δ = 0: das größte offene m ist 33. E2: das größte offene m ist 147.

Die Rechnungen prüfen Zahlenschritte, nicht die Algebra.

## 9. Grenzen und Offenlegung

- Eine Sitzung, kein Subagent, keine Anfrage an ein Fremdmodell, kein Lean.
- Mirandola–Zémor Thm. 3.3 und die Teile von Fables Lemma B, die ich als Grundlage hingenommen habe (Kartenwahl, sl, Schritt 4), habe ich nicht neu gegengelesen.
- Ob S1 §7.3 das Profil l = 7, k = 5 bei n = p = 4 wirklich erledigt, habe ich nicht geprüft. S1 §7 ist für n = 4, p = 3 geschrieben.
- Für §5.2 von F gibt es weiterhin kein Beispiel mit t′ = 1 und injektivem λ. Mein Urteil dort beruht auf der Nachrechnung der Prosa.

## Anhang A: Profilabzählung (Block 1)

```python
"""Rebuild of the profile count (S2 par. 5.3 steps 1-4 plus (K-DG)) for the residual cases in
versuche/V-NPM-kneser-rest-gross-j.md, then apply (CH) from fable-delta-positiv.md par. 7.
Integer bookkeeping only, no proof."""
from math import comb, ceil, floor
from fractions import Fraction as Fr

def profiles(n, p, m, use_hk=True):
    a, d = p - 1, n - 1
    e = d
    b = a * m
    Qn = comb(n + 1, 2)
    L = a * (d - 1) - 1
    C = Fr(a * (d - 2), 2) - 1
    out = []
    for u in range(0, m + 1):
        rho = d + u
        for q in range(0, m + d + 1):
            l = rho + q
            if l > m + d: break
            if q > (d - 1) * rho: continue
            for delta in range(0, rho + 1):
                if L * u + a * delta + C * q > d * (a + 1): continue
                for k in range(rho, min(b, rho + (d - 1) * delta) + 1):
                    if delta > (d - 1) * (k - rho): continue
                    s = b - k
                    if s == 1 and k < d: continue
                    if s >= 2 and k < 2 * d - 1: continue
                    if s > 0 and k + l < Qn - 1: continue
                    ts = [t for t in range(0, min(rho, (d - 1) * q) + 1)
                          if q <= (d - 1) * t and not (delta == 1 and t > rho - 1)]
                    if not ts: continue
                    hlo = ceil(Fr((d - 1) * rho + delta) + Fr(d - 2, 2) * q)
                    hhi = min(d * l, comb(d, 2) * k, floor(Fr(a * d * e + l, a)))
                    for h in range(hlo, hhi + 1):
                        for w in range(max(-m, h - d * d), l // a + 1):
                            if m + w > n * m: continue
                            j = m + w
                            if w <= d - 1:
                                if l < d + a - 1 + (a - 1) * w: continue
                            else:
                                if l < a * d: continue
                            ok = True
                            for v in range(1, m + 1):
                                if w + v >= 0 and v * (w + v) <= d:
                                    if l < d + (a - v) * (w + v): ok = False; break
                            if not ok: continue
                            if m >= n and a <= d:
                                if w < 1 - d: continue
                                if l < a * d and delta + (d - 2) * u + Fr(d - 4, 2) * q > d - a + 1: continue
                            sig = w - (h - d * d)
                            if j >= 1 and sig <= d - 1 and w < d - sig:
                                if l < min(a * (d - sig), d - sig + (a - 1) * j): continue
                            surv = False
                            for t in ts:
                                if d == 3 and h < 2 * rho + delta + t: continue
                                if not use_hk: surv = True; break
                                kap = k - t + min((d - 1) * (k - rho), delta * comb(d, 2))
                                if d == 3: kap = min(kap, 3 * k - h)
                                for d0 in range(0, s + 1):
                                    if s - d0 > kap: continue
                                    if d0 == 1 and s < d + 1: continue
                                    if d0 >= 2 and s < d0 + 2 * d - 1: continue
                                    plo = 0 if s == 0 else (d if s == 1 else 2 * d - 1)
                                    phi = 0 if s == 0 else min(k, d * (s - d0))
                                    for ps in range(plo, phi + 1):
                                        if d0 > 0 and d0 + Qn - 1 > s + ps: continue
                                        surv = True; break
                                    if surv: break
                                if surv: break
                            if surv:
                                out.append(dict(u=u, rho=rho, delta=delta, q=q, l=l, k=k, s=s, h=h, w=w,
                                                sig=sig, Bstar=l - a * w))
    return out

def ch(pr, n, p):
    """(CH): (a-1) B* >= a d - rho; for B* = 0 also divisibility by a."""
    a, d = p - 1, n - 1
    ok = (a - 1) * pr['Bstar'] >= a * d - pr['rho']
    if ok and pr['Bstar'] == 0:
        ok = all(pr[x] % a == 0 for x in ('rho', 'l', 'k', 'delta', 'q', 'h'))
    return ok

if __name__ == '__main__':
    for (n, p) in ((4, 4), (6, 3)):
        for m in range(6, 21):
            res = profiles(n, p, m)
            rest = [x for x in res if ch(x, n, p)]
            print(n, p, m, len(profiles(n, p, m, use_hk=False)), len(res), len(rest),
                  sorted({(x['l'], x['w'], x['Bstar'], x['k']) for x in rest}))
```

## Anhang B: Schwellen (Block 2)

```python
from math import comb

def dk_open(m, cap, parity):
    """(DK): some (t', l, l_tau, g_tau) with t' <= 1, g_tau <= 2 does not violate (AS)."""
    for t in (0, 1):
        for l in range(0, m + 3):
            if parity and (l - t) % 2: continue
            for lc in range(0, (l + t) // 2 + 1):
                for gc in (0, 1, 2):
                    if (lc + gc) % 2: continue
                    sc = m - (lc + gc) // 2
                    if sc <= 0: return True
                    if gc == 0: continue
                    k = (sc - 1) // gc
                    if comb(k + 3, 2) <= cap: return True
    return False

for parity in (False, True):
    print('DK', parity, [m for m in range(1, 400) if dk_open(m, 2 * m, parity)])
print('E1 thin, m >= 5 not closed:', [m for m in range(5, 60) if not comb(m // 2 + 3, 2) > 2 * m])
bad = [m for m in range(1, 200) for g in range(3, 9) for e1 in range(0, 3)
       if 8 - g - 2 * e1 >= 0 and 3 * m - (m - 4 + (m + 2 + g) // 2 + e1) <= 8 * (8 - g - 2 * e1) + m // 3]
print('E1 Delta=0, largest m not closed:', max(bad))
bad2 = [m for m in range(1, 400)
        if any(3 * m - (2 * m + l - t1) // 2 - 8 * t1 - m // 3 <= m + 1
               for t1 in range(4) for l in range(m + 3) if (l - t1) % 2 == 0)]
print('E2, largest m not closed:', max(bad2))
```

Außerhalb der Stufen, ungeprüft, kein Status.

| Aussage | Belegart | Fehlender Schritt |
|---|---|---|
| **(KZ) Kanalzerlegung.** Im Punktschnitt von ⟨n,p,m⟩ mit a = p − 1 Kanälen gilt für jeden Raum S′ mit S′ ⊗ T* ⊆ row M und t′ = rk M − a·dim S′: Die Kanalbilder P^i überlappen um höchstens ι ≤ (a − 1)t′, die Rückkehrräume um höchstens κ ≤ d·ι, und ρ ≥ a·d − (a − 1)t′. Mit S′ = R aus S1 ist t′ = B_*. | hergeleitet, Prosa (§2); Kontrollrechnung an 62 Läufen ohne Verletzung (§9) | Gegenlesung. Kein Lean. |
| **(DK) Dünner Kanal.** ⟨3,3,m⟩, r = 6m + 2: Hat ein Kanal g^τ ≤ 2, so ist m ≤ 23. | hergeleitet relativ zu (L12), (MAC2), (AS) aus `erkundung/fable-333-plus-eins.md` | Gegenlesung der Übertragung von (L12) und (MAC2) auf einen Kanal |
| **(KS) Kanalsatz.** ⟨3,3,m⟩, r = 6m + 2, m ≥ 24: Es gibt keinen Punktschnitt mit (t′ = 0 und g ≤ 4) oder (t′ = 1 und g ≤ 3). Der Dualzuwachs Δ und der Schlupf ε₁ gehen nicht ein. | hergeleitet, Prosa (§3 bis §5) | Gegenlesung, vor allem §5.2 (gemeinsamer Vektor π, Quotient, invarianter Unterraum) |
| **Δ = 2-Rest geschlossen.** Die beiden Restprofile (g, t₁) = (4, 0) und (3, 1) aus `chatgpt-333-delta-zwei-zwischenstand.md` fallen für m ≥ 24. Die Hüllenfassung von Lemma B wird dafür nicht gebraucht. | hergeleitet aus (KS) | wie (KS) |
| **R_K(⟨3,3,m⟩) ≥ 6m + 3 für jedes m ≥ 148 über jedem Körper K,** relativ zu den Eingängen des Auftrags. | hergeleitet aus (KS) und drei übernommenen, nicht gegengelesenen Eingängen (§6) | Gegenlesung der Eingänge: dünne Rückkehr und Δ = 0 (Machbarkeitsprobe), Δ = 1 mit der Hüllenfassung von Lemma B. Die Schwelle 148 stammt allein aus Δ = 1. |
| **(CH) Neuer Filter für ⟨n,p,m⟩ ohne Bedingung an w und Δ:** l ≥ a·w + (a·d − ρ)/(a − 1). Mit S1 (12) und e ≤ d folgt eine feste untere Schranke für B_*, zum Beispiel B_* ≥ 3 bei n = 6, p = 3 und B_* ≥ 2 bei n = p = 4. | hergeleitet aus (KZ) und S1 (12) (§7) | Die Profilabzählung aus `versuche/V-NPM-kneser-rest-gross-j.md` mit (CH) wiederholen. Ich habe sie nicht nachgezählt. |
| Folge für (K-DG): Die in V-NPM beschriebenen Restprofile bei n = 6, p = 3 (alle mit B_* ≤ 1) verletzen (CH). Bei n = p = 4 fallen die Profile mit w = 3; die mit w = 2 bleiben. | hergeleitet relativ zur Profilbeschreibung in V-NPM (übernommen) | Abzählung wie oben; n ∈ {4, 5} bei p = 3 und der Rand s = 0 sind nicht untersucht |
| Hüllenfassung von Lemma B, Schritt 1. | nachgerechnet (§6.2), keine unabhängige Gegenlesung | Gegenlesung. Der Δ = 1-Ausschluss hängt weiter daran. |
| Steigung über n + p. | offen; das Werkzeug gibt keine | Kein Ansatz sichtbar (§8) |

# Dualzuwachs Δ > 0: Kanalzerlegung des Punktschnitts (Claude Fable, 17.12.2026)

Auftrag: `erkundung/format-npm/auftrag-fable-delta-positiv.md`. Diese Datei ist ein Entwurf aus einer Sitzung. Nichts darin ist gegengelesen. „hergeleitet“ heißt: in dieser Sitzung Schritt für Schritt aufgeschrieben. „übernommen (Quelle)“ heißt: Aussage aus der genannten Datei, hier benutzt. Die Rechnungen in §9 sind Stimmigkeitsproben an Beispielen und kein Beweis.

## Kurzfassung

**hergeleitet.** Das Werkzeug beherrscht nicht Δ, sondern umgeht es. Die Bilanz von Fable lautet g + 2ε₁ + 2Δ + t₁ = 4e. Bisher wurde der Summand 2Δ angegriffen (Lemma A, Kneser-Blöcke, konstante Hülle). Hier wird der Summand t₁ benutzt, der Dualrest B_* aus S1. Er misst, wie weit die a Kanäle des Punktschnitts (die a Spalten von U = T ⊗ Y) voneinander abhängen:

- Bei t₁ = 0 zerfällt der ganze Schnitt in a gleiche Kanäle. Jede Größe der Primärseite teilt sich durch a, auch g. Bei ⟨3,3,m⟩ wird aus g = 4 zweimal g = 2, und die Rückkehrkette jedes Kanals ist dünn. Der Abschluss (AS) verbietet das für großes m.
- Bei t₁ = 1 überlappen die Kanäle in genau einem Vektor π, oder gar nicht. Ohne Überlappung trägt ein Kanal höchstens g = 1. Mit Überlappung bleibt nach einer Zählung ein einziger Fall, in dem kein Kanal dünn ist. In ihm ist π ein gemeinsamer Eigenvektor aller linken Auswertungen, und modulo π entsteht ein Unterraum, der unter allen Auswertungen invariant ist. Das verbietet (SN).

Großes Δ erzwingt über die Bilanz kleines t₁. Deshalb trifft das Werkzeug genau den Rest, den die Werkzeuge für kleines Δ offen lassen. Für ⟨n,p,m⟩ gibt dieselbe Zerlegung die Ungleichung (CH), die im Groß-j-Zweig greift, in dem (DG) und (K-DG) abgeschaltet sind.

## 0. Lesestand, Gelesenes, Rahmen

**Lesestand.** `main` bei `d371877` (Merge von #1471). Das ist der erste Commit auf `main`, der den Auftrag enthält; die Datei selbst kam mit `4e9ed91`.

**Gelesen.** Der Auftrag; `CLAUDE.md`; `erkundung/fable-333-plus-eins.md` ganz; `chatgpt-333-plus-zwei-machbarkeit.md`, `chatgpt-333-delta-eins-ausschluss.md`, `chatgpt-333-delta-zwei-zwischenstand.md` ganz; `antigravity-stapleton-potential.md` §2.1; `chatgpt-stapleton-plus-eins.md` (S1) §3 bis §7.1; `versuche/README.md`, `versuche/V-NPM-kneser-rest-gross-j.md` und die Dateiliste von `versuche/`; `erkundung/innere-dimension-drei-programme/schnitt.py` in Teilen.

**Nicht gelesen.** `PROTOKOLL.md`, `STATUS.md`, `LOG.md` (der Auftrag liegt außerhalb der Stufen und nennt nur `CLAUDE.md`); S2 (`chatgpt-stapleton-plus-zwei.md`) und seine Folgedateien; die Gegenlesungen; Literatur. Die übrigen Dateien in `versuche/` kenne ich nur dem Titel nach; keiner betrifft eine Zerlegung nach Kanälen.

**Rahmen.** Kein Lean, kein Fremdmodell, kein Subagent. Kein Status.

## 1. Schreibweise

**übernommen (`erkundung/fable-333-plus-eins.md` §1).** Für ⟨3,3,m⟩ gilt die Schreibweise von Fable: F = K(z₁, z₂), X = F³, Y = F^m, p = (1, z₁, z₂), T = p^⊥ mit Basis τ₁, τ₂, U = T ⊗ Y, r = 6m + e, N = r. Weiter a(x), b(η), u = a(x₀), q_x = a(x)/u, 𝒜 = span(1, q₁, q₂), W, 𝒦 = ker W, J = u ⊙ b(U), P = 𝒜J, l = dim P/J, D = ker F₁ ∩ ker F₂, s = dim D, h = 2m − s, g = 2h − l, die Kette C_k, die Schichten V_j, die Produktabbildung M : X ⊗ U → F^N, ihr Zeilenraum R = (ker M)^⊥, L = (𝒜𝒦)^⊥ und G = 𝒜L. Ich benutze daraus (E1) bis (E3), (GI), (L12), (MAC2), (K), (AS), (N) und (Bil).

**übernommen (S1 §3).** (SN): Für x ≠ 0 und η ≠ 0 ist a(x) ⊙ b(η) ≠ 0. Über F ist das auch (AS) im Grad 1; dort braucht der Beweis v ∈ C_k nicht.

**hergeleitet (Schreibweise für die Kanäle).** Ich identifiziere X ⊗ U = X ⊗ T ⊗ Y mit (X ⊗ Y) ⊗ T. Für τ ∈ T sei

- b^τ(y) = b(τ ⊗ y), J^τ = u ⊙ b^τ(Y). Für τ ≠ 0 ist dim J^τ = m, und J = J^{τ₁} ⊕ J^{τ₂} für jede Basis von T;
- M^τ : X ⊗ Y → F^N, x ⊗ y ↦ a(x) ⊙ b^τ(y), also M^τ(ζ) = M(ζ ⊗ τ). M^τ ist linear in τ;
- P^τ = im M^τ = 𝒜J^τ, K_τ = ker M^τ, l^τ = dim P^τ − m;
- C^τ_k = {v ∈ J^τ : q₁^α q₂^β ⊙ v ∈ J^τ für alle α + β ≤ k + 1}, s^τ = dim C^τ_0, h^τ = m − s^τ, g^τ = 2h^τ − l^τ.

Der **Kanal** zu τ ist das Tripel (𝒜, J^τ, P^τ). Es ist C^τ_k ⊆ C_k.

**hergeleitet (der Rest t′).** Sei S′ ⊆ (X ⊗ Y)* ein Unterraum mit S′ ⊗ T* ⊆ R. Setze Z = S′^⊥ ⊆ X ⊗ Y und

t′ = rk M − 2·dim S′ = 2m + l − 2·dim S′ ≥ 0.

Zwei Wahlen kommen vor. S′ = (Wᵀ)^{−1}(G) ist nach (N) zulässig und gibt t′ = t₁ = 2m + l − 2j wie in der Machbarkeitsprobe; in S1 heißt diese Zahl B_*. S′ = S (Fables σ_R) gibt das kleinere t aus #1234. Alles Folgende gilt für jede Wahl.

## 2. Das Werkzeug: Kanalzerlegung (KZ)

In diesem Abschnitt gilt die Schreibweise von S1 für ⟨n,p,m⟩: a = p − 1, d = n − 1, U = Y^a, B = {B_η}, P = 𝒜B, row M ⊆ (X ⊗ Y)^{*⊕a}, F_x : U → P/B, ρ = max_x rk F_x, l = dim P/B, D_R = ⋂ ker F_i. Der Kanal i ist die i-te Spalte Y von U; B^i, P^i = 𝒜B^i, M^i, D^i, F^i_x, ρ_i sind die Einschränkungen. Statt der Spalten darf jede Basis von T über F stehen. Für n = p = 3 ist B = J/u.

**(KZ) hergeleitet.** Sei S′ ⊆ (X ⊗ Y)* mit S′^{⊕a} ⊆ row M, t′ = rk M − a·dim S′, Z = S′^⊥. Dann gilt:

1. ker M ⊆ Z ⊗ T mit Kodimension t′. Für jeden Kanal ist ker M^i ⊆ Z mit Kodimension höchstens t′, also dim P^i ≤ dim S′ + t′.
2. Sei N_⊕ der Kern von ⊕_i P^i → P und ι = dim N_⊕ = Σ_i dim P^i − dim P. Dann ist **ι ≤ (a − 1)t′**.
3. ⊕_i D^i ⊆ D_R, und κ = dim D_R − Σ_i dim D^i erfüllt **0 ≤ κ ≤ d·ι**.
4. Für jedes x ist rk F_x ≥ Σ_i rk F^i_x − ι. Für m ≥ d ist ρ_i ≥ d. Also **ρ ≥ a·d − ι ≥ a·d − (a − 1)t′**.
5. Ist ι = 0, so ist P = ⊕_i P^i, D_R = ⊕_i D^i und F_x = ⊕_i F^i_x. Jede Größe, die nur aus den F_x gebildet ist (ρ, l, k, δ, q, der Sternrang h, die Rückkehrkette), ist die Summe ihrer Kanalwerte. Ist t′ = 0, so sind die Kanäle zudem untereinander isomorph, und jede dieser Größen ist durch a teilbar.

Herleitung.

Zu 1. row M ⊇ S′^{⊕a} = S′ ⊗ T* gibt ker M ⊆ (S′ ⊗ T*)^⊥ = Z ⊗ T, und die Kodimension ist rk M − a·dim S′. Es ist ker M^i = {ζ : ζ ⊗ τ_i ∈ ker M}. Das ist der Kern von Z → (Z ⊗ T)/ker M, ζ ↦ ζ ⊗ τ_i, und das Ziel hat die Dimension t′.

Zu 2. Σ_i dim P^i ≤ a(dim S′ + t′) und dim P = rk M = a·dim S′ + t′.

Zu 3. Sei η = Σ_i η_i ∈ D_R mit η_i im Kanal i, und sei c ∈ {1, …, d}. Dann ist q_c B_η = Σ_i q_c B_{η_i} ∈ B = ⊕_i B^i; schreibe q_c B_η = Σ_i β_i mit β_i ∈ B^i. Das Tupel (q_c B_{η_i} − β_i)_i liegt in N_⊕. So entsteht eine lineare Abbildung D_R → N_⊕^d. Ihr Kern besteht aus den η mit q_c B_{η_i} ∈ B^i für alle i und c, also aus ⊕_i D^i.

Zu 4. Die Abbildung Ψ : ⊕_i P^i/B^i → P/B ist surjektiv. Ihr Kern ist das Bild von N_⊕, und N_⊕ ∩ ⊕_i B^i = 0, weil B direkte Summe ist. Also dim ker Ψ = ι, und F_x = Ψ ∘ ⊕_i F^i_x gibt die erste Aussage. Für ρ_i ≥ d gilt das Argument von S1 (1) im Kanal: Wähle d Koordinaten, auf die B^i surjektiv projiziert (dim B^i = m ≥ d), und x ≠ 0, dessen linke Formen dort verschwinden. q_x B^i hat nach (SN) die Dimension m und verschwindet auf diesen Koordinaten, also dim(q_x B^i ∩ B^i) ≤ m − d. Der größte Rang wird auf einer nichtleeren offenen Menge von x angenommen, also für ein x in allen Kanälen zugleich.

Zu 5. Die ersten Aussagen sind 2 bis 4 mit ι = 0 = κ. Bei t′ = 0 ist ker M = Z ⊗ T, also ker M^i = Z für jedes i, und M^i(ζ) ↦ M^{i′}(ζ) ist ein Isomorphismus P^i → P^{i′}, der B^i auf B^{i′} abbildet und mit jeder Multiplikation q_x vertauscht, soweit sie in P^i bleibt.

**hergeleitet (Einordnung).** (DG) und (K-DG) benutzen von row M ⊇ R^{⊕a} nur die Dualseite: Auf einer Segre-Familie von Nullstellen von R dürfen die B_* Ergänzungsformen keine gemeinsame Nullstelle haben. `versuche/V-NPM-kneser-rest-gross-j.md` gibt dazu ein Gegenmodell und folgert, es brauche ein Werkzeug für B_* ≈ 0, das die Struktur von P = 𝒜B benutzt. (KZ) ist ein solches: Es liest dieselbe Inklusion auf der Primärseite. Das Gegenmodell dort (R Summe von m + d Rang-1-Paaren, B_* = 0) widerspricht (KZ) nicht; nach Punkt 4 hat es ρ = a·d und q = 0, während die dort übrig gebliebenen Profile ρ = d haben.

## 3. ⟨3,3,m⟩: Kanalmoduln und der dünne Kanal

**hergeleitet.** Für jedes τ ≠ 0 erfüllt der Kanal (𝒜, J^τ, P^τ) dieselben Aussagen wie der ganze Schnitt:

- (GI): Ist v ∈ C^τ_{j−1} mit q₁v, q₂v ∈ C^τ_{j−1}, so ist v ∈ C^τ_j; und ist v ∈ J^τ mit q₁v, q₂v ∈ J^τ, so ist v ∈ C^τ_0. Das ist die Definition.
- Die Multiplikationen q₁, q₂ vertauschen, und P^τ = J^τ + q₁J^τ + q₂J^τ.
- (L12) im Kanal: dim C^τ_0/C^τ_1 ≤ g^τ, und g^τ ≥ 0. Der Beweis von Fable benutzt nur (GI), die Vertauschbarkeit und die gemeinsame Surjektivität.
- (MAC2) im Kanal, mit demselben Beweis.
- (K) im Kanal: Ist g^τ ≤ 2, so ist dim C^τ_k ≥ s^τ − k·g^τ für jedes k ≥ 0.

**hergeleitet (Buchführung für a = d = 2).** Für eine Basis τ₁, τ₂ von T sei ι = dim(P^{τ₁} ∩ P^{τ₂}) und κ = s − s^{τ₁} − s^{τ₂}. Aus l = l^{τ₁} + l^{τ₂} − ι und h = h^{τ₁} + h^{τ₂} − κ folgt

**g = g^{τ₁} + g^{τ₂} − 2κ + ι, mit 0 ≤ κ ≤ 2ι und ι ≤ t′.** (KB)

**(DK) hergeleitet.** Sei r = 6m + 2 und t′ ≤ 1. Hat ein Kanal g^τ ≤ 2, so ist m ≤ 23.

Herleitung: Nach (KZ) 1 ist l^τ ≤ dim S′ + t′ − m = (l + t′)/2 ≤ (m + 3)/2. Also s^τ = m − (l^τ + g^τ)/2 ≥ (3m − 7)/4. Ist g^τ = 0, so ist C^τ_k = C^τ_0 ≠ 0 für jedes k, im Widerspruch zu (AS). Ist g^τ ∈ {1, 2}, so ist C^τ_k ≠ 0 für k = ⌊(s^τ − 1)/g^τ⌋, also C_k ≠ 0, und (AS) verlangt C(k + 3, 2) ≤ 2m. Die Suche über alle ganzzahligen (t′, l, l^τ, g^τ) in §9 gibt: Für m ≥ 24 ist das nie erfüllt (offen bleiben m ≤ 21 und m = 23).

**hergeleitet (Bemerkung, im Weiteren nicht benutzt).** Für v ∈ C^τ_k liegt Π(1, q₁, q₂) ⊙ v für Formen Π vom Grad k + 1 in J^τ, und (AS) macht diese Abbildung injektiv. Also gilt sogar C(k + 3, 2) ≤ m. Damit sinkt die Schwelle in (DK) auf m ≥ 11.

## 4. Der Fall t′ = 0

**hergeleitet.** Sei t′ = 0. Nach (KZ) 5 ist P = P^{τ₁} ⊕ P^{τ₂}, C_k = C^{τ₁}_k ⊕ C^{τ₂}_k, und beide Kanäle sind isomorph. Also ist g gerade und g^τ = g/2. Für g ≤ 4 ist g^τ ≤ 2, und (DK) gibt m ≤ 23.

**hergeleitet (Probe am lokalen Modell).** Das lokale Modell in `chatgpt-333-delta-zwei-zwischenstand.md` §3 hat t₁ = 0, g = 4, Δ = 2 und besteht aus zwei gleichen Kopien. Jede Kopie hat l^τ = 2, h^τ = 2, g^τ = 2 und eine Kette, die je Stufe zwei Dimensionen verliert. Die Datei vermerkt selbst, dass das Modell (AS) verletzt. Das passt: Bei t′ = 0 ist die Verletzung von (AS) erzwungen, sobald m groß ist.

## 5. Der Fall t′ = 1

**hergeleitet.** Sei t′ = 1, also 2m + l = 2·dim S′ + 1; l und g sind ungerade. ker M ist eine Hyperebene in Z ⊗ T. Wähle eine Linearform Λ auf Z ⊗ T mit Kern ker M und setze λ_τ(ζ) = Λ(ζ ⊗ τ). Dann ist τ ↦ λ_τ eine lineare Abbildung T → Z*, nicht null, und K_τ = ker λ_τ.

### 5.1 Ausgeartet: λ hat einen Kern

**hergeleitet.** Sei λ_{τ₂} = 0 für ein τ₂ ≠ 0, und τ₁ ergänze zur Basis. Aus M^{τ₁}(ζ₁) = M^{τ₂}(ζ₂) folgt ζ₁ ⊗ τ₁ − ζ₂ ⊗ τ₂ ∈ ker M, also ζ₁, ζ₂ ∈ Z und λ_{τ₁}(ζ₁) = λ_{τ₂}(ζ₂) = 0, also M^{τ₁}(ζ₁) = 0. Somit ι = 0, nach (KB) κ = 0 und g = g^{τ₁} + g^{τ₂}. Für g ≤ 5 hat ein Kanal g^τ ≤ 2, und (DK) gibt m ≤ 23.

### 5.2 Nicht ausgeartet: λ ist injektiv

**hergeleitet (der gemeinsame Vektor π).** Sei λ injektiv. Dann ist ζ ↦ (λ_{τ₁}(ζ), λ_{τ₂}(ζ)) surjektiv Z → F². Wähle ζ₁, ζ₂ ∈ Z mit λ_{τ₁}(ζ₁) = 0, λ_{τ₁}(ζ₂) = 1, λ_{τ₂}(ζ₁) = −1, λ_{τ₂}(ζ₂) = 0, und setze π = M^{τ₁}(ζ₂). Es ist π ≠ 0, M^{τ₁}(ζ₁) = M^{τ₂}(ζ₂) = 0, und wegen ζ₂ ⊗ τ₁ + ζ₁ ⊗ τ₂ ∈ ker M ist M^{τ₂}(ζ₁) = −π. Auf Z⁺ = ker λ_{τ₁} ∩ ker λ_{τ₂} verschwinden M^{τ₁} und M^{τ₂}. Weil M^τ linear in τ ist, folgt

**M^τ(Z) = F·π für jedes τ ≠ 0.**

Insbesondere liegt π in jedem P^τ, es ist dim P^τ = dim S′ + 1, und P^{τ₁} ∩ P^{τ₂} = F·π für jede Basis (die Dimension ist ι = 2(dim S′ + 1) − (2·dim S′ + 1) = 1).

**hergeleitet (Z trifft x₀ ⊗ Y nicht).** Sei x₀ ⊗ y ∈ Z. Die Linearform τ ↦ λ_τ(x₀ ⊗ y) auf dem zweidimensionalen T hat eine Nullstelle τ ≠ 0 über F. Für sie ist x₀ ⊗ y ∈ K_τ, also u ⊙ b^τ(y) = 0, also y = 0. Folge: π ∉ J^τ für jedes τ ≠ 0. Denn aus π = M^τ(x₀ ⊗ y) und π = M^τ(ζ) mit ζ ∈ Z folgt ζ − x₀ ⊗ y ∈ K_τ ⊆ Z, also x₀ ⊗ y ∈ Z, also y = 0 und π = 0.

**hergeleitet (Rückkehr modulo π).** Setze

- Ŷ₀ = {y ∈ Y : x_i ⊗ y ∈ x₀ ⊗ Y + Z für i = 1, 2}. Zu y ∈ Ŷ₀ gibt es genau ein T_i y ∈ Y mit x_i ⊗ y − x₀ ⊗ T_i y ∈ Z;
- ĥ = m − dim Ŷ₀, l⁰ = dim (X ⊗ Y)/(Z ⊕ x₀ ⊗ Y) = dim S′ − m = (l − 1)/2, ĝ = 2ĥ − l⁰. Es ist ĝ ≥ 0, weil (y₁, y₂) ↦ x₁ ⊗ y₁ + x₂ ⊗ y₂ den Raum (Y/Ŷ₀)² surjektiv auf (X ⊗ Y)/(Z ⊕ x₀ ⊗ Y) abbildet;
- ω_i(y, τ) ∈ F durch a(x_i) ⊙ b^τ(y) − a(x₀) ⊙ b^τ(T_i y) = ω_i(y, τ)·π, also

  q_i ⊙ u ⊙ b^τ(y) = u ⊙ b^τ(T_i y) + ω_i(y, τ)·π für y ∈ Ŷ₀; (R1)

- ρ_τ : Ŷ₀ → F², y ↦ (ω₁(y, τ), ω₂(y, τ)), r_τ = rk ρ_τ, und σ′ = dim(im ρ_{τ₁} + im ρ_{τ₂}) ≤ 2. Es ist r_τ ≤ σ′ für jedes τ, weil ρ_τ linear in τ ist.

Dann gilt:

- Kanal: C^τ_0 = u ⊙ b^τ(ker ρ_τ). Denn y gehört dazu genau dann, wenn x_i ⊗ y − x₀ ⊗ y′ ∈ K_τ ⊆ Z für ein y′, also y ∈ Ŷ₀, y′ = T_i y und ω_i(y, τ) = 0. Also h^τ = ĥ + r_τ, l^τ = l⁰ + 1 und

  **g^τ = ĝ + 2r_τ − 1.**

- Ganzer Schnitt: η = τ₁ ⊗ y₁ + τ₂ ⊗ y₂ liegt in D genau dann, wenn y₁, y₂ ∈ Ŷ₀ und ω_i(y₁, τ₁) + ω_i(y₂, τ₂) = 0 für i = 1, 2. Denn aus a(x_i) ⊙ b(η) = a(x₀) ⊙ b(η′) folgt, dass Σ_k (x_i ⊗ y_k − x₀ ⊗ y′_k) ⊗ τ_k in ker M ⊆ Z ⊗ T liegt. Also s = 2·dim Ŷ₀ − σ′, h = 2ĥ + σ′ und

  **g = 2ĝ + 2σ′ − 1.**

**hergeleitet (Zählung bei g = 3).** Dann ist ĝ + σ′ = 2.

| ĝ | σ′ | r_τ | g^τ | Schluss |
|---:|---:|---|---|---|
| 2 | 0 | 0 | 1 | (DK) |
| 1 | 1 | 0 oder 1 | 0 oder 2 | (DK) |
| 0 | 2 | 1 für ein τ ≠ 0 | 1 | (DK) |
| 0 | 2 | 2 für jedes τ ≠ 0 | 3 | Sonderfall, siehe unten |

In der dritten und vierten Zeile ist r_τ = 0 unmöglich, weil g^τ ≥ 0 ist. Für g = 1 ist ĝ + σ′ = 1, und beide Belegungen geben g^τ ≤ 1.

**hergeleitet (Sonderfall, Schritt 1: π ist gemeinsamer Eigenvektor).** Sei r_τ = 2. Dann gibt es y ∈ Ŷ₀ mit ω₁(y, τ) = 1 und ω₂(y, τ) = 0, also nach (R1)

π = q₁ ⊙ u ⊙ b^τ(y) − u ⊙ b^τ(T₁y) und q₂ ⊙ u ⊙ b^τ(y) = u ⊙ b^τ(T₂y).

Multiplikation der ersten Gleichung mit q₂ und Einsetzen der zweiten gibt q₂ ⊙ π = q₁ ⊙ u ⊙ b^τ(T₂y) − q₂ ⊙ u ⊙ b^τ(T₁y) ∈ P^τ. Ebenso ist q₁ ⊙ π ∈ P^τ. Gilt das für τ₁ und τ₂, so ist q_i ⊙ π ∈ P^{τ₁} ∩ P^{τ₂} = F·π. Also

**𝒜 ⊙ π = F·π:** Auf dem Träger von π ist jedes q_x konstant.

**hergeleitet (Sonderfall, Schritt 2: der Quotient ist ein ehrlicher Kanal mit ĝ = 0).** F^N/Fπ ist ein Modul unter q₁, q₂. Das Bild J̄^τ von J^τ ist isomorph zu J^τ (π ∉ J^τ), und 𝒜J̄^τ = P^τ/Fπ. Der Rückkehrraum dieses Tripels ist {y : M^τ(x_i ⊗ y − x₀ ⊗ y′) ∈ Fπ = M^τ(Z)} = Ŷ₀, seine Zahlen sind l⁰ und ĥ. (GI) und die Vertauschbarkeit gelten im Quotienten, also gilt (L12): dim Ŷ₀/Ŷ₁ ≤ ĝ mit Ŷ₁ = {y ∈ Ŷ₀ : T₁y, T₂y ∈ Ŷ₀}. Im Sonderfall ist ĝ = 0, also

**T_i(Ŷ₀) ⊆ Ŷ₀,** und 𝔐 = u ⊙ b^τ(Ŷ₀) + F·π ist nach (R1) und Schritt 1 unter q₁ und q₂ invariant.

Es ist dim 𝔐 = dim Ŷ₀ + 1 mit dim Ŷ₀ = m − l⁰/2 ≥ m − (m + 1)/4 ≥ 1.

**(INV) hergeleitet.** Sei τ ≠ 0, π ∈ F^N und 𝔐 ⊆ J^τ + F·π ein Unterraum mit q_x ⊙ 𝔐 ⊆ 𝔐 für jedes x. Dann ist dim 𝔐 ≤ 1.

Herleitung: Teile die Koordinaten wie in Lemma A in Klassen I_γ, auf denen jedes q_x die Konstante λ_γ(x) ist. Lagrange-Interpolation in einem q_x, das die Klassen trennt, gibt 𝔐 = ⊕_γ 𝔐_γ mit 𝔐_γ = 𝔐 ∩ F^{I_γ}.

- Enthält ein 𝔐_γ ein v = u ⊙ b^τ(y) ≠ 0 aus J^τ, so wähle x ≠ 0 mit λ_γ(x) = 0. Dann ist a(x) ⊙ b^τ(y) = 0, gegen (SN).
- Sonst bildet jedes 𝔐_γ injektiv nach (J^τ + Fπ)/J^τ ab, hat also höchstens die Dimension 1. Ist dim 𝔐 ≥ 2, so gibt es zwei Klassen γ ≠ γ′ mit Erzeugern f = v + cπ und f′ = v′ + c′π, v, v′ ∈ J^τ, c, c′ ≠ 0. Dann ist c′f − cf′ = c′v − cv′ ein Element von J^τ, nicht null (f und f′ haben disjunkte Träger), mit Träger in I_γ ∪ I_γ′. Wähle x ≠ 0 mit λ_γ(x) = λ_γ′(x) = 0; das geht, weil dim X = 3 ist. Wieder verschwindet a(x) ⊙ b^τ(·), gegen (SN).

**hergeleitet (Schluss im Sonderfall).** 𝔐 aus Schritt 2 hat die Dimension mindestens 2 und widerspricht (INV). Der Sonderfall tritt für kein m ≥ 1 auf.

### 5.3 Der Kanalsatz

**(KS) hergeleitet.** Sei r = 6m + 2, m ≥ 24, und S′ wie in §1. Dann ist ausgeschlossen: t′ = 0 mit g ≤ 4, und t′ = 1 mit g ≤ 3. Im ausgearteten Fall von t′ = 1 ist sogar g ≤ 5 ausgeschlossen.

Das ist §4, §5.1 und §5.2 zusammen. Benutzt werden (SN), (AS), (L12), (MAC2) und die Inklusion S′ ⊗ T* ⊆ R, sonst nichts. Insbesondere kommen Δ, ε₁, Lemma A, Lemma B, die Kneser-Blöcke und die konstante Hülle nicht vor.

## 6. Zusammensetzung für ⟨3,3,m⟩ und Länge 6m + 2

### 6.1 Die Fälle

**übernommen (`chatgpt-333-plus-zwei-machbarkeit.md` §1, §2; `chatgpt-333-delta-eins-ausschluss.md`).** Für r = 6m + 2 gilt g + 2ε₁ + 2Δ + t₁ = 8 mit t₁ = 2m + l − 2j. Die Eingänge schließen aus: g ≤ 2 für m ≥ 7 (dünne Rückkehr); Δ = 0 für m ≥ 34 (Lemma A und B); Δ = 1 mit g ≥ 3 für m ≥ 148 (konstante Hülle).

**hergeleitet.** Für g ≥ 3 bleibt Δ ≤ 2. Bei Δ = 2 ist g + 2ε₁ + t₁ = 4, also (g, ε₁, t₁) = (4, 0, 0) oder (3, 0, 1). Beide schließt (KS) mit S′ = (Wᵀ)^{−1}(G) für m ≥ 24 aus. Bei Δ ≥ 3 ist g ≤ 2.

| Zweig | Werkzeug | Quelle | ausgeschlossen für |
|---|---|---|---|
| g ≤ 2 | (L12), (MAC2), (AS) | übernommen | m ≥ 7 |
| Δ = 0, g ≥ 3 | Lemma A, Lemma B | übernommen | m ≥ 34 |
| Δ = 1, g ≥ 3 | Kneser-Block, konstante Hülle, Lemma B in Hüllenfassung | übernommen | m ≥ 148 |
| Δ = 2, (g, t₁) = (4, 0) | (KZ), (DK) | diese Datei §4 | m ≥ 24 |
| Δ = 2, (g, t₁) = (3, 1) | (KZ), (DK), (INV) | diese Datei §5 | m ≥ 24 |

**hergeleitet (relativ zu den Eingängen).** Für jeden Körper K und jedes m ≥ 148 ist R_K(⟨3,3,m⟩) ≥ 6m + 3. Für Länge unter 6m + 2 gilt dasselbe schon nach Fable (m ≥ 7). Das ausdrückliche m₀ ist 148 und kommt allein aus dem Zweig Δ = 1.

**hergeleitet (was (KS) von Δ = 1 und Δ = 0 mit abdeckt).** Bei Δ = 1 sind die Belegungen (g, ε₁, t₁) = (3, 0, 3), (3, 1, 1), (4, 0, 2), (4, 1, 0), (5, 0, 1), (6, 0, 0). (KS) schließt (3, 1, 1) und (4, 1, 0), dazu (5, 0, 1) im ausgearteten Fall. Die übrigen brauchen weiter die Hülle. Die beiden numerischen Restprofile der Machbarkeitsprobe (§3 dort, Δ = 1, t₁ = 6 − g ∈ {2, 3}) liegen außerhalb von (KS).

### 6.2 Zur Hüllenfassung von Lemma B

**nachgerechnet (keine unabhängige Gegenlesung).** Der Auftrag nennt die Hüllenfassung als heikelsten Eingang. Ich habe Schritt 1 nachgerechnet: Sei S₀ ⊆ (X_K ⊗ Y_K)* über K und S′ ⊆ S₀ ⊗ F mit S′ ⊗ T* ⊆ R. Der Kern von R → ((X ⊗ Y)*/(S₀ ⊗ F)) ⊗ T* ist R ∩ (S₀ ⊗ F ⊗ T*) und enthält S′ ⊗ T*. Also hat das Bild höchstens die Dimension rk M − 2·dim S′ = t′. Die Matrix dieses Bildes hat Einträge in K[z₁, z₂], weil S₀ konstant ist, und die Minoren der Größe t′ + 1 sind Nullpolynome. Ab da benutzt Lemma B (Schritte 2 bis 4) nur den konstanten Quotienten. Die Hüllenfassung 3m − dim S₀ ≤ 8t′ + ⌊m/3⌋ gilt also, ohne dass S₀ ⊗ F ⊆ S verlangt wird. Die übrigen Schritte des Δ = 1-Berichts (Sättigung des Blockbudgets, Büschel, Projektion von 𝒦) habe ich gelesen und keinen Fehler gefunden; das ist eine Lesung, keine Gegenlesung.

**hergeleitet.** Der Δ = 2-Rest hängt nach §6.1 nicht mehr an der Hüllenfassung. Der Zweig Δ = 1 hängt weiter an ihr.

## 7. Zweiter Prüfstein: (K-DG) jenseits seiner Bedingungen

**(CH) hergeleitet.** In der Normalform von S1 gilt für jedes ⟨n,p,m⟩ mit m ≥ d, jede Länge und jeden Körper

**ρ ≥ a·d − (a − 1)·B_*, gleichwertig l ≥ a·w + (a·d − ρ)/(a − 1)** mit w = j − m.

Das ist (KZ) 4 mit S′ = R aus S1 (5); dort ist t′ = b + l − a·j = B_* = l − a·w. Es gibt keine Bedingung an Δ, an w oder an den Dualrang.

**hergeleitet (mit S1 (12)).** S1 (12) lautet a·d·e ≥ [a(d − 1) − 1]ρ + a·δ + C·q mit C = a(d − 2)/2 − 1. Für d ≥ 3 ist C ≥ 0. Für e ≤ d, also Länge höchstens (n + p)m + n − 1, folgt

(a − 1)·B_* ≥ a·d − ρ ≥ a·d·[(a − 1)(d − 1) − 2] / [a(d − 1) − 1].

| n | p | d | a | S1 (12) gibt | (CH) gibt |
|---:|---:|---:|---:|---|---|
| 4 | 3 | 3 | 2 | ρ ≤ 6 | B_* ≥ 6 − ρ |
| 5 | 3 | 4 | 2 | ρ ≤ 6 | B_* ≥ 2 |
| 6 | 3 | 5 | 2 | ρ ≤ 7 | B_* ≥ 3 |
| 4 | 4 | 3 | 3 | ρ ≤ 5 | B_* ≥ 2; bei ρ = 3 sogar B_* ≥ 3 |
| 5 | 4 | 4 | 3 | ρ ≤ 6 | B_* ≥ 3 |

Insbesondere ist B_* = 0 für d ≥ 3 und e ≤ d unmöglich, sobald (a − 1)(d − 1) > 2 ist. Für B_* = 0 gibt (KZ) 5 zusätzlich, dass ρ, l, k, δ, q und h durch a teilbar sind.

**hergeleitet relativ zu einer übernommenen Beschreibung (`versuche/V-NPM-kneser-rest-gross-j.md`, „Woran es scheiterte“ 1 und 2).** Dort bleiben nach (K-DG) und den Filtern von S2 Profile im Groß-j-Zweig:

- n = 6, p = 3: laut der Datei haben alle Restprofile w = 5, l ∈ {10, 11}, B_* ∈ {0, 1}. (CH) verlangt ρ ≥ 9, und S1 (12) gibt 50 ≥ 7ρ. Alle diese Profile fallen. Stimmt die Beschreibung, so folgt R_K(⟨6,3,m⟩) ≥ 9m + 6 für m ≥ 6 relativ zu S1, S2 und (K-DG).
- n = p = 4, m ≥ 6: laut der Datei haben die Restprofile l = 9 (bis auf eines, das S1 §7.3 erledigt). Die mit w = 3 haben B_* = 0 und fallen. Die mit w = 2 haben B_* = 3 und bleiben.
- n ∈ {4, 5}, p = 3 und der Rand s = 0 unterhalb von m₀: nicht untersucht. Bei n = 4, p = 3 ist (CH) mit S1 (12) allein leer (C = 0, ρ ≤ 6).

**offen.** Ich habe die Profilabzählung nicht wiederholt; das Skript dazu liegt nicht im Repo. Der nächste Schritt ist, (CH) und die Teilbarkeit bei B_* = 0 als Filter in diese Abzählung zu nehmen. Erst dann steht fest, wie weit m₀ sinkt und welche Formate neu dazukommen.

**hergeleitet (wo (CH) nichts sagt).** Für d = 2 ist C = −1, und (CH) gibt nur ρ ≥ 4 − t′. Bei ⟨3,3,m⟩ trägt deshalb nicht (CH), sondern die Kette im Kanal (§3 bis §5).

## 8. Was offen bleibt, und warum

**offen (6m + 3 unterhalb von 148).** Die Schwelle hängt an Δ = 1 mit t₁ ∈ {2, 3}. Dort ist ι ≤ t₁ bis 3, und (KB) gibt nur g^{τ₁} + g^{τ₂} ≤ g + 3ι. Kein Kanal muss dünn sein.

**offen (t′ = 1, g = 5, nicht ausgeartet).** Dann ist ĝ + σ′ = 3. Zwei Belegungen bleiben: (ĝ, σ′) = (2, 1) mit r_τ = 1 für jedes τ, und (1, 2) mit r_τ = 2 für jedes τ. Im zweiten Fall ist der Quotient modulo π ein ehrlicher Kanal mit ĝ = 1, seine Kette ist dünn, aber sie endet. (INV) braucht eine Kette, die nie endet. Es fehlt eine Fassung von (AS) modulo π. Der naheliegende Versuch scheitert an W(aⁱ(x) ⊙ π/u) ≠ 0: Nach dem Ableiten bleibt ein Term, den (E1) bis (E3) nicht bestimmen.

**offen (t′ ≥ 2).** Für t′ = 2 hat ker M die Kodimension 2 in Z ⊗ T, und die Kanäle können in einem zweidimensionalen Raum überlappen. Die Analyse von §5.2 beruht darauf, dass T zweidimensional ist und λ ein einziges Büschel. Für t′ = 2 müsste man ein Paar von Formen behandeln. Ich habe das nicht versucht.

**offen (Steigung über n + p).** Das Werkzeug gibt keine. (KZ) verteilt eine feste Schranke auf a Kanäle; die Summe über die Kanäle wächst dabei nicht schneller in m als vorher. Bei ⟨3,3,m⟩ bleibt g ≤ 4e die einzige Kopplung an e.

**hergeleitet (Gegenmodelle).** Ein Gegenmodell zu den benutzten Bedingungen habe ich nicht. Das lokale Modell aus dem Δ = 2-Zwischenstand widerlegt den MDS-Schluss, nicht (KS); es verletzt (AS), wie (KS) verlangt (§4). Für die Kontrollrechnung fehlt ein Beispiel mit t′ = 1 und injektivem λ; §5.2 ist also an keinem Beispiel berührt.

**Gescheiterte Ansätze dieser Sitzung** (hier statt in `versuche/`, weil ich genau eine Datei liefere):

1. **Bewegung der Dualräume zwischen zwei Punkten.** Idee: dim(S(p) + S(p′)) − j durch Δ beschränken und dann den Vierpunktschnitt ohne konstante Hülle führen. Entlang einer Geraden von Punkten p ⊥ v ist M^v_p ein Büschel, und die Summe der Zeilenräume zählt die Spaltenminimalindizes ungleich null. Gescheitert, weil keine der Bedingungen diese Indizes beschränkt: Ein Block mit zwei Auswertungsrichtungen ist ein Reed–Solomon-artiger Code mit beweglichen Stützstellen.
2. **Symmetrischer Tensor.** Für ψ mit a(x) ⊙ ψ ∈ im Wᵀ ist φ_x(x′ ⊗ y) = ⟨ψ, a(x) ⊙ a(x′) ⊙ ḃ(y)⟩ symmetrisch in x, x′. Der Dualraum ist also die Kontraktion eines Raums in S²X* ⊗ Y*, und kleines Δ heißt: Die Kontraktion ist kaum größer als der Raum. Gescheitert, weil die Cartan-Schranke für Prolongationen hier nichts verbietet (s₁ = m, s₂ = m/2 ist zulässig).
3. **Zerlegung nach Z⁺ statt nach Z.** Der Modul zum Durchschnitt Z⁺ aller K_τ ist ehrlich, hat aber g⁺ bis 6 und ist nicht dünn. Erst der Quotient nach π hat die richtigen Zahlen.
4. **(AS) mit Korrekturterm und Macaulay-Wachstum** für den Sonderfall in §5.2. Der Ansatz gab in Charakteristik 0 eine Schranke r_j ≤ r_{j−1} + 4 für die Relationen und damit vielleicht einen Widerspruch für großes m. (INV) ersetzt ihn, gilt in jeder Charakteristik und für jedes m.

## 9. Rechnungen

**hergeleitet (Stimmigkeitsprobe, kein Beweis).** Alle Rechnungen modulo 2³¹ − 1 an Zufallsstellen, mit Python 3 und numpy; Laufzeit unter einer Sekunde.

**Block 1: (KZ) an Zerlegungen.** Programm in Anhang A; es benutzt `erkundung/innere-dimension-drei-programme/schnitt.py`. Eingaben: die Katalogdateien `3x3x3` bis `3x3x8`, `4x4x4`, `4x4x5` von `https://fmm.univ-lille.fr/<Format>_tensor.mpl.bz2` (abgerufen am 17.12.2026, nach Abschnitt 11.3 des Protokolls nicht ins Repo gelegt), `verfahren/4x2x4-r26-s001.json`, die Schulmethode für sechs Formate und die in ⟨3,3,m⟩ eingebettete Strassen-Zerlegung für m = 2, 4, 6. Jede Datei in jeder Orientierung mit innerer Dimension mindestens 3, je zwei Zufallsstellen: 62 Läufe. Geprüft wird mit S′ = (Wᵀ)^{−1}(G): ι ≤ (a − 1)B_*; ρ ≥ Σρ_i − ι; ρ_i ≥ min(d, m); ρ ≥ a·d − (a − 1)B_* für m ≥ d; 0 ≤ κ ≤ d·ι; für d = 2 die Gleichung (KB) und g_i ≥ 0. Alle 62 Läufe bestehen. Auszug:

| Zerlegung | Format | l | j | B_* | ι | ρ | ρ_i | κ | g | g_i |
|---|---|---:|---:|---:|---:|---:|---|---:|---:|---|
| Katalog 3x3x4 | ⟨3,3,4⟩ | 9 | 4 | 9 | 3 | 7 | 3, 4 | 0 | 5 | 1, 1 |
| Katalog 3x3x6 | ⟨3,3,6⟩ | 10 | 6 | 10 | 8 | 8 | 5, 5 | 2 | 6 | 1, 1 |
| Katalog 3x3x8 | ⟨3,3,8⟩ | 15 | 6 | 19 | 11 | 12 | 7, 7 | 2 | 9 | 1, 1 |
| Katalog 4x4x4 | ⟨4,4,4⟩ | 20 | 8 | 8 | 12 | 12 | 4, 4, 4 | 0 | | |
| `4x2x4-r26` | ⟨2,4,4⟩ | 6 | 3 | 9 | 4 | 6 | 4, 3, 3 | 4 | | |
| Schulmethode | ⟨4,4,4⟩ | 36 | 16 | 0 | 0 | 12 | 4, 4, 4 | 0 | | |
| Strassen eingebettet | ⟨3,3,6⟩ | 21 | 12 | 9 | 0 | 12 | 6, 6 | 0 | 3 | 3, 0 |

**Was die Probe nicht deckt.** Keine Zerlegung hat t′ ≤ 1 außer der Schulmethode (B_* = 0, dort sind alle Kanäle gleich und alle g_i = 0). §5.2 wird an keinem Beispiel berührt. Die Schranke κ ≤ d·ι ist einmal scharf (⟨2,4,4⟩), ι ≤ (a − 1)B_* nie.

**Block 2: Schwellen.** Programm in Anhang B: Suche über alle ganzzahligen (t′, l, l^τ, g^τ) mit t′ ≤ 1, l ≤ m + 2, 2l^τ ≤ l + t′, g^τ ≤ 2 nach einer Belegung, die (AS) nicht verletzt. Ergebnis für 1 ≤ m < 400: Mit C(k + 3, 2) ≤ 2m bleiben m ≤ 21 und m = 23 offen. Mit C(k + 3, 2) ≤ m (Bemerkung in §3) bleiben m ≤ 7 und m = 10 offen.

## 10. Punkte zum gezielten Gegenlesen

In der Reihenfolge, in der ein Fehler am meisten kosten würde.

1. **§5.2, π.** Ist M^τ(Z) = F·π für jedes τ, und ist P^{τ₁} ∩ P^{τ₂} = F·π? Die Dimension ι = 1 folgt aus dim P^τ = dim S′ + 1 für jedes τ; das braucht K_τ ≠ Z für jedes τ ≠ 0 über F.
2. **§5.2, die beiden Formeln** g^τ = ĝ + 2r_τ − 1 und g = 2ĝ + 2σ′ − 1, insbesondere die Beschreibung von D durch Ŷ₀ und ω_i.
3. **§5.2, Schritt 2.** Gilt (L12) im Quotienten F^N/Fπ? Benutzt wird: Fπ ist unter q_i invariant (Schritt 1), π ∉ J^τ, und der Rückkehrraum des Quotienten ist Ŷ₀.
4. **(INV).** Die Zerlegung nach Klassen und die zwei Fälle. Hier steht die einzige Benutzung von dim X = 3 (zwei Bedingungen an x lassen ein x ≠ 0).
5. **(KZ) 3 und 4.** Die Abbildung D_R → N_⊕^d und ihr Kern; der Kern von Ψ.
6. **§3.** Dass (L12) und (MAC2) für einen Kanal mit beliebigem τ ∈ T über F gelten, und dass (AS) für C^τ_k über C_k greift.
7. **(CH) mit S1 (12).** Die Rechnung für e ≤ d und die Zuordnung zu den Profilen in V-NPM.
8. **§6.2.** Schritt 1 der Hüllenfassung.

## 11. Grenzen und Offenlegung

- Eine Sitzung, kein Subagent, keine Anfrage an ein Fremdmodell, kein Lean.
- Ins Projektgedächtnis habe ich nichts geschrieben, und mir wurde daraus nichts eingeblendet.
- Die Eingänge (Fable 333, Machbarkeitsprobe, Δ = 1, S1 (12), die Profilbeschreibung in V-NPM) sind nicht gegengelesen oder mir nur als Text bekannt. Die Aussage 6m + 3 ab m = 148 ist nur so gut wie sie.
- S2 habe ich nicht gelesen. Ob (CH) dort schon in anderer Form steht, weiß ich nicht. In den gelesenen Dateien kommt eine Zerlegung des Punktschnitts nach Kanälen nicht vor; der Δ = 2-Zwischenstand nennt als nächsten Prüfpunkt, bei t₁ = 0 die Zeilenraumgleichheit zu verfolgen.
- Literatur habe ich nicht gesucht.
- Die Katalogdateien für §9 liegen nicht im Repo.

## Anhang A: Programm zu Block 1

Aufruf: `python3 -I kanal.py <Pfad zu erkundung/innere-dimension-drei-programme> <Dateien …>`.

```python
#!/usr/bin/env python3
"""Channel checks for erkundung/format-npm/fable-delta-positiv.md.

Outside the stages, unverified, no status. Computation on examples modulo p = 2^31 - 1, no proof.
Needs schnitt.py from erkundung/innere-dimension-drei-programme (path as first argument).

Point slice of <n,k,m> with a = k - 1 channels (U = T (x) Y, channel i = tau_i (x) Y), d = n - 1.
Per decomposition and orientation:
  rkP, rkP_i      rank of the product map M and of its restrictions M^i to the channels
  iota            sum_i rkP_i - rkP                 (overlap of the channel images)
  j, Bstar        j = dim A L with L = (A K)^perp,  Bstar = a m + l - a j
  rho, rho_i      rank of F_x on U and on channel i, random x
  checks          iota <= (a-1) Bstar;  rho >= sum rho_i - iota;  rho_i >= min(d, m);  rho >= a d - (a-1) Bstar
                  h = sum h_i - kappa with 0 <= kappa <= d iota   (h = rank of the stacked maps F_1..F_d)
                  for d = 2:  g = sum g_i - 2 kappa + iota  with g = 2h - l
"""
import sys
import numpy as np

sys.path.insert(0, sys.argv[1])
import schnitt as sc  # noqa: E402

P = sc.P
rank, nullspace, modmat = sc.rank, sc.nullspace, sc.modmat


def stacked_rank(psi, cols):
    """Rank of eta -> (q_c b(eta) mod J)_{c >= 1} on the given columns; J spanned by psi[0] on these columns."""
    n = len(psi)
    w = len(cols)
    r = psi[0].shape[0]
    rows = []
    for c in range(1, n):
        blocks = [psi[c][:, cols]]
        for c2 in range(1, n):
            blocks.append(psi[0][:, cols] if c2 == c else np.zeros((r, w), dtype=np.int64))
        rows.append(np.hstack(blocks))
    return rank(np.vstack(rows)) - (n - 1) * w


def check(name, n, k, m, u, v, w, seed):
    rng = np.random.default_rng(seed)
    r = u.shape[0]
    a, d = k - 1, n - 1
    ax, b, wmat, z, basis = sc.make_slice(n, k, m, u, v, w, rng)
    dim_u = a * m
    psi = [(ax[:, [c]] * b) % P for c in range(n)]
    allc = list(range(dim_u))
    chan = [list(range(i * m, (i + 1) * m)) for i in range(a)]
    rkP = rank(np.hstack(psi))
    l = rkP - dim_u
    rkPi = [rank(np.hstack([p[:, ch] for p in psi])) for ch in chan]
    iota = sum(rkPi) - rkP
    # dual side
    inv0 = np.array([pow(int(x), P - 2, P) for x in ax[:, 0]], dtype=np.int64)
    q = [(ax[:, c] * inv0) % P for c in range(n)]
    kker = nullspace(wmat)
    ak = np.hstack([(q[c][:, None] * kker) % P for c in range(n)])
    lsp = nullspace(ak.T.copy())
    j = rank(np.hstack([(q[c][:, None] * lsp) % P for c in range(n)])) if lsp.shape[1] else 0
    bstar = dim_u + l - a * j
    # rho for a random x = x_1 (the basis is random)
    rho = rank(np.hstack([psi[0], psi[1]])) - dim_u
    rhoi = [rank(np.hstack([psi[0][:, ch], psi[1][:, ch]])) - m for ch in chan]
    h = stacked_rank(psi, allc)
    hi = [stacked_rank(psi, ch) for ch in chan]
    kappa = sum(hi) - h
    ok = (bstar >= 0 and iota >= 0 and iota <= (a - 1) * bstar and rho >= sum(rhoi) - iota
          and all(x >= min(d, m) for x in rhoi) and (m < d or rho >= a * d - (a - 1) * bstar)
          and 0 <= kappa <= d * iota)
    line = ('%-34s <%d,%d,%d> r=%d a=%d d=%d | l=%d j=%d B*=%d iota=%d | rho=%d rho_i=%s | h=%d h_i=%s kappa=%d'
            % (name, n, k, m, r, a, d, l, j, bstar, iota, rho, rhoi, h, hi, kappa))
    if d == 2:
        g = 2 * h - l
        gi = [2 * hi[i] - (rkPi[i] - m) for i in range(a)]
        ok &= (g == sum(gi) - 2 * kappa + iota) and all(x >= 0 for x in gi)
        line += ' | g=%d g_i=%s' % (g, gi)
    print(line + ' -> ' + ('ok' if ok else 'FAIL'), flush=True)
    return ok


def trivial(n, k, m):
    u, v, w = [], [], []
    for i in range(n):
        for jj in range(k):
            for c in range(m):
                aa = np.zeros((n, k), dtype=np.int64); aa[i, jj] = 1
                bb = np.zeros((k, m), dtype=np.int64); bb[jj, c] = 1
                cc = np.zeros((n, m), dtype=np.int64); cc[i, c] = 1
                u.append(aa); v.append(bb); w.append(cc)
    return n, k, m, np.array(u), np.array(v), np.array(w)


def strassen_embedded(m):
    """<3,3,m>, m even: 2x2 corner by Strassen in column pairs, the rest schoolbook (as in fable-333-plus-eins.md)."""
    u, v, w = [], [], []
    def add(alist, blist, clist):
        aa = np.zeros((3, 3), dtype=np.int64); bb = np.zeros((3, m), dtype=np.int64); cc = np.zeros((3, m), dtype=np.int64)
        for (i, jj, x) in alist: aa[i, jj] += x
        for (i, jj, x) in blist: bb[i, jj] += x
        for (i, jj, x) in clist: cc[i, jj] += x
        u.append(aa % P); v.append(bb % P); w.append(cc % P)
    for blk in range(m // 2):
        c0 = 2 * blk
        A = lambda i, jj, x=1: (i, jj, x)
        B = lambda i, jj, x=1: (i, c0 + jj, x)
        C = lambda i, jj, x=1: (i, c0 + jj, x)
        add([A(0,0), A(1,1)], [B(0,0), B(1,1)], [C(0,0), C(1,1)])
        add([A(1,0), A(1,1)], [B(0,0)], [C(1,0), C(1,1,-1)])
        add([A(0,0)], [B(0,1), B(1,1,-1)], [C(0,1), C(1,1)])
        add([A(1,1)], [B(1,0), B(0,0,-1)], [C(0,0), C(1,0)])
        add([A(0,0), A(0,1)], [B(1,1)], [C(0,0,-1), C(0,1)])
        add([A(1,0), A(0,0,-1)], [B(0,0), B(0,1)], [C(1,1)])
        add([A(0,1), A(1,1,-1)], [B(1,0), B(1,1)], [C(0,0)])
    for c in range(m):
        for i in range(2):
            add([(i, 2, 1)], [(2, c, 1)], [(i, c, 1)])
        for jj in range(2):
            add([(2, jj, 1)], [(jj, c, 1)], [(2, c, 1)])
        add([(2, 2, 1)], [(2, c, 1)], [(2, c, 1)])
    dd = (3, 3, m, np.array(u), np.array(v), np.array(w))
    assert sc.brent_ok(*dd)
    return dd


def main():
    items = []
    for path in sys.argv[2:]:
        name = path.split('/')[-1].replace('_tensor.mpl', '').replace('.json', '')
        n0, k0, m0, u0, v0, w0 = sc.load(path, 3)
        assert sc.brent_ok(n0, k0, m0, u0, v0, w0)
        for o in sc.orientations(n0, k0, m0, u0, v0, w0):
            if o[1] >= 3:                      # at least two channels
                items.append((name, o))
    for fmt in ((3, 3, 2), (3, 3, 4), (4, 3, 4), (4, 4, 4), (5, 4, 5), (6, 3, 6)):
        items.append(('schoolbook', trivial(*fmt)))
    for m in (2, 4, 6):
        items.append(('strassen-embedded', strassen_embedded(m)))
    all_ok = True
    for name, dd in items:
        r1 = check(name, *dd, seed=1)
        r2 = check(name, *dd, seed=2)
        all_ok &= r1 and r2
    print('%d runs: %s' % (2 * len(items), 'ALL OK' if all_ok else 'SOME FAIL'))


if __name__ == '__main__':
    main()
```

## Anhang B: Programm zu Block 2

```python
"""Thresholds for the thin-channel argument (e = 2, t <= 1).  Integer search, no proof.
A channel with g_c <= 2 has l_c <= (l + t)/2, l <= m + 2, h_c = (l_c + g_c)/2, s_c = m - h_c,
dim C^tau_k >= s_c - k g_c, and C^tau_k != 0 forces binom(k+3, 2) <= cap (cap = m for the channel form, 2m for the form as stated)."""
from math import comb

def closed(m, cap):
    for t in (0, 1):
        for l in range(0, m + 3):
            for lc2 in range(0, l + t + 1):          # lc2 = 2 * l_c
                if lc2 % 2:
                    continue
                lc = lc2 // 2
                for gc in (0, 1, 2):
                    if (lc + gc) % 2:
                        continue
                    hc = (lc + gc) // 2
                    sc = m - hc
                    if sc <= 0:
                        return False
                    if gc == 0:
                        continue                      # chain never ends, contradiction for every cap
                    k = (sc - 1) // gc                # largest k with sc - k gc >= 1
                    if comb(k + 3, 2) <= cap(m):
                        return False
    return True

for label, cap in (('cap m', lambda m: m), ('cap 2m', lambda m: 2 * m)):
    bad = [m for m in range(1, 400) if not closed(m, cap)]
    print(label, 'last m not closed:', max(bad) if bad else None, '| not closed:', bad)
```

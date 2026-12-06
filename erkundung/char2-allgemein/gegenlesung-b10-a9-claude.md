Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung zu B₁₀/B₁₁ (Δ_A = 2) und zu A₉ (u_Ω = 7), Charakteristik 2

## 0. Rahmen und Übersicht

**übernommen (Quelle)** — Auftrag `erkundung/char2-allgemein/auftrag-gegenlesung-b10-a9-claude.md`, gelesen auf dem Zweig `claude/a9-paket16-auftraege` (Stand `177b93a`); der Zweig ist in `main` enthalten, mein Zweig setzt auf `main` bei `dd6c834` auf. Die gelesenen Dateien sind auf beiden Ständen gleich. Gelesen habe ich ausschließlich die Leseliste: `CLAUDE.md`, `chatgpt-b10-b11-deltaA-zwei-gram.md` (im Folgenden B-Datei), `chatgpt-a9-uomega7-defektgerade.md` (A-Datei), `chatgpt-restprofile-9-11.md` (Restprofile, §0–§2, §6.1, §9), `chatgpt-e11-deltaA-eins-gram.md` (G1-Datei, §1–§3), `chatgpt-a-familie-9-11.md` (Familie, §0, §1.3, §2, §3) und `openrouter/astra-a-familie.md` (Astra). Nicht geöffnet: `pruefung-*.md`, `gegenlesung-*.md`, `LOG.md`, `STATUS.md`, `erkundung/lage-n2m.md`. Wegen der abschließenden Leseliste habe ich auch `PROTOKOLL.md` und `versuche/` nicht gelesen. Das Projektgedächtnis hat mir keine Prüfurteile oder Befunde eingeblendet. Keine Fremdmodell-Anfrage, kein Subagent. Zwei Rechenblöcke, beide weit unter 30 Minuten (alle Läufe zusammen unter fünf Sekunden).

**hergeleitet (Prosa)** — Übersicht der Urteile. Die Begründungen stehen in §1 und §2, die Skripte mit Rohausgabe in §3.

| Kontrollpunkt | Gegenstand | Urteil |
|---|---|---|
| T1.1 | B-Datei §2: dim 𝒟 = 2, U = 0, Gram-Identifikation, Funktionale (11) | trägt |
| T1.2 | B-Datei §3: Ratio-Sättigung (13), gemischte Koszul-Identität (15), „nur bei Δ_A = 2“ | trägt mit Korrektur (Präzisierung der Δ_A-Aussage) |
| T1.3 | B-Datei §4, §5: Ausschlüsse (B,R) = (2,0) und (1,1); Rolle von W = V₀ ≠ 0 | trägt |
| T1.4 | B-Datei §8: Abzählskript gegen Rohausgabe | trägt |
| T2.1 | A-Datei §3: (C13) und Tabelle | trägt |
| T2.2 | A-Datei §3.1: Nullstellen der Vektorquadrik (C14) | trägt mit Korrektur (Formulierung „Fernpunkt“; Zusatz τ ≠ 0) |
| T2.3 | A-Datei §3.2: (C16)–(C19), Q kein Y-Blockpunkt | trägt |
| T2.4 | A-Datei §5.1: Operatorargument im scharfen Fall b = 8, f = 4 | trägt mit Korrektur (redaktionell: „mindestens vier“) |
| T2.5 | A-Datei §4, §5.2: ganzzahlige Kapazitäts- und Kostenschranken | trägt |

**offen** — Nicht Gegenstand dieser Gegenlesung und nicht nachgerechnet: B-Datei §7 (optional E₁₁), A-Datei §1 und §6 sowie die Eingänge, die beide Dateien übernehmen (SC/FE-Rahmen, K35a, c-Injektivität, Restprofile (2), (16), die Sättigungsfilter aus Restprofile §5.1, die Blockstruktur aus Familie §3). Die Urteile gelten unter diesen Eingängen. Die exakten Rechnungen über GF(2), GF(4) und GF(8) prüfen einzelne lineare Algebra- und Polynomschritte an Beispielen. Sie sind keine Suche nach Verfahren und kein Ersatz für die Prosa.

## 1. Teil 1: B₁₀ und B₁₁ bei Δ_A = 2

### 1.1 Paarraum, U = 0 und Gram-Identifikation (B-Datei §1–§2)

**hergeleitet (Prosa)** — Δ_A = r + |Ω| − 6m ist die Spaltenzahl minus der Zeilenzahl von X_A. Mit |Ω| = ρ_J + u + d_Ω + q und ρ_J = m + 1 (g = 0) folgt Δ_A = u + d_Ω + q. Die Abbildung K′_Y → F^Y/K′_Y, f ↦ b₀f, ist surjektiv, weil F^Y = K′_Y + b₀K′_Y. Daher ist ℓ₀ = 2 dim K′_Y − |Y| = 2(2m−1−u) − (4m−2−Δ_A) = Δ_A − 2u = d_Ω + q − u. Bei Δ_A = 2 folgt u ≤ 1 und die drei Verteilungen aus (4) der B-Datei.

**hergeleitet (Prosa)** — Die Restriktion 𝒟 → M_{Y,0}, (f,w) ↦ f_Y, ist surjektiv: Man hebt f_Y nach K′ und b₀f_Y ∈ K′_Y ebenfalls. Ihr Kern ist U × U. Also gilt allgemein dim 𝒟 = 2u + ℓ₀ = Δ_A, unabhängig von u. Die erste Projektion ist genau dann injektiv, wenn U = 0. Die Werte u = 0, d_Ω = q = 1 aus (5) entnimmt die B-Datei der Abzählung. Die Kreuzprobe in §3.1 bestätigt: Das Skript der Restprofile, eingeschränkt auf Δ_A = 2, liefert genau dieselben 8 bzw. 16 Hilfstupel, alle mit u = 0.

**übernommen (Quelle)** — Die Filter, die u = 1 bei Δ_A = 2 ausschließen, stammen aus Restprofile §5.1 (volle U²-Sättigung) und stehen nicht auf meiner Leseliste. Insofern ist U = 0 ein übernommener Eingang.

**hergeleitet (Prosa)** — Blockformel. Mit den Zeilenindizes (i,j′,k) von X_A und (j,k′,i′) von Y_A gilt 𝒫_{(i,j′,k),(j,k′,i′)} = Σ_t α_t[i,j] β_t[j′,k] γ_t[k′,i′] = δ_{jj′}δ_{kk′}δ_{ii′}. Daher ist 𝒫 eine Permutationsmatrix der Größe 6m, und der Block (t,s) von Y_Aᵀ𝒫ᵀX_A ist Σ_{i,j,k} R_t[j,·] γ_t[k,i] L_s[i,·] β_s[j,k] = R_tᵀ β_s γ_t L_s. 𝒢 ist idempotent vom Rang 6m. Π = I − 𝒢 hat Bild ker X_A, Πᵀ hat Bild ker Y_A, und mit Π = P_A Qᵀ folgt QᵀP_A = I aus Π² = Π. Der Block (ω,s) von 𝒢, rechts mit R_sᵀ multipliziert, ergibt (8). Die Zuordnung 𝒒 ↦ (m_s = R_s𝒒_s)_s ist injektiv, und Y_A𝒒 = 0 heißt genau, dass beide Koordinatenfamilien in K′ liegen, auf Rang-eins-Stellen mit m_s ∈ F·R_s. Auf Y ist R_s = (1, b₀)ᵀ, also ker Y_A ≅ 𝒟. Das Skript in §3.2 bestätigt Permutationseigenschaft, Blockformel, (8) und ker Y_A = 𝒟 an einer Zerlegung von ⟨3,2,2⟩ über GF(2) (Strassen plus Standardterme, zufällige Sandwich-Transformation) mit Δ_A = 0, 2, 4 und über GF(4) mit Δ_A = 2.

**hergeleitet (Prosa)** — Funktionale (11). Mit α = (a b) auf Ω bzw. (a, b₀a) auf Y und β = (p;q) hat β_sΞᵀα_s die Einträge (Σa_iπ(j_i), Σb_iπ(j_i); Σa_ij_i, Σb_ij_i). Das ist (10). Die Darstellung Ξᵀ = Σ_ω Θ(j)_ω γ_ω übernehme ich aus der G1-Datei §3.1. Setzt man (8) ein, wird V = Σ_ω Θ(j)_ω U_ω mit Mᵀ multipliziert. Die Zeile r ergibt Σ_k V_{rk}(f^{(k)}, w^{(k)}). Weil die beiden Paare eine Basis von 𝒟 sind, folgt V_{1k} = 0 und (u_B, w_B) = −Σ_k V_{0k}(f^{(k)}, w^{(k)}). Das ist (11) mit τ_k = −V_{0k}, eindeutig. Die Existenz von τ braucht U = 0 nicht. U = 0 wird erst gebraucht, um δ auf ℒ zu definieren.

**hergeleitet (Prosa)** — Urteil T1.1: **trägt.**

### 1.2 Ratio-Sättigung (13) und gemischte Koszul-Identität (15)

**hergeleitet (Prosa)** — Für h ∈ H liegt (u_λ(h), w_λ(h)) in 𝒟, denn auf Y ist c_λ = 0, also w_λ = b₀u_λ (Charakteristik 2). Somit gilt δ(u_λ(h)) = c_λψ(h) für jede Richtung. Bei generischem λ ist c_λ auf ganz Ω von null verschieden, weil (c₁, c₂) ≠ 0 auf Ω. Daher ist der Kern von h ↦ δ(Paar) genau E. Auf E hat die Paarabbildung wegen U = 0 den Rang R. Insgesamt hat sie den Rang B + R. Bei B + R = 2 = dim 𝒟 ist sie surjektiv, und δ(ℒ) = c_λℬ für jede generische Richtung. Für zwei unabhängige generische Richtungen stabilisiert der Diagonaloperator c_μ/c_λ den Raum D_Ω^{err}. Ein invarianter Unterraum eines diagonalisierbaren Operators ist die direkte Summe seiner Schnitte mit den Eigenräumen, in jeder Charakteristik. Damit gilt (13) samt der Zerlegung in höchstens B Ratio-Klassen.

**hergeleitet (Prosa)** — Zusatz zur Richtungswahl: Die Ratio-Werte r₀, r₁, r₂ liegen in F = k(z), nicht notwendig in k. Ein Richtungswechsel mit F-Koeffizienten ist ein Basiswechsel des ersten Faktors, der die Koordinate 0 festhält. Darunter transformieren a, b, c, Θ, u_B und w_B kovariant. Die kombinierte c-Injektivität, K35a, H und W = V₀ bleiben erhalten. Das stützt die entsprechende Bemerkung der B-Datei.

**hergeleitet (Prosa)** — (14)/(15) habe ich von Hand nachgerechnet. Mit π(a_ih) = a_iπ(h) + c_ih + u_i(h) heben sich in u_B(j_h) die Terme a₁c₂ + a₁b₂ = a₁a₂b₀ und a₂c₁ + a₂b₁ = a₁a₂b₀ gegenseitig weg. In w_B(j_h) gelten a₂b₁ + a₁b₂ = a₂c₁ + a₁c₂ und b₁c₂ + b₂c₁ = b₀(a₂c₁ + a₁c₂), jeweils in Charakteristik 2. Daraus folgen beide Zeilen von (14), und mit b₂ + a₂b₀ = c₂ folgt (15). Das Skript in §3.2 bestätigt die Identitäten durch 2000 Auswertungen über GF(2⁸).

**hergeleitet (Prosa)** — Zur Frage „nur bei Δ_A = 2“. Der Schluss braucht zweierlei: (i) U = 0, damit δ auf ℒ definiert ist, und (ii) B + R = dim 𝒟 = Δ_A, damit die Paarabbildung surjektiv ist. Die Kreuzprobe in §3.1 zerlegt die Hilfstupel der Restprofile nach Δ_A = u + d_Ω + q:

| Profil | Δ_A = 2 | Δ_A = 3 | Δ_A = 4 |
|---|---|---|---|
| B₁₀ | 8, u = 0, B+R = 2 | 64, u = 1; B+R = 2 (32), B+R = 3 (32) | 68, u = 2; B+R ∈ {2,3} |
| B₁₁ | 16, u = 0, B+R = 2 | 160, u = 1; B+R = 2 (96), B+R = 3 (64) | 208, u = 2; B+R ∈ {2,3} |

**hergeleitet (Prosa)** — Für B₁₀/B₁₁ treffen (i) und (ii) also tatsächlich nur bei Δ_A = 2 zusammen. Die Begründung muss aber präzisiert werden. Bei Δ_A = 3 gibt es Tupel mit Ranggleichheit B + R = 3 = dim 𝒟; dort scheitert der Schluss an u = 1, nicht an B + R < dim 𝒟. §6 der B-Datei nennt beide Hindernisse; erst das zweite (U ≠ 0) deckt Δ_A = 3 ab. Bei Δ_A = 4 gilt B + R ≤ 3 < 4. Die Aussage ist profilabhängig: Bei E₁₁ sind (i) und (ii) auch bei Δ_A = 1 erfüllt (G1-Datei) sowie bei Δ_A = 2 mit u = 0 und B + R = 2 (15 Hilfstupel). Die Sättigung ist dort also nicht an Δ_A = 2 gebunden.

**hergeleitet (Prosa)** — Urteil T1.2: **trägt mit Korrektur.** (13) und (15) tragen. Die Δ_A-Aussage ist zu lesen als: „Für B₁₀/B₁₁ gelten U = 0 und B + R = Δ_A gemeinsam nur bei Δ_A = 2. Bei Δ_A = 3 verhindert U ≠ 0 den Schluss, bei Δ_A = 4 zusätzlich B + R < Δ_A.“

### 1.3 Ausschlüsse (B,R) = (2,0) und (1,1) (B-Datei §4, §5)

**hergeleitet (Prosa)** — §4.1: c₂ = c_μ − r₀c_λ verschwindet auf S_ψ, also δ(u₂(h)) = c₂ψ(h) = 0. Weil δ auf ℒ injektiv ist, folgt u₂(H) = 0. Mit (16) ist c₂h₀ = 0 auf Ω∖S_ψ, auf S_ψ und auf Y ist c₂ = 0. Das widerspricht der c-Injektivität (auch wenn S_ψ = Ω, denn dann ist c₂ ≡ 0 eine nichtnullige Richtung mit Kern ganz H). Trägt.

**hergeleitet (Prosa)** — §4.2: Die neuen c₁, c₂ verschwinden genau auf S₂ bzw. S₁. (17) folgt aus c₁ℬ = (c₁/c_λ)D_Ω^{err} = F v₁. Die Unabhängigkeit von χ₁, χ₂ folgt aus der Surjektivität von h ↦ c_λψ(h). (18) habe ich aus (15) mit u₁(h) = f₁, u₂(h) = 0 bzw. umgekehrt nachgerechnet, mit (a₂c₁ + a₁c₂)ψ(h) = a₂v₁ bzw. a₁v₂. (20) gilt punktweise: auf Y und S₂ wegen c₁ = 0, auf S₁ wegen a₂ = α, auf Ω∖S_ψ an Stellen mit c₁h₀ ≠ 0 über f₁ ≠ 0, c₂ = 0, f₂ = 0 und a₂ = α. Trägt.

**hergeleitet (Prosa)** — §5.1: Die Relation j ≠ 0 aus E ∩ h₀P₁ ist korrekt: Wäre j = 0, so folgte aus der Unabhängigkeit von h₀ℓ und h₀ℓ′, dass ℓ = ℓ′ = 0. (21) folgt aus ψ(Σa_ie_i) = 0 und ψ(E) = 0. (22) folgt aus K35a und der Injektivität von Θ. Zu (23): Weil f ∉ span(a₁f, a₂f) und f ∈ ℒ mit dim ℒ = 2, ist ℒ ∩ span(a₁f, a₂f) höchstens eindimensional. Daher hat (M + α₀I) Rang ≤ 1, und det(M + α₀I) = det M + α₀ tr M + α₀² = det M wegen tr M = α₀ (Charakteristik 2; Zufallsauswertung in §3.2). Dass f in A liegt, wird nicht gebraucht; es genügt ker δ = Ff. Trägt.

**hergeleitet (Prosa)** — §5.2–§5.4: (24) folgt aus δ(u₁(h)) = c₁ψ(h) = χ(h)v und δ(u₂(h)) = 0. Die Fallunterscheidung (φ|E, θ|E abhängig) ist vollständig. In §5.4 macht die Ersetzung „Richtung 1 plus κ·Richtung 2“ in Charakteristik 2 die erste Fehlerkomponente auf E zu null (φ + κθ = 2κθ = 0); in anderer Charakteristik wäre ein Minuszeichen nötig, hier ist alles in Ordnung. (26), (27) und g = 0 auf Ω∖S_ψ habe ich nachgerechnet, ebenso (28). Trägt.

**hergeleitet (Prosa)** — Wo der Lift auf W = V₀ ≠ 0 benutzt wird:

1. Liftidentität (16): ψ(a_ih₀) ∈ ℬ verlangt a_ih₀ ∈ H, also h₀ ∈ W. Benutzt in §4.1 (c₂h₀ = u₂(h₀)), §4.2 (c₁h₀ = χ₁(h₀)f₁), §5.3 (c₂h₀ = θ(h₀)f) und §5.4 (c₂h₀ = θ(h₀)f).
2. Zugehörigkeit (a_i − α)h₀ ∈ H in (20) und (28): Die c-Injektivität gilt nur auf H, nicht auf J. Erst h₀ ∈ W macht (a_i − α)h₀ zu einem Element von H. K35a liefert dann (a_i − α)h₀ ≠ 0.
3. Polynomblock h₀P₁ ⊆ H in §5.1: daraus dim(E ∩ h₀P₁) ≥ 2 und die lineare Relation j ∈ E³.

Genau diese drei Stellen fehlen bei E₁₁ (W = 0), in Übereinstimmung mit §7.2 der B-Datei.

**hergeleitet (Prosa)** — Urteil T1.3: **trägt** (unter den in §0 genannten Eingängen, insbesondere U = 0 und B + R = 2 aus der Abzählung).

### 1.4 Abzählskript (B-Datei §8)

**hergeleitet (Prosa)** — Ich habe den Python-Block aus §8 der B-Datei unverändert herausgeschnitten und mit Python 3.13 ausgeführt. Die Ausgabe stimmt Zeichen für Zeichen mit der dort abgedruckten Rohausgabe überein (`diff` leer, §3.1). Zusätzlich liefert das Skript der Restprofile (§9 dort), eingeschränkt auf Δ_A = 2, für B₁₀, B₁₁ und E₁₁ exakt dieselben Tupelmengen wie das spezialisierte Skript (8, 16, 66). Den Filtervergleich Zeile für Zeile habe ich auch von Hand gemacht. Das spezialisierte Skript ist eine treue Einschränkung von Restprofile §9 auf g = 0, d = 1, n = 4, e = 0, Charakteristik 2, mit der Zusatzbedingung u + d_Ω + q = 2.

**hergeleitet (Prosa)** — Urteil T1.4: **trägt.** Die Zeile `after new arguments: 0` ist, wie die B-Datei selbst sagt, eine Kodierung der Prosa (Assertion u = 0, B + R = 2) und keine Rechnung.

## 2. Teil 2: A₉ bei u_Ω = 7

### 2.1 Lokale Defektabrechnung (C13) und Tabelle

**hergeleitet (Prosa)** — (C9): Für P ∈ L gilt P^{[2]}·n^{[2]} = (P·n)² = 0 in Charakteristik 2, also n^{[2]} ∈ (P^{[2]})^⊥. Die Projektion des letzten Faktors modulo Fn^{[2]} hat auf X_P den Kern X_P ∩ P²⊗Fn^{[2]} und ein Bild der Dimension ≤ 1. Daraus folgt d_L = m_L + k_L. (C10): X_L liegt in Γ²(ker n)⊗F³, der Projektionskern dort ist U_L, und die Bilder sind die quartischen Auswertungsvektoren an verschiedenen Punkten von ℙ¹. Exakt über GF(8) bestätigt (§3.3): Auf drei zufälligen Geraden ergibt jede der 3·512 Teilmengen der neun Punkte den Rang min(5, k_L).

**hergeleitet (Prosa)** — (C13): Für P ∈ L ist n(P) = 0, also s_ω pr_P k = 0 und K ∩ L = ∅. Weil die A_i mit T, N kommutieren, gilt A_n l = T A_n z = s_ω Tk und A_n n^{row} = s_ω Nk. Damit ist A_n(U_L) = D⁺. A_n = Σ_P n(P) pr_P hat auf 𝒱 den Kern ⊕_{n(P)=0} X_P = X_L. Also dim(U_L ∩ X_L) = 3 − ρ. Die Tabelle folgt aus den beiden Gleichungen d_L = m_L + k_L und d_L − min(5, k_L) = 3 − ρ: Regulär heißt m_L = 3 − ρ, Ausnahme heißt d_L = 8 − ρ und m_L = d_L − k_L ≤ 2 − ρ. Bei ρ = 3 ist die Ausnahme wegen d_L ≥ k_L ≥ 6 > 5 unmöglich. Zweierblöcke auf L sind für L markiert, daher ist ihre Zahl ≤ m_L.

**hergeleitet (Prosa)** — Urteil T2.1: **trägt.**

### 2.2 Nullstellen der Vektorquadrik (C14)

**hergeleitet (Prosa)** — (C15) folgt aus (xa + yb)^{⊗2}⊗n^{[2]} = λ⁻¹(x²z + xy l + y² n^{row}) und A_n X_L = 0. Auf einer regulären Geraden ist U_L ∩ X_L die direkte Summe der markierten Linien, weil die Projektionsbilder unabhängig sind. Die Aussage über reine Quadrate im Spann zweier markierter Quadrate ist die Kegelschnitteigenschaft der Veronese-Kurve xz = y² (exakt über GF(8) bestätigt, §3.3).

**hergeleitet (Prosa)** — ρ = 1: Fk ⊕ Fk ist invariant unter der globalen Begleitmatrix ⊕_P 𝒞_P. Diese ist nach Familie (23) blockweise diagonalisierbar, also auch ihre Einschränkung [[0,1],[η,τ]]. Eine nicht skalare diagonalisierbare 2×2-Matrix hat zwei verschiedene Eigenwerte. Zusatz: In Charakteristik 2 hat x² + τx + η genau dann zwei verschiedene Nullstellen, wenn τ ≠ 0. Die Folgerung ist also gleichwertig mit **Tk = τk mit τ ≠ 0**, exakt bestätigt über GF(8) für alle (τ, η) (§3.3). Die Nullstellen von (x² + τxy + ηy²)k sind die Paare (β_i : 1) mit den Eigenwerten β_i. Der Parameter (1 : 0) ist **nie** eine Nullstelle, weil der Koeffizient von x² der Vektor k ≠ 0 ist.

**hergeleitet (Prosa)** — Korrektur zur Formulierung: Der Zusatz „einschließlich eines möglichen Fernpunkts“ ist missverständlich. Liest man ihn als Parameter (1 : 0), ist er falsch (siehe oben). Liest man ihn als Punkt xa + yb mit nullter Koordinate null, ist er harmlos: Auf einer regulären defekten Geraden sind beide Nullstellen markierte Y-Punkte, also affin. Die Schlüsse der A-Datei hängen davon nicht ab.

**hergeleitet (Prosa)** — ρ = 2: Der Koeffizientenraum hat einen eindimensionalen Kern (κ₀, κ₁, κ₂), und (x² : xy : y²) bestimmt (x : y). Höchstens eine Nullstelle; eine reguläre defekte Gerade (m_L = 1) liefert eine. ρ = 3: kein Kern, keine Nullstelle, passend zu m_L = 0. Trägt.

**hergeleitet (Prosa)** — Urteil T2.2: **trägt mit Korrektur** (Formulierung „Fernpunkt“ streichen oder präzisieren; die Bedingung τ ≠ 0 kann als ausdrückliche Folgerung ergänzt werden).

### 2.3 Trägerschranke (C16), (C17)–(C19)

**hergeleitet (Prosa)** — (C16): Aus π₀k = Σ_{P∈K} P⊗g_P = 0 folgt: Für jede Koordinate des letzten Faktors liegt (g_{P,r})_P im Relationsraum der Punktspalten. Bei höchstens zwei Punkten und bei drei nichtkollinearen Punkten ist er null. Bei drei kollinearen Punkten ist er eindimensional mit lauter nichtnullen Einträgen c_P, also g_P = c_P g und g ⊥ span(P^{[2]}), damit g ∝ n₀^{[2]} (Frobenius: (P·n₀)² = P^{[2]}·n₀^{[2]}). Bei vier Punkten vom Rang drei ist der Relationsraum eindimensional. Liegen drei davon auf einer Geraden, hat die Relation an der vierten Stelle eine Null, also g₄ = 0. Liegen keine drei auf einer Geraden, haben die P^{[2]} wegen det(P^{[2]}) = det(P)² den Rang drei, also g = 0. Die Formulierung „vier nichtkollineare Punkte“ der A-Datei umfasst beide Unterfälle; das sollte ausgeschrieben werden. Exakt über GF(4) (alle Mengen mit höchstens vier affinen Punkten, gezählt als Komponententupel):

| Lage von K | dim der Tupel mit Σ P⊗g_P = 0 | Tupel mit vollem Träger |
|---|---|---|
| 1 oder 2 Punkte | 0 | nein |
| 3, nicht kollinear | 0 | nein |
| 3, kollinear | 1, Gestalt (c_P P²⊗n₀^{[2]}), alle c_P ≠ 0 | ja |
| 4, keine drei kollinear | 0 | nein |
| 4, genau drei kollinear | 1 | nein |
| 4, kollinear | 2 | ja |

**hergeleitet (Prosa)** — Damit gilt |K| ≥ 3, ρ ≥ 2 ⇒ |K| ≥ 4 und |K| ≤ 4 ⇒ K kollinear. Bei vier kollinearen Punkten ist die Tupelmenge zweidimensional; der Zweig ρ = 2 mit kollinearem K ist also linear-algebraisch nicht leer, und §4.2 wird gebraucht.

**hergeleitet (Prosa)** — (C17): A_n ist auf ⊕_{P∉L} X_P invertierbar und blocktreu. Die Komponente eines Vektors aus U_L außerhalb von X_L ist daher A_n⁻¹ seines Bildes, also liegt sie in O_L = (A_n|_{X_K})⁻¹D⁺. Wegen A_n(U_L) = D⁺ ist das Bild ganz O_L. (C18): π_n = π₀A_n, also π_n O_L = π₀D⁺ = 0. Ein symmetrischer Tensor mit verschwindender n-Kontraktion im ersten Faktor verschwindet auch im zweiten, liegt also in Γ²(ker n)⊗F³. Bei K ⊆ L₀ ist Γ²(ker n) ∩ Γ²(ker n₀) = Γ²(Q), und die Spur gibt (Q^{[2]})^⊥. Exakt über GF(8) bestätigt (§3.3): In 451 Fällen mit |K| ∈ {3, 4, 5} kollinear und L ∩ K = ∅ liegt Σ_P n(P)⁻¹ k_P in Q²⊗(Q^{[2]})^⊥.

**hergeleitet (Prosa)** — Warum Q kein Y-Blockpunkt sein kann: Nur bei ρ = 2 gilt Gleichheit O_L = Q²⊗(Q^{[2]})^⊥. Jeder Block X_Q ⊆ Q²⊗(Q^{[2]})^⊥ läge dann in O_L ⊆ X_K, obwohl X_Q ∩ X_K = 0 wegen der direkten Zerlegung und Q ∉ K (Q ∈ L, K ∩ L = ∅). Das Argument ist richtig und an ρ = 2 gebunden. Bei ρ = 1 ist O_L eine Gerade, und Q **kann** ein Einerblock sein; genau das tritt in §5.1 der A-Datei ein und wird dort getrennt behandelt. Bei der Weiterverwendung von (C18) muss diese Grenze beachtet werden.

**hergeleitet (Prosa)** — (C19): X_L ⊕ O_L liegt in Γ²(ker n)⊗F³ und enthält U_L. Seine Projektion hat die Dimension d_L + ρ − 3, ebenso viel wie die von X_L. Also liegt die quartische Auswertung an Q im Spann der Auswertungen der beitragenden Blockpunkte von L, und da Q selbst kein Blockpunkt ist, folgt k_L ≥ 5. Mit der Tabelle ergibt sich d_L = 6 und höchstens ein Zweierblock. Trägt.

**hergeleitet (Prosa)** — Nebenbefund, ohne Auswirkung auf die A-Datei: Die maximalen Blöcke an vier kollinearen Punkten spannen in Charakteristik 2 nur einen siebendimensionalen Raum (exakt über GF(8), §3.3). Grund: Ein Funktional (A,B,C) auf Γ²(ker n₀)⊗F³ annulliert P²⊗(P^{[2]})^⊥ genau dann, wenn Q(s,t) = s²A + stB + t²C parallel zu P^{[2]} = s²a′ + t²b′ ist (a′ = a^{[2]}, b′ = b^{[2]}). Für vier Punkte mit Quartik f = Σ f_i s^{4−i}t^i löst A = f₀b′ + μa′, B = f₁b′ + f₃a′, C = f₄a′ + νb′ mit μ + ν = f₂ die Bedingung Q × P^{[2]} = f·n₀^{[2]}. Neben der Spur gibt es also ein zweites Funktional. Ab fünf Punkten gilt das nicht mehr (Rang 8 = dim Γ²(ker n₀)⊗F³ ∩ ker tr). Folgerung: Vier kollineare Punkte können nicht alle Zweierblöcke sein. In den Fällen der A-Datei folgt das bereits aus m_L ≤ 3 bzw. m_L ≤ 2 auf einer der zehn Geraden. Für Geraden außerhalb der zehn Rohgeraden (etwa L₀) ist es eine zusätzliche, bisher nicht benutzte Einschränkung.

**hergeleitet (Prosa)** — Urteil T2.3: **trägt.**

### 2.4 Operatorargument im scharfen Fall b = 8, f = 4 (A-Datei §5.1)

**hergeleitet (Prosa)** — Interpolation: Auf einer nichtdefekten regulären Geraden ist U_L = ⊕ der drei markierten Linien, und (sa + tb)² = Σ c_P(s,t) P̂² mit binären Quadriken c_P, die an den Parametern der beiden anderen Markierungen verschwinden. c_P(1,0) ≠ 0, weil a_ω nach FE kein Y-Punkt ist. Aus Familie (24) folgt T_P e_P = τ_P e_P und N_P e_P = η_P e_P, wobei (τ_P, η_P) die Koeffizienten der auf s² normierten Quadrik sind. Verschiedene Nullstellenpaare ergeben verschiedene normierte Quadriken. Exakt über GF(8) bestätigt (§3.3): alle 56 Parametertripel ohne (1 : 0) auf drei zufälligen Geraden; c_P(1,0) ≠ 0, drei verschiedene Paare (τ, η), Nullstellen an den beiden anderen Markierungen.

**hergeleitet (Prosa)** — Skalare Operatoren: Jeder Zweierblock hat im scharfen Fall mindestens drei Markierungen auf verschiedenen Geraden, also drei verschiedene Eigenlinien in X_P. T_P und N_P sind daher skalar. Wegen ρ = 1 gilt Tk = τk und Nk = ηk, mit pr_P k ≠ 0 für P ∈ K also T_P = τI und N_P = ηI auf allen Blöcken in K. Alle Markierungen aus K tragen damit dasselbe Paar (τ, η). Zwei davon auf einer nichtdefekten regulären Geraden sind unmöglich. Das braucht, dass im scharfen Fall alle neun nichtdefekten Geraden regulär sind; das ist der Fall.

**hergeleitet (Prosa)** — Zählung und Lage von Q: |K| ≥ 4 ergäbe mindestens drei Zweierblöcke in K und ≥ 3·3 + 1 = 10 > 9 Markierungen. Redaktionell: „Enthielte K vier“ ist als „enthielte K mindestens vier“ zu lesen. Also |K| = 3, kollinear auf L₀, und O_L = F(Q²⊗n₀^{[2]}) nach (C16)/(C18). Die Projektion ist ungleich null (n₀ ≠ n). k_L ≤ 3 (höchstens zwei Zweierblöcke auf L, die für L markiert sind, und ein Einerblock im ganzen System). Die Unabhängigkeit von höchstens vier Auswertungen erzwingt, dass Q ein beitragender Blockpunkt ist. Ein Zweierblock bei Q enthielte O_L ⊆ X_K, also ist Q der Einerblock, unmarkiert auf L. Die drei Punkte von K sind dann Zweierblöcke mit genau drei Markierungen, jede der neun nichtdefekten Geraden geht durch genau einen von ihnen (insbesondere ist L₀ keine der zehn Geraden), und jeder der vier vierfach markierten Punkte liegt auf höchstens drei nichtdefekten Geraden. Seine vierte Gerade ist L. Das ergibt vier Markierungen auf L statt zwei. Trägt.

**hergeleitet (Prosa)** — Urteil T2.4: **trägt mit Korrektur** (nur redaktionell: „mindestens vier“; die Voraussetzung FE für c_P(1,0) ≠ 0 sollte ausdrücklich genannt werden, die A-Datei tut das).

### 2.5 Kapazitäts- und Kostenschranken (A-Datei §4, §5.2, dazu §2 und §5.1)

**hergeleitet (Prosa)** — Das Skript in §3.4 rechnet 53 Ungleichungen aus ausdrücklich aufgezählten Annahmen nach: Gesamtbudget 17, Blockdimensionen, Zahl der Zweierblöcke je Gerade, Mindestzahl von K-Punkten außerhalb, Abzüge an Schnittpunkten (bei verschiedenen Schnittpunkten und bei Konkurrenz, mit der Bedingung „höchstens ein Zweierblock je defekter Gerade“) und verlorene Markierungen an Zweierblöcken defekter Geraden. Die Kapazität einer Blockmenge berechnet das Skript selbst, als Maximum über die zulässige Zahl der Zweierblöcke. Die Schnittabzüge bestimmt es durch vollständige Aufzählung der zulässigen Schnittblockdimensionen. Alle Ungleichungen der A-Datei halten. In vier Fällen gilt Gleichheit; diese schließt die A-Datei nicht durch Zählen, sondern durch ein Zusatzargument aus: 4.1c (j = 1, dann 4.1d/4.1e), 5.1f (vier vierfach markierte Punkte außerhalb E, Widerspruch nach §2 (i)), 5.1g (f = 4, Operatorargument) und 5.2c (j = 1, dann 5.2d/5.2e). An einer Stelle ist die Schranke der Datei grober als nötig (4.1b: außerhalb 2·(17 − d), ohne die Punktbedingung |K| ≥ 4). Mit ihr ergibt sich 7 bzw. 10 statt 10 bzw. 12. Das ändert nichts.

**hergeleitet (Prosa)** — Zusätzlich habe ich die Schnittrechnungen im Text nachvollzogen: In §4.2 und §5.2 kann bei drei verschiedenen Schnittpunkten höchstens ein Schnittblock zweidimensional sein, weil jeder Zweierblock an einem Schnittpunkt den einzigen Zweierblock beider Geraden verbraucht. Bei Konkurrenz ist der Abzug 2·dim. In §4.2 ist bei E = L₀ der Schnitt mit jeder defekten Geraden der Punkt Q, also nach (C18) kein Blockpunkt. Für E ≠ L₀ liegen höchstens ein K-Punkt auf E und keiner auf den defekten Geraden.

**hergeleitet (Prosa)** — Urteil T2.5: **trägt.**

## 3. Skripte und Rohausgaben

**hergeleitet (Prosa)** — Python 3.13, nur Standardbibliothek. Arbeitsverzeichnis mit Kopien der Skripte; die Quelldateien des Repos werden nur gelesen.

### 3.1 Abzählung: Rohausgabe der B-Datei und Kreuzprobe mit Restprofile §9

```bash
F=erkundung/char2-allgemein
awk '/^```python/{f=1;next} /^```/{if(f){exit}} f' $F/chatgpt-b10-b11-deltaA-zwei-gram.md > b_enum.py
awk '/^```python/{f=1;next} /^```/{if(f){exit}} f' $F/chatgpt-restprofile-9-11.md > rp_enum.py
awk '/^```text/{f=1;next} /^```/{if(f){exit}} f' $F/chatgpt-b10-b11-deltaA-zwei-gram.md > b_raw_doc.txt
python3 -I b_enum.py > b_raw_run.txt; diff b_raw_doc.txt b_raw_run.txt && echo IDENTISCH
```

```text
IDENTISCH
```

```python
# cross.py
# Cross-check: Restprofile enumerator (section 9) restricted to Delta_A=g+u+dO+q
# versus the specialised Delta_A=2 enumerator of the B-file (section 8).
import importlib.util, sys
from collections import Counter
def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod); return mod
rp = load('rp', 'rp_enum.py'); bf = load('bf', 'b_enum.py')
for name, m, pr in [('B10', 10, (3,0,1,0,0,4,1)), ('B11', 11, (3,0,1,0,1,4,1)), ('E11', 11, (4,0,1,0,0,4,0))]:
    v,g,d,e,h,n,s = pr
    W = list(rp.witnesses(m, pr, 2, True))
    byD = Counter()
    sat = Counter()
    for w in W:
        k,L,q,p,eps,sig,nu,B,R,t,u,us,aU,ab,eo,eta,dO = w
        D = g+u+dO+q
        byD[D] += 1
        sat[(D, u, B+R)] += 1
    print(name, 'char 2, restprofile after:', len(W))
    print('  by Delta_A:', sorted(byD.items()))
    print('  (Delta_A,u,B+R):', sorted(sat.items()))
    rp2 = sorted(w for w in W if g+w[10]+w[16]+w[2] == 2)
    b2 = sorted(bf.enumerate2(m, s, h))
    print('  Delta_A=2: restprofile', len(rp2), 'B-file', len(b2), 'identical sets:', rp2 == b2)
```

Rohausgabe (`python3 -I cross.py`):

```text
B10 char 2, restprofile after: 140
  by Delta_A: [(2, 8), (3, 64), (4, 68)]
  (Delta_A,u,B+R): [((2, 0, 2), 8), ((3, 1, 2), 32), ((3, 1, 3), 32), ((4, 2, 2), 32), ((4, 2, 3), 36)]
  Delta_A=2: restprofile 8 B-file 8 identical sets: True
B11 char 2, restprofile after: 384
  by Delta_A: [(2, 16), (3, 160), (4, 208)]
  (Delta_A,u,B+R): [((2, 0, 2), 16), ((3, 1, 2), 96), ((3, 1, 3), 64), ((4, 2, 2), 112), ((4, 2, 3), 96)]
  Delta_A=2: restprofile 16 B-file 16 identical sets: True
E11 char 2, restprofile after: 397
  by Delta_A: [(1, 8), (2, 66), (3, 161), (4, 162)]
  (Delta_A,u,B+R): [((1, 0, 1), 8), ((2, 0, 1), 5), ((2, 0, 2), 15), ((2, 1, 1), 35), ((2, 1, 2), 11), ((3, 1, 1), 37), ((3, 1, 2), 84), ((3, 1, 3), 40), ((4, 2, 1), 26), ((4, 2, 2), 74), ((4, 2, 3), 54), ((4, 2, 4), 8)]
  Delta_A=2: restprofile 66 B-file 66 identical sets: True
```

### 3.2 Exakte Kontrollen zu Teil 1

```python
# teil1_exakt.py
# Exact checks for part 1 (B10/B11, Delta_A = 2), characteristic 2.
# (a) Gram block identity (G5)/(8) on a concrete decomposition of <3,2,2> over GF(2).
# (b) char-2 identities (14), (15), (21), (23) by evaluation over GF(2^8) (Schwartz-Zippel).
import random
random.seed(1)

# ---------- GF(2^k) ----------
class GF:
    def __init__(self, k, poly):
        self.k, self.poly, self.q = k, poly, 1 << k
    def mul(self, a, b):
        r = 0
        while b:
            if b & 1: r ^= a
            b >>= 1; a <<= 1
            if a >> self.k: a ^= self.poly
        return r
    def inv(self, a):
        assert a
        r, e = 1, self.q - 2
        while e:
            if e & 1: r = self.mul(r, a)
            a = self.mul(a, a); e >>= 1
        return r

def rref(F, M):
    M = [row[:] for row in M]; piv = []; r = 0
    ncol = len(M[0]) if M else 0
    for c in range(ncol):
        p = next((i for i in range(r, len(M)) if M[i][c]), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]
        iv = F.inv(M[r][c]); M[r] = [F.mul(iv, x) for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c]:
                f = M[i][c]; M[i] = [x ^ F.mul(f, y) for x, y in zip(M[i], M[r])]
        piv.append(c); r += 1
    return M[:r], piv

def rank(F, M): return len(rref(F, M)[0]) if M else 0

def nullspace(F, M, ncol):
    if not M: return [[int(i == j) for j in range(ncol)] for i in range(ncol)]
    R, piv = rref(F, M); free = [c for c in range(ncol) if c not in piv]; out = []
    for fc in free:
        v = [0] * ncol; v[fc] = 1
        for i, pc in enumerate(piv): v[pc] = R[i][fc]
        out.append(v)
    return out

def matmul(F, A, B):
    out = [[0] * len(B[0]) for _ in A]
    for i in range(len(A)):
        for j in range(len(B[0])):
            for l in range(len(B)): out[i][j] ^= F.mul(A[i][l], B[l][j])
    return out

GF2 = GF(1, 0b11)

# ---------- (a) decomposition of <3,2,2>, cyclic convention ----------
# sum_t alpha_t[i,j] beta_t[j',k] gamma_t[k',i'] = delta_jj' delta_kk' delta_ii'
m = 2
def E(r, c, R, C):
    M = [[0] * C for _ in range(R)]; M[r][c] = 1; return M
def add(*Ms):
    out = [[0] * len(Ms[0][0]) for _ in Ms[0]]
    for M in Ms:
        for i in range(len(M)):
            for j in range(len(M[0])): out[i][j] ^= M[i][j]
    return out
A = lambda i, j: E(i, j, 3, 2)
B = lambda j, k: E(j, k, 2, m)
# Strassen on rows 0,1 of A; over GF(2) all signs are +.
prods = [(add(A(0,0),A(1,1)), add(B(0,0),B(1,1))), (add(A(1,0),A(1,1)), B(0,0)),
         (A(0,0), add(B(0,1),B(1,1))), (A(1,1), add(B(1,0),B(0,0))),
         (add(A(0,0),A(0,1)), B(1,1)), (add(A(1,0),A(0,0)), add(B(0,0),B(0,1))),
         (add(A(0,1),A(1,1)), add(B(1,0),B(1,1)))]
Cuse = {(0,0): [0,3,4,6], (0,1): [2,4], (1,0): [1,3], (1,1): [0,1,2,5]}
terms = []
for t, (al, be) in enumerate(prods):
    ga = [[0] * 3 for _ in range(m)]
    for (i, k), ts in Cuse.items():
        if t in ts: ga[k][i] = 1
    terms.append((al, be, ga))
for j in range(2):
    for k in range(m):
        terms.append((A(2, j), B(j, k), E(k, 2, m, 3)))

def brent_ok(F, terms):
    for i in range(3):
        for j in range(2):
            for j2 in range(2):
                for k in range(m):
                    for k2 in range(m):
                        for i2 in range(3):
                            s = 0
                            for al, be, ga in terms:
                                s ^= F.mul(F.mul(al[i][j], be[j2][k]), ga[k2][i2])
                            if s != int(j == j2 and k == k2 and i == i2): return False
    return True

def rand_inv(F, n):
    while True:
        M = [[random.randrange(F.q) for _ in range(n)] for _ in range(n)]
        if rank(F, M) == n: return M
def inverse(F, M):
    n = len(M); R, _ = rref(F, [row + [int(i == j) for j in range(n)] for i, row in enumerate(M)])
    return [row[n:] for row in R]

def sandwich(F, terms):
    X, Y, Z = rand_inv(F, 3), rand_inv(F, 2), rand_inv(F, m)
    Xi, Yi, Zi = inverse(F, X), inverse(F, Y), inverse(F, Z)
    return [(matmul(F, matmul(F, X, al), Yi), matmul(F, matmul(F, Y, be), Zi),
             matmul(F, matmul(F, Z, ga), Xi)) for al, be, ga in terms]

def gram_check(F, terms, label):
    assert brent_ok(F, terms)
    # factor alpha = L R^T
    LR = []
    for al, _, _ in terms:
        if rank(F, al) == 2: LR.append((al, [[1, 0], [0, 1]]))
        else:
            col = next(c for c in range(2) if any(al[i][c] for i in range(3)))
            Lc = [[al[i][col]] for i in range(3)]
            piv = next(i for i in range(3) if Lc[i][0]); ivp = F.inv(Lc[piv][0])
            Rc = [[F.mul(ivp, al[piv][j])] for j in range(2)]
            assert matmul(F, Lc, [[Rc[0][0], Rc[1][0]]]) == al
            LR.append((Lc, Rc))
    rho = [len(L[0]) for L, _ in LR]
    r = len(terms); ncol = sum(rho); Omega = [t for t in range(r) if rho[t] == 2]
    DeltaA = r + len(Omega) - 6 * m
    rows_X = [(i, j2, k) for i in range(3) for j2 in range(2) for k in range(m)]
    rows_Y = [(j, k2, i2) for j in range(2) for k2 in range(m) for i2 in range(3)]
    XA = [[0] * ncol for _ in rows_X]; YA = [[0] * ncol for _ in rows_Y]
    off = []; o = 0
    for t in range(r): off.append(o); o += rho[t]
    for t, (al, be, ga) in enumerate(terms):
        L, R = LR[t]
        for c in range(rho[t]):
            for a, (i, j2, k) in enumerate(rows_X): XA[a][off[t] + c] = F.mul(L[i][c], be[j2][k])
            for a, (j, k2, i2) in enumerate(rows_Y): YA[a][off[t] + c] = F.mul(R[j][c], ga[k2][i2])
    P = matmul(F, XA, [list(x) for x in zip(*YA)])
    is_perm = all(sum(1 for x in row if x) == 1 and 1 in row for row in P) and rank(F, P) == 6 * m
    Pinv = inverse(F, P)
    G = matmul(F, matmul(F, [list(x) for x in zip(*YA)], Pinv), XA)
    Pi = [[G[a][b] ^ int(a == b) for b in range(ncol)] for a in range(ncol)]
    idem = matmul(F, Pi, Pi) == Pi
    # block formula G_ts = R_t^T beta_s gamma_t L_s
    blocks_ok = True
    for t in range(r):
        for s in range(r):
            al_s, be_s, _ = terms[s]; _, _, ga_t = terms[t]
            Lt, Rt = LR[t]; Ls, Rs = LR[s]
            want = matmul(F, matmul(F, matmul(F, [list(x) for x in zip(*Rt)], be_s), ga_t), Ls)
            got = [[G[off[t] + c][off[s] + d] for d in range(rho[s])] for c in range(rho[t])]
            blocks_ok &= (want == got)
    # identity (8): beta_s gamma_w alpha_s = delta I - Pi_{ws} R_s^T  for w in Omega
    eq8 = True
    for w in Omega:
        for s in range(r):
            al_s, be_s, _ = terms[s]; _, _, ga_w = terms[w]; _, Rs = LR[s]
            lhs = matmul(F, matmul(F, be_s, ga_w), al_s)
            Piws = [[Pi[off[w] + c][off[s] + d] for d in range(rho[s])] for c in range(2)]
            rhs = matmul(F, Piws, [list(x) for x in zip(*Rs)])
            rhs = [[rhs[a][b] ^ int(w == s and a == b) for b in range(2)] for a in range(2)]
            eq8 &= (lhs == rhs)
    # ker Y_A versus the pair space D_gen = {(f,w) in K'^2 : (f_t,w_t) in F R_t on rank-one t}
    kerY = nullspace(F, YA, ncol)
    Gam = [[ga[k][i] for (_, _, ga) in terms] for k in range(m) for i in range(3)]  # Gamma: F^r -> F^{3m}
    Kp = nullspace(F, Gam, r)
    # D_gen as nullspace in unknowns (f,w) in F^{2r}
    eqs = []
    for row in Gam:
        eqs.append(row + [0] * r); eqs.append([0] * r + row)
    for t in range(r):
        if rho[t] == 1:
            _, Rt = LR[t]; e = [0] * (2 * r)
            e[t] = Rt[1][0]; e[r + t] = Rt[0][0]   # R0*w_t - R1*f_t = 0 (char 2)
            eqs.append(e)
    Dgen = nullspace(F, eqs, 2 * r)
    # image of ker Y_A under q -> m_s = R_s q_s
    def to_pair(q):
        f = [0] * r; w = [0] * r
        for t in range(r):
            _, Rt = LR[t]
            mm = [0, 0]
            for c in range(rho[t]):
                for a in range(2): mm[a] ^= F.mul(Rt[a][c], q[off[t] + c])
            f[t], w[t] = mm
        return f + w
    img = [to_pair(q) for q in kerY]
    same = rank(F, img) == len(kerY) == len(Dgen) == rank(F, img + Dgen)
    print(label, '| r', r, '|Omega|', len(Omega), 'Delta_A', DeltaA, '| P permutation', is_perm,
          '| Pi idempotent', idem, 'rank Pi', rank(F, Pi), '| blocks', blocks_ok, '| (8)', eq8,
          '| dim kerY_A', len(kerY), 'dim D', len(Dgen), 'kerY_A = D', same, '| dim K\'', len(Kp))

base = terms
gram_check(GF2, base, 'Strassen+standard            ')
t1 = sandwich(GF2, base)
gram_check(GF2, t1, 'sandwich                     ')
pair = t1 + [t1[8], t1[8]]               # cancelling pair, alpha of rank one
gram_check(GF2, pair, 'sandwich + pair rank-one     ')
pair2 = t1 + [t1[0], t1[0]]              # cancelling pair, alpha of rank two
gram_check(GF2, pair2, 'sandwich + pair rank-two     ')
GF4 = GF(2, 0b111)
t4 = sandwich(GF4, base); t4 = t4 + [t4[9], (t4[9][0], t4[9][1], t4[9][2])]
gram_check(GF4, t4, 'GF(4) sandwich + pair r-one  ')

# ---------- (b) char-2 identities by random evaluation over GF(2^8) ----------
F8 = GF(8, 0b100011011)
mu, R_ = F8.mul, lambda: random.randrange(256)
ok14 = ok15 = ok21 = ok23 = True
for _ in range(2000):
    a1, a2, b0, b1, b2, P0, h, U1, U2 = (R_() for _ in range(9))
    c1, c2 = b1 ^ mu(a1, b0), b2 ^ mu(a2, b0)
    pa = lambda ai, ci, Ui: mu(ai, P0) ^ mu(ci, h) ^ Ui      # pi(a_i h) = a_i pi(h)+c_i h+u_i(h)
    pa1, pa2 = pa(a1, c1, U1), pa(a2, c2, U2)
    # j_h = (0, a2 h, a1 h);  u_B = sum a_i pi(j_i) - Theta(j),  w_B = sum b_i pi(j_i)
    uB = mu(a1, pa2) ^ mu(a2, pa1) ^ mu(b1, mu(a2, h)) ^ mu(b2, mu(a1, h))
    wB = mu(b1, pa2) ^ mu(b2, pa1)
    psi = P0 ^ mu(b0, h)
    ok14 &= uB == mu(a2, U1) ^ mu(a1, U2)
    ok14 &= wB == mu(b2, U1) ^ mu(b1, U2) ^ mu(mu(a2, c1) ^ mu(a1, c2), psi)
    ok15 &= (mu(b0, uB) ^ wB) == mu(c2, U1) ^ mu(c1, U2) ^ mu(mu(a2, c1) ^ mu(a1, c2), psi)
    # (21): relation j=(e0,e1,e2), e0 = a1 e1 + a2 e2 (char 2): Theta(j) = c1 e1 + c2 e2
    e1, e2 = R_(), R_(); e0 = mu(a1, e1) ^ mu(a2, e2)
    ok21 &= (mu(b0, e0) ^ mu(b1, e1) ^ mu(b2, e2)) == mu(c1, e1) ^ mu(c2, e2)
    # (23)-type determinant: det(M + alpha0 I) = det M when tr M = alpha0 (char 2)
    m11, m12, m21 = R_(), R_(), R_(); al0 = R_(); m22 = al0 ^ m11
    detM = mu(m11, m22) ^ mu(m12, m21)
    ok23 &= (mu(m11 ^ al0, m22 ^ al0) ^ mu(m12, m21)) == detM
print('identity (14):', ok14, '| (15):', ok15, '| Theta(j)=c1e1+c2e2:', ok21, '| det(M+a0 I)=det M:', ok23)
```

Rohausgabe (`python3 -I teil1_exakt.py`):

```text
Strassen+standard             | r 11 |Omega| 1 Delta_A 0 | P permutation True | Pi idempotent True rank Pi 0 | blocks True | (8) True | dim kerY_A 0 dim D 0 kerY_A = D True | dim K' 5
sandwich                      | r 11 |Omega| 1 Delta_A 0 | P permutation True | Pi idempotent True rank Pi 0 | blocks True | (8) True | dim kerY_A 0 dim D 0 kerY_A = D True | dim K' 5
sandwich + pair rank-one      | r 13 |Omega| 1 Delta_A 2 | P permutation True | Pi idempotent True rank Pi 2 | blocks True | (8) True | dim kerY_A 2 dim D 2 kerY_A = D True | dim K' 7
sandwich + pair rank-two      | r 13 |Omega| 3 Delta_A 4 | P permutation True | Pi idempotent True rank Pi 4 | blocks True | (8) True | dim kerY_A 4 dim D 4 kerY_A = D True | dim K' 7
GF(4) sandwich + pair r-one   | r 13 |Omega| 1 Delta_A 2 | P permutation True | Pi idempotent True rank Pi 2 | blocks True | (8) True | dim kerY_A 2 dim D 2 kerY_A = D True | dim K' 7
identity (14): True | (15): True | Theta(j)=c1e1+c2e2: True | det(M+a0 I)=det M: True
```

### 3.3 Exakte Kontrollen zu Teil 2

```python
# teil2_exakt.py
# Exact checks for part 2 (A9, u_Omega = 7), characteristic 2, over GF(4) and GF(8).
# Tensors live in F^3 (x) F^3 (x) F^3, index (i,j,l) -> 9i+3j+l.
import itertools, random
random.seed(2)

class GF:
    def __init__(self, k, poly): self.k, self.poly, self.q = k, poly, 1 << k
    def mul(self, a, b):
        r = 0
        while b:
            if b & 1: r ^= a
            b >>= 1; a <<= 1
            if a >> self.k: a ^= self.poly
        return r
    def inv(self, a):
        r, e = 1, self.q - 2
        while e:
            if e & 1: r = self.mul(r, a)
            a = self.mul(a, a); e >>= 1
        return r
    def sqrt(self, a):                       # Frobenius is bijective on a finite field
        return next(x for x in range(self.q) if self.mul(x, x) == a)

def rref(F, M):
    M = [row[:] for row in M]; piv = []; r = 0
    for c in range(len(M[0]) if M else 0):
        p = next((i for i in range(r, len(M)) if M[i][c]), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]
        iv = F.inv(M[r][c]); M[r] = [F.mul(iv, x) for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c]:
                f = M[i][c]; M[i] = [x ^ F.mul(f, y) for x, y in zip(M[i], M[r])]
        piv.append(c); r += 1
    return M[:r], piv
def rank(F, M): return len(rref(F, M)[0]) if M else 0
def nullspace(F, M, n):
    if not M: return [[int(i == j) for j in range(n)] for i in range(n)]
    R, piv = rref(F, M); out = []
    for fc in [c for c in range(n) if c not in piv]:
        v = [0] * n; v[fc] = 1
        for i, pc in enumerate(piv): v[pc] = R[i][fc]
        out.append(v)
    return out
def t3(F, x, y, z):
    return [F.mul(F.mul(x[i], y[j]), z[l]) for i in range(3) for j in range(3) for l in range(3)]
def cross(F, a, b):
    return [F.mul(a[1], b[2]) ^ F.mul(a[2], b[1]), F.mul(a[2], b[0]) ^ F.mul(a[0], b[2]),
            F.mul(a[0], b[1]) ^ F.mul(a[1], b[0])]
def frob(F, v): return [F.mul(x, x) for x in v]
def dot(F, u, v):
    s = 0
    for x, y in zip(u, v): s ^= F.mul(x, y)
    return s
def lin(F, cs, vs):
    out = [0] * len(vs[0])
    for c, v in zip(cs, vs):
        for t in range(len(v)): out[t] ^= F.mul(c, v[t])
    return out
def perp(F, w):                              # basis of {g : w . g = 0}
    return nullspace(F, [w], 3)
def block(F, P):                             # full two-block P^2 (x) (P^[2])^perp
    return [t3(F, P, P, g) for g in perp(F, frob(F, P))]
def proj_eq(F, u, v):
    return rank(F, [u, v]) == 1

F8 = GF(3, 0b1011); F4 = GF(2, 0b111)

# ---------- (a) (C10): quartic evaluation rank on a line, GF(8) ----------
def line_points(F, a, b):
    return [lin(F, [x, 1], [a, b]) for x in range(F.q)] + [a]          # all q+1 points of L
ok_a = True; ok_sq = True; tested = 0
for trial in range(3):
    a = [1, random.randrange(8), random.randrange(8)]
    b = [random.randrange(8) for _ in range(3)]
    n = cross(F8, a, b)
    if not any(n): continue
    n2 = frob(F8, n)
    UL = [t3(F8, a, a, n2), lin(F8, [1, 1], [t3(F8, a, b, n2), t3(F8, b, a, n2)]), t3(F8, b, b, n2)]
    assert rank(F8, UL) == 3
    pts = line_points(F8, a, b)
    contrib = []
    for P in pts:
        g = next(g for g in perp(F8, frob(F8, P)) if rank(F8, [g, n2]) == 2)
        assert dot(F8, frob(F8, P), n2) == 0          # n^[2] lies in (P^[2])^perp for P on L
        contrib.append(t3(F8, P, P, g))
    for S in range(1 << len(pts)):
        idx = [i for i in range(len(pts)) if S >> i & 1]
        rk = rank(F8, UL + [contrib[i] for i in idx]) - 3
        ok_a &= (rk == min(5, len(idx))); tested += 1
    # a pure square in span of two distinct marked squares is one of them
    sq = [t3(F8, P, P, n2) for P in pts]
    for i, j in itertools.combinations(range(len(pts)), 2):
        inside = [k for k in range(len(pts)) if rank(F8, [sq[i], sq[j], sq[k]]) == 2]
        ok_sq &= sorted(inside) == [i, j]
print('(C10) rank of projected blocks = min(5,k_L) on all', tested, 'subsets:', ok_a,
      '| pure squares in span of two marked squares only those two:', ok_sq)

# ---------- (b) (C16): component tuples (g_P) with sum_P P (x) g_P = 0, g_P perp P^[2], GF(4) ----------
# k = sum_P P^2 (x) g_P has pi_0 k = sum_P P (x) g_P (P_0 = 1).  We count component tuples,
# i.e. coefficient vectors with respect to the maximal blocks, as the argument in 3.2 does.
def VK(F, K):
    XK = [v for P in K for v in block(F, P)]
    M = [[v[3 * j + l] for v in XK] for j in range(3) for l in range(3)]   # entries with first index 0
    return nullspace(F, M, len(XK)), XK
def full_support(F, cs, nK):
    # does the span of the tuples contain one with every component nonzero? (exhaustive, small)
    if not cs: return False
    for co in itertools.product(range(F.q), repeat=len(cs)):
        c = lin(F, co, cs) if any(co) else None
        if c and all(c[2 * i] or c[2 * i + 1] for i in range(nK)): return True
    return False
def collinear(F, P, Q, R): return rank(F, [P, Q, R]) < 3
aff4 = [[1, x, y] for x in range(4) for y in range(4)]
stats = {}
for size in (1, 2, 3, 4):
    for K in itertools.combinations(aff4, size):
        cs, _ = VK(F4, K)
        ncol = sum(collinear(F4, *T) for T in itertools.combinations(K, 3))
        key = (size, 'all collinear' if size >= 3 and rank(F4, list(K)) == 2 else
               ('three collinear' if ncol else 'general'))
        stats.setdefault(key, set()).add((len(cs), full_support(F4, cs, size)))
for k in sorted(stats):
    print('(C16) |K| =', k[0], k[1], '-> (dim of tuple space, full support possible):', sorted(stats[k]))
ok_shape = True
for K in itertools.combinations(aff4, 3):
    if rank(F4, list(K)) == 2:
        cs, XK = VK(F4, K); v = lin(F4, cs[0], XK)
        n02 = frob(F4, cross(F4, K[0], K[1]))
        comps = [lin(F4, cs[0][2 * i:2 * i + 2], XK[2 * i:2 * i + 2]) for i in range(3)]
        ok_shape &= len(cs) == 1 and all(any(c) and rank(F4, [c, t3(F4, P, P, n02)]) == 1
                                         for c, P in zip(comps, K))
print('(C16) three collinear: the tuple is (c_P P^2 (x) n0^[2]) with all c_P != 0:', ok_shape)

# ---------- (c) (C17)/(C18): sum_P n(P)^{-1} v_P lies in Q^2 (x) (Q^[2])^perp, GF(8) ----------
ok_c = True; dims = set(); count = 0
for trial in range(60):
    a0 = [1, random.randrange(8), random.randrange(8)]; d0 = [0, random.randrange(8), random.randrange(8)]
    if not any(d0): continue
    L0pts = [lin(F8, [1, x], [a0, d0]) for x in range(8)]              # affine points of L0
    size = random.choice([3, 4, 5])
    K = random.sample(L0pts, size)
    cs, XK = VK(F8, K)
    dims.add((size, len(cs)))
    n0 = cross(F8, a0, d0)
    for _ in range(6):                                                   # random line L avoiding K
        p, q = [1, random.randrange(8), random.randrange(8)], [random.randrange(8) for _ in range(3)]
        n = cross(F8, p, q)
        if not any(n) or rank(F8, [n, n0]) < 2 or any(dot(F8, n, P) == 0 for P in K): continue
        target = block(F8, cross(F8, n, n0))                             # Q = L cap L0
        for c in cs:
            w = [0] * 27
            for idx, P in enumerate(K):
                s_ = F8.inv(dot(F8, n, P))
                comp = lin(F8, c[2 * idx:2 * idx + 2], XK[2 * idx:2 * idx + 2])
                w = [x ^ F8.mul(s_, y) for x, y in zip(w, comp)]
            ok_c &= rank(F8, target + [w]) == 2
            count += 1
print('(C18) A_n^{-1}-image in Q^2 (x) (Q^[2])^perp for', count, 'tuples:', ok_c,
      '| (|K| collinear, dim tuple space):', sorted(dims))
side = {}
for trial in range(60):
    a0 = [1, random.randrange(8), random.randrange(8)]; d0 = [0, random.randrange(8), random.randrange(8)]
    if not any(d0): continue
    pts = [lin(F8, [1, x], [a0, d0]) for x in range(8)]
    for j in (2, 3, 4, 5):
        K = random.sample(pts, j)
        side.setdefault(j, set()).add(rank(F8, [v for P in K for v in block(F8, P)]))
print('side check: rank of the maximal blocks at j collinear points (direct sum needs 2j):',
      sorted((j, sorted(r)) for j, r in side.items()))

# ---------- (d) companion matrix on Fk + Fk, rho = 1 ----------
ok_d = True
for tau in range(8):
    for eta in range(8):
        roots = [x for x in range(8) if F8.mul(x, x) ^ F8.mul(tau, x) ^ eta == 0]
        # over the algebraic closure: distinct roots iff discriminant-free, char 2: iff tau != 0
        if tau == 0:
            lam = F8.sqrt(eta)                                           # double root
            Cm = [[lam, 1], [eta, tau ^ lam]]                            # C - lam I
            ok_d &= rank(F8, Cm) == 1                                    # one eigenline -> not diagonalisable
        else:
            ok_d &= len(roots) in (0, 2)                                 # two roots (here or in GF(64))
print('rho=1 companion [[0,1],[eta,tau]]: diagonalisable iff tau != 0 (char 2):', ok_d)

# ---------- (e) interpolation of the path on a nondefect regular line, GF(8) ----------
ok_e = True; triples = 0
for trial in range(3):
    a = [1, random.randrange(8), random.randrange(8)]; b = [random.randrange(8) for _ in range(3)]
    n = cross(F8, a, b)
    if not any(n): continue
    n2 = frob(F8, n)
    z = t3(F8, a, a, n2); l = lin(F8, [1, 1], [t3(F8, a, b, n2), t3(F8, b, a, n2)]); nr = t3(F8, b, b, n2)
    for xs in itertools.combinations(range(8), 3):                       # parameters (x:1), never (1:0)
        Ps = [lin(F8, [x, 1], [a, b]) for x in xs]
        e = [t3(F8, P, P, n2) for P in Ps]
        def coords(v):
            sol = nullspace(F8, [list(r) + [vv] for r, vv in zip(zip(*e), v)], 4)
            s = next(s for s in sol if s[-1]); iv = F8.inv(s[-1])
            return [F8.mul(iv, x) for x in s[:3]]
        cz, cl, cn = coords(z), coords(l), coords(nr)
        ok_e &= all(cz)                                                  # value at (1:0) nonzero
        pairs = [(F8.mul(cl[i], F8.inv(cz[i])), F8.mul(cn[i], F8.inv(cz[i]))) for i in range(3)]
        ok_e &= len(set(pairs)) == 3
        for i in range(3):                                               # monic quadric s^2+tau st+eta t^2
            tau, eta = pairs[i]                                          # vanishes at the two other params
            for j in range(3):
                if j != i:
                    s_, t_ = xs[j], 1
                    ok_e &= (F8.mul(s_, s_) ^ F8.mul(tau, F8.mul(s_, t_)) ^ F8.mul(eta, 1)) == 0
        triples += 1
print('(5.1) path interpolation on', triples, 'triples: c_P(1,0)!=0, distinct (tau,eta), zeros at other marks:', ok_e)
```

Rohausgabe (`python3 -I teil2_exakt.py`):

```text
(C10) rank of projected blocks = min(5,k_L) on all 1536 subsets: True | pure squares in span of two marked squares only those two: True
(C16) |K| = 1 general -> (dim of tuple space, full support possible): [(0, False)]
(C16) |K| = 2 general -> (dim of tuple space, full support possible): [(0, False)]
(C16) |K| = 3 all collinear -> (dim of tuple space, full support possible): [(1, True)]
(C16) |K| = 3 general -> (dim of tuple space, full support possible): [(0, False)]
(C16) |K| = 4 all collinear -> (dim of tuple space, full support possible): [(2, True)]
(C16) |K| = 4 general -> (dim of tuple space, full support possible): [(0, False)]
(C16) |K| = 4 three collinear -> (dim of tuple space, full support possible): [(1, False)]
(C16) three collinear: the tuple is (c_P P^2 (x) n0^[2]) with all c_P != 0: True
(C18) A_n^{-1}-image in Q^2 (x) (Q^[2])^perp for 451 tuples: True | (|K| collinear, dim tuple space): [(3, 1), (4, 2), (5, 4)]
side check: rank of the maximal blocks at j collinear points (direct sum needs 2j): [(2, [4]), (3, [6]), (4, [7]), (5, [8])]
rho=1 companion [[0,1],[eta,tau]]: diagonalisable iff tau != 0 (char 2): True
(5.1) path interpolation on 168 triples: c_P(1,0)!=0, distinct (tau,eta), zeros at other marks: True
```

### 3.4 Kapazitäts- und Kostenschranken

```python
# kapazitaet.py
# Integer capacity and cost bounds of chatgpt-a9-uomega7-defektgerade.md (sections 2, 4, 5),
# recomputed from explicit assumptions.  Budget: dim V = 17 (A9, char 2).
# Facts used (each listed again per case):
#   block dims 1 or 2; one-block carries <=1 marking, two-block <=4 (<=4 lines through a point);
#   a two-block on a line is marked for that line; two lines meet in one point;
#   nondefect regular line needs 3 markings; defect regular line: 2 (rho=1) or 1 (rho=2);
#   global capacity 17+b+f (b two-blocks, f four-fold marked points), f<=5, f=5 => capacity<=27,
#   an unmarked line forces f<=3, a line with <=1 marking forces f<=4.
from itertools import product

TOTAL = 17
results = []

def cap(D, pmin=0, bmax=99, per_two=4):
    """max markings of a block set of total dim D with >= pmin points and <= bmax two-blocks,
    each two-block contributing at most per_two markings, each one-block at most 1."""
    best = -1
    for b in range(0, D // 2 + 1):
        if b > bmax or D - b < pmin: continue      # number of blocks is D-b
        best = max(best, (D - 2 * b) + b * per_two)
    return best

def max_overlap(two_cap, one_only=(), no_block_pairs=(), concurrent=False, n=3):
    """largest total overlap (inclusion-exclusion deduction) of n lines (n=2 or 3).
    two_cap[i]: max two-blocks on line i that may sit in intersection points;
    one_only: lines with one-blocks only; no_block_pairs: intersections that are no block point."""
    pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
    best = 0
    if concurrent and n == 3:
        for delta in (0, 1, 2):
            if no_block_pairs and delta: continue
            if delta == 2 and (any(two_cap[i] < 1 for i in range(3)) or one_only): continue
            best = max(best, 2 * delta)
        return best
    for dims in product((0, 1, 2), repeat=len(pairs)):
        ok = True
        for (i, j), d in zip(pairs, dims):
            if (i, j) in no_block_pairs and d: ok = False
            if d == 2 and (i in one_only or j in one_only): ok = False
        for i in range(n):
            if sum(1 for (p, d) in zip(pairs, dims) if d == 2 and i in p) > two_cap[i]: ok = False
        if ok: best = max(best, sum(dims))
    return best

def case(label, assumptions, lhs, rel, rhs, note=''):
    ok = {'<': lhs < rhs, '>': lhs > rhs, '==': lhs == rhs}[rel]
    results.append((label, ok))
    print(f'{label:7s} {"; ".join(assumptions)}')
    print(f'        -> {lhs} {rel} {rhs}: {ok}' + (f'   [{note}]' if note else ''))

print('=== section 2 (D=0, Astra), for completeness ===')
ov = max_overlap([2, 2, 2]); ovc = max_overlap([2, 2, 2], concurrent=True)
case('S2.1', ['three exceptional lines, d_L=8 each', f'max overlap distinct {ov}, concurrent {ovc}'],
     24 - max(ov, ovc), '>', TOTAL)
case('S2.2', ['two exceptional lines, overlap <=2', 'outside dim 17-14=3', '8 regular lines need >=1 marking outside each'],
     cap(TOTAL - 14), '<', 8)
case('S2.3', ['one exceptional line', 'outside dim 9', '9 regular lines need >=2 outside each'], cap(9), '<', 18)
case('S2.4', ['no exceptional line, need 30', 'b<=8, f<=4: 17+b+f'], 17 + 8 + 4, '<', 30)
case('S2.5', ['no exceptional line, f=5', 'capacity <=27'], 27, '<', 30)

print('=== 4.1: rho=2, every defect line exceptional (d=6, one-blocks only), |K|>=4 off defect lines ===')
ov = max_overlap([0, 0, 0], one_only=(0, 1, 2)); ovc = max_overlap([0, 0, 0], one_only=(0, 1, 2), concurrent=True)
case('4.1a', ['t=3', f'overlap distinct {ov}, concurrent {ovc}', '4 points of K outside'],
     18 - max(ov, ovc) + 4, '>', TOTAL)
for j in (0, 1):
    d = 12 - j
    case(f'4.1b j{j}', ['t=2, no nondefect exceptional, need 8*3=24', f'union dim {d}, one-blocks: cap inside {d}',
                         f'outside dim {TOTAL - d}, >=4 K points: cap {cap(TOTAL - d, pmin=4)} (file: 2*{TOTAL - d})'],
         d + max(cap(TOTAL - d, pmin=4), 2 * (TOTAL - d)), '<', 24)
for j in (0, 1):
    d = 12 - j
    case(f'4.1c j{j}', ['t=2 + nondefect exceptional E (8)', 'E meets each defect line in a one-block (<=1)',
                         f'union dim {d}'], d + 8 - 2, '>' if j == 0 else '==', TOTAL,
         'equality: budget used, K on E' if j == 1 else '')
case('4.1d', ['t=2 + E, equality j=1: budget used', 'further exceptional line meets 3 lines in <=1+1+2'],
     1 + 1 + 2, '<', 8)
case('4.1e', ['t=2 + E, equality: 7 regular lines need >=2 outside E', 'outside E only one-blocks of the union (<=12)'],
     12, '<', 14)
case('4.1f', ['t=1, no E, need 9*3=27', 'defect line 6 one-blocks: b<=(17-6)//2', 'unmarked line: f<=3'],
     17 + (TOTAL - 6) // 2 + 3, '<', 27)
case('4.1g', ['t=1 + one E', 'E cap defect <=1: union >=13, outside <=4', '8 regular lines need >=16 outside E',
              'outside E: defect one-blocks <=6 plus cap(4)'], 6 + cap(4), '<', 16)
ov = max_overlap([0, 2, 2], one_only=(0,)); ovc = max_overlap([0, 2, 2], one_only=(0,), concurrent=True)
case('4.1h', ['t=1 + two E', f'overlap distinct {ov}, concurrent {ovc}'], 6 + 8 + 8 - max(ov, ovc), '>', TOTAL)

print('=== 4.2: rho=2, K collinear on L0, |K|>=4, defect lines d=6 with <=1 two-block, Q=L cap L0 no block ===')
ov = max_overlap([1, 1, 1]); ovc = max_overlap([1, 1, 1], concurrent=True)
case('4.2a', ['t=3', f'overlap distinct {ov}, concurrent {ovc}', '4 points of K outside'], 18 - max(ov, ovc) + 4, '>', TOTAL)
for j in (0, 1, 2):
    d = 12 - j
    if j == 2:
        inside = (d - 2) + (4 - 2)                 # common two-block, marked for both defect lines
        bmax_in = 1
    else:
        inside = max((d - 2 * b) + 3 * b for b in range(0, 3))   # <=1 two-block per line, each loses >=1
        bmax_in = 2
    out = cap(TOTAL - d, pmin=4)
    case(f'4.2b j{j}', ['t=2, no E, need 24', f'union dim {d}, two-blocks inside <= {bmax_in}, each loses '
                        + ('2' if j == 2 else '>=1') + ' marking', f'inside {inside}',
                        f'outside dim {TOTAL - d}, >=4 K points: b_out<={TOTAL - d - 4}, cap {out}'],
         inside + out, '<', 24)
case('4.2c', ['t=2, E=L0', 'E disjoint from defect lines at block level (Q no block)', 'union >=10'], 10 + 8, '>', TOTAL)
for j in (0, 1, 2):
    d = 12 - j
    # overlap of E with the union: E meets each defect line once
    ovE = 2 if j == 2 else 4
    case(f'4.2d j{j}', ['t=2, E != L0', f'union {d}', f'E cap union <= {ovE}', '>=3 K points off the three lines'],
         d + 8 - ovE + 3, '>', TOTAL)
case('4.2e', ['t=1, no E, defect line unmarked (exceptional)', 'b<=5, f<=3, need 27'], 17 + 5 + 3, '<', 27)
case('4.2f', ['t=1, no E, defect line with one marking', 'b<=1+5, f<=4, need 27+1'], 17 + 6 + 4, '<', 28)
case('4.2g', ['t=1, one E=L0 (block-disjoint)', 'outside both 17-14=3', 'need 16 outside E',
              'defect line: 6 dims, <=1 two-block'], cap(6, bmax=1) + cap(3), '<', 16)
for j in (0, 1, 2):
    outside = cap(3 + j, pmin=3)
    defect = cap(6 - j, bmax=0 if j == 2 else 1)
    case(f'4.2h j{j}', ['t=1, one E != L0', f'outside both {3 + j} dims, >=3 K points', f'defect outside E {6 - j} dims, '
                        + ('no two-block' if j == 2 else '<=1 two-block'), 'need 16 outside E'],
         outside + defect, '<', 16)
ov = max_overlap([1, 2, 2], no_block_pairs=((0, 1),))
case('4.2i', ['t=1, two E, E1=L0', f'overlap <= {ov} (defect cap L0 no block)'], 22 - ov, '>', TOTAL)
ov = max_overlap([1, 2, 2]); ovc = max_overlap([1, 2, 2], concurrent=True)
case('4.2j', ['t=1, two E, both != L0', f'overlap distinct {ov}, concurrent {ovc}', '>=2 K points off the lines'],
     22 - max(ov, ovc) + 2, '>', TOTAL)

print('=== 5.1: rho=1, t=1 ===')
case('5.1a', ['defect exceptional (7, m_L=0), no E', 'b<=(17-7)//2, f<=3, need 27'], 17 + (TOTAL - 7) // 2 + 3, '<', 27)
case('5.1b', ['defect exceptional (7, m_L=1), no E', 'b<=1+5, f<=4, need 28'], 17 + 6 + 4, '<', 28)
for j in (0, 1, 2):
    case(f'5.1c j{j}', ['defect exceptional + one E', f'outside both {2 + j} dims (no K assumption)',
                        f'defect outside E {7 - j} dims, ' + ('no two-block' if j == 2 else '<=1 two-block'),
                        'need 16 outside E'], cap(2 + j) + cap(7 - j, bmax=0 if j == 2 else 1), '<', 16)
ov = max_overlap([1, 2, 2]); ovc = max_overlap([1, 2, 2], concurrent=True)
case('5.1d', ['defect exceptional + two E', f'overlap distinct {ov}, concurrent {ovc}'], 23 - max(ov, ovc), '>', TOTAL)
case('5.1e', ['defect regular (m_L=2) + two E', 'outside union of E1,E2 <= 3 dims',
              '7 regular lines need >=1 outside each'], cap(3), '<', 7)
case('5.1f', ['defect regular + one E', 'outside E 9 dims', 'need 16+1'], cap(9), '==', 17,
     'equality: four four-fold points off E; contradiction by 2(i), not by counting')
for f, c in ((5, 27), (3, 17 + 8 + 3), (4, 17 + 8 + 4)):
    case(f'5.1g f{f}', ['all lines regular, need 9*3+2=29', f'f={f}'], c, '<' if f != 4 else '==', 29,
         'sharp case b=8, f=4: operator argument' if f == 4 else '')
case('5.1h', ['sharp case, |K|>=4', '>=3 two-blocks in K with >=3 markings + 1', 'at most 9 nondefect lines'],
     3 * 3 + 1, '>', 9)
case('5.1i', ['sharp case, |K|=3 two-blocks, 3 markings each', 'four-fold point off K on <=3 nondefect lines',
              '4 four-fold points need a 4th marking on L'], 4, '>', 2)

print('=== 5.2: rho=1, every defect line exceptional (7, <=1 two-block), |K|>=3 off defect lines ===')
ov = max_overlap([1, 1, 1]); ovc = max_overlap([1, 1, 1], concurrent=True)
case('5.2a', ['t=3', f'overlap distinct {ov}, concurrent {ovc}', '3 points of K outside'], 21 - max(ov, ovc) + 3, '>', TOTAL)
for j in (0, 1, 2):
    d = 14 - j
    inside = (d - 2) + 2 if j == 2 else max((d - 2 * b) + 3 * b for b in range(0, 3))
    out = cap(TOTAL - d, pmin=3)
    case(f'5.2b j{j}', ['t=2, no E, need 24', f'union {d}, inside {inside}', f'outside {TOTAL - d} dims, >=3 K points: {out}'],
         inside + out, '<', 24)
case('5.2c j2', ['t=2 + E, j=2', 'E cap union <=2'], 12 + 8 - 2, '>', TOTAL)
case('5.2c j0', ['t=2 + E, j=0', 'E cap union <=4'], 14 + 8 - 4, '>', TOTAL)
case('5.2c j1', ['t=2 + E, j=1', 'E cap union <=4'], 13 + 8 - 4, '==', TOTAL, 'equality: both two-blocks of the defect lines on E')
case('5.2d', ['j=1 equality: outside E one-blocks only, 9 dims', '7 regular lines need >=2 outside E'], 9, '<', 14)
case('5.2e', ['j=1 equality: further exceptional line', 'meets the three lines in <=2+2+2'], 6, '<', 8)

print('all inequalities hold:', all(ok for _, ok in results), '| cases:', len(results))
```

Rohausgabe (`python3 -I kapazitaet.py`):

```text
=== section 2 (D=0, Astra), for completeness ===
S2.1    three exceptional lines, d_L=8 each; max overlap distinct 6, concurrent 4
        -> 18 > 17: True
S2.2    two exceptional lines, overlap <=2; outside dim 17-14=3; 8 regular lines need >=1 marking outside each
        -> 5 < 8: True
S2.3    one exceptional line; outside dim 9; 9 regular lines need >=2 outside each
        -> 17 < 18: True
S2.4    no exceptional line, need 30; b<=8, f<=4: 17+b+f
        -> 29 < 30: True
S2.5    no exceptional line, f=5; capacity <=27
        -> 27 < 30: True
=== 4.1: rho=2, every defect line exceptional (d=6, one-blocks only), |K|>=4 off defect lines ===
4.1a    t=3; overlap distinct 3, concurrent 2; 4 points of K outside
        -> 19 > 17: True
4.1b j0 t=2, no nondefect exceptional, need 8*3=24; union dim 12, one-blocks: cap inside 12; outside dim 5, >=4 K points: cap 7 (file: 2*5)
        -> 22 < 24: True
4.1b j1 t=2, no nondefect exceptional, need 8*3=24; union dim 11, one-blocks: cap inside 11; outside dim 6, >=4 K points: cap 10 (file: 2*6)
        -> 23 < 24: True
4.1c j0 t=2 + nondefect exceptional E (8); E meets each defect line in a one-block (<=1); union dim 12
        -> 18 > 17: True
4.1c j1 t=2 + nondefect exceptional E (8); E meets each defect line in a one-block (<=1); union dim 11
        -> 17 == 17: True   [equality: budget used, K on E]
4.1d    t=2 + E, equality j=1: budget used; further exceptional line meets 3 lines in <=1+1+2
        -> 4 < 8: True
4.1e    t=2 + E, equality: 7 regular lines need >=2 outside E; outside E only one-blocks of the union (<=12)
        -> 12 < 14: True
4.1f    t=1, no E, need 9*3=27; defect line 6 one-blocks: b<=(17-6)//2; unmarked line: f<=3
        -> 25 < 27: True
4.1g    t=1 + one E; E cap defect <=1: union >=13, outside <=4; 8 regular lines need >=16 outside E; outside E: defect one-blocks <=6 plus cap(4)
        -> 14 < 16: True
4.1h    t=1 + two E; overlap distinct 4, concurrent 2
        -> 18 > 17: True
=== 4.2: rho=2, K collinear on L0, |K|>=4, defect lines d=6 with <=1 two-block, Q=L cap L0 no block ===
4.2a    t=3; overlap distinct 4, concurrent 4; 4 points of K outside
        -> 18 > 17: True
4.2b j0 t=2, no E, need 24; union dim 12, two-blocks inside <= 2, each loses >=1 marking; inside 14; outside dim 5, >=4 K points: b_out<=1, cap 7
        -> 21 < 24: True
4.2b j1 t=2, no E, need 24; union dim 11, two-blocks inside <= 2, each loses >=1 marking; inside 13; outside dim 6, >=4 K points: b_out<=2, cap 10
        -> 23 < 24: True
4.2b j2 t=2, no E, need 24; union dim 10, two-blocks inside <= 1, each loses 2 marking; inside 10; outside dim 7, >=4 K points: b_out<=3, cap 13
        -> 23 < 24: True
4.2c    t=2, E=L0; E disjoint from defect lines at block level (Q no block); union >=10
        -> 18 > 17: True
4.2d j0 t=2, E != L0; union 12; E cap union <= 4; >=3 K points off the three lines
        -> 19 > 17: True
4.2d j1 t=2, E != L0; union 11; E cap union <= 4; >=3 K points off the three lines
        -> 18 > 17: True
4.2d j2 t=2, E != L0; union 10; E cap union <= 2; >=3 K points off the three lines
        -> 19 > 17: True
4.2e    t=1, no E, defect line unmarked (exceptional); b<=5, f<=3, need 27
        -> 25 < 27: True
4.2f    t=1, no E, defect line with one marking; b<=1+5, f<=4, need 27+1
        -> 27 < 28: True
4.2g    t=1, one E=L0 (block-disjoint); outside both 17-14=3; need 16 outside E; defect line: 6 dims, <=1 two-block
        -> 13 < 16: True
4.2h j0 t=1, one E != L0; outside both 3 dims, >=3 K points; defect outside E 6 dims, <=1 two-block; need 16 outside E
        -> 11 < 16: True
4.2h j1 t=1, one E != L0; outside both 4 dims, >=3 K points; defect outside E 5 dims, <=1 two-block; need 16 outside E
        -> 13 < 16: True
4.2h j2 t=1, one E != L0; outside both 5 dims, >=3 K points; defect outside E 4 dims, no two-block; need 16 outside E
        -> 13 < 16: True
4.2i    t=1, two E, E1=L0; overlap <= 4 (defect cap L0 no block)
        -> 18 > 17: True
4.2j    t=1, two E, both != L0; overlap distinct 5, concurrent 4; >=2 K points off the lines
        -> 19 > 17: True
=== 5.1: rho=1, t=1 ===
5.1a    defect exceptional (7, m_L=0), no E; b<=(17-7)//2, f<=3, need 27
        -> 25 < 27: True
5.1b    defect exceptional (7, m_L=1), no E; b<=1+5, f<=4, need 28
        -> 27 < 28: True
5.1c j0 defect exceptional + one E; outside both 2 dims (no K assumption); defect outside E 7 dims, <=1 two-block; need 16 outside E
        -> 13 < 16: True
5.1c j1 defect exceptional + one E; outside both 3 dims (no K assumption); defect outside E 6 dims, <=1 two-block; need 16 outside E
        -> 13 < 16: True
5.1c j2 defect exceptional + one E; outside both 4 dims (no K assumption); defect outside E 5 dims, no two-block; need 16 outside E
        -> 13 < 16: True
5.1d    defect exceptional + two E; overlap distinct 5, concurrent 4
        -> 18 > 17: True
5.1e    defect regular (m_L=2) + two E; outside union of E1,E2 <= 3 dims; 7 regular lines need >=1 outside each
        -> 5 < 7: True
5.1f    defect regular + one E; outside E 9 dims; need 16+1
        -> 17 == 17: True   [equality: four four-fold points off E; contradiction by 2(i), not by counting]
5.1g f5 all lines regular, need 9*3+2=29; f=5
        -> 27 < 29: True
5.1g f3 all lines regular, need 9*3+2=29; f=3
        -> 28 < 29: True
5.1g f4 all lines regular, need 9*3+2=29; f=4
        -> 29 == 29: True   [sharp case b=8, f=4: operator argument]
5.1h    sharp case, |K|>=4; >=3 two-blocks in K with >=3 markings + 1; at most 9 nondefect lines
        -> 10 > 9: True
5.1i    sharp case, |K|=3 two-blocks, 3 markings each; four-fold point off K on <=3 nondefect lines; 4 four-fold points need a 4th marking on L
        -> 4 > 2: True
=== 5.2: rho=1, every defect line exceptional (7, <=1 two-block), |K|>=3 off defect lines ===
5.2a    t=3; overlap distinct 4, concurrent 4; 3 points of K outside
        -> 20 > 17: True
5.2b j0 t=2, no E, need 24; union 14, inside 16; outside 3 dims, >=3 K points: 3
        -> 19 < 24: True
5.2b j1 t=2, no E, need 24; union 13, inside 15; outside 4 dims, >=3 K points: 6
        -> 21 < 24: True
5.2b j2 t=2, no E, need 24; union 12, inside 12; outside 5 dims, >=3 K points: 9
        -> 21 < 24: True
5.2c j2 t=2 + E, j=2; E cap union <=2
        -> 18 > 17: True
5.2c j0 t=2 + E, j=0; E cap union <=4
        -> 18 > 17: True
5.2c j1 t=2 + E, j=1; E cap union <=4
        -> 17 == 17: True   [equality: both two-blocks of the defect lines on E]
5.2d    j=1 equality: outside E one-blocks only, 9 dims; 7 regular lines need >=2 outside E
        -> 9 < 14: True
5.2e    j=1 equality: further exceptional line; meets the three lines in <=2+2+2
        -> 6 < 8: True
all inequalities hold: True | cases: 53
```

## 4. Bilanz

| Gegenstand | Befund | Marke |
|---|---|---|
| T1.1 Paarraum, Gram-Identifikation, (11) | trägt; dim 𝒟 = Δ_A allgemein, Blockformel und ker Y_A = 𝒟 exakt bestätigt | hergeleitet (Prosa) |
| T1.2 (13), (15) | trägt mit Korrektur: für B₁₀/B₁₁ gelten U = 0 und B + R = Δ_A nur bei Δ_A = 2; bei Δ_A = 3 scheitert der Schluss an U ≠ 0 trotz B + R = 3 in einem Teil der Tupel; bei E₁₁ auch Δ_A = 1 | hergeleitet (Prosa) |
| T1.3 Ausschlüsse (2,0), (1,1) | trägt; W benutzt in (16), in (a_i − α)h₀ ∈ H und in h₀P₁ ⊆ H | hergeleitet (Prosa) |
| T1.4 Skript §8 | trägt; Ausgabe identisch, Kreuzprobe mit Restprofile §9 deckungsgleich | hergeleitet (Prosa) |
| T2.1 (C13) und Tabelle | trägt | hergeleitet (Prosa) |
| T2.2 (C14) | trägt mit Korrektur: (1 : 0) ist nie Nullstelle; ρ = 1 ist gleichwertig mit τ ≠ 0 | hergeleitet (Prosa) |
| T2.3 (C16)–(C19) | trägt; „Q kein Blockpunkt“ gilt nur bei ρ = 2 | hergeleitet (Prosa) |
| T2.4 §5.1 scharfer Fall | trägt mit redaktioneller Korrektur („mindestens vier“) | hergeleitet (Prosa) |
| T2.5 Schranken §4, §5.2 | trägt; 53 Ungleichungen nachgerechnet, vier Gleichheitsfälle durch Zusatzargumente der Datei erledigt | hergeleitet (Prosa) |
| Nebenbefund | vier kollineare Zweierblöcke spannen nur 7 Dimensionen; mögliche Zusatzbedingung für die Trägergerade L₀ | hergeleitet (Prosa) |
| Eingänge | U = 0 aus Restprofile §5.1, Familie §3, SC/FE, K35a, c-Injektivität | übernommen (Quelle) |
| Restklassen | ρ = 1 mit t ≥ 2, ρ = 2 nichtkollinear, ρ = 3 nichtkollinear; B₁₀/B₁₁ bei Δ_A = 3, 4 | offen |

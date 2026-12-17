Außerhalb der Stufen, ungeprüft, kein Status.

# A₁₀ bei L = 17: Regel (G1) im Dreipunktzweig, Teilfall T1

**Übernommen (Auftrag).** Autor: Claude Code (Opus), nach dem [Auftrag](auftrag-opus-a10-g1.md), den Justus am 17.12.2026 in dieser Sitzung erteilt hat. Keine Fremdmodelle, keine Subagenten, kein Lean. Zwei Rechenblöcke, beide unter 30 Minuten (§9). Skripte und Ausgaben stehen im Anhang.

**Übernommen (git).** Lesestand ist `01141211ff176a17f817ba54df5fa5a6274d6ce0` (Merge #1491). Das ist der erste Commit auf `main`, der die Auftragsdatei enthält (`git log --first-parent`). Im Seitenzweig kam sie mit `9b09d5d23b6b8db09780fac82fa139ab0dc748a3` hinzu. Der Zweig dieses Berichts geht von demselben Commit ab. Gelesen habe ich `CLAUDE.md`, den Kopf von `PROTOKOLL.md`, aus `versuche/` die beiden Dateien zu A₁₀ (V-A10-A11, V-A10-Q4) und vollständig [Opus, Querstellen](opus-a10-querstellen.md) (OQS), [Opus, I₁](opus-a10-i1.md) (I1) und [Opus, Dreipunktzweig](opus-a10-dreipunkt-q4.md) (OQ). Nach Bedarf habe ich aus [Astra #1418](codex-astra-a10-a11.md) (Astra) §1 und §§6–7, aus [A-Familie](chatgpt-a-familie-9-11.md) (AF) §3 und §§6.1–6.2 und aus [Operatorstarrheit II](claude/chatgpt-globale-operatorstarrheit.md) (GO) §§0–3 gelesen. `STATUS.md` und `LOG.md` habe ich nicht gelesen, der Auftrag braucht sie nicht. Aus dem Projektgedächtnis wurde mir nichts eingeblendet.

## 0. Ergebnis

**Hergeleitet.** (G1) ist nicht vollständig hergeleitet. Der Teilfall T1 ist aber ohne (G1) weitgehend geschlossen. Satz 4 (§5): Ohne Querstelle ist T1 unmöglich, mit oder ohne Blöcke an Sonderpunkten und Stellen auf L₀. Satz 2 aus I1 gilt also ohne (G1). Mit OQS Satz 3 folgt: Ein Fall von T1 hätte eine Querstelle **und zugleich** einen Block, auf dem ρ nicht injektiv ist, oder eine Stelle auf L₀. Solche Blöcke liegen an Sonderpunkten, und es gibt höchstens zwei davon (Lemma K₀). Dieser gemischte Rest ist der erste nicht ableitbare Schritt (§7). Satz 4 beruht auf neuen Hilfssätzen an den Sonderpunkten (§3) und einer erschöpfenden Gerüstprüfung (Rechnung D, 746 + 1568 Lagen, keine erfüllbar). Eine lokale Fassung von (G1) gibt es nicht: Drei Stellengeraden durch einen Sonderpunkt spannen dort schon den ganzen dreidimensionalen Raum 𝒱_S auf (§3.6).

| Aussage | Belegart | fehlender Schritt |
|---|---|---|
| Lemma S0: An einem Sonderpunkt S ist dim 𝒱_S = 3, ker ρ ∩ 𝒱_S = F f_S, und verschiedene Geraden durch S haben unabhängige Richtungen (§3.1) | Prosa | – |
| Lemma K₀: Höchstens zwei Blöcke treffen ker ρ, und alle liegen an Sonderpunkten (§3.2) | Prosa aus dim ρ𝒱 = 17 | Astra §7.3 (dim ρ𝒱 = 17) gegenlesen |
| Lemma X: Für jede Stelle mit L_ω ≠ L₀ sind die Anteile an Blöcken auf L₀ durch die übrigen festgelegt. Anteile ohne Queranteil und die Anteile an R_ω, S_ω haben an Sonderpunkten Rang eins (§3.3) | Prosa | ρ-Form an R, S (Gegenlesung §8, über OQ §6) gegenlesen |
| Lemma S: Klassifikation der Blöcke an Sonderpunkten ohne Querstelle. Neu sind nur Dreierblöcke (außen, Z oder P_i in B) und ein Zweierblock am Q-Punkt B. Alle anderen sind ρ-injektiv wie gewöhnliche Punkte (§3.4) | Prosa | – |
| Lemma L₀: Eine Stelle auf L₀ ist nie Querstelle, ihr Träger besteht aus mindestens drei Sonderblöcken, und B = E ∩ L₀ ist dann Sonderpunkt. Für zwei Stellen auf L₀ gilt eine Fassung von Regel 2 (§3.5) | Prosa | Astra §7.3 (höchstens vier Sonderpunkte) gegenlesen |
| Lemma R: Ist jeder Block ρ-injektiv und liegt auf L₀ keine Stelle, so gelten OQS §2 Nr. 1–4. OQS Satz 3 und I1 Satz 2 greifen dann ohne (G1) (§4) | Lesart der Beweise in OQS und I1 | – |
| Satz 4: T1 ohne Querstelle ist unmöglich, (G1) wird nicht vorausgesetzt (§5) | Prosa, Lemma R und Rechnung D (erschöpfend über die Gerüste) | – |
| Folgerung: Jeder Fall von T1 hat eine Querstelle und einen nicht ρ-injektiven Block oder eine Stelle auf L₀ (§5) | Satz 4, Lemma R, OQS Satz 3 | – |
| (G1) im Teilfall T1, T1 ganz | offen | **erster nicht ableitbarer Schritt: (G1\*)**, „gibt es in T1 eine Querstelle, so ist jeder Block ρ-injektiv, und auf L₀ liegt keine Stelle“ (§7) |
| Gegenmodell ohne Querstelle | gibt es nicht (Satz 4) | – |
| Gegenmodell mit Querstelle | nicht gesucht (§8) | Modell der Queranteile an einem Kernblock |
| Ohne die Regeln (A) und (B) aus §3.5 gibt es Gerüste mit zwei Stellen auf L₀: 17 in einem Teillauf, mit (A) und schwachem (B) noch 6 (§6) | Rechnung (Ablation) | – |

**Hergeleitet.** Kein Ausschluss von A₁₀ und keine neue Ranggrenze. Dots übrige Zusatzannahmen, Träger mit 4 oder 5 Punkten und A₁₁ habe ich nicht bearbeitet.

**Hergeleitet (Abbruchregel).** Das Ziel ist nicht ganz aufgegangen. Ich höre beim gemischten Rest auf (§7) und nenne dort den ersten nicht ableitbaren Schritt.

## 1. Eingänge

**Übernommen (I1 §§1–4, OQS §§1–3).** Schreibweise, Teilfall T1 (V1, V3, V4), Punktarten P_i, Q, Z, Außenpunkte, E-Stelle, N- und I-Geraden, Lemma A, Lemma Q (Spann-Fassung von Q13), Lemma L₀, Rangregel, Dreiecksregel, K-Regel, Gleichmarkenregel, Querstelle, Lemma T, Lemma K, Lemma B, Lemma P, Satz 2 (I1) und Satz 3 (OQS). Aus OQ §3 Lemma D und κ_ω ∈ 𝒱_Q, aus OQ §6 Lemma E, das Rang-eins-Kriterium, Lemma Z und die Marken im Teilfall. Aus OQ §6 nach Gegenlesung §8: ρ pr_R ζ_ω(v) = L_R(v)·R²⊗h_ω und ebenso an S_ω, sowie L_Q ∝ f.

**Übernommen (AF §3, §6.1).** 𝒱_P = {P⊗(P⊗h, x) : P^[2]·h = 0, F₂(P)·h = ℓ(P)x}, X_P ⊆ 𝒱_P, 𝒱 = ⊕_P X_P mit Σ d_P = 19. T und N erhalten jeden Block, AF (24). ℓ ist die einzige Ergänzungsform, L₀ = {ℓ = 0}. Auf jeder Stelle gilt die binäre Relation F₂(v)·h_ω = ℓ(v)G_ω(v) auf ⟨L_ω⟩.

**Übernommen (Astra §6, §7.1–7.3).** Jede Stelle, deren Träger auf ihrer Geraden liegt, hat mindestens drei Trägerpunkte. Regel 2: Nur L₀ kann zwei Stellen tragen. Bei doppeltem L₀ sind nach Angleichung von h die beiden G verschieden, und gleiche Pfade hätten proportionale Θ-Klassen. Querkosten (11). dim ρ𝒱 = 17. Auf L₀ gibt es höchstens vier Sonderpunkte (Nullstellen einer nichtnulligen binären Quartik).

**Übernommen (GO §3).** S_η = 0 für jede Gerade η, auch für η = L₀. Damit gilt Lemma Q auch mit η = L₀.

## 2. Festlegungen

**Hergeleitet (Festlegung).** Ein **Sonderpunkt** ist ein Punkt S ∈ L₀ mit F₂(S) ∈ F·S^[2] (I1 §2). Für S ∈ L₀ sei f_S := S⊗(0, 1), der **Kernvektor** an S. Ein Block X_P heißt **ρ-injektiv**, wenn ρ auf X_P injektiv ist, sonst **Kernblock**. B := E ∩ L₀. Eine **L₀-Stelle** ist eine Stelle mit Geraden L₀. Die **neuen Blockarten** sind: O3, ein Außenpunkt mit d = 3; Z3, ein Z-Punkt in B mit d = 3; P3, ein P_i = B mit d = 3; Q2, ein Q-Punkt in B mit d = 2. Für einen Anteil schreibe ich wie in I1 g(v)·w, wenn er Rang eins hat.

**Hergeleitet (Festlegung).** (G2) bedeutet wie in I1: keine Querstelle. „Ohne Querstelle“ heißt in diesem Bericht immer (G2) für alle elf Stellen.

## 3. Hilfssätze an den Sonderpunkten

### 3.1 Lemma S0

**Hergeleitet.** Sei S ein Sonderpunkt. Dann gilt F₂(S)·h = c·S^[2]·h = 0 für alle h mit S^[2]·h = 0, und ℓ(S)x = 0 für alle x. Also ist 𝒱_S = {S⊗(S⊗h, x) : h ∈ U_S, x ∈ F} mit U_S := (S^[2])^⊥, dim 𝒱_S = 3, ρ𝒱_S = S⊗S⊗U_S zweidimensional und ker ρ ∩ 𝒱_S = F f_S. Zu jeder Richtung h ∈ U_S gibt es genau eine Gerade M durch S mit n_M^[2] ∝ h, denn n ↦ n^[2] ist auf Punkten injektiv und jede Richtung ist ein Quadrat (OQS §2 Nr. 4). Anders als an gewöhnlichen Punkten von L₀ gibt Lemma L₀ an S keine Einschränkung: Die binäre Relation an v = S ist für jede Gerade durch S leer.

**Hergeleitet (Folgerung).** Für einen gewöhnlichen Punkt P ∈ L₀ gilt nach Lemma L₀ d_P ≤ dim D_P. Ein Block dort ist also ein P_i, nämlich P = B mit d_B = 1. Dort ist ρ k_B ≠ 0, der Block ist ρ-injektiv. Für P ∉ L₀ ist ρ auf 𝒱_P injektiv (AF). Kernblöcke liegen also nur an Sonderpunkten.

### 3.2 Lemma K₀: höchstens zwei Kernblöcke

**Hergeleitet.** Es gilt dim(𝒱 ∩ ker ρ) = 19 − 17 = 2 (Astra §7.3). Die Räume X_S ∩ ker ρ liegen darin und sind wegen der direkten Summe unabhängig. Jeder ist höchstens eindimensional (Lemma S0). Also gibt es höchstens zwei Kernblöcke.

### 3.3 Lemma X: Ergänzung auf L₀

**Hergeleitet.** Sei ω eine Stelle mit L_ω ≠ L₀. Ihr Träger enthält höchstens zwei Punkte von L₀: bei einer inzidenten Stelle L_ω ∩ L₀; bei einer nichtinzidenten zusätzlich B, falls B = P_i. Zwei verschiedene Punkte von L₀ sind linear unabhängige Vektoren. Seien c_P(v) Vektoren in 𝒱_P mit Σ_P c_P(v) = ζ_ω(v), die an jedem Trägerpunkt denselben ρ-Teil haben wie pr_P ζ_ω(v). Dann gilt pr_P ζ_ω(v) = c_P(v) für alle P.

Beweis. Für P ∉ L₀ ist ρ auf 𝒱_P injektiv, also pr_P ζ_ω = c_P. Die Differenzen an den höchstens zwei Punkten P ∈ L₀ liegen in ker ρ ∩ 𝒱_P ⊆ F f_P und summieren sich zu null. Die f_P sind unabhängig, weil die P es sind. ∎

**Hergeleitet (Kandidaten).** (i) Eine inzidente Stelle ohne Queranteil hat ρ pr_P ζ_ω(v) = g_P(v)·P⊗P⊗h_ω mit Σ_P g_P(v)·P⊗P = v⊗v. Setze c_P(v) := g_P(v)·ζ_ω(P) mit ζ_ω(P) := P⊗(P⊗h_ω, G_ω(P)) ∈ 𝒱_P. Weil ζ_ω quadratisch auf ⟨L_ω⟩ ist, gibt es eine lineare Abbildung Ψ auf Sym²⟨L_ω⟩ mit Ψ(P⊗P) = ζ_ω(P). Also ist Σ c_P = Ψ(v⊗v) = ζ_ω(v). (ii) Eine nichtinzidente Stelle hat an P_i genau den Anteil f(v)·s_ω k_{P_i}/n_ω(P_i), denn n_ω(P_i)·z_{ω,P_i} = s_ω k_{P_i} und Tk = τk, Nk = ηk. Setze c_R := L_R ζ_ω(R), c_S := L_S ζ_ω(S) und c_Q := L_Q ζ_ω(Q) + f·κ_ω (Charakteristik 2). Mit Lagrange-Interpolation und κ_ω = s_ω Σ_i k_{P_i}/n_ω(P_i) ist die Summe ζ_ω(v). An R und S stimmen die ρ-Teile nach OQ §6 überein, an Q folgt das aus der Summe.

**Hergeleitet (Folgerung).** An einem Sonderpunkt S ist der Anteil einer Stelle ohne Queranteil auf einer Geraden M ≠ L₀ gleich g_S(v)·ζ_M(S). An R_ω bzw. S_ω eines Sonderpunkts ist er L_R(v)·ζ_ω(R) bzw. L_S(v)·ζ_ω(S), an Q_ω = B gleich f(v)·(μ_ω ζ_ω(B) + κ_ω). Alle haben Rang eins mit ρ-Teil ≠ 0. Nach Lemma A und Lemma E ist der Vektor ein gemeinsamer Eigenvektor von T und N. Seine Marke ist wie in I1 §3.4 und OQ §6 bestimmt.

**Hergeleitet (k an B).** Ist B = P_i, so gilt k_B ∝ ζ_E(B) mit dem virtuellen Pfad ζ_E aus OQ §3. Grund: Nach Lemma D ist k = Σ w_i P_i⊗(P_i⊗ν_E, x_i) mit x_i = G_E(P_i) für P_i ≠ B. Die Abbildung P ↦ (P⊗ν_E, G_E(P)) ist linear auf ⟨E⟩. Aus π₀k = 0, also Σ ω_i P_i = 0 und Σ ω_i x_i = 0, folgt ω_B x_B = ω_B G_E(B) mit ω_B ≠ 0. Die E-Stelle hat nach Regel 2 G = G_E (eindeutig auf E ≠ L₀). Ihr Anteil an B liegt also in F k_B = D_B, auch wenn B Sonderpunkt ist.

### 3.4 Lemma S: Blöcke an Sonderpunkten ohne Querstelle

**Hergeleitet.** Es gebe keine Querstelle. Sei X_S ein Block an einem Sonderpunkt S, und an S sei keine L₀-Stelle aktiv. Nach Lemma X ist jeder Anteil an S vom Rang eins mit einem gemeinsamen Eigenvektor. Die Vektoren verschiedener Geraden sind paarweise unabhängig (Lemma S0). Lemma Q mit η gleich einer aktiven Geraden verlangt, dass die übrigen Vektoren zusammen mit D_S den Block aufspannen. Es folgt:

1. *d_S = 1* nur für P_i = B (X_B = F k_B) und für einen Q-Punkt in B. Sonst bräuchte es zwei aktive Geraden, deren Vektoren unabhängig sind.
2. *d_S = 2, kein Q-Punkt.* Es gibt mindestens zwei verschiedene aktive Richtungen, also ist ρX_S zweidimensional und der Block ρ-injektiv. Außen und an Z braucht er mindestens drei aktive Geraden und ist skalar, genau wie ein gewöhnlicher Punkt (I1 §4 Nr. 1, 5). Ist S = B = P_i, so ist nach §3.3 der Anteil der E-Stelle in D_B. Lemma Q mit η = E verlangt also mindestens eine I-Gerade, und der Block ist ρ-injektiv wie in I1 §4 Nr. 4.
3. *d_S = 3, außen oder Z (O3, Z3).* Der Block enthält f_S. Lemma Q verlangt mindestens vier aktive Geraden, die E-Stelle mitgezählt: Nach Weglassen jeder einzelnen spannen die übrigen den Block auf. T ist dann skalar. Bei drei verschiedenen Eigenwerten gäbe es höchstens drei paarweise unabhängige Eigenvektoren. Bei einem zweidimensionalen und einem eindimensionalen Eigenraum liegt höchstens einer der Vektoren im eindimensionalen Raum. Lässt man ihn weg, spannen die übrigen nur zwei Dimensionen. Ebenso ist N skalar. Der Block trägt also eine einzige Marke.
4. *d_S = 3, S = B = P_i (P3).* Der Anteil der E-Stelle liegt in D_B (§3.3). Lemma Q mit η = E verlangt mindestens zwei I-Geraden. Skalar muss der Block nicht sein: T = diag(t_k, t, t) mit k_B im ersten Eigenraum ist mit allen Bedingungen verträglich.
5. *Q-Punkt in B.* Nach (V3) ist ρX_Q eindimensional, also d ≤ 2. Jede N-Gerade trägt einen Vektor f(v)·(μζ_ω(B) + κ_ω) mit der Marke {σ₁, σ₂}, höchstens eine I-Gerade trägt einen weiteren, die E-Stelle ist nicht aktiv (I1 §4 Nr. 2). Bei d = 2 (Q2) enthält der Block f_B. Lemma Q verlangt dann mindestens drei aktive Geraden, davon mindestens zwei N-Geraden mit unabhängigen Vektoren. Der Block ist dann skalar mit der Marke {σ₁, σ₂}.

**Hergeleitet (Zusatz).** Ein Zweierblock mit Kernvektor ist nur als Q2 möglich, auch wenn L₀-Stellen aktiv sind. Hätte X_S = span(w, f_S) eine einzige ρ-Richtung h, so wären alle Geraden außer der zu h und außer L₀ an S inaktiv. Lemma Q mit η = L₀ oder mit η gleich der Geraden zu h ließe höchstens eine Dimension übrig. Bei S = B = P_i liegt der Anteil der E-Stelle in D_B, und η = L₀ ließe nur F k_B übrig. Einerblöcke X_S = F f_S gibt es aus demselben Grund nicht. Die Kernblöcke sind also genau O3, Z3, P3 und Q2.

### 3.5 Lemma L₀: Stellen auf L₀

**Hergeleitet (keine Querstelle auf L₀).** Trägt L₀ eine Stelle, so gilt F₂(v)·h₀ = ℓ(v)G₀(v) = 0 auf L₀ mit h₀ = n₀^[2]. An einem gewöhnlichen Punkt P ∈ L₀ ist ρ𝒱_P = F·P⊗P⊗h₀ ohne Querrichtung. Queranteile gibt es also höchstens an den vier Sonderpunkten. Lemma T verlangt sechs. Das ist Astras Argument aus §7.3, hier für T1 gelesen.

**Hergeleitet (Träger).** Eine inzidente L₀-Stelle hat mindestens drei Trägerblöcke auf L₀. Ist B gewöhnlich, so ist der Block an B gleich F k_B mit ρ-Richtung h_E ≠ h₀, die L₀-Stelle ist dort also null. Alle Trägerblöcke sind daher Sonderblöcke. Eine nichtinzidente L₀-Stelle hat Q = B sowie R und S an Sonderpunkten.

**Hergeleitet (B ist Sonderpunkt).** Trägt L₀ eine Stelle, so ist B ein Sonderpunkt, auch wenn dort kein Block liegt. Denn h₀ und ν_E erfüllen beide B^[2]·h = 0 und F₂(B)·h = 0, das zweite für ν_E nach Lemma D (φ_E(B) = 0). Wäre B gewöhnlich, so wäre die Lösungsmenge eindimensional, also ν_E ∝ h₀ und E = L₀.

**Hergeleitet (Rangregel, Regel A).** Sei X_S ρ-injektiv mit d_S = 2, und an S sei eine L₀-Stelle aktiv. Lemma Q mit η = L₀ verlangt zwei Geraden ≠ L₀ mit Vektoren w₁, w₂. Wäre T auf X_S nicht skalar, so wäre der L₀-Anteil α g_{m₁}(v) w₁ + β g_{m₂}(v) w₂ (Lemma E komponentenweise) mit verschiedenen Marken m₁ ≠ m₂. Sein ρ-Teil soll für alle v proportional zu S²⊗h₀ sein, und h₀ ist eine Kombination von h_{M₁} und h_{M₂} mit zwei Koeffizienten ≠ 0. Daraus folgt g_{m₁} ∝ g_{m₂} oder αβ = 0, beides ein Widerspruch. Der Block ist also skalar, und der L₀-Anteil hat Rang eins mit der Blockmarke. Sind alle Trägerblöcke einer L₀-Stelle ρ-injektiv, so gilt für sie die Rangregel samt Dreiecksregel wie für jede Stelle ohne Queranteil. An Kernblöcken mit aktiver L₀-Stelle lege ich nichts fest.

**Hergeleitet (Regel 2 bei doppeltem L₀, Regel B).** Tragen zwei Stellen L₀, so gleiche ich h an und betrachte δ(v) := ζ₁(v) − ζ₂(v) = (G₁ − G₂)(v)·v⊗(0, 1). Sei U die Vereinigung der Träger auf L₀ mit |U| ≤ 3.

- *Beide inzident.* δ(v) liegt in ⊕_{S∈U} X_S. Die Tensoren S⊗S sind für höchstens drei Punkte einer Geraden unabhängig. Aus ρδ = 0 folgt deshalb, dass jede Komponente in X_S ∩ ker ρ liegt, also in F f_S an Kernblöcken und bei null sonst. Gibt es in U höchstens einen Kernblock S₀, so ist (G₁ − G₂)(v)·v ∈ F·S₀ für alle v, also G₁ = G₂. Das widerspricht Regel 2. Also ist |U| = 4, oder U enthält zwei Kernblöcke (Regel B′).
- *Mindestens eine nichtinzident.* Dann ist B ∈ U, und δ hat zusätzlich den Term c(v)·κ₀ mit κ₀ := Σ_i k_{P_i}/n₀(P_i) ∈ 𝒱_B (OQ §3). Ist U ganz ρ-injektiv, so verschwinden die Komponenten außerhalb von B, und es bleibt (G₁ − G₂)(v)·v ∈ F·B, also G₁ = G₂. Also ist |U| = 4, oder U enthält einen Kernblock (Regel B).

**Hergeleitet (Regel C).** Nach Lemma K₀ gibt es höchstens zwei Kernblöcke.

### 3.6 Ein lokales Beispiel

**Hergeleitet.** In AF §6.2 (ℓ = X₀, F₂ = (X₁², X₁X₂, X₂²)) ist S = (0:0:1) ein Sonderpunkt, denn F₂(S) = (0, 0, 1) = S^[2]. Die Polarform ist β(S, A) = (0, A₁, 0). Für die Gerade M durch S mit n = (r, 1, 0) gilt normiert h_M = (r², 1, 0). Mit A′ = (1, r, ·) ∈ M ist G_M(S) = β(S, A′)·h_M = r. Also ist ζ_M(S) ∝ S⊗(S⊗(r², 1, 0), r). Für drei verschiedene r sind die Vektoren (r², 1, r) unabhängig, denn eine Relation wäre ein Polynom vom Grad 2 mit drei Nullstellen. Drei Stellen durch S spannen also schon ganz 𝒱_S auf, einschließlich f_S. Kernblöcke an Sonderpunkten lassen sich deshalb nicht lokal ausschließen. Der Ausschluss in Satz 4 kommt erst aus der globalen Zählung.

## 4. Lemma R: Reduktion auf die bekannten Sätze

**Hergeleitet (Lesart).** Lemma R. Sind in T1 alle Blöcke ρ-injektiv und liegt auf L₀ keine Stelle, so gelten die Folgen von (G1) aus OQS §2 Nr. 1–4: keine Stelle auf L₀; elf verschiedene Geraden (Regel 2); ρ injektiv auf jedem Block, also d_P ≤ dim ρ𝒱_P ≤ 2; die Richtungsregel (Nr. 4 gilt allgemein). Die Beweise von OQS Satz 3 und I1 Satz 2 benutzen (G1) nur über diese vier Folgen. In I1 §4 geht „P ∉ L₀“ nur in Nr. 1, 2 und 4 ein, und zwar für die ρ-Injektivität, in I1 §4 Nr. 6 nur „keine Stelle auf L₀“. Ein Sonderpunkt mit ρ-injektivem Block ist dort ein gewöhnlicher Punkt seiner Art. Unter diesen Annahmen gilt also OQS Satz 3, es gibt keine Querstelle, und I1 Satz 2 schließt T1 aus.

## 5. Satz 4

**Hergeleitet.** Satz 4. In A₁₀ (Charakteristik 2, L = 17, j = 1, u_Ω = 8, D_op = Fk) gibt es keinen Fall von T1 ohne Querstelle. (G1) wird nicht vorausgesetzt.

Beweis. Sind alle Blöcke ρ-injektiv und liegt auf L₀ keine Stelle, so greift Lemma R. Sonst gibt es einen Kernblock oder eine L₀-Stelle. Nach §3.4 ist jeder Kernblock einer der Arten O3, Z3, P3 oder Q2. Ein ρ-injektiver Block an einem Sonderpunkt verhält sich wie ein gewöhnlicher Punkt seiner Art. Hinzu kommt nur die Bedingung, dass eine Gerade ≠ L₀ höchstens einen Sonderpunkt enthält. Rechnung D (§9) zählt alle Lagen mit diesen Punktarten auf und prüft sie mit den Regeln aus §§3.3–3.5 und I1, OQS. Keine ist erfüllbar. ∎

**Hergeleitet (Folgerung).** Gibt es in T1 keinen Kernblock und keine L₀-Stelle, so ist T1 nach Lemma R unmöglich. Mit Satz 4 folgt: Ein Fall von T1 hat eine Querstelle und zugleich einen Kernblock (höchstens zwei, an Sonderpunkten) oder eine L₀-Stelle. Insbesondere gilt I1 Satz 2 ohne (G1), und unter (G1) bleibt OQS Satz 3 die Aussage, dass T1 unmöglich ist.

**Hergeleitet (Reichweite).** Benutzt werden die Y-Zerlegung mit Σ d_P = 19, die Blockoperatoren aller elf Stellen (Lemma A, E, Z), Lemma Q an allen Blöcken auch mit η = L₀, Regel 2, FE, Lemma D, die Marken im Teilfall, dim ρ𝒱 = 17, höchstens vier Sonderpunkte und der Kubikrang 10 in Lemma K. Die Θ-Basis geht nur über Regel 2 ein, Q4 gar nicht.

## 6. Rolle der neuen Regeln

**Hergeleitet (Ablation).** Die Regeln (A), (B) und (C) aus §3.5 kamen in zwei Schritten ins Modell (Fassungen 1–3, §9). In Fassung 1 fehlen sie. Dort fand ein Teillauf über 190 Lagen mit zwei inzidenten L₀-Stellen 17 erfüllbare Gerüste. Alle haben zwei L₀-Stellen mit demselben Träger aus drei ρ-injektiven Zweierblöcken gleicher Marke. Sie verletzen (A) (Gleichmarkenregel auf L₀) und (B). Fassung 2 enthält (A) und die schwache Form (B). Sie ließ 6 Gerüste übrig, alle mit einem O3-Block und zwei ρ-injektiven Zweierblöcken im gemeinsamen Träger. Sie verletzen (B′). Fassung 3 schließt sie aus. Ohne L₀-Stelle braucht keine Lage die Regeln (A)–(C). Ein Lauf ohne Marken für den Fall ohne L₀-Stelle wurde nicht gemacht.

**Hergeleitet (Beispiel aus Fassung 1).** Lage (I, I), keine Art in B, (d₁, d₂, d₃) = (1, 1, 1), b_Q = 4, b_Z = 0, drei Außenpunkte O, drei ρ-injektive Sonderblöcke S mit d = 2:

    I {Q3, O2, S2}, N {Q1, O1, S2}, I {Q2, O0, S2}, N {Q2, O2, S1}, I {Q0, O1, S1},
    N {Q1, O0, S1}, I {Q1, O2, S0}, N {Q3, O1, S0}, N {Q0, O0, S0},
    L₀ {S0, S1, S2}, L₀ {S0, S1, S2};  Marken O: {0,12}, S: {1,12}.

Beide L₀-Stellen tragen dreimal dieselbe Marke {1,12} (gegen Regel A), und ihr gemeinsamer Träger ist ρ-injektiv (gegen Regel B).

## 7. Abbruch: der erste nicht ableitbare Schritt

**Offen.** Der erste Schritt, den ich nicht ableiten kann, ist

    (G1*): Gibt es in T1 eine Querstelle, so ist jeder Block ρ-injektiv, und auf L₀ liegt keine Stelle.

Mit (G1\*) wäre T1 ganz erledigt (Lemma R, OQS Satz 3, Satz 4). (G1) impliziert (G1\*).

**Offen (was fehlt).** OQS Satz 3 arbeitet mit d ≤ 2, ρ-Injektivität und Rang-eins-Anteilen der Nicht-Querstellen. Ohne (G1\*) fehlen drei Dinge. Erstens kann eine Quergerade L′ ≠ L₀ einen Kernblock in L′ ∩ L₀ haben. Dort legt Lemma X die f_S-Komponente des Queranteils nur über die anderen Punkte von L′ fest. Lemma P gibt keine Eigenbasis, und die Marken in Lemma T entfallen an diesem Punkt. Zweitens verändern O3-Blöcke abseits von L′ und L₀-Stellen die Zählungen von OQS §§5–7 (Außenpunkte mit d = 3, Geraden mit Trägern auf L₀). Drittens verlangt Satz 4 an Kernblöcken mit aktiver L₀-Stelle keine Marken. Ein Modell, das alle drei Punkte sicher abschwächt, habe ich nicht gebaut.

**Hergeleitet (was bleibt).** Für den Rest gilt: höchstens zwei Kernblöcke, alle an Sonderpunkten (Lemma K₀); L₀ ist keine Quergerade (§3.5); jede Quergerade L′ ≠ L₀ enthält höchstens einen Sonderpunkt; ist eine L₀-Stelle da, so ist B Sonderpunkt und die L₀-Stelle braucht mindestens drei Sonderblöcke. Höchstens zwei Querstellen gibt Astra §7.3 auch bei d = 3 (übernommen, dort mit „27 − 6“).

**Hergeleitet.** Nach der Abbruchregel höre ich hier auf.

## 8. Gegenmodell

**Hergeleitet.** Ein Gegenmodell, das Inzidenz, Lemma Q, Budget, Marken und Lemma L₀ erfüllt, gibt es ohne Querstelle nicht (Satz 4). Für den Rest aus §7 habe ich keines gesucht. Grund: Ein Gerüst müsste dort Queranteile an einem Kernblock zulassen. Deren Form ist nach Lemma X durch die anderen Punkte der Quergeraden bestimmt, aber nicht als Eigenvektor fassbar. Eine Suche, die das nicht sicher abschwächt, würde nur Scheinmodelle liefern, eine sichere Abschwächung habe ich nicht formuliert. Die Ablation in §6 zeigt, welche Regeln die Gerüste mit zwei L₀-Stellen ausschließen. Diese Gerüste verletzen aber die Rangregel auf L₀ und sind deshalb keine Gegenmodelle im Sinn des Auftrags. Das lokale Beispiel aus §3.6 zeigt nur, dass Kernblöcke lokal möglich sind. Es ist kein Brent-Verfahren.

**Hergeleitet (Ablage).** Der Auftrag beschränkt die Änderungen auf diese Datei. Unter `versuche/` lege ich daher nichts ab. Gescheitert ist nur der Versuch, (G1) lokal an einem Sonderpunkt zu zeigen (§3.6).

## 9. Rechnung

**Hergeleitet.** Python 3.13.18, z3 5.5.0, im Notizordner der Sitzung, nicht im Repo. Die Skripte stehen in den Anhängen A und B.

- **Modell** (`sondermodell.py`, Fassung 3 in Anhang A). Eine Lage legt die Punkte fest: Art (P, Q, Z, O), Dimension, Lage auf E, Lage auf L₀ (Sonderpunkt), dazu die Zahl und die Art der L₀-Stellen. Der Löser wählt die Geraden ≠ L₀ als Trägermengen (I oder N), die E-Stelle, die Träger der L₀-Stellen und alle Marken. Kodiert sind: Geometrie (zwei Geraden ≠ L₀ teilen höchstens einen Punkt, jede trifft E und L₀ höchstens einmal); Trägergrößen; Lemma Q je Punkt und je aktiver Gerade mit den Beiträgen aus §3.4 (Geraden ≠ L₀ und E-Stelle je eins, L₀-Stellen eins an Zweierblöcken und vorsichtig zwei an Dreierblöcken, D_P eins an P_i); die Q-Regeln; Lemma K mit L₀ durch jeden Sonderpunkt und E durch jeden Punkt von E; die Marken (skalar bei d ≤ 2 und bei O3, Z3 ohne aktive L₀-Stelle; P3 frei; Dreiecksregel und mindestens drei Marken für jede Gerade ≠ L₀ und die E-Stelle); dazu (A), (B) bzw. (B′) und (C) aus §3.5. An P3 zählt die E-Stelle mit eins, obwohl ihr Anteil nach §3.3 in D_B liegt. Das schwächt das Modell nur ab.
- **Lagen** (`konfig2.py`). Drei P_i, davon höchstens eins in B; b_Q gewöhnliche Q-Punkte, b_Z Z-Punkte, p Außenpunkte mit d = 2; s₂ Sonderblöcke außen mit d = 2 und s₃ mit d = 3; die Art in B (keine, P mit d ∈ {1,2,3}, Q mit d ∈ {1,2}, Z mit d ∈ {2,3}); null, eine oder zwei L₀-Stellen der Arten I und N; Budget 19; höchstens vier Sonderpunkte, mit L₀-Stelle einschließlich B. Ohne L₀-Stelle werden nur Lagen mit einer neuen Art aufgezählt (s₃ ≥ 1 oder Art in B aus P3, Q2, Z3). Gewöhnliche Arten in B und Sonderblöcke mit d = 2 sind dort gewöhnliche Punkte, das schwächt nur ab.
- **Vorfilter** für die Läufe mit L₀-Stelle (`lauf4.py`): Jede der mindestens 10 − #L₀ Geraden ≠ E, L₀ braucht ein eigenes Paar von Außenpunkten, die nicht beide Sonderpunkte sind. Lagen mit C(p+s₂+s₃, 2) − C(s₂+s₃, 2) < 10 − #L₀ fallen weg.
- **Kontrolle.** Ohne Sonderpunkte, ohne Marken und ohne Lemma K reproduziert das Modell I1 Rechnung A: 128 Lagen, genau die 12 erfüllbaren aus I1 §8.
- **Rechenblock 1** (15:41–15:47 Uhr, Fassung 1): Kontrolle und alle 746 Lagen ohne L₀-Stelle, alle unerfüllbar, längste Einzelprüfung 27 s.
- **Rechenblock 2** (15:48–16:08 Uhr): Alle 1568 Lagen mit L₀-Stelle nach dem Vorfilter. Fassung 1: eine Stelle der Art I (526) und der Art N (172), alle unerfüllbar außer 9 Zeitüberschreitungen bei 60 s; dazu ein abgebrochener Teillauf (I, I) mit 17 erfüllbaren Gerüsten (§6). Fassung 2: die 9 Zeitüberschreitungen mit 200 s, alle unerfüllbar; (I, I) mit 526 Lagen, davon 6 erfüllbar; (I, N) und (N, N) mit je 172, alle unerfüllbar. Fassung 3: die 6 Lagen, alle unerfüllbar. Jede Fassung enthält alle Regeln der vorigen, eine unerfüllbare Lage bleibt also unerfüllbar. In Fassung 2 galt die schwache Regel (B) für alle doppelten Fälle. Die starke Form (B′) gilt in Fassung 3 nur für (I, I), und nur dort wurde sie benutzt.

Kein Lauf endete am Schluss mit „unknown“. Die Rechnung kontrolliert das Gerüst. Die algebraischen Schritte in §§3–4 belegt sie nicht.

## 10. Was offen bleibt

**Offen.** (G1\*) aus §7, also T1 mit einer Querstelle und einem Kernblock oder einer L₀-Stelle. Erst damit ist T1 ganz entschieden.

**Offen.** Nicht gegengelesen sind die Eingänge Q12 (S_η = 0, auch für η = L₀), Q13, Regel 2, FE, Astra (11) und §7.3 (dim ρ𝒱 = 17, höchstens vier Sonderpunkte, höchstens zwei Querstellen), die ρ-Form an R und S (Gegenlesung §8) und der Kubikrang 10. Satz 4 hängt über Lemma Q an Q12 und Q13, über Lemma K₀ an dim ρ𝒱 = 17 und über Lemma K am Kubikrang.

**Offen.** Lemma R ist eine Lesart der Beweise von OQS Satz 3 und I1 Satz 2. Eine Gegenlesung sollte prüfen, ob dort (G1) noch an einer anderen Stelle eingeht.

**Offen.** Dots übrige Zusatzannahmen (E = L₀, Zusatzpunkte, große Rohgeraden), Träger mit 4 oder 5 Punkten und A₁₁ habe ich nicht bearbeitet.

## 11. Verbrauch

**Übernommen (Sitzung).** Keine Fremdmodell-Anfrage, keine Subagenten, kein Lean. Zwei Rechenblöcke (etwa 6 und 20 Minuten), bis zu vier Prozesse parallel. Nichts aus dem Projektgedächtnis eingeblendet, nichts dorthin geschrieben.

## Anhang A. Modell (`sondermodell.py`, Fassung 3)

**Hergeleitet (Rechnung).** Hier steht Fassung 3, in der Sitzung unter dem Namen `sondermodell3.py`. Fassung 1 hat weder (A) noch (B) noch (C). Fassung 2 hat (A) und die schwache Regel (B) für alle doppelten Fälle, aber nicht (C). Gelaufen sind: Kontrolle, „no“, I, N und der Teillauf (I, I) mit Fassung 1; die Wiederholungen der Zeitüberschreitungen, (I, I), (I, N) und (N, N) mit Fassung 2; die letzten 6 Lagen (I, I) mit Fassung 3.

```python
"""Skeleton check: T1 (A10, L=17, char 2) WITHOUT rule (G1), under (G2) (no Querstelle).

Blocks may sit at special points of L0 (at most four, collinear on L0).  New point
types (report, section 3):
  O  off E, d = 2 (ordinary or special) or d = 3 (special only)
  Z  on E, d = 2, or d = 3 at B = E n L0 (special)
  Q  on E, d = 1, or d = 2 at B (special)
  P  P_i, d = 1, 2, or d = 3 at B (special)
Stations on L0 (0, 1 or 2) are allowed; their support consists of special blocks.

A configuration fixes the points.  The solver chooses the non-L0 station lines
(I or N), the optional E-station, the supports of the L0-stations and all marks.

Constraint families
  geometry  two non-L0 lines share <= 1 point; a non-L0 line meets E and L0 once
  supports  incident station >= 3 support points; N-station exactly {Q, R, S}
  Lemma Q   for each point and each active line eta: the contributions of the other
            lines (plus D_P) reach d.  Non-L0 lines and the E-station contribute 1,
            L0-stations contribute 1 at d = 2 and (conservatively) 2 at d = 3.
  Q-points  >= 1 N-line, <= 1 I-line; d = 2 needs >= 3 lines, >= 2 N-lines
  P d=1     no line except the E-station
  Kubik     <= 5 station lines through a point, <= 8 through two points
  marks     scalar blocks: all incidences carry the block mark; P, Q carry {s1,s2};
            triangle rule on 3-point supports, >= 3 marks on longer supports, for every
            non-L0 station and the E-station.  No mark rule at P with d = 3 and none
            at d = 3 blocks where an L0-station is active.
  (A)       the same mark rules for an L0-station whose support blocks are all
            rho-injective (version 2 on)
  (B)       doubled L0: the union of the supports has four points or meets a block
            that is not rho-injective; two such blocks if both stations are
            incident (version 2: one such block for every doubled case)
  (C)       at most two blocks that are not rho-injective (version 3)
"""
import itertools
from z3 import (Solver, Bool, Int, Or, And, Not, If, Sum, Implies, BoolVal, Distinct, PbEq)

K01 = (0, 1)


def build(pts, L0kinds=(), marks=True, kub=True, timeout_ms=None):
    n = len(pts)
    s = Solver()
    if timeout_ms:
        s.set("timeout", timeout_ms)
    nL0 = len(L0kinds)
    nslots = 11 - nL0
    x = [[Bool("x_%d_%d" % (l, i)) for i in range(n)] for l in range(nslots)]
    used = [Bool("u_%d" % l) for l in range(nslots)]
    isN = [Bool("N_%d" % l) for l in range(nslots)]
    eSt = Bool("eSt")
    Eidx = [i for i in range(n) if pts[i]["onE"]]
    Sidx = [i for i in range(n) if pts[i]["sp"]]
    Qidx = [i for i in range(n) if pts[i]["kind"] == "Q"]
    xe = {i: Bool("xe_%d" % i) for i in Eidx if pts[i]["kind"] in ("P", "Z")}
    y = [{i: Bool("y_%d_%d" % (j, i)) for i in Sidx} for j in range(nL0)]

    def cnt(bs):
        bs = list(bs)
        return Sum([If(b, 1, 0) for b in bs]) if bs else 0

    # (C) at most two blocks meet ker rho (dim of V n ker rho is 2, blocks are direct)
    nbad = sum(1 for P in pts if P["d"] == 3 or (P["kind"] == "Q" and P["d"] == 2))
    if nbad > 2:
        s.add(BoolVal(False))

    # ---- non-L0 lines -------------------------------------------------------
    s.add(cnt(used) == nslots - If(eSt, 1, 0))
    for l in range(nslots):
        s.add(Implies(used[l], cnt(x[l]) >= 3))
        s.add(Implies(Not(used[l]), And([Not(v) for v in x[l]] + [Not(isN[l])])))
        s.add(cnt([x[l][i] for i in Eidx]) <= 1)
        s.add(cnt([x[l][i] for i in Sidx]) <= 1)
        s.add(Implies(isN[l], And(cnt(x[l]) == 3, cnt([x[l][i] for i in Qidx]) == 1)))
        for i in range(n):
            if pts[i]["kind"] == "P" and pts[i]["d"] == 1:
                s.add(Not(x[l][i]))
    keys = [Sum([If(x[l][i], 2 ** i, 0) for i in range(n)]) for l in range(nslots)]
    for l in range(nslots - 1):
        s.add(Implies(used[l + 1], And(used[l], keys[l] > keys[l + 1])))
    for l in range(nslots):
        for m in range(l + 1, nslots):
            s.add(cnt([And(x[l][i], x[m][i]) for i in range(n)]) <= 1)
    s.add(cnt(isN) + sum(1 for k in L0kinds if k == "N") >= 1)
    # ---- E-station ----------------------------------------------------------
    if xe:
        s.add(Implies(eSt, cnt(xe.values()) >= 3))
        s.add(Implies(Not(eSt), And([Not(v) for v in xe.values()])))
    else:
        s.add(Not(eSt))
    # ---- L0-stations --------------------------------------------------------
    for j, kd in enumerate(L0kinds):
        for i in Sidx:
            if pts[i]["kind"] == "P" and pts[i]["d"] == 1:
                s.add(Not(y[j][i]))
        if kd == "I":
            s.add(cnt(y[j].values()) >= 3)
        else:
            qB = [i for i in Sidx if pts[i]["kind"] == "Q"]
            if not qB:
                s.add(BoolVal(False))
            s.add(cnt(y[j].values()) == 3, cnt([y[j][i] for i in qB]) == 1)
            for i in Sidx:
                if pts[i]["onE"] and pts[i]["kind"] != "Q":
                    s.add(Not(y[j][i]))
    if nL0 == 2:
        # (B) Regel 2 on a doubled L0: the union of both supports has four points or
        #     contains a block that is not rho-injective (d = 3, or Q with d = 2);
        #     two such blocks if both L0-stations are incident
        bad = [i for i in Sidx if pts[i]["d"] == 3 or (pts[i]["kind"] == "Q" and pts[i]["d"] == 2)]
        uni = [Or(y[0][i], y[1][i]) for i in Sidx]
        need = 2 if tuple(L0kinds) == ("I", "I") else 1     # (B') for two incident stations
        s.add(Or(cnt(uni) >= 4, cnt([Or(y[0][i], y[1][i]) for i in bad]) >= need))
    if nL0 == 2:   # symmetry
        k0 = Sum([If(y[0][i], 2 ** i, 0) for i in Sidx]); k1 = Sum([If(y[1][i], 2 ** i, 0) for i in Sidx])
        if L0kinds[0] == L0kinds[1]:
            s.add(k0 >= k1)

    # ---- points: Lemma Q ----------------------------------------------------
    cross = [cnt([x[l][i] for l in range(nslots)]) for i in range(n)]
    crossI = [cnt([And(x[l][i], Not(isN[l])) for l in range(nslots)])
              + sum(If(y[j][i], 1, 0) for j in range(nL0) if L0kinds[j] == "I" and i in y[j])
              for i in range(n)]
    crossN = [cnt([And(x[l][i], isN[l]) for l in range(nslots)])
              + sum(If(y[j][i], 1, 0) for j in range(nL0) if L0kinds[j] == "N" and i in y[j])
              for i in range(n)]
    l0act = [cnt([y[j][i] for j in range(nL0) if i in y[j]]) for i in range(n)]
    for i, P in enumerate(pts):
        k, d = P["kind"], P["d"]
        if k == "Q":
            tot = cross[i] + l0act[i]
            s.add(crossN[i] >= (2 if d == 2 else 1), crossI[i] <= 1, tot >= d + 1)
            continue
        # contributions
        items = [(x[l][i], 1) for l in range(nslots)]
        if i in xe and (k == "Z" or (k == "P" and d == 3)):
            items.append((xe[i], 1))
        for j in range(nL0):
            if i in y[j]:
                items.append((y[j][i], 2 if d == 3 else 1))
        base = 1 if k == "P" else 0
        total = base + Sum([If(a, c, 0) for a, c in items])
        if k == "P" and d == 1:
            continue
        s.add(total >= d)
        for a, c in items:
            s.add(Implies(a, total - c >= d))
    # ---- Kubikrang -----------------------------------------------------------
    if kub:
        thr = []
        for i, P in enumerate(pts):
            t = cross[i] + (If(eSt, 1, 0) if P["onE"] else 0) + (nL0 if P["sp"] else 0)
            thr.append(t)
            s.add(t <= 5)
        for i in range(n):
            for j in range(i + 1, n):
                com = cnt([And(x[l][i], x[l][j]) for l in range(nslots)])
                if pts[i]["onE"] and pts[j]["onE"]:
                    com = com + If(eSt, 1, 0)
                if pts[i]["sp"] and pts[j]["sp"]:
                    com = com + nL0
                s.add(thr[i] + thr[j] - com <= 8)
    info = dict(x=x, used=used, isN=isN, eSt=eSt, xe=xe, y=y, n=n, nslots=nslots, L0=L0kinds)
    if not marks:
        return s, info

    # ---- marks ---------------------------------------------------------------
    def mvar(name):
        a, b = Int(name + "a"), Int(name + "b")
        s.add(0 <= a, a <= b)
        return (a, b)

    def meq(A, B):
        return And(A[0] == B[0], A[1] == B[1])

    m = [[mvar("m_%d_%d" % (l, i)) for i in range(n)] for l in range(nslots)]
    me = {i: mvar("me_%d" % i) for i in xe}
    pm = [mvar("pm_%d" % i) for i in range(n)]
    sc = [Bool("sc_%d" % i) for i in range(n)]
    for i, P in enumerate(pts):
        k, d = P["kind"], P["d"]
        if k in ("P", "Q"):
            s.add(meq(pm[i], K01))
        if d <= 2:
            s.add(sc[i])
        elif k in ("O", "Z"):
            s.add(Implies(l0act[i] == 0, sc[i]))
        # P with d = 3: free
        for l in range(nslots):
            s.add(Implies(And(sc[i], x[l][i]), meq(m[l][i], pm[i])))
        if i in me:
            s.add(Implies(And(sc[i], xe[i]), meq(me[i], pm[i])))
            if k == "P" and d <= 2:
                s.add(Implies(xe[i], meq(me[i], K01)))

    def line_rules(xs, ms, tag, active):
        X, Y, Z = Int(tag + "X"), Int(tag + "Y"), Int(tag + "Z")
        size = cnt([b for _, b in xs])
        s.add(Implies(active, Distinct(X, Y, Z)))
        opts = lambda M: Or(And(M[0] == Y, M[1] == Z), And(M[0] == Z, M[1] == Y),
                            And(M[0] == X, M[1] == Z), And(M[0] == Z, M[1] == X),
                            And(M[0] == X, M[1] == Y), And(M[0] == Y, M[1] == X))
        for i, b in xs:
            s.add(Implies(And(active, size == 3, b), And(opts(ms[i]), ms[i][0] < ms[i][1])))
        for (i, b), (j, c) in itertools.combinations(xs, 2):
            s.add(Implies(And(active, size == 3, b, c), Not(meq(ms[i], ms[j]))))
        sel = [[Bool("%sw%d_%d" % (tag, t, i)) for i, _ in xs] for t in range(3)]
        for t in range(3):
            s.add(Implies(active, PbEq([(v, 1) for v in sel[t]], 1)))
            for (i, b), v in zip(xs, sel[t]):
                s.add(Implies(v, b))
        for t1, t2 in itertools.combinations(range(3), 2):
            for (i, _), v1 in zip(xs, sel[t1]):
                for (j, _), v2 in zip(xs, sel[t2]):
                    s.add(Implies(And(v1, v2), Not(meq(ms[i], ms[j]))))

    for l in range(nslots):
        line_rules([(i, x[l][i]) for i in range(n)], {i: m[l][i] for i in range(n)}, "L%d" % l, used[l])
    # (A) rank rule for an L0-station whose support blocks are all rho-injective
    #     (d <= 2 and not Q with d = 2): anteile rank one with the (scalar) block mark
    mL = [{i: mvar("mL_%d_%d" % (j, i)) for i in y[j]} for j in range(nL0)]
    for j in range(nL0):
        bad = [i for i in y[j] if pts[i]["d"] == 3 or (pts[i]["kind"] == "Q" and pts[i]["d"] == 2)]
        for i in y[j]:
            s.add(Implies(And(sc[i], y[j][i]), meq(mL[j][i], pm[i])))
        ok = And([Not(y[j][i]) for i in bad]) if bad else BoolVal(True)
        line_rules([(i, y[j][i]) for i in y[j]], mL[j], "Lnull%d" % j, ok)
    if xe:
        line_rules([(i, xe[i]) for i in xe], me, "E", eSt)
    info.update(m=m, me=me, pm=pm, sc=sc)
    return s, info


def show(s, info, pts):
    M = s.model()
    out = []
    for l in range(info["nslots"]):
        if M.evaluate(info["used"][l]):
            sup = [pts[i]["name"] for i in range(info["n"]) if M.evaluate(info["x"][l][i])]
            out.append(("N" if M.evaluate(info["isN"][l]) else "I", sup))
    if M.evaluate(info["eSt"]):
        out.append(("E", [pts[i]["name"] for i in info["xe"] if M.evaluate(info["xe"][i])]))
    for j, kd in enumerate(info["L0"]):
        out.append(("L0" + kd, [pts[i]["name"] for i in info["y"][j] if M.evaluate(info["y"][j][i])]))
    if "pm" in info:
        mk = {}
        for i in range(info["n"]):
            mk[pts[i]["name"]] = (str(M.evaluate(info["pm"][i][0])), str(M.evaluate(info["pm"][i][1])),
                                  bool(M.evaluate(info["sc"][i])))
        out.append(("marks", mk))
    return out
```

## Anhang B. Lagen und Läufe

**Hergeleitet (Rechnung).** `konfig2.py` zählt die Lagen auf. `lauf4.py` ist der Lauf mit Vorfilter. `lauf3.py` ist bis auf den Import (`sondermodell` statt `sondermodell2`) gleich, `lauf2.py` ist derselbe Lauf ohne Vorfilter (Kontrolle und „no“). `redo.py` wiederholt einzelne Lagen mit Fassung 3.

```python
# konfig2.py
"""Configurations for sondermodell.py."""

BT = [None, ("P", 1), ("P", 2), ("P", 3), ("Q", 1), ("Q", 2), ("Z", 2), ("Z", 3)]
NEW = {("P", 3), ("Q", 2), ("Z", 3)}
L0OPTS = [(), ("I",), ("N",), ("I", "I"), ("I", "N"), ("N", "N")]


def P(name, d, kind, onE, sp):
    return dict(name=name, d=d, kind=kind, onE=onE, sp=sp)


def configs(L0set=None):
    for L0 in L0OPTS:
        if L0set is not None and L0 not in L0set:
            continue
        for Bt in BT:
            if L0 and Bt is None:
                pass                       # B special but no block at B
            if not L0 and Bt is not None and Bt not in NEW:
                continue                   # ordinary types at B: covered by I1 Satz 2
            if "N" in L0 and not (Bt and Bt[0] == "Q"):
                continue                   # nonincident L0-station needs Q = B
            nPfree = 3 - (1 if Bt and Bt[0] == "P" else 0)
            for x2 in range(nPfree + 1):
                Pd = tuple([1] * (nPfree - x2) + [2] * x2)
                for s3 in range(0, 5):
                    for s2 in range(0, 5):
                        if not L0 and s2:
                            continue
                        nsp = s2 + s3 + (1 if (L0 or Bt) else 0)
                        if nsp > 4:
                            continue
                        if not L0 and s3 == 0 and Bt not in NEW:
                            continue
                        for bQ in range(0, 17):
                            if bQ == 0 and not (Bt and Bt[0] == "Q"):
                                continue
                            for bZ in range(0, 9):
                                for p in range(0, 9):
                                    tot = sum(Pd) + bQ + 2 * bZ + 2 * p + 2 * s2 + 3 * s3 + (Bt[1] if Bt else 0)
                                    if tot != 19:
                                        continue
                                    pts = [P("P%d" % j, d, "P", True, False) for j, d in enumerate(Pd)]
                                    pts += [P("Q%d" % j, 1, "Q", True, False) for j in range(bQ)]
                                    pts += [P("Z%d" % j, 2, "Z", True, False) for j in range(bZ)]
                                    pts += [P("O%d" % j, 2, "O", False, False) for j in range(p)]
                                    pts += [P("S%d" % j, 2, "O", False, True) for j in range(s2)]
                                    pts += [P("T%d" % j, 3, "O", False, True) for j in range(s3)]
                                    if Bt:
                                        pts.append(P("B", Bt[1], Bt[0], True, True))
                                    yield (L0, Bt, Pd, bQ, bZ, p, s2, s3), pts


if __name__ == "__main__":
    from collections import Counter
    c = Counter()
    for key, pts in configs():
        c[key[0]] += 1
    print(c, sum(c.values()))

# lauf4.py
import sys, time
import konfig2, sondermodell2 as sondermodell
from z3 import sat
mode = sys.argv[1]; part, nparts = int(sys.argv[2]), int(sys.argv[3])
tmo = int(sys.argv[4]) if len(sys.argv) > 4 else 120
t0 = time.time()
def gen():
    if mode == "ctrl":   # ordinary configurations as in I1 Rechnung A
        for Pd in [(1,1,1),(1,1,2),(1,2,2),(2,2,2)]:
            for bQ in range(1, 20):
                for bZ in range(0, 10):
                    rest = 19 - sum(Pd) - bQ - 2*bZ
                    if rest < 0 or rest % 2: continue
                    p = rest // 2
                    pts = [konfig2.P("P%d"%j, d, "P", True, False) for j, d in enumerate(Pd)]
                    pts += [konfig2.P("Q%d"%j, 1, "Q", True, False) for j in range(bQ)]
                    pts += [konfig2.P("Z%d"%j, 2, "Z", True, False) for j in range(bZ)]
                    pts += [konfig2.P("O%d"%j, 2, "O", False, False) for j in range(p)]
                    yield ("ctrl", Pd, bQ, bZ, p), pts, ()
    else:
        L0set = {"no": [()], "I": [("I",)], "N": [("N",)], "II": [("I","I")], "IN": [("I","N")], "NN": [("N","N")]}[mode.split("_")[0]]
        from math import comb
        for key, pts in konfig2.configs(L0set):
            L0, Bt, Pd, bQ, bZ, p, s2, s3 = key
            if comb(p + s2 + s3, 2) - comb(s2 + s3, 2) < 10 - len(L0):
                continue
            yield key, pts, key[0]
marks = not mode.endswith("_nomarks") and mode != "ctrl"
kub = mode != "ctrl"
for idx, (key, pts, L0) in enumerate(gen()):
    if idx % nparts != part: continue
    t1 = time.time()
    s, info = sondermodell.build(pts, L0, marks=marks, kub=kub, timeout_ms=tmo*1000)
    r = s.check()
    line = "%s %s %.1fs" % (key, r, time.time() - t1)
    if r == sat:
        line += " " + str(sondermodell.show(s, info, pts))
    print(line, flush=True)
print("done", round(time.time() - t0), flush=True)

# redo.py
import sys, time, ast
import konfig2, sondermodell3 as sondermodell
from z3 import sat
part, nparts, tmo = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
want = [ast.literal_eval(l.strip()) for l in open("redo.txt") if l.strip()]
want = set(want)
idx = 0
for key, pts in konfig2.configs():
    if key not in want: continue
    idx += 1
    if idx % nparts != part: continue
    t1 = time.time()
    s, info = sondermodell.build(pts, key[0], timeout_ms=tmo*1000)
    r = s.check()
    line = "%s %s %.1fs" % (key, r, time.time() - t1)
    if r == sat: line += " " + str(sondermodell.show(s, info, pts))
    print(line, flush=True)
print("done", flush=True)
```

## Anhang C. Ausgaben

**Hergeleitet (Rechnung).** Je Ausgabedatei: Zahl der Lagen, unerfüllbar, erfüllbar, Zeitüberschreitung, längste Einzelprüfung in Sekunden. Die erfüllbaren Zeilen in L0a gehören zum Teillauf (I, I) mit Fassung 1, die in R zu den 6 Lagen (I, I) mit Fassung 2. Beide sind in R3 mit Fassung 3 unerfüllbar. Die Zeitüberschreitungen in L0a sind in R mit Fassung 2 unerfüllbar.

| Datei | Lagen | unsat | sat | unknown | max s |
|---|---|---|---|---|---|
| ctrl_0 | 32 | 26 | 6 | 0 | 0.1 |
| ctrl_1 | 32 | 26 | 6 | 0 | 0.2 |
| ctrl_2 | 32 | 32 | 0 | 0 | 0.2 |
| ctrl_3 | 32 | 32 | 0 | 0 | 35.5 |
| no_0 | 187 | 187 | 0 | 0 | 12.9 |
| no_1 | 187 | 187 | 0 | 0 | 27.1 |
| no_2 | 186 | 186 | 0 | 0 | 11.9 |
| no_3 | 186 | 186 | 0 | 0 | 13.4 |
| L0a_0 | 234 | 226 | 7 | 1 | 60.7 |
| L0a_1 | 230 | 224 | 4 | 2 | 60.6 |
| L0a_2 | 220 | 215 | 3 | 2 | 60.7 |
| L0a_3 | 204 | 197 | 3 | 4 | 60.7 |
| R_0 | 220 | 218 | 2 | 0 | 61.1 |
| R_1 | 221 | 219 | 2 | 0 | 45.4 |
| R_2 | 219 | 219 | 0 | 0 | 49.8 |
| R_3 | 219 | 217 | 2 | 0 | 65.3 |
| R3 | 6 | 6 | 0 | 0 | 0.6 |

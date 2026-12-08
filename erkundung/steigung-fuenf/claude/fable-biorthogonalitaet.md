> **Claude-Antwort**
>
> - Modell: claude-fable-5-2
> - Datum: 08.12.2026, 23:44
> - Batch: Auftrag claude:msgbatch_01BLCvXQ9uVKN5QbN8KhUnVq, abgegeben 08.12.2026, 23:40, fertig 08.12.2026, 23:43
> - Eingelesene Dateien: speichert die Bridge nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 194.469 · Ausgabe 12.990 (davon Denken 1.674)
> - Geschätzte Kosten (Batch, 50 % des Standardpreises, Stand 05.12.2026): ~1,04 US-$ (Eingabe 194.469 × 4 $/M, Ausgabe inkl. Denken 12.990 × 20 $/M; Preisstand 05.12.2026); Schätzung der Bridge, Anthropic liefert keine Kosten
> - Fortsetzung von: einem Batch-Auftrag (ID in der Abgabe-Meldung); Denkblöcke des Ursprungs unverändert an Anthropic zurückgegeben
> - Eingabe erwartet rund 194.366 Tokens (Ursprung: Eingabe 66.366, Ausgabe 128.000), gemeldet 194.469
> - input_transformations: keine (Anthropic hat keinen Denkblock verworfen oder durchgelassen)
> - Denkstufe: high (effort)
> - Datenregel: laut Anthropic kein Training; Batch: Eingabe und Ergebnis bis 29 Tage ab Abgabe gespeichert (markierte Inhalte bis 2 Jahre); kein ZDR
> - stop_reason: end_turn

---

Außerhalb der Stufen, ungeprüft, kein Status.

# Was erzwingt die Biorthogonalität jenseits der Summenräume? Unterraumform, drei Punkte, Paarzerlegung

## Urteil

**hergeleitet (Prosa)** — Bei drei benutzten y-Punkten steckt in (iii)/(KR) gar keine Information jenseits der Summenräume: Ein Rahmen existiert dort genau dann, wenn Zeilen- und Spaltenspanntest bestehen (§2); daraus folgen die F₂-Befunde und (LR) für Dreipunktrahmen ohne Suche. **hergeleitet (Prosa)** — Die erste echte Zusatzinformation tritt ab vier Punkten auf und ist für Rahmen mit lauter Rang-eins-B_s (das ist Δ_B = 0) vollständig durch eine Paarzerlegung X = ⊕ Y_{ik} beschrieben, deren Stücke von den Sekantenräumen W_{y_i} + W_{y_k} begrenzt werden; das gibt ℓ ≤ m + (S − 2m)/(3P − 1) mit einer Kerngröße S (§4). **offen** — K₀ schließt nicht: Es fehlt schon für drei Punkte der rein lineare Satz (S3) über die Relationen der Blöcke, und für Rang-zwei-B_s fehlt eine Korrektur der Paarungleichung; eine kleine Rangrechnung am Sechserkern (zehn Ränge über F₄) entscheidet, ob der Kern m = 24, ℓ = 25 über F₄ einen Rahmen mit Δ_B = 0 tragen kann (§5).

## 0. Worauf ich aufbaue

**übernommen (Quelle)** — Nichts davon habe ich nachgerechnet.
- Begleitdatei §3, §4: exakter Kern, X, W_y, Rahmen (i) bis (iii), (U), (KR), K_y. §5: gescheiterte Wege, (LR). §6: Büschel Λ_y, Ω-Netz.
- Fable (1.1), (1.3), (1.4), (1.5), (1.6), Lemma 4.1; Gegenlesung §2 (X_y = ker T_y, dim G_y = f_y) und §3 (Verlusttabelle der Kronecker-Blöcke).
- Claude Code `claudecode-kern-24-f4.md` §1 (Basisform, R_y = y⊗W_y^⊥), §2.2 und Rohausgabe §9.1 (alle Zahlen zu HK5, Sechserkern, Kern 24).
- ChatGPT-Lokalisierung §1 (Zerfall von X, W_y bei Blocksummen), §3 (Projektionszeuge), §4 (LR).

**hergeleitet (Prosa)** — Notation. d = dim X = 3m − ℓ. Für y ∈ K^{1×2} sei w_y ≠ 0 mit y w_y = 0, z(y) = w_y y ∈ sl₂, g_t(y) = A_t z(y) B_t, W_y = span_t g_t(y), w(y) = dim W_y, δ(y) = ℓ − w(y). Φ: K^ℓ⊗sl₂ → W₀, (Z_t) ↦ Σ A_t Z_t B_t, 𝒩 = ker Φ, dim 𝒩 = 3ℓ − dim W₀. Y ist die Menge der benutzten projektiven y-Punkte, p = |Y|, κ_i = κ_{y_i}. „Rang-eins-aufgespannt“ heißt: von Matrizen x bᵀ vom Rang eins aufgespannt. Wegen d = 3m − ℓ gilt **ℓ ≤ m ⇔ d ≥ 2ℓ**; K₀ ist also eine untere Schranke für dim X in der Blockzahl.

## 1. Unterraumform eines Rahmens

**hergeleitet (Prosa)** — Lemma A. Sei ein Rahmen gegeben, Γ_i = span{c̄_s : y_s = y_i} ⊂ X^*, X_i = Γ_i^⊥ ⊂ X (das X_y aus (KR), Gegenlesung §2). Dann gilt:
- (F1) V^* = ⊕_i y_i⊗Γ_i und W_{y_i} ⊂ X_i. Also Σ_i codim X_i = 2d, das heißt Σ_i dim X_i = (p − 2)d.
- (F2) U_i = ∩_{j≠i} κ_j⁻¹(X_j), und jedes U_i ist von reinen Spalten aufgespannt.
- Umgekehrt ist jede Familie (X_i) mit W_{y_i} ⊂ X_i, (F1) und (F2) ein Rahmen.

Begründung: d_{s′}(c_s) = c̄_{s′}(κ_j c_s) = 0 für alle s′ der Gruppe j heißt κ_j(c_s) ∈ X_j; der Annullator von ⊕_{j≠i} y_j⊗Γ_j hat die Dimension f_i = dim U_i. Rückrichtung: reine Basen der U_i wählen; die duale Basis der Gruppe i liegt in y_i⊗Γ_i ⊂ R_{y_i}. Charakteristikfrei, keine Bedingung an |K|.

**hergeleitet (Prosa)** — Folgerungen, in jedem Rahmen:
- ∩_{j≠i} X_j = 0. Sonst läge w_i⊗g ≠ 0 in U_i mit κ_i = 0, gegen dim G_i = f_i.
- Zählung: Σ_{i∈Y} w(y_i) ≤ (p − 2)d. Das ist Σ q_y ≥ 2d aus Claude Code §2.1 und trägt nur Summenrauminformation. Umgestellt: ℓ ≤ [3(p − 2)m + D_Y]/(2p − 2) mit D_Y = Σ_{i∈Y} δ(y_i).
- Ein Rahmen ist also durch p Unterräume X_i ⊃ W_{y_i} festgelegt. Die Zeilenseite ist (F1), die ganze Biorthogonalität steckt in der Reinheit (F2) der Schnitte.

## 2. Drei y-Punkte: nichts jenseits der Summenräume

**hergeleitet (Prosa)** — Lemma B. Sei Y = {y₁, y₂, y₃}, nach Skalierung y₃ = y₁ + y₂, (h₁, h₂) dual zu (y₁, y₂), also w₁ = h₂, w₂ = h₁, w₃ = h₁ − h₂. Dann:
- (F1) ⇔ X = X₁ ⊕ X₂ ⊕ X₃. Eine Relation in Σ y_i⊗Γ_i ist γ₁ = γ₂ = −γ₃ ∈ ∩Γ_i; dazu die Dimension Σ dim X_i = d.
- U₃ = h₁⊗X₁ ⊕ h₂⊗X₂, U₁ = w₂⊗X₃ ⊕ w₃⊗X₂, U₂ = w₁⊗X₃ ⊕ w₃⊗X₁.
- Eine reine Spalte x⊗B liegt in U₃ genau dann, wenn x b₁ᵀ ∈ X₁ und x b₂ᵀ ∈ X₂. Also ist (F2) gleichwertig dazu, dass X₁, X₂, X₃ Rang-eins-aufgespannt sind.

Ein Dreipunktrahmen ist demnach dasselbe wie eine Zerlegung X = X₁⊕X₂⊕X₃ in Rang-eins-aufgespannte Räume mit W_{y_i} ⊂ X_i. Alle B_s dürfen vom Rang eins gewählt werden.

**hergeleitet (Prosa)** — Dreipunktkriterium. Die drei z(y_i) spannen sl₂ auf (Koordinaten (ab, b², a²), Vandermonde, in jeder Charakteristik), also W_{y₁} + W_{y₂} + W_{y₃} = W₀. Jedes W_y ist nach Definition Rang-eins-aufgespannt. Daher trägt ein Kern genau dann einen Rahmen auf den drei Punkten, wenn
- (a) dim W₀ = w(y₁) + w(y₂) + w(y₃), und
- (b) X Rang-eins-aufgespannt ist.

Für „⇐“ setzt man X₁ = W_{y₁} ⊕ (Rang-eins-Ergänzung von W₀ zu X), X₂ = W_{y₂}, X₃ = W_{y₃}. (b) ist der Spaltenspanntest. (a) ist der Zeilenspanntest auf den drei Punkten, denn dim(R_{y₁}+R_{y₂}+R_{y₃}) = 2d − Σ w(y_i) + dim W₀. Zwei Punkte erzwingen ℓ = 0 (Γ_i = X^*, also W_{y_i} = 0).

**hergeleitet (Prosa)** — Abgleich mit der Rohausgabe §9.1 von Claude Code (Formel gegen „dim sum R“ der drei F₂-Punkte):
- Sechserkern: 24 − 14 + 11 = 21, wie gemeldet. (a) verletzt (14 ≠ 11).
- Kern 24: 94 − 59 + 47 = 82, wie gemeldet. (a) verletzt (59 ≠ 47).
- HK5: gemeldet 20, also dim W₀ = 10 = d = 3 + 3 + 4. HK5 ist gesättigt, X_i = W_{y_i}, f = (7, 7, 6) wie im bekannten Rahmen.

**hergeleitet (Prosa)** — **|K| = 2:** Über F₂ hat P¹ drei Punkte, jeder Rahmen mit ℓ ≥ 1 ist ein Dreipunktrahmen. Die Befunde „Kern 24 und Sechserkerne tragen über F₂ keinen Rahmen“ (Begleitdatei §5) sind damit genau das Scheitern von (a) und brauchen keine Suche. Über F₂ ist die Rahmenfrage rein linear.

**hergeleitet (Prosa)** — (LR) für Dreipunktrahmen. Bei einer Blocksumme zerfallen W₀ und W_y direkt (ChatGPT §1). Lokal gilt stets Σ_i w^{(k)}(y_i) ≥ dim W₀^{(k)}; globale Gleichheit erzwingt lokale Gleichheit. Die Projektion einer Rang-eins-Matrix von X auf eine Spaltengruppe hat Rang ≤ 1 und liegt im lokalen X^{(k)}. Also vererben sich (a) und (b), und jeder globale Dreipunktrahmen liefert lokale Rahmen auf denselben drei Punkten, mit Rangsumme n₁ + n₂. Das ist (LR) für p = 3, insbesondere über F₂. Der Projektionszeuge aus ChatGPT §3 benutzt drei Etiketten und passt dazu: Die Reparatur ist die Neuwahl der X_i.

**offen** — Fehlender Satz (S3), gleichwertig zu K₀ für Dreipunktrahmen über K. Seien p_t, q_t ∈ K³ unabhängig und β_t, γ_t ∈ K^m unabhängig (t = 1, …, ℓ). Ist die Summe der vier Räume

span{q_tβ_tᵀ}, span{p_tγ_tᵀ}, span{(p_t − q_t)(β_t + γ_t)ᵀ}, span{p_tβ_tᵀ}

direkt und hat der letzte die Dimension ℓ, so ist ℓ ≤ m.

**hergeleitet (Prosa)** — Zur Gleichwertigkeit: Mit A_t = [p_t q_t] und Zeilen β_tᵀ, γ_tᵀ von B_t sind die ersten drei Räume W_{y₁}, W_{y₂}, W_{y₃}, der vierte ist span{A_tE₁₁B_t}. Direktheit ist (a) plus Exaktheit (Fable (1.1)); ein X mit (b) lässt sich immer dazu wählen. (S3) ist m-frei formuliert: w(y₁) + w(y₂) + w(y₃) ≥ 2ℓ, also dim 𝒩 ≤ ℓ. Kleine Fälle von Hand: ℓ = 2 erzwingt dim span{β_t, γ_t} ≥ 3.

**übernommen (Quelle)** — Aus dem Gedächtnis, nicht aus den Dateien: Hopcroft–Kerr geben 5m als untere Schranke über F₂ an. Trifft das zu, gilt (S3) über F₂. Ob ihr Argument nur die Dreipunktstruktur benutzt und dann über jedem Körper trägt, habe ich nicht geprüft; das wäre die billigste Quelle für (S3).

## 3. Teilfrage 1: Kandidaten

**hergeleitet (Prosa)** — Ausgeschiedener Rohstoff vorweg: das Ω-Netz. In der Rohausgabe §9.1 hat HK5 an allen 21 Punkten von P²(F₄) dim P_x ≥ 2, also e_x ≥ 1 und det M(x) = 0. Fünf F₂-rationale Geraden ν_t = 0 überdecken höchstens 10 der 14 nichtrationalen Punkte. Mit det M = c·∏ν_t (Fable Lemma 4.1) folgt c = 0, sofern die Kontrolle, wie `split_hk_f2` nahelegt, über F₂ definiert ist. **Charakteristik 2:** K₀⁺ ist dort an HK5 falsch, und ein polynomiales b(x) mit x b(x)ᵀ ∈ X existiert schon bei ℓ = m. „Ein Rahmen schließt b(x) aus“ (Fable §5, Punkt 4) kann also nicht der Hebel sein.

### Kandidat 1 (stärkster): Paarzerlegung und Sekantenräume

**hergeleitet (Prosa)** — Größe: die Stücke Y_{ik} = ∩_{j∉{i,k}} X_j für Paare {i,k} ⊂ Y und die Kernzahlen s_{ik} = 2ℓ − dim(W_{y_i} + W_{y_k}) = dim(𝒩 ∩ K^ℓ⊗⟨z(y_i), z(y_k)⟩), mit S = Σ s_{ik} über die benutzten Paare. Für Rahmen mit Δ_B = 0 kontrolliert das (KR) an allen Punkten zugleich (§4).
- **HK, Sechserkern:** An HK5 sind die Y_{ik} die W_{y_j}, die Paarkapazitäten 4, 3, 3 summieren sich zu d = 10, S = 2m, die Ungleichung ist scharf. Am Sechserkern über F₂ scheitert der Paartest genau wie (a); über F₄ schließt die Zählung nichts aus (Σ c_{ik} ≥ 16 + I₆ ≥ 12).
- **Kern 24:** Über F₄ greift die Zählung genau dann, wenn die Summe der zehn Paarschnitte am Sechserkern I₆ ≤ 3 ist (§4, §5); bekannt ist nur I₆ ≥ 1. Über Körpern mit mindestens 8 Elementen greift die bloße Zählung nicht mehr, weil jedes Paar Kapazität ≥ 1 hat und die Zahl der Paare quadratisch wächst.
- **|K|:** geht über die Zahl der Paare P ≤ (|K|+1)|K|/2 ein.

### Kandidat 2: Rang-zwei-B-Spalten als Defekt (Δ_B)

**hergeleitet (Prosa)** — Größe: b₂ = Zahl der Rahmenspalten mit Rang B_s = 2. Mit der Abflachung (K^{3×2}⊗K^m gegen K²⊗K^{m×3}) ist r + ℓ_B = 6m + Δ_B, und bei Δ_A = 0 gilt Δ_B = b₂, weil alle Ω-Terme Rang B = 2 haben. In jedem Rahmen ist ⊕_{k≠i} w_k⊗Y_{ik} ⊂ U_i (die Summe ist direkt wegen ∩_{j≠i}X_j = 0), und Rang-eins-B-Spalten der Gruppe i liegen darin. Also b₂ ≥ 2(d − Σ_{Paare} dim Y_{ik}).
- **HK, Sechserkern:** Dreipunktrahmen haben b₂ = 0 wählbar; verträglich.
- **Kern 24, |K|:** Eine Rang-zwei-Spalte x⊗B in U_i ist eine Gerade in P(E′_x), die p − 1 Unterräume in Punkten mit vorgeschriebenem Doppelverhältnis der y_j trifft. Das verlangt p ≥ 4, also |K| ≥ 3, und wird mit wachsendem |K| leichter. Ob es am Kern 24 hilft, ist offen.

**offen** — Zwischenstand: Es fehlt eine obere Schranke der Form d ≤ Σ_{Paare} c_{ik} + κ·b₂. Ohne sie trägt Kandidat 1 nur bei Δ_B = 0.

### Kandidat 3: Punktbudget des Büschels Λ_y

**hergeleitet (Prosa)** — Größe: Σ_{i∈Y} w(y_i) gegen (p − 2)d, in Kronecker-Daten 2d ≤ p·n_R + (rationale geometrische Vielfachheiten in Y). Wegen rang Λ_y = ℓ + w(y) ist w_gen = ℓ − n_L, und die Abfälle δ(y) − n_L summieren sich höchstens zur Größe ρ des regulären Teils.
- **HK, Sechserkern:** an HK5 scharf (10 = 10); verträglich.
- **Kern 24:** Aus der Rohausgabe und der Tabelle der Gegenlesung §3 folgt n_L = 0 (Rang 50 an den Punkten 12, 13), n_R = 22, voller Zeilenspann über F₄, also ρ = 16 mit lauter 1×1-Blöcken an den drei F₂-Punkten (Abfälle 4, 8, 4) und ε ∈ {1, 2, 3}. Über jedem Erweiterungskörper von F₂ ist daher w(y) = 25 außerhalb der F₂-Punkte.
- **|K|:** Über p ≤ |K| + 1. Das Budget greift bei p = 3 (59 > 47) und greift ab p = 5 nicht mehr (109 ≤ 141). Bei vier Punkten mit w = ℓ gibt es ℓ ≤ m für jeden Rahmen; ab fünf Punkten nur ℓ ≤ 9m/8.

**hergeleitet (Prosa)** — Kandidat 3 ist reine Summenrauminformation und erklärt, warum die bisherigen Tests ab fünf Punkten leer sind. Er ist die Vergleichslinie, nicht der Mechanismus.

## 4. Teilfrage 2: Ausarbeitung von Kandidat 1

**hergeleitet (Prosa)** — Lemma C (Paarzerlegung). Ein Rahmen, in dem alle B_s Rang eins haben, ist dasselbe wie eine Zerlegung

X = ⊕_{Paare {i,k}⊂Y} Y_{ik}, jedes Y_{ik} Rang-eins-aufgespannt, W_{y_j} ⊂ X_j := ⊕_{Paare ∌ j} Y_{ik} für alle j.

Die Spalten sind w_k⊗g (Etikett y_i) und w_i⊗g (Etikett y_k) für g aus einer Rang-eins-Basis von Y_{ik}.

Begründung:
- Hinrichtung: Sei c_s = u_s⊗g_s in U_i. Aus κ_j(c_s) = (y_ju_s)g_s ∈ X_j und ∩_{j≠i}X_j = 0 folgt u_s ∝ w_k für genau ein k ≠ i und g_s ∈ Y_{ik}. Also U_i = ⊕_{k≠i} w_k⊗Y_{ik} und G_i = ⊕_{k≠i}Y_{ik}.
- Direktheit von G_i: Aus Σ_k g_k = 0 folgt g_{k₀} ∈ X_{k₀} ∩ Y_{ik₀} = ∩_{j≠i}X_j = 0.
- Dimension: Σ_i f_i = 2d gibt Σ dim Y_{ik} = d; V = K²⊗ΣY_{ik} gibt ΣY_{ik} = X.
- Rückrichtung: ⊕_{j≠i}U_j = w_i⊗X + K²⊗X_i = κ_i⁻¹(X_i) ⊃ Z_{y_i}.

Für p = 3 ist das Lemma B. Charakteristikfrei.

**hergeleitet (Prosa)** — Polynomidentität in y. Sei Π_{ik} der Projektor auf Y_{ik}. Π_{ik}(A_tZB_t) ist linear in Z ∈ sl₂ und verschwindet bei z(y_i) und z(y_k), weil W_{y_i} ⊂ X_i das Stück Y_{ik} nicht enthält. Also gibt es n_{t,ik} ∈ Y_{ik} mit

A_t w_y y B_t = Σ_{Paare} (y_i w_y)(y w_k) · n_{t,ik} für alle y,

als Identität quadratischer Formen, auch an unbenutzten Punkten und über Erweiterungskörpern. Jede Blockkonik wird mit den Formen l_i l_k auf die Paarstücke verteilt; das ist (KR) an allen Punkten in einer Gleichung. In einem beliebigen Rahmen bleibt nur die schwächere Form σ_i(g_t(y)) = (y_iw_y)·λ_{t,i}(y) mit λ_{t,i} linear in y und Werten in U_i.

**hergeleitet (Prosa)** — Paarungleichung. Die zu Y_{ik} dualen Funktionale verschwinden auf allen anderen Stücken, also auf X_i ⊃ W_{y_i} und X_k ⊃ W_{y_k}. Mit c_{ik} := d − dim(W_{y_i}+W_{y_k}) = s_{ik} − 3(ℓ − m) folgt:
- (P1) ∩_{Paare}(W_{y_i} + W_{y_k}) = 0;
- (P2) dim Y_{ik} ≤ c_{ik} und d ≤ Σ_{Paare} c_{ik};
- (P3) Σ_{k≠j} dim Y_{jk} = f_j, mit dim K_{y_j} ≤ f_j ≤ d − w(y_j).

In Matrizen: Die Zeilen zum Paar {i,k} sind die C, für die alle B_tCA_t in der Basis (w_i, w_k) diagonal sind. Das Paar entspricht einer zerfallenden Cartan-Richtung in sl₂, nicht mehr einem Punkt der Konik. Das ist die Information, die keine Funktion der R_y-Summen ist: Die Tripelschnitte der Z_y hängen nur von Σw und dim W₀ ab, die Paarsummen W_{y_i}+W_{y_k} dagegen nicht.

**hergeleitet (Prosa)** — Schranke bei Δ_A = Δ_B = 0. Mit P benutzten Paaren und S = Σ s_{ik} gibt (P2)

ℓ ≤ m + (S − 2m)/(3P − 1).

- Ein Paar trägt nur, wenn s_{ik} > 3(ℓ − m).
- Sind an allen benutzten Paaren die 2ℓ Erzeuger g_t(y_i), g_t(y_k) unabhängig (s_{ik} = 0), so folgt ℓ < m, für jede Punktzahl. Das Punktbudget gibt dort nur ℓ ≤ 3m(p−2)/(2p−2).
- HK: S = 2Σδ = 2(3ℓ − d) = 2m bei ℓ = m, Gleichheit.
- Eine Verletzung von K₀ mit Δ_B = 0 verlangt S > 2m, also Relationen zwischen Paaren von Konikpunkten in einer mit m wachsenden Gesamtzahl.

**hergeleitet (Prosa)** — Am Kern 24 über F₄ (**Charakteristik 2, |K| = 4**). dim 𝒩 = 75 − 47 = 28 = 4·7, und die vier gedrehten Kopien liefern je den Relationenraum 𝒩₆ des Sechserkerns (Drehung ist Linksmultiplikation). Also 𝒩 = 𝒩₆^{⊕4}, der angebaute Block steht in keiner Relation, und s_{ik}(24) = 4·s_{ik}(6), c_{ik}(24) = 4·s_{ik}(6) − 3. Nach §2.2 von Claude Code müssen alle fünf Punkte benutzt werden. (P2) verlangt dann

Σ_{10 Paare} s_{ik}(6) ≥ 20, gleichwertig I₆ := Σ_{Paare} dim(W^{(6)}_{y_i} ∩ W^{(6)}_{y_k}) ≥ 4.

Aus den Daten folgt nur s_{ik}(6) ≥ max(δ_i + δ_k, 1) mit δ = (1, 2, 1, 0, 0), in der Summe 17, also I₆ ≥ 1. Die Entscheidung hängt an drei fehlenden Einheiten. Vorausgesetzt ist, dass „six“ der Rohausgabe der in den Kern eingebaute Sechserkern ist.

**offen** — Hindernis und genau fehlende Sätze.
1. **(S3)** aus §2: der Dreipunktfall, rein linear, P = 3.
2. **(PZ)**, die Verallgemeinerung: Ist für einen exakten Kern 𝒩^⊥ ⊂ K^ℓ⊗sl₂^* (modulo W₀^⊥) eine direkte Summe ⊕ Λ_{ik}⊗φ_{ik} mit φ_{ik}(Z) = y_i Z w_k und sind die dualen Stücke Rang-eins-aufgespannt, so ist d ≥ 2ℓ. (P2) allein reicht nicht: An HK5 über F₄ ist die Summe der s_{ik} über alle zehn Paare schon ≥ 20 > 2m. Die Direktheit und die Herkunft von 𝒩 aus Rechtecken P_t⊗L_t (A_tM₂B_t = im A_t ⊗ Zeilenraum B_t) müssen eingehen.
3. **(B2)**: eine Schranke d ≤ Σ c_{ik} + κ·b₂ für Rahmen mit Rang-zwei-B_s. Ohne sie sagt Kandidat 1 nichts über Δ_B > 0. Mit κ ≤ 1 hätte man eine Kappe, in der Δ_B die Rolle eines Defekts spielt.
4. **(LR)** für p ≥ 4: Bei Δ_B = 0 ist es ein Schrumpflemma. Die projizierten Stücke π^{(k)}Y_{ij} spannen X^{(k)} auf und enthalten die lokalen W; gesucht sind direkte Teilstücke mit denselben Enthaltungen. Für p = 3 folgt das aus der Zählung, für p ≥ 4 habe ich es nicht.

**offen** — Zwischenstand zur Skalierung: Der Mechanismus liefert eine mit m skalierende Ungleichung nur unter einer Voraussetzung an S. Eine unbedingte Schranke S ≤ 2m + o(m) für rahmentragende Paarsysteme wäre K₀ bei Δ_B = 0. Ein δ < 1/24 folgt daraus bisher nicht.

## 5. Endliche Rechnungen, die Kandidat 1 prüfen

**offen** — R1 (klein, entscheidet den Fall Δ_B = 0 über F₄). Eingabe: der F₂-Sechserkern (Kernindex 0 in `w0_m6_f2.txt`), die fünf Punkte von P¹(F₄).
- Für jedes der zehn Paare den Rang r_{ik} der 12×18-Matrix mit Zeilen vec(A_t w_{y_i} y_i B_t), vec(A_t w_{y_k} y_k B_t) über F₄ bestimmen; s_{ik}(6) = 12 − r_{ik}.
- Ist Σ s_{ik}(6) ≤ 19, so trägt der Kern m = 24, ℓ = 25 über F₄ keinen Rahmen mit lauter Rang-eins-B_s; jedes Verfahren der Länge 119 mit diesem Kern hätte Δ_B ≥ 1.
- Ist die Summe ≥ 20, zusätzlich (P1) am Kern 24 prüfen: dim Σ_{Paare}(W_{y_i}+W_{y_k})^⊥ = 47, und (P3) mit f ≥ (8, 12, 8, 4, 4).
- Positivkontrolle: HK5 an den drei F₂-Punkten muss c = (4, 3, 3) und (P1) mit Dimension 10 geben. Frobenius erzwingt s_{01,12} = s_{01,13} und entsprechend für 10 und 11.

**offen** — R2 (für große Körper). Der generische Wert von dim(W_y + W_{y′}) am Sechserkern als Rang über F₂(s, t) oder an Punkten von F₆₄, dazu (P1) über alle Paare. Ist s_gen(6) = 1 und scheitert (P1), fällt Δ_B = 0 am Kern 24 über jedem Körper.

**offen** — R3 (falls R1 nicht ausschließt). Die Suche halbiert sich: gesucht ist eine Basis von X (47 statt 94 Vektoren) aus Rang-eins-Matrizen mit Paaretikett, deren duale Basis in (W_{y_i}+W_{y_k})^⊥ liegt. Das ist die Kodierung aus Claude Code §3 mit n = 47 und zehn Zeilenetiketten.

## 6. Was nicht schließt

**offen** —
- K₀ selbst, auch für drei Punkte: Es hängt an (S3).
- Rahmen mit Rang-zwei-B_s ab vier Punkten: Die Unterraumform (F1), (F2) gilt, aber die Paarstücke erfassen U_i nicht mehr ganz; ab fünf Punkten ist die Lage der X_i ein Fünf-Unterraum-Problem ohne Normalform.
- Der Kern 24 über F₄: R1 kann nur den Fall Δ_B = 0 entscheiden.
- Δ_A ≥ 1: nicht behandelt.

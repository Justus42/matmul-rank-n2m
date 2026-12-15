Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung von Satz F für ⟨3,3,m⟩ über endlichen Körpern (Claude Code, 15.12.2026)

Auftrag: `erkundung/auftrag-opus-gegenlesung-dimension-drei-satz-f.md`. Gegenstand: `erkundung/chatgpt-dimension-drei-gesamtbericht.md`, Teil III.3 (Satz F). Marken: **hergeleitet** (hier nachgerechnet, sonst von niemandem gegengelesen), **übernommen** (Quelle genannt), **offen**.

## 0. Gesamturteil und Urteile je Prüfpunkt

**Gesamturteil: trägt.** Die Kette von (SN) über Lemma 12 und das Produktlemma (F3) bis zur Zählung (F4) schließt. Eine Lücke, die eine Aussage von Satz F kippt, habe ich nicht gefunden. An drei Stellen fehlt ein Halbsatz oder die Quellenangabe ist schief. Keine dieser Stellen braucht eine Reparatur der Mathematik (§§2, 4 und 5).

| Punkt | Aussage | Urteil | erste Stelle, an der etwas fehlt |
|---|---|---|---|
| 1 | (SN) über F = 𝔽_q(z₁, z₂) für jedes x ∈ F³, also T_x auf B injektiv | **trägt** | keine |
| 2 | dim D₁ ≥ s − g, g = 2h − l, ohne Annahme an die Charakteristik | **trägt** | keine; g ≥ 0 ist im Gegenstand nicht begründet, folgt aber aus Fable §2.5 (§2) |
| 3 | (F3): s ≤ (L_* − 2)g und (8L_* − 11)e ≥ 3m | **trägt** | keine; „aus (II.1) g ≤ 4e“ verweist auf Teil II, die Ungleichung folgt aber ohne Teil II aus (1′) und σ_R ≤ m + l/2 (§3.3) |
| 4 | jede Koordinate wird annulliert; L_q = q + 1 + (q³−1)(q³−q)/(q−1) | **trägt** | keine; dass die beiden Sorten von Richtungen disjunkt sind, steht nicht ausdrücklich da (§4.3) |
| 5 | die Zerlegung ist über 𝔽_q gegeben | **trägt** | keine; die Erweiterungsbemerkung gilt sogar, wenn jedes α_t nur ein Vielfaches einer 𝔽_q-Form ist (§5) |

Die Rechnung (§6) zählt L₂ = 45 und L₃ = 316 ohne die Teilerfremdheitsaussage aus (F4). Sie bestätigt außerdem, dass jedes Paar (ℓ_{j,1}, ℓ_{j,2}) annulliert wird. Innerhalb dieser Familie kann man keine Richtung weglassen.

## 1. Lesestand, Gelesenes, Rahmen

**übernommen (Quelle: Git).** Lesestand ist `f3a158d04f70b8000c59d772ebb2c5ae2c59af1b` (Merge von #1254). Das ist der erste Commit auf der Hauptlinie von `main`, der den Auftrag enthält. Angelegt wurde der Auftrag im Zweigcommit `def638e655e02840ae9615ba1698d0d6febced5f`, zusammen mit dem Gegenstand. Beim Start dieser Lesung war `f3a158d` zugleich die Spitze von `main`.

Gelesen:

- `CLAUDE.md` und der Auftrag.
- `erkundung/chatgpt-dimension-drei-gesamtbericht.md`: Kopf, Teil I §1 (Notation), die Gleichung (II.1) mit ihrem Absatz, Teil III.3 ganz, Teil IV. Teil III.1, III.2 und III.4 habe ich gelesen, aber nicht gegengelesen, Teil II nur bis Lemma A. Alle diese Teile sind nicht Gegenstand.
- `erkundung/fable-innere-dimension-drei.md` §§0 bis 2.4 und den Anfang von §2.5.
- `erkundung/opus-gegenlesung-innere-dimension-drei.md`, ganz.
- `erkundung/n2n/chatgpt-produktvariante.md`, ganz.
- `versuche/README.md`. In `versuche/` liegt kein Ansatz zu Satz F.

Nicht gelesen: `PROTOKOLL.md`, `STATUS.md`, `LOG.md`, die anderen Dateien aus `def638e` (Lesenotiz, Literaturwache), Stapletons Arbeit und Yangs Arbeit.

Rahmen: kein Lean, kein Fremdmodell, keine Subagenten. Ein Rechenblock von unter zwei Minuten (§6). Geändert ist nur diese Datei.

Bezeichnungen wie im Gegenstand und bei Fable §2.1: n = k = 3, F = K(z₁, z₂) mit K = 𝔽_q, p = (1, z₁, z₂), X = F³, U = T ⊗ Y mit dim U = 2m, r = 6m + e, u = a(x₀) ohne Nullkoordinate, q_x = a(x)/u, T_x = diag(q_x), B = b(U), C = b(D), C₁ = b(D₁), s = dim D, h = 2m − s, l = dim P/J, g = 2h − l.

## 2. Punkt 1: (SN) über F und die Injektivität von T_x auf B

**hergeleitet. Die Gleichungen (E1) bis (E3) über F.** Die Identität AB = Σ_t α_t(A) β_t(B) C_t ist eine Identität bilinearer Abbildungen über K. Sie gilt deshalb für Matrizen mit Einträgen in jeder kommutativen K-Algebra, also auch über F. Mit pτ_j = 0, e_{i+1}ᵀτ_j = δ_ij und pe₁ = 1 folgen (E1) bis (E3) für jedes x ∈ F³, η ∈ U und y ∈ F^m. Das hat auch Opus §2 so nachgerechnet.

**hergeleitet. Die Ableitungsregel in jeder Charakteristik.** ∂_i = ∂/∂z_i ist eine K-lineare Derivation von F. Sie existiert in jeder Charakteristik, denn eine Derivation von K[z₁, z₂] setzt sich eindeutig auf den Quotientenkörper fort. Sie verschwindet auf K. Bei K = 𝔽_q folgt das auch ohne Konstruktion: Aus c^q = c folgt ∂c = q c^{q−1} ∂c = 0. Also ist ∂_i(β_t(M)) = β_t(∂_i M) für jede Matrix M über F. Mit τ_j = e_{j+1} − z_j e₁ und ∂_i τ_j = −δ_ij e₁ gilt

∂_i(b(η)) = b(∂_i η) − ḃ(π_i η), wobei ∂_i η = Σ_j τ_j ⊗ ∂_i y_j.

Das ist Fables Regel in §2.1.

**hergeleitet. (SN).** Sei a(x) ⊙ b(η) = 0 mit x ∈ F³, η ∈ U. In jeder Koordinate t ist a(x)_t = 0 oder b(η)_t = 0 in F. Im zweiten Fall ist auch ∂_i(b(η)_t) = 0. Also ist a(x) ⊙ ∂_i(b(η)) = 0, das heißt a(x) ⊙ b(∂_i η) = a(x) ⊙ ḃ(π_i η). Anwenden von W gibt links 0 nach (E1) und rechts x ⊗ π_i(η) nach (E3). Für x ≠ 0 folgt π₁(η) = π₂(η) = 0, also η = 0. Es wird durch nichts geteilt, und die Charakteristik geht nicht ein. Die Aussage gilt für jedes x ∈ F³, nicht nur für konstante x. Das ist Fables Herleitung in §2.2, Wort für Wort.

**hergeleitet. Injektivität von T_x auf B.** Für η ∈ U ist T_x b(η) = (a(x) ⊙ b(η))/u. Weil u keine Nullkoordinate hat, ist T_x b(η) = 0 genau dann, wenn a(x) ⊙ b(η) = 0. Für x ≠ 0 heißt das η = 0 nach (SN), also b(η) = 0. Damit ist T_x für jedes x ≠ 0 in F³ auf B injektiv. Gebraucht wird noch, dass u existiert. Das zeigt Opus §2: Kein α_t ist null, also ist x ↦ α_t(xp) als Form über F nicht null, weil 1, z₁, z₂ über K linear unabhängig sind, und F ist unendlich.

**hergeleitet. Die beiden Inklusionen.** Für η ∈ D und jedes x ∈ X ist a(x) ⊙ b(η) = u ⊙ b(E_η x) (Rückkehr, Opus §6). Also gilt T_x b(η) = b(E_η x) ∈ B, das heißt T_x C ⊆ B. Für η ∈ D₁ ist E_η x ∈ D, also T_x C₁ ⊆ C. Beides gilt für jedes x ∈ F³, auch für die nicht konstanten Richtungen aus (F4).

**Einordnung.** Der Satz in Teil I §2.1, (SN) bleibe bei Körpererweiterung erhalten, wird für Satz F nicht gebraucht. Die Richtungen aus (F4) liegen schon in F³, und (SN) ist direkt über F hergeleitet.

## 3. Punkte 2 und 3: Lemma 12, das Produktlemma, die Schlussarithmetik

### 3.1 dim D₁ ≥ s − g

**übernommen und nachgerechnet** (Fable §2.2, Opus §6). Bei n = 3 ist h = 2m − s. L(y₁, y₂) = F₁y₁ + F₂y₂ hat das Bild P/J, also dim ker L = 4m − l. D × D liegt in ker L. Die Abbildung D → ker L/(D × D), η ↦ [(η₂, −η₁)] mit η_i = E_η x_i, hat genau den Kern D₁. Rang–Nullität gibt

dim D₁ ≥ s − (4m − l − 2s) = s − (2h − l) = s − g.

Eingesetzt werden nur Rang–Nullität, die exakte Identität a(x₁) ⊙ b(η₂) = a(x₂) ⊙ b(η₁) und das Kürzen von u. Eine Annahme an die Charakteristik wird nirgends gebraucht.

**hergeleitet (Ergänzung).** g ≥ 0: D liegt im Kern jedes F_x, also ist rk F_i ≤ 2m − s = h und l = dim(im F₁ + im F₂) ≤ 2h (Fable §2.5). Im Gegenstand steht g ≥ 0 ohne Begründung. Für das Produktlemma braucht man es nur, damit „höchstens g Dimensionen“ sinnvoll ist. Es gilt.

Weil b auf U injektiv ist (E2), ist dim C = s und dim C₁ = dim D₁. Also ist codim_C C₁ ≤ g.

### 3.2 Das Produktlemma (F3)

**hergeleitet.** Seien x⁽¹⁾, …, x⁽ᴸ⁾ mit L ≥ 2 nicht null in F³ und T_{x⁽ᴸ⁾} ⋯ T_{x⁽¹⁾} = 0 auf F^r. Setze P₀ = id, P_i = T_{x⁽ⁱ⁾} P_{i−1}, V₀ = C und für i = 1, …, L − 2

V_i = {v ∈ V_{i−1} : P_{i−1} v ∈ C₁}.

Induktiv gilt P_{i−1}(V_{i−1}) ⊆ C. V_i ist das Urbild von C₁ unter der linearen Abbildung P_{i−1}: V_{i−1} → C, also ist codim_{V_{i−1}} V_i ≤ codim_C C₁ ≤ g. Für v ∈ V_i ist P_i v = T_{x⁽ⁱ⁾}(P_{i−1} v) ∈ T C₁ ⊆ C. Nach L − 2 Schritten ist also

dim V_{L−2} ≥ s − (L − 2)g und P_{L−2}(V_{L−2}) ⊆ C.

Injektivität: Jedes P_{i−1}v liegt in C ⊆ B, und T_{x⁽ⁱ⁾} ist auf B injektiv (§2). Also ist P_{L−2} auf V_{L−2} injektiv. Der vorletzte Faktor bildet C injektiv nach B ab (T C ⊆ B und Injektivität auf B). Der letzte Faktor ist auf B injektiv, sein Bild muss nirgends liegen. Also ist das Gesamtprodukt auf V_{L−2} injektiv. Weil es null ist, ist V_{L−2} = 0 und

s ≤ (L − 2)g.

Die Rückziehungen stehen genau vor den Multiplikationen 1 bis L − 2. Vor dem ersten Schritt liegt der Startraum schon in C, kostet also nichts zusätzlich. Die letzten zwei Faktoren kosten nichts, wie behauptet. Die Bauart ist dieselbe wie bei (16) in `erkundung/n2n/chatgpt-produktvariante.md` §2.3: C entspricht V = f_{x₀}(D), B entspricht J, g entspricht t + κ. Nirgends wird verlangt, dass ein T_x außerhalb von B injektiv ist, und die Reihenfolge der Faktoren ist gleichgültig, weil die Operatoren diagonal sind.

### 3.3 Die Schlussarithmetik

**hergeleitet. (F2).** h = (l + g)/2 ist die Definition von g. Mit l ≤ dim Q = m + e (P ⊆ 𝒦 nach (E1)) ist

s = 2m − h ≥ 2m − (m + e + g)/2 = (3m − e − g)/2.

**hergeleitet. g ≤ 4e, ohne Teil II.** Der Gegenstand schreibt „aus (II.1)“, und (II.1) steht in Teil II. Dort ist (II.1) aber nur eine Umschreibung der Bilanz. Direkt: (1′) bei n = 3 lautet 2e = h + m − σ_R + υ mit υ = Δ + η₁ + η₂ ≥ 0 (Fable §2.3, Opus Punkte 3 und 4). Punkt 5 bei Opus gibt σ_R ≤ m + l/2. Also ist

2e ≥ h + m − (m + l/2) = h − l/2, das heißt 4e ≥ 2h − l = g.

Das braucht kein Lemma aus Teil II und keine Annahme an die Charakteristik. Es ist dieselbe skalare Ungleichung, die der Gegenstand in Teil I §1 aus der Stapleton-Lesenotiz übernimmt (4e ≥ 2 rk H − rk L). Die Lesenotiz habe ich nicht gelesen. Die Aussage hier hängt nicht von ihr ab.

**Reparatur (nur Quellenangabe).** In III.3 sollte „aus (II.1)“ ersetzt werden durch „aus (1′) und σ_R ≤ m + l/2 (Fable §2.3; Opus Punkte 3 bis 5)“. Dann stimmt auch der Satz „kein Teil von II … ist Voraussetzung“ wörtlich.

**hergeleitet. Zusammensetzen.** Aus s ≤ (L − 2)g und (F2) folgt (3m − e − g)/2 ≤ (L − 2)g, also 3m ≤ e + (2L − 3)g. Wegen L ≥ 2 ist 2L − 3 > 0, und mit g ≤ 4e folgt

3m ≤ e + (8L − 12)e = (8L − 11)e.

Also ist r = 6m + e ≥ (6 + 3/(8L − 11))m. Weil r ganz ist, gilt die Aufrundung. Als Probe: Aus dim D₁ ≥ s − g und (F2) folgt dim D₁ ≥ (3m − 13e)/2. Das ist Fables Zeile am Ende von §2.4.

## 4. Punkt 4: die annullierenden Richtungen und die Zahl L_q

### 4.1 Die Form von a(x)_j

**hergeleitet.** Es ist a(x)_j = α_j(xp) = Σ_{i,c} α_j[i,c] x_i p_c = Σ_i x_i ℓ_{j,i} mit ℓ_{j,i} = Σ_c α_j[i,c] p_c. Sind alle Einträge von α_j in 𝔽_q, so liegt ℓ_{j,i} in V_q = span_{𝔽_q}(1, z₁, z₂), und |V_q| = q³. Erst hier geht ein, dass die Zerlegung über 𝔽_q gegeben ist.

### 4.2 Jede Koordinate wird annulliert

**hergeleitet.** Für (A, B) ∈ V_q² ∖ {0} ist x = (B, −A, 0) ≠ 0 in F³, und a(x)_j = Bℓ_{j,1} − Aℓ_{j,2}.

- Ist (ℓ_{j,1}, ℓ_{j,2}) ≠ (0, 0), so gibt (A, B) = (ℓ_{j,1}, ℓ_{j,2}) den Wert ℓ_{j,2}ℓ_{j,1} − ℓ_{j,1}ℓ_{j,2} = 0 in F.
- Ist (ℓ_{j,1}, ℓ_{j,2}) = (0, 0), so ist a(x)_j = 0 für jedes x mit x₃ = 0, also für jede Richtung der Familie.

Proportionale Richtungen haben dieselben Nullkoordinaten. Deshalb genügt ein Vertreter je Richtung. Weil u keine Nullkoordinate hat, ist (T_x)_{jj} = 0 genau dann, wenn a(x)_j = 0. Das Produkt der T_x über alle Richtungen ist also auf F^r null. Dass die x nicht konstant sind, stört nicht: (SN), T_x C ⊆ B und T_x C₁ ⊆ C gelten für jedes x ∈ F³ (§2).

### 4.3 Die Zählung (F4)

**hergeleitet.** Richtungen sind die Punkte [A : B] ∈ P¹(F).

- (A, B) über 𝔽_q linear abhängig, also A = λw, B = μw mit w ≠ 0 und (λ, μ) ≠ 0: Dann ist [A : B] = [λ : μ] ∈ P¹(𝔽_q). Das gibt genau q + 1 Richtungen.
- (A, B) über 𝔽_q linear unabhängig: Homogenisiert sind A, B zwei unabhängige Linearformen in P₀, P₁, P₂. [A : B] = [A′ : B′] heißt AB′ = A′B in 𝔽_q[P₀, P₁, P₂]. Dehomogenisieren bei P₀ = 1 ist auf Formen festen Grades injektiv, also ist das dieselbe Bedingung wie in F. Zwei unabhängige Linearformen sind nicht assoziiert und irreduzibel, also teilerfremd. Aus A | A′B folgt A | A′, also A′ = cA mit c ∈ 𝔽_q^× (Grad 0, Koeffizienten in 𝔽_q) und dann B′ = cB. Jede Richtung hat also genau q − 1 geordnete Paare. Das gibt (q³ − 1)(q³ − q)/(q − 1) Richtungen.
- Die beiden Sorten sind disjunkt. Im zweiten Fall ist A/B nicht in 𝔽_q ∪ {∞}, denn sonst wären A, B abhängig. Dieser Halbsatz fehlt im Gegenstand. Für die Schranke spielt er keine Rolle, denn (F3) braucht nur eine obere Schranke für die Zahl der Richtungen.

Also ist L_q = q + 1 + (q³ − 1)(q³ − q)/(q − 1). Für q = 2 ist L₂ = 3 + 42 = 45 und 8L₂ − 11 = 349. Daraus folgt 6 + 3/349 = 2097/349 ≈ 6,008596. Für q = 3 ist L₃ = 316 und 6 + 3/2517 = 6 + 1/839. Die Zahlen im Gegenstand stimmen.

**hergeleitet (Rechnung, §6).** Innerhalb der Familie x₃ = 0 kann man keine Richtung weglassen. Für jede Richtung [A : B] gibt es ein Paar (ℓ₁, ℓ₂) = (A, B), das nur von ihr annulliert wird, denn Bℓ₁ − Aℓ₂ = 0 heißt [ℓ₁ : ℓ₂] = [A : B]. Ob eine kleinere annullierende Menge außerhalb dieser Ebene existiert, habe ich nicht untersucht. Eine solche Menge würde nur die Konstante verbessern (**offen**, kein Prüfpunkt).

## 5. Punkt 5: die Voraussetzung über 𝔽_q

**hergeleitet.** R_{𝔽_q}(⟨3,3,m⟩) ist der Rang über 𝔽_q. Eine Zerlegung dieser Länge hat Koeffizienten in 𝔽_q und, weil sie minimal ist, kein α_t und kein β_t gleich null. Mehr verlangt Fables Aufbau in §2.1 nicht. Die Voraussetzung geht an genau einer Stelle ein, in §4.1: ℓ_{j,i} ∈ V_q. Alles andere (§§2, 3) ist lineare Algebra über F und gilt für jeden Grundkörper. m ≥ 1 reicht.

**hergeleitet (Präzisierung der Erweiterungsbemerkung).** Der Gegenstand sagt, (F) gelte auch über einer Erweiterung K′ ⊇ 𝔽_q, wenn alle linken Matrizen der Zerlegung aus 𝔽_q stammen. Das stimmt. F = K′(z₁, z₂), und ∂_i ist K′-linear. Zwei über 𝔽_q unabhängige Paare bleiben über K′ unabhängig. Die Teilerfremdheit gilt in K′[P₀, P₁, P₂], und aus A′ = cA mit c ∈ K′ folgt c ∈ 𝔽_q^×, weil A und A′ Koeffizienten in 𝔽_q haben. Es reicht sogar, dass jedes α_t ein K′-Vielfaches einer 𝔽_q-Form ist. Der Faktor wandert in β_t, und die Nullkoordinaten von a(x) ändern sich nicht. Eine Zerlegung mit Nulltermen kürzt man vorher. Das ist eine Bedingung an die Zerlegung, wie der Gegenstand sagt. Es ist keine Schranke für den Rang über K′.

Die Grenze ist dieselbe wie bei der ⟨n,2,m⟩-Produktvariante (§1.3 dort): Die Annullierung braucht Koeffizienten aus einem festen endlichen Vorrat. Ein Unterschied in der Bauart: Dort genügen konstante Richtungen aus einem dreidimensionalen 𝔽_q-Raum, weil a_t(u) = A_t(u) + zC′_t(u) nur zwei Koeffizienten hat. Hier hat a(x)_j drei Koeffizienten (1, z₁, z₂), und X ist dreidimensional. Konstante Richtungen reichen also nicht, und Satz F nimmt Richtungen über F. Das ist zulässig, weil (SN) und die Rückkehr für jedes x ∈ F³ gelten. Die Warnung der Produktvariante betrifft nur Richtungen einer transformierten Normalform ohne Rücktransport. Hier wird a(x) direkt aus den ursprünglichen α_t gebildet.

## 6. Rechnung

Ein Block von unter zwei Minuten. Python 3, ohne Bibliotheken. Das Skript habe ich selbst geschrieben. Es liegt nicht im Repo, weil der Auftrag nur diese eine Datei vorsieht. Das ist eine Rechnung an Beispielen und kein Beleg.

Für q = 2 und q = 3 läuft es über alle Paare (A, B) ∈ V_q² ∖ {0} mit V_q = 𝔽_q³ als Linearformen in P₀, P₁, P₂. Es fasst Paare zusammen, für die A·B′ = A′·B als quadratische Form gilt, durch direkten Vergleich aller Paare. Die Teilerfremdheitsaussage aus §4.3 benutzt es nicht. Dann prüft es für jedes (ℓ₁, ℓ₂) ∈ V_q², ob ein Vertreter Bℓ₁ − Aℓ₂ = 0 erfüllt, und zählt die Richtungen, die für irgendein (ℓ₁, ℓ₂) die einzige annullierende sind.

| q | Paare | Richtungen | Formel (F4) | jede Koordinate annulliert | unentbehrliche Richtungen | 8L_q − 11 |
|---|---|---|---|---|---|---|
| 2 | 63 | 45 | 45 | ja | 45 | 349 |
| 3 | 728 | 316 | 316 | ja | 316 | 2517 |

Ausgerechnet ist außerdem: 6 + 3/349 = 2097/349. Bei q = 2 ist ⌈2097m/349⌉ > 6m + 1 zum ersten Mal für m = 117. Das stimmt mit der Angabe im Gegenstand überein (III.3, „offen (Literatur)“), die selbst nicht Gegenstand ist.

## 7. Grenzen und Offenlegung

- Eine Lesung in einer Sitzung. Nichts hiervon ist eine Prüfung im Sinne von Abschnitt 5 des Protokolls.
- Die Eingänge aus Fable §§2.1 bis 2.4 habe ich so weit nachgerechnet, wie Satz F sie braucht: (E1) bis (E3), (SN), Rückkehr, Lemma 12, (1′) und die Schranke für σ_R. Für (1′) und die Schranke für σ_R stütze ich mich auf Opus §§3 bis 5. Die Zeilen habe ich nachgelesen, die Rechnung dort nicht wiederholt.
- Nicht gelesen oder nicht Gegenstand: die Teile II, III.1, III.2 und III.4, die Neuheit in der Literatur und der Vergleich mit bekannten Schranken über 𝔽₂. Fable §1 nennt R_{𝔽₂}(⟨3,3,m⟩) ≥ ⌈91m/16⌉ als übernommen. Die Frage, ob eine kleinere annullierende Menge die Konstante verbessert, ist ebenfalls nicht untersucht.
- An einer echten Zerlegung über 𝔽_q habe ich die Kette nicht nachgerechnet. Im Repo liegt keine nicht triviale Zerlegung von ⟨3,3,m⟩ über 𝔽₂, und für kleine m ist (F) ohnehin leer.
- Aus dem Projektgedächtnis war mir nichts eingeblendet. Ich habe nichts hineingeschrieben.
- Geändert ist nur diese Datei.

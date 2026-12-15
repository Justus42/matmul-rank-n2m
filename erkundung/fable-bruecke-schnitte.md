Außerhalb der Stufen, ungeprüft, kein Status.

# Bewegung zwischen Schnitten: eine gemeinsame Brückenfrage für ⟨4,2,m⟩ und ⟨3,3,m⟩ (Claude Code, 15.12.2026)

Auftrag: `erkundung/auftrag-fable-bruecke-schnitte.md`. Marken: **hergeleitet** (in dieser Sitzung hergeleitet, von niemandem gegengelesen), **übernommen (Quelle)**, **vermutet**, **offen**. „Rechnung“ heißt: an Beispielen modulo 2³¹ − 1 gerechnet, kein Beweis.

## 0. Kernaussagen

1. **hergeleitet.** Die drei Sprachen beschreiben dasselbe Objekt. Für eine Zerlegung von ⟨n,q,m⟩ und eine innere Matrix ω ∈ V\*⊗V sei Φ(ω): X⊗Y → K^r die Abbildung mit j-ter Zeile (L_j⊗B_j)(ω). Die Brent-Gleichungen lauten W·Φ(ω) = tr(ω)·id. Ein Schnitt ist ein Rang-eins-Nilpotent ω = p⊗v mit p(v) = 0. **Die Größe, die sich zwischen Schnitten bewegt, ist der Zeilenraum Row(ω) von Φ(ω)**, gleichwertig der Raum der Produktsyzygien ℒ(ω) = ker Φ(ω). Unser D^∨ und der erste Konduktor von Peng–Wu sind derselbe Raum, unser gemeinsamer Kern D und ihr zweiter Konduktor ebenfalls. Ihr Lemma 2 ist für H = P bei ⟨3,3,m⟩ genau die Ungleichung Δ ≤ υ. Bei ⟨4,2,m⟩ ist es eine verwandte Ungleichung, die neben (DS) steht und nicht mit ihr zusammenfällt (§2.3, §5). Peng–Wu arbeiten an einem einzigen Schnitt. Eine Aussage über den Wechsel des Schnitts enthält ihre Arbeit nicht.
2. **hergeleitet.** Beide bedingten Steigungssätze sind dieselbe Zange um die Spursyzygien 𝔏 = ⋂_ω ℒ(ω). Von unten: 𝔏 hat in X⊗Y höchstens Kodimension ρ_R + (q² − 2)·b₂, mit der Zweipunktbewegung b₂ = dim(Row(ω) + Row(ω′)) − ρ_R (Spann-Lemma (U1), §3.2). Von oben: 𝔏 ist starr, für n = q gilt dim 𝔏 ≤ ⌊m/q⌋ (U2). Für ⟨3,3,m⟩ folgt daraus eine Zweipunktfassung von Lemma B: **7m ≤ 15e − 6υ + 42·b₂** (B′). Sie braucht keinen konstanten Unterraum S₀. Als Nebenergebnis wird (M) zu 183e ≥ 7m + 90υ − 42c, mit 42 statt 90 (§3.4). Für ⟨2,2,m⟩ gibt dieselbe Rechnung r ≥ ⌈7m/2⌉ − 2b₂ (§3.5).
3. **offen.** Die Brückenaussage ist **(BR): b₂ ≤ C·e** mit einer Konstanten C, die weder von m noch vom Körper abhängt, für jede Zerlegung von ⟨4,2,m⟩ und von ⟨3,3,m⟩ der Länge 6m + e. Aus (BR) folgt r ≥ (6 + 2/(67 + 72C))·m bei ⟨4,2,m⟩ (übernommen: (ZW), `erkundung/n2n/chatgpt-moonshot-steigung-n4.md` §2) und r ≥ (6 + 7/(15 + 42C))·m bei ⟨3,3,m⟩ (hergeleitet: (B′)). **hergeleitet:** (BR) ist in jedem der beiden Formate gleichwertig zur Steigungsaussage selbst. Eine schwächere gemeinsame Aussage dieser Bauart gibt es also nicht. (BR) ist aber schwächer als die bisherigen Ziele c ≤ CΔ und δ_a ≤ C_a·e bei ⟨3,3,m⟩ und fällt bei ⟨4,2,m⟩ mit der dort fehlenden Schranke zusammen (§6).
4. **hergeleitet.** Statische Koordinaten tragen nichts zur Bewegung bei (Lemma S, §4): Jeder Ausgabetest, dessen Auswertung W^Tφ auf Produkten mit linker Matrix vom Rang eins getragen ist, liegt in Row(ω) für jeden generischen Schnitt und in S(p) für jeden generischen Punkt p. Dasselbe gilt für Row(ω) mit rechten Matrizen vom Rang eins. Also b₂ ≤ bLR und c ≤ β\*, und ℒ(ω) liegt im Spann der Ausgabefaktoren der links bewegten Produkte. Das verschärft die Wahl von S₀ in Lemma C des Gesamtberichts. **Rechnung:** Die einseitigen Größen (β, β\*, Δ, N_hi) ändern sich unter Flips bei gleicher Länge, die Zeilenraumgrößen b₂ und c₂ in denselben Läufen nicht. Eine Brücke über den Träger des Konduktors (β = 0) ist deshalb das falsche Ziel.
5. **Rechnung, kein Beweis.** In allen 44 gerechneten Lagen von Katalog-, Hopcroft–Kerr- und Pappus-Zerlegungen mit innerer Dimension 2 ist b₂ = 0. Mit angehängten Störpaaren wird b₂ positiv, in den Zielformaten war stets b₂ ≤ e/2 bei ⟨4,2,m⟩. Bei ⟨3,3,m⟩ liegt das größte Verhältnis bei b₂/e = 3/4 (Katalog, m = 6 und m = 12). Keine dieser Zerlegungen liegt im Bereich e < m/36, in dem (BR) erst etwas sagt. Die Rechnung prüft die Ungleichungen dieses Berichts an Beispielen, sie stützt (BR) nicht. Das Lokalmodell aus Moonshot-Steigung §4.3 verletzt (BR) so stark wie möglich: Die Bewegung vom Basisschnitt aus ist 3m − l bei e = o(m) (**hergeleitet**, §6.4). (BR) muss also die vierte Brent-Gleichung benutzen.

## 1. Lesestand, Gelesenes, Rahmen

**übernommen (Quelle: Git).** Lesestand ist `9933ab9c6e3185c20d0c4bf95b4490e94facb4a9` (Merge von #1258). Das ist der erste Commit auf der Hauptlinie von `main`, der den Auftrag enthält. Angelegt wurde der Auftrag im Zweigcommit `9341a1c54e868242899327ab1f3fbd806f67839c`. Offenlegung: Beim Start dieser Sitzung stand `main` noch auf `e80e5b7` (Merge von #1256) und enthielt den Auftrag nicht. Ich habe ihn zuerst vom Zweig `begleitchat-ablage-rest6-char2-bruecke` gelesen. Die Datei auf `main` ist inhaltsgleich (derselbe Blob). Vor dem Schreiben habe ich `main` neu geholt (Spitze `a6c2c66`, Merge von #1264) und die seither hinzugekommene Gegenlesung von Satz F zur Kenntnis genommen. Der Zweig dieses Berichts setzt auf `7cd294b` auf (Merge von #1265). Was zwischen `a6c2c66` und `7cd294b` hinzukam, habe ich nicht gelesen.

Gelesen:

- `CLAUDE.md`, der Auftrag, `erkundung/LANDKARTE.md`, `erkundung/werkzeugregister.md`, `versuche/README.md` und die Köpfe aller Dateien unter `versuche/` (Regel 7).
- `erkundung/n2n/chatgpt-moonshot-steigung-n4.md`, ganz. `erkundung/n2n/chatgpt-moonshot-4210.md`, ganz. `erkundung/chatgpt-dimension-drei-gesamtbericht.md`, ganz.
- `erkundung/n2n/opus-gegenlesung-ds.md` und `erkundung/n2n/opus-gegenlesung-steigung-n4.md`: nur Urteil und Präzisierungen. `erkundung/opus-gegenlesung-dimension-drei-satz-f.md`: nur Gesamturteil. `erkundung/n2n/chatgpt-produktvariante.md` habe ich nicht gelesen, sie wird hier nicht benutzt.
- `erkundung/fable-innere-dimension-drei.md`: Tabellen und §2. `erkundung/innere-dimension-drei-programme/schnitt.py`.
- Peng–Wu: Repo `zxcipo753/all-field-matmul-lower-bounds`, Commit `46e9f514059d7604095c854c0616513a5dc93d13` („Release v1.0.0“, 9.12.2026), Datei `all-field-matmul-lower-bounds.tex`, Abschnitte 1 bis 3 ganz, der Rest überflogen. Lizenz CC BY 4.0 laut Auftrag. Nichts daraus liegt im Repo. Ihr Python habe ich nicht ausgeführt.

Rahmen: kein Lean, keine Arbeit an ⟨4,2,10⟩ bei Länge 62 und an ⟨4,2,5⟩ (die Katalogdateien 2x4x5 und 2x4x10 wurden nicht geladen). Drei Rechenblöcke, zusammen etwa 13 Minuten Rechenzeit (§7). Keine Suche nach Verfahren.

## 2. Eine Sprache für alle drei

### 2.1 Die globale Form der Brent-Gleichungen

**hergeleitet (Umschreibung, keine neue Mathematik).** Sei K ein Körper, X = Kⁿ, V = K^q, Y = K^m. Eine Zerlegung von ⟨n,q,m⟩ der Länge r besteht aus linken Faktoren L_j: V\* → X\*, rechten Faktoren B_j: V → Y\* und Ausgabefaktoren C_j ∈ X⊗Y, so dass für alle p ∈ V\*, v ∈ V und jeden Ausgabetest φ ∈ (X⊗Y)\*

  Σ_j φ(C_j)·L_j(p)⊗B_j(v) = p(v)·φ.

Das ist die Schreibweise des Gesamtberichts II.2, Schritt 3. Setze W: K^r → X⊗Y, e_j ↦ C_j, und für ω = Σ_i p_i⊗v_i ∈ V\*⊗V

  Φ(ω): X⊗Y → K^r, j-te Zeile von Φ(ω) = (L_j⊗B_j)(ω) = Σ_i L_j(p_i)⊗B_j(v_i).

Dann sind die Brent-Gleichungen genau

  **W·Φ(ω) = tr(ω)·id für alle ω.** (G)

Φ ist linear in ω. Für spurfreies ω liegen die Spalten von Φ(ω) in 𝒦 = ker W, und dim 𝒦 = r − nm. Ich schreibe Row(ω) ⊂ (X⊗Y)\* für den Zeilenraum von Φ(ω), ℒ(ω) = ker Φ(ω) = Row(ω)^⊥ für die Produktsyzygien und H₀ = im W^T ⊂ K^r.

Ein **Schnitt** ist ein Rang-eins-Nilpotent ω = p⊗v, p(v) = 0. Die Schnitte bilden eine irreduzible Varietät 𝒩. Für q = 2 ist das der Kegel über einem Kegelschnitt: p ist durch v bestimmt, und in der Parametrisierung der Moonshot-Texte ist ω_z quadratisch in z. Für q = 3 ist 𝒩 der Kegel über der Fahnenvarietät {(p,v): p(v) = 0}. „Generisch“ heißt: auf einer dichten offenen Teilmenge, nach Erweiterung von K zu einem unendlichen Körper. Ränge und die Zerlegungseigenschaft bleiben unter Körpererweiterung erhalten.

Generische Größen: ρ_R = dim Row(ω), λ = (r − nm) − ρ_R ≥ 0, und für zwei unabhängige generische Schnitte

  **b₂ = dim(Row(ω) + Row(ω′)) − ρ_R = rk(Φ(ω′)|_{ℒ(ω)}).**

Die zweite Gleichheit ist Rang-Nullität für die gestapelte Matrix.

### 2.2 Der Punktschnitt

Für p ∈ V\* \ 0 sei T = p^⊥ ⊂ V, dim T = q − 1. Die Zeilen des Punktschnitts sind L_j(p)⊗B_j|_T. Ihr Spann ist R(p) ⊂ (X⊗Y)\*⊗T\*, S(p) = {φ : φ⊗T\* ⊂ R(p)}, σ_R = dim S(p), t = dim R(p) − (q−1)σ_R. Kontraktion mit v ∈ T bildet R(p) auf Row(p⊗v) ab, und ihr Kern enthält S(p)⊗v^⊥. Also

  S(p) ⊂ Row(p⊗v) und **ρ_R ≤ σ_R + t.** (2.1)

Für q = 2 ist T eine Gerade, S(p) = Row(ω), σ_R = ρ_R und t = 0.

Zwei Größen der Bewegung von S: c = σ_R − dim ⋂_p S(p) (über alle generischen Punkte, wie c in Lemma B mit dem größten zulässigen S₀) und die Zweipunktfassung c₂ = σ_R − dim(S(p) ∩ S(p′)). Es gilt c₂ ≤ c und, weil S(p) ∩ S(p′) in Row(ω) ∩ Row(ω′) liegt,

  **b₂ ≤ (ρ_R − σ_R) + c₂ ≤ t + c₂ ≤ t + c.** (2.2)

### 2.3 Wörterbuch

**hergeleitet (Abgleich der Definitionen).** P–W = Peng–Wu, Abschnitt 2 ihres Textes. Dort heißen die Formate P, Q, S mit Dimensionen p, q, s. Ihr P ist unser X, ihr Q unser V, ihr S unser Y. Ihr η ist unser Punkt p, ihr F unser T.

| Objekt | global (dieser Bericht) | ⟨4,2,m⟩: Moonshot-Texte | ⟨3,3,m⟩: Gesamtbericht | Peng–Wu |
|---|---|---|---|---|
| Zeilen des Schnitts | Φ(p⊗v) | Ψ_z, nach Normierung M | M: X⊗U → F^r | Koordinatenformen von M·BF |
| Produktsyzygien | ℒ(ω) = ker Φ(ω) | ℒ_z = ker Ψ_z | ker M = R^⊥ | (ohne Namen) |
| Zeilenraum | Row(ω), dim ρ_R | H^∨ = row(MŴ) ≅ R, dim m + l | R(p), dim 2m + l; S(p), dim σ_R | Raum Y im Beweis von Lemma 3 |
| Ausgabetests in K^r | H₀ = im W^T | (𝒦)^⊥ | H₀ | N = γ(Hom(P,S)) |
| linke Auswertungen | a(p⊗X), normiert q_x = a_x/u | A = ⟨q_x⟩ | A | M = m(H), H ⊂ P |
| rechte Auswertungen | b(T⊗Y) | ℬ = b(Y) | J = u·b(U) | BF = β(Hom(S,F)) |
| erster Konduktor | {f ∈ H₀ : q_x f ∈ H₀ für alle x} | D^∨ = (A𝒦)^⊥ | L (II.1), dim d = σ_R − Δ | D = (N : M), H = P |
| zweiter Konduktor | gemeinsamer Kern | b(D), dim s | b(D), dim s | Z = (BF : M), dim z |
| Dualinklusion | A·D^∨ ⊂ W^T(S(p)) | (N): D^∨ ⊂ AD^∨ ⊂ H^∨ | (N), (II.2) | E = MD ⊂ N, a = dim T |
| Bilanz | Δ ≤ υ | (DS), (SB): Δ ≤ 3e + l − h, h der Koszul-Rang | 2e = h + m − σ_R + υ, h = 2m − s | Lemma 2: d + z ≥ h(n + b) − (h − 1)r |
| Rückkehr | — | E_x auf D | F_x, E_i | C_y(v), B_t(v), „joint symmetrizer“ |
| statische Klasse | I_lo (linke Matrix vom Rang 1) | statische Zeile, §4.1 | Rang-eins-Koordinaten, Klassen I_g | „Column rulings“, Lemma 5; I_G ⊂ A_G |
| Wechsel des Schnitts | b₂, c₂, c, 𝔏 | b_mov, ℒ_\*, D_\*, (ZS), (ZW) | S₀, c, Lemma B, (M) | kommt nicht vor |

Zur Zeile „Bilanz“, **hergeleitet:** Mit H = P ist bei Peng–Wu h = n, n_PW = nm, b = (q−1)m, d = dim des ersten Konduktors und z = s.

- ⟨3,3,m⟩: Lemma 2 lautet d + s ≥ 3m − 2e. Aus der Bilanz 2e = h + m − σ_R + υ mit h = 2m − s und d = σ_R − Δ folgt d + s = 3m − 2e + (υ − Δ). Lemma 2 ist dort also gleichwertig zu Δ ≤ υ.
- ⟨4,2,m⟩: Lemma 2 lautet d + s ≥ 2m − 3e. Mit d = dim D^∨ = m + l − Δ heißt das **Δ ≤ 3e + l − (m − s)**. (DS) sagt Δ ≤ υ = 3e + l − h, wobei h in den Moonshot-Texten der Rang der Koszul-Abbildung H ist und nicht m − s. Die beiden Ungleichungen sind verschieden. Zusammen: Δ ≤ 3e + l − max(h, m − s). Mit der exakten Formel Δ = 3e + l − h − η₁ − η₂ aus (SB) sagt Lemma 2 genau **h + η₁ + η₂ ≥ m − s**. Elementar sehe ich nur h ≥ 2ρ und m − s ≤ 3ρ, also h ≥ 2(m − s)/3. Ob h + η₁ + η₂ ≥ m − s im Projekt schon anderswo folgt, habe ich nicht geklärt (**offen**). Wenn nicht, ist es eine weitere notwendige Bedingung an Profile mit ρ < (m − s)/2.

Das Programm prüft Lemma 2 in allen Lagen mit n ≥ 3 (§7). Für n = 2 gilt es nicht, in Übereinstimmung mit der Voraussetzung h ≥ 3 bei Peng–Wu.

Zur letzten Zeile: Peng–Wu halten η fest. Ihre „zwei gekoppelten Konduktoren“ koppeln die linke und die rechte Seite an einem Schnitt über M·BF ⊥ N, das ist die erste Gleichung von (B4). Ihre zusätzliche Stärke liegt in exakten Fallunterscheidungen für kleine Formate (Symmetrisierer, Büschel binärer Formen), nicht in einer Aussage, die mit m wächst. Was bei ihnen allgemeiner ist als bei uns, steht in §5.

## 3. Was sich bewegt, und die Zange

### 3.1 Spursyzygien

**hergeleitet.** Sei sl(V) ⊂ V\*⊗V der Raum der spurfreien ω und

  𝔏 = ⋂_{ω ∈ sl(V)} ker Φ(ω) ⊂ X⊗Y.

Für q = 2 ist das ℒ_\* aus Moonshot-Steigung §2.1. Fasse ζ ∈ X⊗Y als Bilinearform auf X\*×Y\* auf. Dann gilt:

  ζ ∈ 𝔏 ⟺ für jedes j gibt es z_j(ζ) ∈ K mit ζ(L_j(p), B_j(v)) = z_j(ζ)·p(v) für alle p, v. (3.1)

Denn ω ↦ ⟨(L_j⊗B_j)(ω), ζ⟩ ist eine Linearform auf V\*⊗V, die auf sl(V) verschwindet, also ein Vielfaches der Spur. Für p(v) = 1 ist z(ζ) = Φ(p⊗v)ζ, und nach (G) gilt W·z(ζ) = ζ. Die Abbildung z: 𝔏 → K^r ist also linear und injektiv.

Ist z_j(ζ) ≠ 0, dann sind L_j und B_j injektiv: Zu p ≠ 0 im Kern von L_j wähle v mit p(v) = 1, dann wäre z_j(ζ) = 0, ebenso für B_j. Mit I_qq = {j : rk L_j = rk B_j = q} gilt daher

  **dim 𝔏 ≤ |I_qq|.** (3.2)

Beispiel: Strassens Zerlegung von ⟨2,2,2⟩ hat 𝔏 = ⟨x₁⊗y₁ + x₂⊗y₂⟩, getragen vom einen Produkt mit zwei Faktoren vom Rang 2.

### 3.2 Das Spann-Lemma (U1)

**hergeleitet.** Für jede Zerlegung von ⟨n,q,m⟩, q ≥ 2, über jedem Körper:

  **nm − dim 𝔏 ≤ ρ_R + (q² − 2)·b₂.** (U1)

Beweis. Die Rang-eins-Nilpotenten spannen sl(V) in jeder Charakteristik: die E_ij mit i ≠ j sind solche, und (e_i\* + e_j\*)⊗(e_i − e_j) liefert E_ii − E_jj modulo dieser. Spannen ist eine offene Bedingung, also gibt es q² − 1 generische Schnitte ω₁, …, ω_{q²−1}, die sl(V) spannen, je generischen Rang ρ_R haben und für die jedes Paar (ω₁, ω_i) den generischen Wert b₂ hat. Weil Φ linear ist, gilt 𝔏 = ⋂_i ker Φ(ω_i), also nm − dim 𝔏 = dim Σ_i Row(ω_i). Jeder weitere Summand vergrößert Row(ω₁) um höchstens dim(Row(ω₁) + Row(ω_i)) − ρ_R = b₂. ∎

Für q = 2 ist das Ungleichung (20) der Moonshot-Steigung (drei Schnitte, Vandermonde). Für q = 3 ist es Schritt 2 von Lemma B, ohne den Quotienten nach S₀ und mit acht generischen statt vier besonderen Schnitten.

Wegen ρ_R ≤ r − nm folgt aus (U1) und (3.2) für jedes Format

  r ≥ 2nm − |I_qq| − (q² − 2)·b₂, bei ⟨4,2,m⟩ also **2m ≤ e + |I_qq| + 2b₂.** (3.3)

In den Katalogzerlegungen von ⟨4,2,m⟩ (m = 4, 7, 8, 9) gilt hier Gleichheit mit b₂ = 0 (§7).

### 3.3 Starrheit für n = q (U2)

**hergeleitet (Schritte 3 und 4 von Lemma B, in der Sprache von §3.1 nachgerechnet).** Für n = q gilt

  **dim 𝔏 ≤ ⌊m/q⌋.** (U2)

Beweis. Sei k = dim 𝔏. Weil z injektiv ist, gibt es Koordinaten j₁, …, j_k und eine Basis ζ₁, …, ζ_k von 𝔏 mit z_{j_a}(ζ_i) = δ_{ai}. Die L_{j_a} sind injektiv, wegen n = q also bijektiv, und die B_{j_a} sind injektiv. Angenommen Σ_a B_{j_a}(v_a) = 0. Für jedes ξ ∈ X\* und jedes i ist nach (3.1)

  0 = ζ_i(ξ, Σ_a B_{j_a}(v_a)) = Σ_a z_{j_a}(ζ_i)·⟨L_{j_a}^{−1}ξ, v_a⟩ = ⟨L_{j_i}^{−1}ξ, v_i⟩,

also v_i = 0. Die Bilder der B_{j_a} bilden eine direkte Summe in Y\*, somit qk ≤ m. ∎

Für n > q trägt dieser Schluss nicht, weil ζ_i(ξ, ·) für ξ außerhalb des Bildes von L_{j_a} nicht kontrolliert ist. Mein Versuch, auf diesem Weg dim 𝔏 ≤ nm/q² zu erhalten, ist gescheitert (§8). Bei ⟨4,2,m⟩ leistet etwas anderes den Dienst von (U2): das Lemma D_{\*,1} = 0 aus Moonshot-Steigung §2.2, zusammen mit (BUD) (**übernommen**, gegengelesen durch Opus). D_\* besteht aus den y ∈ D, deren drei Rückkehrsyzygien x_i⊗y − x₀⊗E_{x_i}y in 𝔏 liegen.

### 3.4 Zweipunktfassung von Lemma B für ⟨3,3,m⟩

**hergeleitet.** Für jede echte Zerlegung von ⟨3,3,m⟩ der Länge 6m + e gilt

  3m − ⌊m/3⌋ ≤ ρ_R + 7b₂ ≤ σ_R + t + 7b₂, (3.4)

  **7m ≤ 15e − 6υ + 42·b₂.** (B′)

Herleitung. (U1) und (U2) mit n = q = 3 geben die erste Ungleichung, (2.1) die zweite. Mit σ_R = m + (l − t)/2 wird daraus 10m ≤ 3l + 3t + 42b₂. Einsetzen von l ≤ m + e und t ≤ 4e − 2υ (**übernommen**: (II.1) des Gesamtberichts) gibt (B′). ∎

Folgerungen, **hergeleitet:**

- Aus b₂ ≤ C·e folgt r ≥ (6 + 7/(15 + 42C))·m.
- Mit (2.2), b₂ ≤ t + c, wird (3.4) zu 3m − ⌊m/3⌋ ≤ σ_R + 8t + 7c. Lemma B gibt an derselben Stelle σ_R + 8t + 15c. Also 10m ≤ 3l + 45t + 42c und

  **183e ≥ 7m + 90υ − 42c.** (M′)

  Das ist (M) mit 42 statt 90 vor c. Bei c ≤ CΔ und Δ ≤ υ ≤ 2e gilt damit die Steigung 6 + 7/183 schon für C ≤ 15/7, und für größeres C die Steigung 6 + 7/(3 + 84C).
- In (M′) darf c durch die Zweipunktgröße c₂ ersetzt werden. Ein vom Schnitt unabhängiger Unterraum S₀ wird für die Steigung nicht gebraucht. Es genügt, dass sich S(p) zwischen **zwei** generischen Punkten wenig ändert.

Die Zahlenprobe an allen gerechneten Lagen mit n = q = 3 steht in §7. Prüfbitten in §9.

### 3.5 Kalibrierung an ⟨2,2,m⟩

**hergeleitet.** Für n = q = 2 geben (U1), (U2) und ρ_R ≤ r − 2m

  r ≥ 4m − ⌊m/2⌋ − 2b₂ = ⌈7m/2⌉ − 2b₂.

**übernommen (aus dem Gedächtnis, nicht nachgeschlagen: Hopcroft–Kerr 1971, Alekseyev 1985).** Der Rang von ⟨2,2,m⟩ ist ⌈7m/2⌉. **Rechnung:** In den Katalogzerlegungen von ⟨2,2,m⟩, m = 2 bis 6, ist b₂ = 0, dim 𝔏 = ⌊m/2⌋ und r = ⌈7m/2⌉. Die Zange schließt dort also scharf. Das Format ist der kleinste Ort, an dem man eine Schranke für b₂ direkt zu beweisen versuchen kann, siehe Stufe 0 des Auftragsentwurfs.

### 3.6 Einordnung von (ZW)

**übernommen (Moonshot-Steigung §2, gegengelesen durch Opus).** 2m ≤ 67e + 72·b_mov mit b_mov = b₂. Der Beweis hat genau die Form der Zange: (20) ist (U1) für q = 2, daraus c_n4 = s − dim D_\* ≤ 6b₂, und die Starrheit D_{\*,1} = 0 gibt s ≤ 3(τ + κ) + 4c_n4. Für n ≥ 5 steht dieselbe Rechnung dort als (23).

## 4. Statische Koordinaten

### 4.1 Lemma S

Sei I_lo^L = {j : rk L_j ≤ 1} (links statisch), I_hi^L das Komplement (links bewegt), N_hi = |I_hi^L|, entsprechend I_lo^R, I_hi^R mit den B_j. Setze

  𝔑^L = {φ ∈ (X⊗Y)\* : φ(C_j) = 0 für alle j ∈ I_hi^L}, 𝔑^R entsprechend.

Das sind die Ausgabetests, deren Auswertung W^Tφ auf statischen Koordinaten getragen ist. Beide Räume sind über dem Konstantenkörper definiert und hängen von keinem Schnitt ab.

**hergeleitet. Lemma S.** Für jede Zerlegung von ⟨n,q,m⟩, q ≥ 2, und jeden generischen Schnitt ω = p⊗v gilt

  (a) 𝔑^L + 𝔑^R ⊂ Row(ω), gleichwertig ℒ(ω) ⊂ W(K^{I_hi^L}) ∩ W(K^{I_hi^R});

  (b) 𝔑^L ⊂ S(p) für jeden generischen Punkt p.

Beweis. Für j ∈ I_lo^L schreibe L_j(p) = p(v_j)·ξ_j. (a), links: Sei ζ ∈ ℒ(p⊗v) und p′ mit p′(v) = 1. Setze κ = Φ(p′⊗v)ζ, dann Wκ = ζ nach (G). Für j ∈ I_lo^L ist 0 = (Φ(p⊗v)ζ)_j = p(v_j)·⟨ξ_j⊗B_j(v), ζ⟩. Für generisches p ist p(v_j) ≠ 0, falls L_j ≠ 0, also κ_j = p′(v_j)·⟨ξ_j⊗B_j(v), ζ⟩ = 0. Somit ζ ∈ W(K^{I_hi^L}). Dualisieren gibt 𝔑^L ⊂ Row(ω). Rechts genauso mit B_j(v) = v_j\*(v)·η_j, κ = Φ(p⊗v″)ζ und p(v″) = 1. (b): Für φ ∈ 𝔑^L ist die Zerlegungsgleichung, als Identität in v gelesen, Σ_j φ(C_j)·p′(v_j)·ξ_j⊗B_j = φ⊗p′ für jedes p′. Einschränken auf T = p^⊥ und Teilen der Summanden durch p(v_j) schreibt φ⊗p′|_T als Kombination der Zeilen p(v_j)ξ_j⊗B_j|_T des Punktschnitts. Weil p′|_T ganz T\* durchläuft, ist φ⊗T\* ⊂ R(p). ∎

Der Kern des Arguments steht für υ = 0 schon in Moonshot-4210 §4.3 („für ζ ∈ ℒ ist C_zζ auf allen statischen Koordinaten null“). Neu ist, dass er ohne jede Voraussetzung an υ, Δ oder Stabilität gilt, in jeder inneren Dimension, und dass er ganz H₀ ∩ K^{I_lo} erfasst und nicht nur den Anteil des Konduktors.

### 4.2 Folgerungen

**hergeleitet.** Setze β\* = σ_R − dim 𝔑^L und bLR = ρ_R − dim(𝔑^L + 𝔑^R). Sei d die Dimension des Konduktors L aus II.1 und β = d − dim(L ∩ K^{I_lo^L}) sein bewegter Anteil. Dann

  b₂ ≤ bLR, c₂ ≤ c ≤ β\* ≤ Δ + β, nm − ρ_R ≤ N_hi. (4.1)

Die vorletzte Ungleichung gilt, weil W^T(𝔑^L) = H₀ ∩ K^{I_lo} den Raum L ∩ K^{I_lo} enthält. Die letzte gilt wegen dim ℒ(ω) ≤ dim W(K^{I_hi^L}). Mit ρ_R ≤ r − nm folgt N_hi ≥ 2nm − r, bei ⟨4,2,m⟩ also: mindestens 2m − e Produkte haben eine linke Matrix vom Rang 2, und ebenso viele eine rechte.

- Verhältnis zu Lemma C: Dort ist S₀ = (W^T)^{−1}(L_lo) mit L_lo = L ∩ F^{I_lo}. Nach Lemma S darf man das größere S₀ = 𝔑^L nehmen. Ein Vektor von H₀, der auf mehreren statischen Klassen getragen ist, liegt im Allgemeinen nicht in L, aber stets in W^T(S(p)).
- Ist β = 0, also der Konduktor auf statischen Koordinaten getragen, dann c ≤ Δ. Bei ⟨3,3,m⟩ gibt (M′) dann 183e ≥ 7m ohne weitere Annahme. Bei ⟨4,2,m⟩ ist b₂ = c₂ ≤ Δ ≤ 3e, und (ZW) gibt 2m ≤ 283e, die Konstante von (STAB).
- **übernommen (Moonshot-Steigung §3.2, hier nur an Beispielen bestätigt):** β ≤ ν, mit ν = N_hi minus dem Rang der Minorentensoren der bewegten Produkte.

### 4.3 Warum der Träger des Konduktors nicht die Brücke ist

**Rechnung.** In allen Katalog-, Hopcroft–Kerr- und Pappus-Lagen ist β = 0 und ν = 0. Unter Flips bei gleicher Länge bleibt das nicht so: Aus der Hopcroft–Kerr-Zerlegung in der Lage ⟨8,2,3⟩ entstehen Zerlegungen derselben Länge 40 mit β bis 3, ν bis 5, Δ bis 9 und β\* bis 7 (nicht alle zugleich), aus dem Katalogverfahren in der Lage ⟨7,2,4⟩ solche mit β = 2 und Δ = 3. In denselben Läufen bleiben ρ_R, b₂ = 0 und dim 𝔏 unverändert. **hergeleitet:** Ein Flip, dessen gemeinsamer Faktor ein Eingabefaktor ist, lässt Row(ω) für jedes ω unverändert, also auch ρ_R, b₂, 𝔏 und für q = 2 auch c₂ und c. Er ersetzt zwei Zeilen L(p)⊗B_i(v), L(p)⊗B_j(v) durch zwei Kombinationen derselben. Ein Flip mit gemeinsamem Ausgabefaktor kann Row(ω) ändern. Die Zeilenraumgrößen sind also unter mehr Umformungen stabil als die Größen, die über einzelne Koordinaten definiert sind.

Dazu passt die Diagonalraumwarnung des Gesamtberichts III.1: Kleine Ein-Schritt-Kodimension erzwingt keinen einzigen Vektor, der auf wenigen Koordinaten getragen ist. Eine Brücke der Form „β\* ≤ C·e“ oder „bLR ≤ C·e“ müsste genau das liefern. In den gerechneten Zuständen der Zielformate war bLR ≤ 9e/4 (§7). Ich halte diese Formen trotzdem für das falsche Ziel und formuliere die Brücke mit b₂.

## 5. Was Peng–Wu darüber hinaus enthalten

**übernommen (Peng–Wu, Abschnitte 2 und 3), mit eigenem Abgleich.**

- **Lemma 2 bei ⟨4,2,m⟩.** Siehe §2.3: Es gibt Δ ≤ 3e + l − (m − s), gleichwertig h + η₁ + η₂ ≥ m − s, neben (DS). Ob das für die Profilfilter etwas Neues sagt, ist **offen**. Ich habe es nicht auf ⟨4,2,10⟩ bei Länge 62 angewandt, das liegt außerhalb dieses Auftrags.
- **Teilräume H ⊊ P.** Ihre Konduktoren sind für jeden Unterraum H der linken Zeilen definiert, mit Lemma 2 für jedes h ≥ 3. Bei ⟨4,2,m⟩ und h = 3 lautet es d₃ + z₃ ≥ 3m − 2e für die größeren Konduktoren zu drei von vier Zeilen. Diese Fassung ist im Projekt meines Wissens nicht benutzt. Nicht untersucht (**offen**).
- **Lemma 3 („physical“):** nm + (q−1)·dim(A·D^∨) ≤ r. Bei uns folgt dasselbe aus A·D^∨ ⊂ H^∨ beziehungsweise A·L ⊂ S_H und den bekannten Dimensionen. Keine neue Information.
- **Lemma 4 („quad“):** p·ρ ≤ dim(N·Z) ≤ r − dim M². Das verbindet den zweiten Konduktor mit dem Wachstum von A². Ein Gegenstück wäre (KW). Nicht abgeglichen (**offen**).
- **„Joint symmetrizer“:** C_y(u)B_t(v) = C_y(v)B_t(u) für y ∈ D, t ∈ Z. Das ist die Kommutativität der Koordinatenprodukte auf dem Produkt der beiden Konduktoren. Bei uns steckt sie in den Koszul-Rechnungen zu (KW) und in f_iG_j = f_jG_i.
- **Lemma 1 („support“) und „Column rulings“:** Ein Test, dessen Auswertung auf G getragen ist, hat linken Träger in I_G. Das ist das Klassenlemma aus Moonshot-4210 §4.1 für beliebige Koordinatenmengen. Zusammen mit Lemma S heißt es: Die Tests in 𝔑^L sind die, die Peng–Wu über Substitution zählen.

Keine dieser Aussagen vergleicht zwei Schnitte. Für die Brückenfrage liefert Peng–Wu das Wörterbuch und die Bestätigung, dass die Ein-Schnitt-Bilanz in ihrer und in unserer Sprache dieselbe ist, aber keinen Kandidaten für die Brücke.

## 6. Die Brückenaussage

### 6.1 Formulierung

**offen. (BR).** Es gibt eine Konstante C mit folgender Eigenschaft. Für jeden Körper K, jedes m ≥ 1, (n,q) ∈ {(4,2), (3,3)} und jede Zerlegung von ⟨n,q,m⟩ über K der Länge r = 6m + e ohne Nullfaktor gilt für zwei unabhängige generische Rang-eins-Nilpotente ω, ω′ ∈ V\*⊗V

  **rk(Φ(ω′)|_{ker Φ(ω)}) ≤ C·e.**

Alle Ränge sind über einer unendlichen Erweiterung von K gemeint. In Koordinaten: Sind u_j (n×q), v_j (q×m) die Faktormatrizen, dann ist die j-te Zeile von Φ(Ω) die n×m-Matrix u_j·Ω·v_j, und b₂ ist der Rang der gestapelten r×nm-Matrizen zu Ω und Ω′ minus dem Rang der einen. So rechnet `bewegung.py`.

### 6.2 Was aus (BR) folgt

- ⟨4,2,m⟩: r ≥ (6 + 2/(67 + 72C))·m. **übernommen** aus (ZW).
- ⟨3,3,m⟩: r ≥ (6 + 7/(15 + 42C))·m. **hergeleitet** aus (B′), ungeprüft.
- **Rechnung:** Nach den gerechneten Zuständen ist C ≥ 1/2 bei ⟨4,2,m⟩ und C ≥ 3/4 bei ⟨3,3,m⟩ nötig. Hielte (BR) mit genau diesen Werten, wären die Steigungen 6 + 2/103 und 6 + 14/93.

### 6.3 Gleichwertigkeit, und was daraus für die Leitfrage folgt

**hergeleitet.** Für jedes der beiden Formate ist (BR) gleichwertig zur Existenz eines ε > 0 mit r ≥ (6 + ε)m für alle Zerlegungen über allen Körpern. Die eine Richtung ist §6.2. Umgekehrt ist stets b₂ ≤ min(ρ_R, nm − ρ_R) ≤ nm/2, und aus e ≥ εm folgt b₂ ≤ (n/(2ε))·e.

Die Antwort auf die Leitfrage ist damit zweiteilig.

- Es gibt eine gemeinsame Aussage, nämlich (BR), und sie hat in beiden Formaten denselben Wortlaut und denselben Mechanismus (Spann-Lemma plus Starrheit von 𝔏).
- Es gibt keine gemeinsame Aussage dieser Bauart, die schwächer wäre als das Ziel. Wer (BR) in einem Format beweist, hat dort die Steigung bewiesen. (BR) ist eine Lokalisierung, kein Zwischenlemma.

Der Gewinn gegenüber dem Stand vor diesem Bericht liegt bei ⟨3,3,m⟩:

- (BR) folgt aus c ≤ CΔ, denn b₂ ≤ t + c ≤ 4e + 2Ce. Die Umkehrung gilt im Allgemeinen nicht: c zählt, was allen Punkten gemeinsam ist, b₂ nur, was zwei Punkten gemeinsam ist. **Rechnung:** In Zuständen mit Störpaaren kommt c = 9 bei c₂ = b₂ = 2 vor (⟨4,2,7⟩, Länge 57).
- Aus δ_a ≤ C_a·e folgt über (P2) die Fassung b₂ ≤ C′e + r/(a+1), die für a + 1 > 36 ebenfalls eine Steigung gibt. Den Umweg über Gradräume und minimale Indizes braucht man für (BR) nicht.
- Die Diagonalraumwarnung trifft Argumente, die aus kleiner Ein-Schritt-Kodimension einen großen konstanten Unterraum folgern. (BR) verlangt keinen konstanten Unterraum. Ob b₂ klein ist, sagt die Warnung nicht.

Bei ⟨4,2,m⟩ ist (BR) wörtlich die Schranke, die Moonshot-Steigung am Abbruchpunkt von Ansatz 1 als fehlend nennt.

### 6.4 Was die beiden Lokalmodelle zeigen

**hergeleitet (kurze Rechnung im Modell von Moonshot-Steigung §4.3, Gegenlesung erbeten).** Das Modell hat Büschel a_z = q_x + z·c_x, b_z = b(y) + z·d_y und konstantes Ŵ. Für ζ = Σ_i x_i⊗y_i im Kern des Schnitts z = 0, also Σ_i q_{x_i}y_i = 0, verschwindet wegen (27) der Koeffizient von z, und der Koeffizient von z² ist

  Σ_i c_{x_i}d_{y_i} = (U − S₀)·Σ_i y_i·𝒟q_{x_i} + Σ_i 𝒟q_{x_i}·𝒟y_i.

In der Basis e₀, …, e₃ ist Σ_i y_i𝒟q_{e_i} = S₁y₁ + S₂y₂ + S₃y₃, und (y₁,y₂,y₃) bestimmt ζ. Die Abbildung ζ ↦ Σ c d ist also als Abbildung in den Polynomring injektiv. Verlangt man von den Auswertungspunkten zusätzlich Injektivität auf dem Bild (Dimension 3m − l ≤ r, eine weitere offene Bedingung), dann ist im Modell

  rk(Ψ_z|_{ker Ψ₀}) = dim ker Ψ₀ = 3m − l bei e = 2l = O(m^{2/3}).

Das Modell erfüllt alle Ein-Schnitt-Bedingungen einschließlich (N), (DS), (SB) und verletzt (BR) so stark wie möglich. Zugleich liegt das Bild Ψ_z(ker Ψ₀) dort nicht in ker Ŵ, das ist (29). In einer echten Zerlegung liegt Φ(ω′)(ℒ(ω)) dagegen in 𝒦. Jeder Beweis von (BR) muss also die Brent-Gleichung am zweiten Schnitt benutzen, in der Sprache der Moonshot-Texte die vierte Gleichung.

Zur Diagonalraumwarnung siehe §4.3 und §6.3: Sie verbietet den Weg über statisch getragene Vektoren, nicht (BR).

## 7. Rechnungen

Programme und Rohausgaben: `erkundung/bruecke-programme/` (siehe `LIESMICH.md` dort). Alle Ränge modulo p = 2³¹ − 1 an Zufallspunkten, zwei Keime, die übereinstimmen müssen. Jede Zerlegung wird vorher gegen alle Brent-Gleichungen modulo p geprüft.

| Block | Inhalt | Zustände | Rechenzeit |
|---|---|---|---|
| 1 | `bewegung.py` auf 29 Katalogdateien, s001, drei Hopcroft–Kerr- und drei Pappus-Zerlegungen, jede Lage mit innerer Dimension 2 oder 3 | 82 | 19 s |
| 2 | `flipwalk.py`, 14 Startlagen, je 2 Läufe mit 300 Flips | 168 | 23 s |
| 3 | `flipwalk.py --junk K`, 7 Startlagen, K = 1, 2, 3, 4, 6, je 3 Läufe mit 200 Flips | 315 | 53 s |

Dazu kommt ein abgebrochener erster Durchgang von Block 3 (etwa 10 Minuten): Ein Flip hatte einen Nullfaktor erzeugt, und die Normierung lief in eine Endlosschleife. Das Programm überspringt solche Flips jetzt. Zwei Katalogdateien (2x3x5, 2x4x6) haben symbolische Einträge und wurden übersprungen.

**Geprüft wird in jedem Zustand** (alle 565 Zustände bestehen): Δ ≥ 0; (U1); (U2) bei n = q; c₂ ≤ c ≤ β\* ≤ Δ + β; β ≤ ν; b₂ ≤ (ρ_R − σ_R) + c₂; b₂ ≤ cR ≤ bLR, wobei cR = ρ_R − dim ⋂_ω Row(ω); Peng–Wu Lemma 2 bei n ≥ 3; kein minimaler Index 0 bei q = 2.

**Befund 1, Zielformate im Katalog.**

| Zerlegung | m | r | e | ρ_R | b₂ | dim 𝔏 | σ_R | t | c | Δ | N_hi | bLR | s |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ⟨4,2,4⟩ Katalog | 4 | 26 | 2 | 10 | 0 | 6 | 10 | 0 | 0 | 0 | 6 | 0 | 1 |
| ⟨4,2,4⟩ s001 | 4 | 26 | 2 | 10 | 0 | 6 | 10 | 0 | 0 | 1 | 6 | 0 | 0 |
| ⟨4,2,7⟩ | 7 | 45 | 3 | 17 | 0 | 11 | 17 | 0 | 0 | 0 | 11 | 0 | 1 |
| ⟨4,2,8⟩ | 8 | 51 | 3 | 19 | 0 | 13 | 19 | 0 | 0 | 0 | 13 | 0 | 1 |
| ⟨4,2,9⟩ | 9 | 58 | 4 | 22 | 0 | 14 | 22 | 0 | 0 | 0 | 14 | 0 | 1 |
| ⟨3,3,3⟩ | 3 | 23 | 5 | 9 | 0 | 0 | 3 | 8 | 0 | 0 | 6 | 4 | 0 |
| ⟨3,3,4⟩ | 4 | 29 | 5 | 12 | 0 | 0 | 4 | 9 | 0 | 0 | 8 | 8 | 1 |
| ⟨3,3,5⟩ | 5 | 36 | 6 | 14 | 1 | 0 | 7 | 7 | 0 | 0 | 9 | 7 | 0 |
| ⟨3,3,6⟩ | 6 | 40 | 4 | 15 | 3 | 0 | 6 | 10 | 0 | 0 | 16 | 9 | 4 |
| ⟨3,3,7⟩ | 7 | 49 | 7 | 18 | 3 | 0 | 9 | 10 | 0 | 0 | 16 | 9 | 4 |
| ⟨3,3,8⟩ | 8 | 55 | 7 | 21 | 3 | 0 | 6 | 19 | 0 | 0 | 25 | 12 | 4 |
| ⟨3,3,9⟩ | 9 | 63 | 9 | 24 | 3 | 0 | 9 | 18 | 0 | 0 | 22 | 13 | 4 |
| ⟨3,3,12⟩ | 12 | 80 | 8 | 30 | 6 | 0 | 12 | 20 | 0 | 0 | 32 | 18 | 8 |

Bei ⟨4,2,m⟩ ist in jeder Zeile ρ_R = r − 4m, dim 𝔏 = 2m − e = N_hi und Row(ω) hängt nicht vom Schnitt ab. Bei ⟨3,3,m⟩ bewegt sich Row(ω) (b₂ > 0 ab m = 5), während S(p) konstant ist (c = 0). Das zweite ist die Vorhersage von Lemma A, weil überall Δ = 0 ist. Probe von (3.4) bei m = 6: 18 − 0 ≤ 15 + 7·3.

**Befund 2, innere Dimension 2 allgemein.** In allen 44 Lagen mit q = 2 (auch ⟨3,2,m⟩ mit Hopcroft–Kerr und Pappus unter 5m, ⟨5,2,m⟩, ⟨6,2,m⟩, ⟨2,2,m⟩) ist b₂ = 0 und ρ_R = r − nm, auch dort, wo Δ > 0 ist (⟨7,2,5⟩: Δ = 4; ⟨8,2,5⟩: Δ = 5). Ein allgemeiner Satz ist das nicht: Mit Störpaaren wird b₂ positiv (Befund 4).

**Befund 3, Flips bei gleicher Länge.** b₂, cR, ρ_R, dim 𝔏 blieben in allen 168 Zuständen gleich. Geändert haben sich Δ, N_hi, β, ν, β\* und in zwei Fällen bLR (siehe §4.3). Bei ⟨3,3,7⟩ stieg bLR von 9 auf 11, bei ⟨3,3,4⟩ von 8 auf 9.

**Befund 4, Störpaare.** Ein Störpaar ist f⊗g⊗h − f⊗g⊗h, wobei ein Faktor von einem vorhandenen Produkt kopiert ist. Es erhöht die Länge um 2. Größte beobachtete Verhältnisse in den Zielformaten, über alle drei Blöcke:

| Format | Zustände | größtes b₂/e | größtes bLR/e | größtes c₂/e |
|---|---|---|---|---|
| ⟨4,2,m⟩, m = 2, 3, 4, 7, 8, 9 | 7 + 36 + 135 | 1/2 (Störpaare: e = 4, b₂ = 2; e = 10, b₂ = 5; e = 12, b₂ = 6) | 1 (Störpaare) | 1/2 (Störpaare) |
| ⟨3,3,m⟩, m = 2 bis 9 und 12 | 9 + 36 + 90 | 3/4 (Katalog, m = 6 und 12) | 9/4 (Katalog, m = 6 und 12) | 1/8 (Störpaare) |

Bei ⟨4,2,m⟩ wächst b₂ etwa um 1 je Störpaar, bis Row(ω) ganz (X⊗Y)\* ist, dann fällt es auf 0. Zugleich schrumpft 𝔏 auf 0, und (U1) wird scharf (m = 4, Länge 28: 16 − 0 = 12 + 2·2). Bei ⟨3,3,m⟩ füllt sich Row(ω) schneller, b₂ fällt mit wachsender Länge.

**Befund 5, Nachbarformat.** In der Lage ⟨2,3,m⟩ der Pappus-Zerlegungen ist b₂ = 2, 2, 4 für m = 13, 16, 25, obwohl r − 5m dort negativ ist. Bewegung bei innerer Dimension 3 gibt es also auch ohne Überschuss. Ein Beweis von (BR) für ⟨3,3,m⟩ muss n ≥ 3 benutzen.

**Grenze der Rechnung.** Die kleinsten Verhältnisse e/m in den Zielformaten sind 3/8 bei ⟨4,2,8⟩ und 2/3 bei ⟨3,3,6⟩ und ⟨3,3,12⟩. (ZW) wird erst für e < m/36 verletzt, wenn b₂ klein ist. Dort gibt es keine bekannte Zerlegung. Wie in V-Q2 und V-M3 festgehalten, sagen bekannte kurze Zerlegungen nichts über den Bereich, in dem die Aussage gebraucht wird. Die Rechnung zeigt nur: Die hier hergeleiteten Ungleichungen stimmen an 565 Zuständen, und in keinem Zustand der beiden Zielformate ist b₂ > 3e/4.

## 8. Gescheitertes

Nach Regel 7 gehören gescheiterte Ansätze nach `versuche/`. Der Auftrag erlaubt keine Änderung an anderen Dateien, deshalb stehen sie hier.

- **dim 𝔏 ≤ nm/q² für n > q.** Ansatz: Die Paare (im L_{j_a}, im B_{j_a}) aus §3.3 als kreuzweise orthogonales System lesen. Scheitert, weil ζ_i auf im L_{j_a} × im B_{j_b} für a ≠ b nicht kontrolliert ist. Die einzige allgemeine Schranke, die ich habe, ist (3.2).
- **Ein Satz „ρ_R = r − nm erzwingt b₂ = 0“ für q = 2.** Die Katalogdaten legen ihn nahe. Ich habe keinen Beweis gefunden, und ein dreidimensionaler Raum von Matrizen mit vollem generischem Rang hat im Allgemeinen bewegliche Kerne. Störpaar-Zustände mit ρ_R = r − nm und b₂ = 2 (⟨4,2,4⟩, Länge 28) widerlegen die Aussage ohne Minimalitätsannahme.
- **β = 0 als Brücke.** Verworfen wegen §4.3.
- **Ein direkter Beweis von (BR).** Nicht gelungen, auch nicht für ⟨2,2,m⟩. Die Kommutativität a_p(x)b_v(y)·a_{p′}(x′)b_{v′}(y′) = a_p(x)b_{v′}(y′)·a_{p′}(x′)b_v(y) liefert für ζ ∈ ℒ(p⊗v) keine unmittelbare Auslöschung in Φ(p′⊗v′)ζ.

## 9. Prüfbitten, gezielt

1. **(U1), §3.2.** Spannen acht generische Rang-eins-Nilpotente sl(V) für q = 3 in jeder Charakteristik, und sind die drei Generizitätsforderungen gleichzeitig erfüllbar?
2. **(U2), §3.3.** Ist die Rechnung mit z_{j_a}(ζ_i) = δ_{ai} dieselbe wie Schritt 4 von Lemma B, und gilt sie ohne den Quotienten nach S₀?
3. **(B′) und (M′), §3.4.** Arithmetik von (3.4) bis (B′). Ist ρ_R ≤ σ_R + t richtig, und ist b₂ ≤ t + c₂ richtig? Gilt (M′) damit wirklich mit 42?
4. **Lemma S, §4.1.** Teil (b): Liegt jeder links statisch getragene Test in S(p), auch wenn mehrere statische Klassen beteiligt sind? Ist die Verschärfung von Lemma C richtig?
5. **Abgleich mit Peng–Wu, §2.3.** Ist ihr Lemma 2 mit H = P bei ⟨3,3,m⟩ gleichwertig zu Δ ≤ υ? Sagt es bei ⟨4,2,m⟩ wirklich h + η₁ + η₂ ≥ m − s, und folgt das schon aus Bekanntem?
6. **§6.4.** Ist im Modell von Moonshot-Steigung §4.3 die Bewegung vom Schnitt 0 zum Schnitt z wirklich 3m − l?
7. **§6.3.** Ist die Gleichwertigkeit von (BR) mit der Steigungsaussage richtig, insbesondere b₂ ≤ nm/2?

## 10. Zeilen für das Werkzeugregister

Im Format der ersten Tabelle des Registers. Der Begleitchat entscheidet, was er übernimmt.

| Werkzeug | Herkunft | Übertragen auf | Befund | Marke | Quelle |
|---|---|---|---|---|---|
| Spann-Lemma: Kodimension von 𝔏 ≤ ρ_R + (q²−2)·b₂ | ⟨4,2,m⟩, (20); ⟨3,3,m⟩, Lemma B Schritt 2 | jedes ⟨n,q,m⟩ | gilt in jeder Charakteristik, ohne festen Unterraum S₀ | nur Prosa | `erkundung/fable-bruecke-schnitte.md` §3.2 |
| Starrheit der Spursyzygien, dim 𝔏 ≤ ⌊m/q⌋ | ⟨3,3,m⟩, Lemma B Schritte 3–4 | ⟨q,q,m⟩; ⟨2,2,m⟩ | trägt für n = q und gibt bei ⟨2,2,m⟩ r ≥ ⌈7m/2⌉ − 2b₂; für n > q trägt der Schluss nicht, dort nur dim 𝔏 ≤ \|I_qq\| | nur Prosa | ebd. §3.1, §3.3, §3.5 |
| Zweipunktfassung von Lemma B | ⟨3,3,m⟩ | ⟨3,3,m⟩ | 7m ≤ 15e − 6υ + 42b₂; (M) mit 42c statt 90c; c darf durch c₂ ersetzt werden | nur Prosa | ebd. §3.4 |
| Statische Tests liegen in jedem Schnitt (Lemma S) | ⟨4,2,m⟩ bei υ = 0, Moonshot-4210 §4.3 | jedes ⟨n,q,m⟩, ohne Voraussetzung | b₂ ≤ bLR, c ≤ β\*; verschärft S₀ in Lemma C; N_hi ≥ 2nm − r | nur Prosa | ebd. §4 |
| Konduktorträger β = 0 als Stabilitätsannahme | ⟨4,2,m⟩, ⟨3,3,m⟩ | Zerlegungen nach Flips | nicht invariant unter Flips gleicher Länge (Rechnung); als Brücke verworfen | nur Prosa | ebd. §4.3, §7 |
| Zwei Konduktoren von Peng–Wu | ⟨3,3,4⟩, ⟨3,4,4⟩, ⟨4,4,4⟩ | ⟨4,2,m⟩, ⟨3,3,m⟩ | D = D^∨ bzw. L, Z = b(D); Lemma 2 mit H = P ist bei ⟨3,3,m⟩ genau Δ ≤ υ, bei ⟨4,2,m⟩ die Bedingung h + η₁ + η₂ ≥ m − s neben (DS); kein Schnittwechsel; Fassung mit H ⊊ P offen | nur Prosa | ebd. §2.3, §5 |
| Brückenaussage b₂ ≤ C·e | ⟨4,2,m⟩, b_mov | ⟨3,3,m⟩ | gleichwertig zur Steigung in jedem Format; schwächer als c ≤ CΔ; vom Lokalmodell §4.3 maximal verletzt | offen | ebd. §6 |

## 11. Auftragsentwurf: die Brückenfrage

**Entwurf, vom Begleitchat oder von Justus zu vergeben.**

> **Auftrag: Zweipunktbewegung der Produktsyzygien, Schranke b₂ ≤ C·e**
>
> Außerhalb der Stufen, ungeprüft, kein Status.
>
> **Eingänge.** `erkundung/fable-bruecke-schnitte.md` §§2, 3, 4, 6 (Notation, (G), (U1), (U2), (B′), Lemma S, (BR)). `erkundung/n2n/chatgpt-moonshot-steigung-n4.md` §2 und §4.3. `erkundung/chatgpt-dimension-drei-gesamtbericht.md` Teil II. Die Aussagen des ersten Berichts sind ungeprüft. Wer sie benutzt, rechnet sie nach.
>
> **Gegenstand.** Für eine Zerlegung von ⟨n,q,m⟩ mit Faktormatrizen u_j, v_j und Ausgabematrix W sei Φ(Ω) die r×nm-Matrix mit j-ter Zeile u_jΩv_j. Es gilt W·Φ(Ω) = tr(Ω)·id. Für zwei unabhängige generische Rang-eins-Nilpotente Ω, Ω′ sei b₂ = rk(Φ(Ω′)|_{ker Φ(Ω)}).
>
> **Stufe 0, Kalibrierung an ⟨2,2,m⟩.** Zeige direkt, ohne den bekannten Rang ⌈7m/2⌉ zu benutzen: Es gibt C mit b₂ ≤ C·(r − 3m) für jede Zerlegung von ⟨2,2,m⟩ über jedem Körper. Zusammen mit r ≥ ⌈7m/2⌉ − 2b₂ wäre das ein neuer Beweis einer Steigung über 3. Oder gib eine Zerlegung von ⟨2,2,m⟩ der Länge ⌈7m/2⌉ mit b₂ > 0 an.
>
> **Stufe 1, Zielformate.** Beweise oder widerlege (BR): b₂ ≤ C·e für alle Zerlegungen von ⟨4,2,m⟩ und ⟨3,3,m⟩ der Länge 6m + e, C unabhängig von m und vom Körper. Erlaubte Abschwächungen, die noch eine Steigung geben: b₂ ≤ C·e + δ·m mit δ < 1/36 bei ⟨4,2,m⟩ und δ < 1/6 bei ⟨3,3,m⟩; bei ⟨3,3,m⟩ auch c₂ ≤ C·e für die Zweipunktgröße c₂ = σ_R − dim(S(p) ∩ S(p′)).
>
> **Was ein Beweis benutzen muss.** Die Brent-Gleichung an beiden Schnitten mit demselben W, also Φ(Ω′)(ker Φ(Ω)) ⊂ ker W. Das Lokalmodell aus Moonshot-Steigung §4.3 erfüllt alle Bedingungen an einem Schnitt und hat b₂ = 3m − l bei e = o(m). Nicht benutzen: Argumente, die aus kleinem Δ einen großen konstanten oder auf statischen Koordinaten getragenen Unterraum folgern (Diagonalraumwarnung, Gesamtbericht III.1; §4.3 des ersten Berichts).
>
> **Was eine Widerlegung wäre.** Eine Folge von Zerlegungen mit e = o(m). Die gibt es nach heutigem Wissen nicht, und sie wäre selbst das Hauptergebnis. Eine einzelne Zerlegung mit großem b₂/e widerlegt nur einen Wert von C.
>
> **Abbruchregel.** Höchstens drei Ansätze. Abbruch, sobald (a) ein Ansatz nur Bedingungen an einem Schnitt benutzt, (b) er einen konstanten Unterraum braucht, dessen Existenz nicht aus der Zerlegung folgt, oder (c) Stufe 0 nach zwei Ansätzen nicht entschieden ist. Im Fall (c) wird Stufe 1 nicht begonnen. Kein Lean, keine Suche nach Verfahren, keine Arbeit an ⟨4,2,10⟩ bei Länge 62 und an ⟨4,2,5⟩.
>
> **Form.** Eine Datei. Ergebnis zuerst. Jede Aussage markiert als hergeleitet, übernommen (Quelle), vermutet oder offen.

**Empfehlung zum Modell.** Stufe 0 und Stufe 1 an **ChatGPT** in Justus' Fenster. Begründung: Die Frage ist ein offener Beweisversuch mit freier Wahl des Wegs, und beide Vorarbeiten zu b_mov und zu Lemma B stammen von dort. Das Modell kennt den Mechanismus und hat die fehlende Schranke selbst benannt. **Astra** erst danach und nur für eine klar umrissene Rechnung, etwa wenn ChatGPT ein endliches Gleichungssystem für ein Gegenbeispiel in Stufe 0 bei kleinem m hinterlässt, oder für die Frage, ob es bei ⟨2,2,4⟩ eine Zerlegung der Länge 14 mit b₂ > 0 gibt. Vor der Vergabe sollte **Opus** die Prüfbitten 1 bis 4 und 6 aus §9 gegenlesen, denn der Auftragsentwurf stützt sich auf (B′) und auf die Rechnung im Lokalmodell.

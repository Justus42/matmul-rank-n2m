Außerhalb der Stufen, kein Status.

# Gegenlesung: Schnittkern-Kriterium und Schwelle 14 bei ⟨3,3,m⟩, §§1–3

Autor: Claude Code (Opus). Auftrag: `erkundung/moonshots/auftrag-opus-gegenlesung-unter-15.md`. Gegenstand: `erkundung/moonshots/chatgpt-333-unter-15-schnittkern-fahne.md` (Dot), nur §§1–3. Lesestand: `main` bei cd8a575 (nach dem Merge von #1611). §§4–7 des Dot-Berichts habe ich nicht beurteilt.

| Punkt | Urteil | Begründung in einem Satz |
|---|---|---|
| 1. §1 Schnittkern-Kriterium: fester Kern K₀, Basissatz, dim H = t, Injektivität von H ⊗ v^⊥ → Q, Linksrang eins | **trägt** | Die Konstanz in v bei festem p folgt aus S1 (5) zusammen mit Einzelrang t. Die Konstanz in p bei festem v folgt aus der Direktheit. Die Verklebung über den gemeinsamen Annullator ergibt ein über K definiertes K₀ der Kodimension t. Daraus folgt dim(Spann der Z_i) = dim Q + t, und die übrigen Aussagen ergeben sich durch lineare Algebra. |
| 2. §2, m = 14, Δ = 0 | **trägt** | Die Zahlen t = 5, g = 3, j = 19, l = 15, b = 1, dim Q = 23 und 28 habe ich nachgerechnet. Die M3f- und M3h-Argumente übertragen sich Zeile für Zeile auf den Basissatz, mit 13 statt 14 und 12 > 10 statt 13 > 10. Es gibt höchstens einen Rang-zwei-Term, also mindestens 27 Rang-drei-Terme, aber höchstens 14 rechte Dimensionen. |
| 3. §3, m = 14, Δ = 1, und die Zusammensetzung | **trägt** (relativ zu den Eingängen) | Für t ≤ 2 gilt d₀ ≥ 3 und damit 17 > 15. Für t = 3 gilt j ≤ 20 und damit 126 ≤ 125. Die Fallliste g ≤ 2 / Δ ∈ {0, 1, 2} / m = 15 / m ≥ 16 ist vollständig. |

Alle Urteile gelten relativ zu den unten aufgelisteten Eingängen. Diese Eingänge habe ich hier nicht erneut gegengelesen. Eine Lücke habe ich in den Punkten 1–3 nicht gefunden. Es gibt drei Präzisierungen ohne Einfluss auf das Ergebnis (A1–A3 unten), aber keine Reparatur.

## Gelesen, Verbrauch, Offenlegung

Ganz gelesen habe ich `CLAUDE.md`, `PROTOKOLL.md` §5, den Auftrag und den Dot-Bericht (§§4–7 nur, um die Abgrenzung zu sehen). Ebenfalls ganz gelesen habe ich `chatgpt-333-63plus29-abschluss.md`, `opus-gegenlesung-63plus29.md`, `chatgpt-m3e-delta-null.md`, `chatgpt-m3f-gesaettigt.md`, `format-npm/chatgpt-mehrschnitt-delta-eins.md`, `format-npm/chatgpt-333-schwelle-16.md` und `format-npm/chatgpt-333-unter-28.md`. Aus `format-npm/fable-critical-pairs.md` habe ich nur §5.2 (RI) und §6.1 gelesen. M3g und M3h habe ich nicht erneut gelesen. Die Rekonstruktion von M3h §§1–2 entnehme ich `opus-gegenlesung-63plus29.md` und rechne sie unten für m = 14 selbst nach. `STATUS.md`, `LOG.md` und `pruefvermerke/` habe ich nicht gelesen. In `versuche/` liegt zu diesem Gegenstand nichts.

Offenlegung: `opus-gegenlesung-63plus29.md` ist ein früheres Urteil zum Schluss bei m = 15. Der Auftrag nennt ihn als Hintergrund. Ein Urteil zum hier gelesenen Gegenstand habe ich nicht gesehen. Der Auftrag an Antigravity zum selben Gegenstand liegt auf `main`, ein Ergebnis dazu dort nicht.

Ich habe keine Subagenten, kein Fremdmodell und keinen Rechenblock benutzt, und ich habe nichts ins Projektgedächtnis geschrieben.

## Übernommene Eingänge

**übernommen (Quelle).**
- E1, S1 (5), wie in M3e §2 benutzt: Für generisches p hat die Abbildung c ↦ [v ↦ T_{p,v}c], v ∈ ker p, modulo D ⊗ (ker p)* höchstens Rang t = B_*.
- E2, (MM) §2 mit c ∈ {1, 2}, für beliebigen Grundkörper formuliert. Bei Δ = 0 sind beide Kopien gleich D. Der Beweis zeigt außerdem, dass die beiden Schnittspannen zusammen den örtlichen Quotienten Q_E erzeugen.
- E3, (MM) §1 und M3e §1: Ein gewöhnlicher Block von Gewicht b hat einen konstanten Ausgabedual, der eine Ebene E_ν annulliert. Bei b = 1 ist das ℓ_γ ⊗ ψ_γ, und die Terme des Blocks haben Linksrang eins.
- E4, (RI) aus `fable-critical-pairs.md` §5.2: B_* ≥ a(m − ψ) + min(d, a(m − ψ)) mit a = d = 2. Die Formel hängt nicht von m ab.
- E5, M3e §3: die feste Injektion Θ aus ungekürztem Brent mit T_{p,v}Θ(z) = p(v)z. Außerdem die Verschiebung eines Rang-zwei-Terms längs seines Kernvektors nach v^⊥.
- E6, für Punkt 3: „Schwelle 16“ (K) und (R), „Schwelle 18“ §2 (A), (P) und u ≥ d, k ≥ b + d, „Schwelle 18“ §3 (Δ = 2, g ≥ 3 ab m = 11), Fable 333 (Längen ≤ 6m + 1 und g ≤ 2 ab m = 7), Schwelle 15 nach `chatgpt-333-63plus29-abschluss.md` mit `opus-gegenlesung-63plus29.md`.

## Punkt 1: §1, Schnittkern-Kriterium

**hergeleitet.** *Konstanz in v bei festem p.* Sei (p, v) ein generisches Inzidenzpaar. Nach E1 hat W'(p) := ⋂_{v' ∈ ker p} ker T_{p,v'} höchstens Kodimension t. Es liegt in ker T_{p,v}, und das hat Kodimension genau t, sobald der Einzelrang t ist. Also gilt ker T_{p,v} = W'(p) für generisches v ∈ ker p. Für diesen Schritt braucht man keine Direktheit, nur Einzelrang t.

**hergeleitet.** *Konstanz in p bei festem v.* Seien p₁, p₂ generisch in v^⊥ mit direkten Bildern vom Rang t. Für eine Unbestimmte λ ist p₁ + λp₂ wieder generisch in v^⊥, also gilt rk ≤ t. Bei direkten Bildern ist ker(T₁ + λT₂) = ker T₁ ∩ ker T₂. Diese Kodimension ist ≤ t, beide Einzelkerne haben Kodimension t, also sind sie gleich. Das trägt.

**hergeleitet.** *Verklebung und Abstieg.* Seien v, v′ unabhängig generisch und p ihr gemeinsamer Annullator. Dann ist p generisch in v^⊥ über K(v) und ebenso in v′^⊥. Nach den beiden Schritten gilt ker T_{p,v} = W'(p) = ker T_{p,v′}. Jeder Kern an einem generischen Paar ist also gleich dem an einem unabhängigen zweiten Paar. Der Unterraum hat dann Plücker-Koordinaten f mit f(x) = f(x′) im Funktionenkörper des Produkts. Weil die Inzidenzvarietät geometrisch ganz ist, liegen diese Koordinaten in K. Also ist K₀ über K definiert. Die Variante, die Dot nennt, ist gleichwertig: K₀ als die Lösungsmenge von „T_{p,v}c = 0 für alle Spur-null-Paare“, als Polynomidentität. Die generische Gleichheit ergibt dann ein K₀ der Kodimension genau t.

**hergeleitet.** *Raum der projizierten Abbildungen.* Sei Φ: K^r → Hom(V* ⊗ V, Q), e_i ↦ Z_i.
- Auf K₀ verschwindet die bilineare Abbildung auf allen Spur-null-Paaren. Die Rang-eins-Tensoren mit Spur null spannen sl₃ in jeder Charakteristik auf, zum Beispiel E_ii − E_jj = (e_i + e_j)(e_i − e_j)^T + E_ij − E_ji. Also ist Φ(c) = p(v)z(c) rein.
- Θ(Q) ⊆ K₀ erreicht alle reinen Abbildungen. Also ist Φ(K₀) gleich dem Raum der reinen Abbildungen, und dieser hat Dimension dim Q.
- Aus Φ(c) rein folgt c ∈ K₀. Daher gilt im Φ / rein ≅ K^r / K₀, und das hat Dimension t. Insgesamt ist dim im Φ = dim Q + t.

**hergeleitet.** *Basissatz.* Wähle B ⊆ {1, …, r} so, dass (Z_i)_{i∈B} eine Basis von im Φ ist. Schreibe Z_k = Σ_{i∈B} λ_{ki} Z_i.
- Θ_B(z)_i := Θ_i(z) + Σ_{k∉B} Θ_k(z) λ_{ki} erfüllt Σ_{i∈B} Θ_B(z)_i Z_i = p(v)z. Θ_B ist injektiv.
- Der Spur-null-Kern in K^B ist genau Θ_B(Q), weil die Z_i mit i ∈ B unabhängig sind. Also gilt dim H = |B| − dim Q = t.
- Die Bilder T^B_{p,v} und T_{p,v} sind gleich, denn jedes Z_k liegt im Spann der Basisabbildungen. Rang und Direktheit gehen deshalb unverändert über.
- Kein Term wird gestrichen. Die Terme außerhalb von B kommen in der Brent-Identität im Basissatz nur nicht mehr vor, und alle späteren Aussagen betreffen nur Terme aus B. Das trägt.

**hergeleitet.** *Injektivität.* ι_v: H ⊗ v^⊥ → Q ist wohldefiniert, denn Θ_B(Q) verschwindet auf Spur-null-Paaren. Ihr Bild ist im T_{p₁,v} ⊕ im T_{p₂,v} = R(v) mit Dimension 2t. Das ist gleich dim(H ⊗ v^⊥). Also ist ι_v injektiv, und damit auch jede Einschränkung auf H ⊗ Kp. Das trägt.

**hergeleitet.** *Linksrang eins.* Sei L_i(p) = λ_i(p)ℓ_i und w = Π(ℓ_i ⊗ B_i(v)). Dann liegt λ_i(p_k)w in im T_{p_k,v} für k = 1, 2. Bei generischem v verschwindet λ_i auf v^⊥ nicht identisch, also gilt λ_i(p₁)λ_i(p₂) ≠ 0. Damit liegt w im Schnitt der beiden Bilder, und der ist null. Es folgt Z_i(·, v) = 0 bei generischem v, also Z_i ≡ 0. Hierfür genügt die Direktheit. Die Kerngleichheit, die Dot zusätzlich nennt, schadet nicht. Basisterme sind nichtnull, also haben sie Linksrang zwei oder drei. Das trägt.

**Urteil Punkt 1: trägt.** Gebraucht werden Einzelrang t und die Direktheit der beiden Nullschnittbilder am generischen Inzidenzpunkt. Bei m = 14 liefert beides §2, erster Absatz (siehe Punkt 2).

## Punkt 2: §2, m = 14, Δ = 0

**gerechnet.** *Zahlen.*
- Bei Δ = 0 und g ≥ 3 gilt g + 2ε₁ + t = 8, also t ≤ 5.
- (MM) auf einer Ebene, die einen Block tötet, ergibt 28 ≤ j − b + 2t. Außerdem gilt j ≤ (28 + 16 − t)/2. Zusammen folgt 14 ≤ 3t, also t = 5, g = 3, ε₁ = 0.
- l ≡ t (mod 2) gibt l ≤ 15, also j ≤ 19. Aus j − b ≥ 18 folgen j = 19, l = 15 und b = 1 für jeden Block.
- dim D_E ≥ 18 und dim Q_E = 28 − dim D_E ≤ 10. Weil die beiden Schnittspannen Q_E erzeugen (E2), haben beide Dimension 5 und sind direkt.
- Anheben nach Q wie in M3e §2: Die globalen Bilder haben Dimension ≤ 5 und bilden surjektiv auf die örtlichen Fünferbilder ab. Also sind sie fünfdimensional, injektiv abgebildet und direkt.
- dim Q = 42 − 19 = 23, Basissatz 23 + 5 = 28, dim R(v) = 10, dim Q̄ = 13.
- Nicht verschwindende Terme gibt es höchstens 86 − 3 · 19 = 29 (E3). Zu 28 Basistermen kommt also höchstens eine feste Abhängigkeit. Alles stimmt.

**gerechnet.** *Geradenschranke.* D ∩ (x ⊗ Y*) besteht aus den Formen in D, die auf ker x ⊗ Y verschwinden. (MM) mit c = 2 gibt dim D|_{ker x ⊗ Y} ≥ 28 − 10 = 18, also dim D ∩ (x ⊗ Y*) ≤ 19 − 18 = 1. Für x über K(v) gilt das nach Grundkörperwechsel, wie in `opus-gegenlesung-63plus29.md`, Punkt 1, Körperfrage. Die Begründung hängt nicht von m ab.

**gerechnet.** *(RI) bei m = 14.* Wäre ψ ≤ m − 2, dann gälte 2(m − ψ) + min(2, 2(m − ψ)) ≥ 4 + 2 = 6 > 5 = B_*. Also gilt dim⟨ψ_γ⟩ ≥ m − 1 = 13.

**hergeleitet.** *Sektoren.* S(v) ist der Spann der B_i(v) über die Rang-drei-Terme **des Basissatzes** (siehe A2).
- Brent im Basissatz bei p₀(v) = 1 macht T^B_{p₀,v} surjektiv. Die Rang-zwei-Beiträge liegen nach Verschiebung längs des Kerns in R(v) (E5). Also spannen die q_j der Rang-drei-Basisterme den Raum Q̄ auf, und es gilt d ≥ 13. Andererseits gilt d ≤ dim Y* = 14.
- Bei d = 13 sind die q_j unabhängig. Aus a_j f_j|_{P_i} = 0 folgt f_j ∼ f_i.
- Bei d = 14 ist S(v) = Y*, und die q_j haben genau eine Relation Kw.
  - Träger: Aus Π̄(ℓ_γ ⊗ ψ_γ) = 0 und f_j(ℓ_γ) ≠ 0 (generisch) folgt supp a_γ ⊆ J_w. Also gilt |J_w| ≥ dim⟨ψ_γ⟩ ≥ 13.
  - Mischung: Verschwindet die Koordinatenabbildung auf P_i nicht, so liegen alle f_j mit j ∈ J_w in ⟨μ̃, f_i⟩. Es gibt dann ein x ≠ 0 über K(v) mit Π(x ⊗ U_J) ⊆ R(v), wobei dim U_J ≥ 13. Der Kern ist höchstens eine Gerade, also hat das Bild Dimension ≥ 12 > 10. Widerspruch.
- Aus f_j ∼ f_i bei generischem v folgt [L_j] = [L_i]. Also gilt S(v) = ⊕_λ S_λ(v). Das trägt.

**hergeleitet.** *Höchstens ein Rang-zwei-Term im Basissatz.* Für jeden Rang-zwei-Term s in B gilt h_s ≠ 0. Sonst wäre Z_s rein, und das verlangt Linksrang drei. Außerdem gilt Π̄(P_s ⊗ B_s(v)) = 0.
- Fall d = 13: Es ist Y* = S(v) ⊕ Ky₀, und B_s(v) liegt nicht in S(v). Zwei verschiedene Ebenen ergeben g_j ∈ ⟨f_j, ν₁⟩ ∩ ⟨f_j, ν₂⟩ = Kf_j. Normiert man die y₀-Koordinate von ψ_γ auf 1, folgen die Koeffizienten −g_j(ℓ_γ)/f_j(ℓ_γ). Diese sind von γ unabhängig, also wären alle ψ_γ proportional. Widerspruch.
- Fall d = 14: Auf J_w sind die f_j|_{P_s} generisch proportional. Weil v ↦ f_j|_{P_s} den Rang 2 hat, sind sie sogar konstant proportional. Zwei Ebenen ergeben dann L_j^{-1} ∝ L_{j′}^{-1} auf ganz X* für j, j′ ∈ J_w. Damit sind alle a_γ proportional zu (w_j/κ_j). Widerspruch.
- In beiden Fällen ist die rechte Gerade eindeutig. Also liegen alle Rang-zwei-Terme in Π(P ⊗ Ky(v)). Diese Abbildung ist injektiv, denn für einen Term liegen die zwei nichtnullen Schnittzeilen in direkten Bildern. Jedes Schnittbild trifft den Zweierraum in genau einer Geraden. Also sind die h_s proportional.
- Aus h_s = c h_{s′} folgt, dass Z_s − cZ_{s′} rein ist. Auf v^⊥ folgt mit der Injektivität L_s|_{v^⊥} ∝ L_{s′}|_{v^⊥}. Drei generische Ebenen ergeben eine konstante Proportionalität L_s = κL_{s′}. Am gemeinsamen Kernvektor p₀ gilt dann 0 = p₀(v)q für alle v, also q = 0. Das widerspricht der Unabhängigkeit der Basisabbildungen.
- Das ist M3f §§2–3 mit „Unabhängigkeit der 29“ ersetzt durch „Unabhängigkeit des Basissatzes“. Das trägt.

**hergeleitet.** *Unabhängigkeit je Typ und Schluss.*
- Aus Σ_{i∈λ} c_i h_i = 0 mit c ≠ 0 folgt Π(L(p) ⊗ B(v)) = p(v)z mit z ≠ 0, B injektiv und U = B(V) dreidimensional. Dann gilt Π(X* ⊗ U) = Kz, also dim D ∩ (x ⊗ U) ≥ 2. Das widerspricht der Geradenschranke.
- Damit sind die a_λ Bilder ι_v(h_i ⊗ p) unabhängig und liegen in Π(L_λ(p) ⊗ S_λ(v)). Also gilt a_λ ≤ dim S_λ(v).
- Mit der Direktheit folgt: Anzahl der Rang-drei-Basisterme = Σ a_λ ≤ d ≤ 14.
- Es gibt mindestens 28 − 1 = 27 Rang-drei-Basisterme, und 27 > 14. Widerspruch. Das trägt.

**gerechnet.** Für den Widerspruch würden schon 15 Rang-drei-Basisterme genügen. Die Reserve ist groß.

**Urteil Punkt 2: trägt.**

## Punkt 3: §3, m = 14, Δ = 1, und Zusammensetzung

**gerechnet.** *Grundlagen.*
- Bei Δ = 1 und g ≥ 3 gilt g + 2ε₁ + t = 6, also t ≤ 3. Es gilt j ≤ ⌊(44 − t)/2⌋ und d₀ = 28 − j − 2t.
- Es gibt einen gewöhnlichen Block. Sonst wäre b = j, also k ≥ b + d₀ = 28 − 2t ≥ 22, und 2k ≥ 44. Aber nach (R) gilt 2k ≤ h = (l + g)/2 ≤ (16 + 6)/2 = 11.
- Also gilt (K): b ≥ d₀ + 1.

**gerechnet.** *t ≤ 2.*
- t = 0: j ≤ 22, d₀ ≥ 6.
- t = 1: j ≤ 21, d₀ ≥ 5.
- t = 2: j ≤ 21, d₀ ≥ 3.
- Mit (A) folgt 15 = m + 1 ≥ u + 2k ≥ d₀ + 2(2d₀ + 1) = 5d₀ + 2 ≥ 17. Widerspruch.
- Bei t = 2 ist (K) nötig: Mit b ≥ d₀ allein wäre 5d₀ = 15 ≤ 15, und es gäbe keinen Widerspruch. Dot benutzt (K) korrekt.

**gerechnet.** *t = 3.*
- Es gilt g = 3, ε₁ = 0, und l ist ungerade mit l ≤ 15, also j ≤ 20. Außerdem gilt h = j − 11.
- Die Kette h ≥ 2k ≥ 2(b + d₀) ≥ 4d₀ + 2 gibt j − 11 ≥ 4(22 − j) + 2, also 5j ≥ 101.
- Das entspricht Dots 9m ≤ 5j + 25 mit 126 ≤ 125 bei j = 20. Widerspruch.

**übernommen (Quelle) / gerechnet.** *Zusammensetzung.*
- Längen ≤ 6m + 1 und g ≤ 2 sind ab m = 7 ausgeschlossen (Fable 333).
- Bei g ≥ 3 bleibt Δ ∈ {0, 1, 2}.
- Δ = 2 fällt ab m = 11 („Schwelle 18“ §3).
- Δ = 1 bei m = 14 fällt nach §3.
- Δ = 0 bei m = 14 fällt nach §2.
- m = 15 folgt aus der Schwelle 15, m ≥ 16 aus „Schwelle 16“.

Die Fallliste ist vollständig. Daraus folgt die Schwelle 14 relativ zu E1–E6.

**Urteil Punkt 3: trägt** (relativ zu den Eingängen).

## Anmerkungen ohne Einfluss auf die Urteile

- **A1.** In §2, „Dimensionsanpassung“, nennt Dot als Grund für d ∈ {13, 14} die Rang-zwei-Verschiebung. Die liefert nur die Untergrenze 13. Die Obergrenze ist dim Y* = 14.
- **A2.** S(v), die Typen und die Zahlen a_λ sollten ausdrücklich über die Rang-drei-Terme **des Basissatzes** gebildet werden. So verwendet Dot sie in der Sache. Ein Term außerhalb von B kommt in der Brent-Identität im Basissatz nicht vor.
- **A3.** Die Zählung „höchstens 29 Außenterme, also höchstens eine feste Abhängigkeit“ braucht man für den Schluss nicht. Er benutzt nur die 28 Basisterme, die nach §1 immer existieren. E3 (drei Rang-eins-Terme je Block) wird nur für diese Nebenbemerkung gebraucht.
- **A4.** In §1 genügt für das Verschwinden der Linksrang-eins-Terme die Direktheit. In der Konstanz in v bei festem p wird nur Einzelrang t gebraucht. Die Direktheit wird für die Konstanz in p und für die Injektivität von ι_v gebraucht.

## Offen

**offen.**
- Die Eingänge E1–E6 sind übernommen. Ob (RI), (K), (R) und S1 (5) inzwischen gegengelesen sind, habe ich nicht nachgesehen.
- Der Grundkörperwechsel für die Geradenschranke setzt wie bei m = 15 voraus, dass (MM) über jedem Körper gilt. So ist (MM) formuliert.
- §§4–7 des Dot-Berichts (m = 13, Fahnen-Ungleichung, Korollarrahmen) gehören nicht zu diesem Auftrag.

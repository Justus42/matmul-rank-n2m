Außerhalb der Stufen, kein Status.

# Gegenlesung: kurzer Schluss gegen den Typ 63 + 29 bei ⟨3,3,15⟩, Δ = 0

Autor: Claude Code (Opus). Auftrag: `erkundung/moonshots/auftrag-opus-gegenlesung-63plus29.md`. Gegenstand: `erkundung/moonshots/chatgpt-333-63plus29-abschluss.md` (Dot), §§1–2. Gelesen vom Zweig `begleitchat-333-63plus29`, denn auf `main` (f0a5298) lag die Datei noch nicht. §3 des Dot-Berichts habe ich nicht beurteilt.

| Punkt | Urteil | Begründung in einem Satz |
|---|---|---|
| 1. Unabhängigkeit der h_i je Typ (M3h §1), Geradenschranke (1) über dem Erweiterungskörper | **trägt** | Eine Relation innerhalb eines Typs ergibt eine reine Abbildung Π(L(p) ⊗ B(v)) = p(v)z mit z ≠ 0, also Π(X* ⊗ U) = Kz mit dim U = 3. Das widerspricht (1). Hier reicht (1) für ein über K definiertes x, und für ein von v abhängiges x gilt (1) nach Grundkörperwechsel, weil (MM) für jeden Körper hergeleitet ist. |
| 2. Direktheit S(v) = ⊕_λ S_λ(v) (M3h §2 (5)), d = 14 und d = 15 | **trägt** | Bei d = 14 liefert die Basis q_j sofort f_j ∼ f_i. Bei d = 15 hängt alles am selben generischen v: Der Träger J_w hat mindestens 14 Elemente, weil alle ψ_γ darin liegen, ker Π̄ = Π⁻¹(R(v)) gilt nach Definition, und ein von v abhängiges x mit f_j(x) = 0 auf J_w gibt ein Bild der Dimension ≥ 13 in R(v). |
| 3. Injektivität von h ↦ ι_v(h ⊗ p), Identifikation ι_v(h_i ⊗ p) = Π(L_i(p) ⊗ B_i(v)) | **trägt** | ι_v ist eine Abbildung zwischen zwei zehndimensionalen Räumen und surjektiv auf R(v), also injektiv; die Einschränkung auf H ⊗ Kp ist dann ebenfalls injektiv. Die Identifikation gilt nach Definition von ι_v über die Hebung e_i. |
| 4. Schluss in §1: a_λ ≤ dim S_λ(v), Summe, 28 ≤ d ≤ 15 | **trägt** | Die a_λ Bilder sind unabhängig und liegen in Π(L_λ(p) ⊗ S_λ(v)). Mit der Direktheit folgt N = Σ a_λ ≤ Σ dim S_λ(v) = d ≤ 15, aber nach M3f gilt N ≥ 28. |
| 5. Zusammensetzung zu R(⟨3,3,15⟩) ≥ 93 (nur Abgleich der Fallliste) | **trägt** (relativ zu den Eingängen) | Bei Länge 92 und g ≥ 3 bleiben nur Δ ∈ {0, 1, 2}. Δ = 2 fällt ab m = 11 („Schwelle 18“), Δ = 1 bei m = 15 nach M3d, Δ = 0 über M3e und diesen Schluss. g ≤ 2 und kürzere Längen sind ab m = 7 ausgeschlossen. |

Alle Urteile gelten relativ zu den unten aufgelisteten Eingängen. Diese habe ich hier nicht erneut gegengelesen. Eine Lücke in den Punkten 1–4 habe ich nicht gefunden.

## Gelesen, Verbrauch

Gelesen habe ich `CLAUDE.md`, `PROTOKOLL.md` §5, den Auftrag und den Dot-Bericht ganz, außerdem `chatgpt-m3h-gradbilanzen.md`, `chatgpt-m3e-delta-null.md`, `chatgpt-m3f-gesaettigt.md` und `chatgpt-m3g-rang-drei.md` ganz, `opus-gegenlesung-m3e-m3g.md` und `opus-gegenlesung-m3h-ca.md` ganz und `format-npm/chatgpt-mehrschnitt-delta-eins.md` sowie `format-npm/chatgpt-333-unter-16.md` ganz. Für Punkt 5 habe ich nur die Kopftabellen und die Zusammensetzungsabsätze gelesen, und zwar von `format-npm/chatgpt-333-unter-28.md`, `format-npm/chatgpt-333-schwelle-16.md`, `format-npm/chatgpt-333-schwelle.md`, `chatgpt-m3d-restfaelle.md`, `opus-gegenlesung-m3d.md` und `fable-333-plus-eins.md`. `STATUS.md` und `LOG.md` habe ich nicht inhaltlich gelesen. In `versuche/` liegt zu diesem Gegenstand nichts.

Ich habe keine Subagenten, kein Fremdmodell und keinen Rechenblock benutzt, und ich habe nichts ins Projektgedächtnis geschrieben.

## Übernommene Eingänge

**übernommen (Quelle).**
- E1 (M3e §§2–4, gegengelesen in `opus-gegenlesung-m3e-m3g.md`): Die Zeilen der 63 Klassenterme verschwinden in Q, und es gilt dim Q = 24. Die 29 Abbildungen Z_i sind unabhängig. Θ: Q → K²⁹ ist injektiv mit Σ_i Θ_i(z) Z_i(p,v) = p(v)z identisch. Für generisches v und eine Basis p₁, p₂ von v^⊥ sind die beiden Schnittbilder fünfdimensional und direkt, ihre Summe ist R(v) mit dim 10, und beide Kerne sind Θ(Q). Die q_s der Terme mit invertierbarem L_s spannen Q/R(v), und d = dim S(v) ∈ {14, 15}.
- E2 (M3f §§1–3, ebenda gegengelesen): Höchstens ein Term hat Linksrang zwei, also N ∈ {28, 29}.
- E3 ((MM) §2 in `chatgpt-mehrschnitt-delta-eins.md`, für beliebigen Grundkörper K formuliert): Für einen konstanten Teilraum E ⊂ X mit dim E = c gilt c·m − dim D|_{E⊗Y} ≤ c·B_*. Bei Δ = 0 sind beide Kopien gleich D (M3e §1).
- E4 ((RI), wie in „Unter 16“ §2 benutzt; Zuordnung A3 der früheren Gegenlesung): dim⟨ψ_γ⟩ ≥ 14.
- E5 (für Punkt 5): Fable 333 (6m + 2 ab m = 7, dünne Rückkehr bei g ≤ 2), „Schwelle 18“ §3 (Δ = 2, g ≥ 3 ab m = 11), M3d mit `opus-gegenlesung-m3d.md` (Δ = 1 bei m = 15), „Unter 16“ §1 und M3e §1 (Randdaten).

## Punkt 1: Unabhängigkeit innerhalb eines Typs

**hergeleitet.** *Geradenschranke (1).* Sei x ∈ X* mit x ≠ 0 und E = ker x ⊂ X eine Ebene. Die Formen aus D, die auf E ⊗ Y verschwinden, sind genau D ∩ (x ⊗ Y*). Also gilt dim D|_{E⊗Y} = 21 − dim(D ∩ (x ⊗ Y*)). (MM) mit c = 2, m = 15 und B_* = 5 gibt 30 − dim D|_{E⊗Y} ≤ 10, also dim D|_{E⊗Y} ≥ 20. Daraus folgt (1): dim(D ∩ (x ⊗ Y*)) ≤ 1. Nachgerechnet.

**hergeleitet.** *Der Schluss.* Sei λ ein Typ, und sei Σ_{i∈λ} c_i h_i = 0 mit c ≠ 0. Dann liegt der Vektor c (mit Nullen außerhalb von λ) in Θ(Q), also c = Θ(z). Es gilt z ≠ 0, weil Θ injektiv ist; ebenso folgt es aus der Unabhängigkeit der Z_i. Brent gibt Σ_{i∈λ} c_i Z_i(p,v) = p(v)z. Mit L_i = s_i L und B := Σ c_i s_i B_i wird daraus Π(L(p) ⊗ B(v)) = p(v)z.
- B ist injektiv: Aus B(v₀) = 0 mit v₀ ≠ 0 und einem p mit p(v₀) = 1 folgt z = 0.
- L ist invertierbar. Das gilt schon, weil L_i im Typ Rang drei hat, und unabhängig davon aus demselben Grund wie bei B.
- Für U = B(V) mit dim U = 3 ist Π(X* ⊗ U) = Kz, weil L(p) ganz X* und B(v) ganz U durchläuft.
- Für jedes x ≠ 0 geht x ⊗ U (Dimension 3) nach Kz, also gilt dim(D ∩ (x ⊗ U)) ≥ 2. Das widerspricht (1).

Der Fall a_λ = 1 mit h_i = 0, also ein reiner Term, ist enthalten. Damit verschärft der Schluss die Schranke h ≤ 2 aus M3f §1 auf h = 0. Das ist kein Widerspruch zu M3f, denn dort wurde nur gezählt.

**hergeleitet.** *Körperfrage (Dots Prüfpunkt i).*
1. Im Schluss oben reicht ein über K definiertes x ≠ 0. Die L_i, B_i und Θ(Q) sind über K definiert. Eine Relation unter den h_i über einem Erweiterungskörper zieht eine Relation über K nach sich, denn lineare Abhängigkeit hängt nicht vom Körper ab. Also sind z und U über K definiert, und E = ker x ist konstant, wie (MM) es verlangt. Hier stellt sich die Erweiterungsfrage nicht.
2. Gebraucht wird (1) über einem Erweiterungskörper erst in Punkt 2, im Fall d = 15, denn dort hängt x von v ab. Dafür wechselt man den Grundkörper zu K′ = K(v), oder zu einem beliebigen K′ ⊇ K. Die Zerlegung bleibt eine Zerlegung derselben Länge. D, Θ(Q) und die Randdaten (g, t, j, l, Δ) sind durch lineare Algebra über K bzw. durch Dimensionen bestimmt und vertauschen mit der Skalarerweiterung. (MM) ist für beliebigen Grundkörper hergeleitet und gilt deshalb für jedes über K′ konstante E. Wie M3h sagt, braucht man dazu frische Schnittvariablen über K′.
3. Damit gilt (1) für jedes x ∈ X*_{K′}. Das trägt.

## Punkt 2: Direktheit der Sektoren

**hergeleitet.** *Gemeinsame Grundlage.* Für invertierbares L_j und p ∈ v^⊥ ist Z_j(p,v) = ι_v(h_j ⊗ p) ∈ R(v). Also verschwindet p ↦ Π̄(L_j(p) ⊗ B_j(v)) auf v^⊥ und ist gleich p(v)q_j. In x geschrieben heißt das Π̄(x ⊗ y_j) = f_j(x)q_j. Wichtig ist, dass q_j am Term j hängt und nicht nur am Vektor y_j. Für B_i(v) = Σ_j a_j y_j ist dieselbe Auswertung einerseits Σ_j a_j f_j(x)q_j und andererseits f_i(x)q_i. Auf P_i = ker f_i folgt (4). Nach E1 spannen die q_j der Basisindizes Q̄: Jedes q_s liegt in ihrem Spann, weil Π̄(x ⊗ y_j) ∈ Kq_j gilt.

**hergeleitet.** *d = 14.* Hier ist (q_j) eine Basis von Q̄. Aus (4) folgt a_j f_j|_{P_i} = 0 für alle j. Ist a_j ≠ 0, so verschwindet f_j auf ker f_i, also f_j ∈ Kf_i. Die Geradenschranke wird in diesem Fall nicht gebraucht.

**hergeleitet.** *d = 15, Dots Prüfpunkt ii.* (q_j) hat genau eine Relation Kw, weil 15 Vektoren einen 14-dimensionalen Raum spannen.
- *Träger.* Für jedes γ schreibe ψ_γ = Σ_j a_{γj} y_j. Da ℓ_γ ⊗ ψ_γ ∈ D ist, gilt Π̄(ℓ_γ ⊗ ψ_γ) = 0. Also liegt (a_{γj} f_j(ℓ_γ))_j in Kw. Mit f_j(ℓ_γ) ≠ 0 für alle j und γ folgt supp(a_γ) ⊆ J_w. Alle ψ_γ liegen also in ⟨y_j : j ∈ J_w⟩, und nach E4 gilt |J_w| ≥ 14.
- *Identifikation.* Π̄ ist die Komposition X* ⊗ Y* → Q → Q/R(v). Daher gilt ker Π̄ = Π⁻¹(R(v)) nach Definition, bei jedem v.
- *Dasselbe v.* Benutzt werden nur endlich viele Bedingungen an v: dim R(v) = 10 (ι_v injektiv), die gewählten 15 Terme bilden eine Basis von S(v), f_j(ℓ_γ) ≠ 0 für alle j und γ, und f_i ≁ f_j für jedes Paar verschiedener Typen. Jede dieser Bedingungen ist offen und nichtleer, die letzte, weil L_j^{-T}L_i^{T} nicht skalar ist. Am generischen Punkt, oder an einem Punkt des Durchschnitts, gelten alle zugleich. Die ψ_γ und E4 hängen nicht von v ab. Damit sind die Untergrenze 14 und ker Π̄ = Π⁻¹(R(v)) am selben v gesichert.
- *Hauptschritt.* Sei φ(x) = (a_j f_j(x))_j auf P_i nicht null. Nach (4) liegt φ(P_i) in Kw, also φ(x) = μ(x)w mit μ ≠ 0. Für j ∈ J_w ist w_j ≠ 0. Daraus folgen a_j ≠ 0 und f_j|_{P_i} = (w_j/a_j)μ. Ist μ̃ eine Fortsetzung von μ, so gilt f_j − (w_j/a_j)μ̃ ∈ Kf_i. Also liegen alle f_j mit j ∈ J_w in ⟨μ̃, f_i⟩, einem höchstens zweidimensionalen Raum. Es gibt daher ein x ≠ 0 in X*_{K(v)} mit f_j(x) = 0 für alle j ∈ J_w. Dann gilt Π(x ⊗ U_J) ⊆ R(v) mit U_J = ⟨y_j : j ∈ J_w⟩ und dim U_J ≥ 14. Der Kern ist D ∩ (x ⊗ U_J), nach (1) über K(v) also höchstens eine Gerade (Punkt 1, Körperfrage). Das Bild hat daher Dimension ≥ 13 > 10. Widerspruch.
- Nebenbei: Liegt i in J_w, so erzwingt a_i f_i|_{P_i} = 0 schon μ = 0. Der Fall ist also mit erfasst.

**hergeleitet.** *Von f_j ∼ f_i zur Direktheit.* f_i = L_i^{-T}v. Proportionalität am generischen v heißt, dass v Eigenvektor von L_j^{-T}L_i^{T} ist. Als Polynomidentität in v, oder außerhalb einer echten abgeschlossenen Menge, erzwingt das einen skalaren Operator, also [L_j] = [L_i]. Damit liegt jedes B_i(v) im Spann der Basisvektoren y_j vom Typ [L_i]. Es folgt S_λ(v) = ⟨y_j : j Basisindex vom Typ λ⟩. Da die Typen die Basis zerlegen, ist S(v) = ⊕_λ S_λ(v). Das trägt in beiden Fällen.

## Punkt 3: Auswertung an einem einzelnen p

**hergeleitet.** ι_v(h ⊗ p) := T_{p,v}(h̃) ist für p ∈ v^⊥ wohldefiniert, denn Θ(Q) liegt identisch im Kern (p(v)z = 0). ι_v ist bilinear. Das Bild von ι_v auf H ⊗ v^⊥ ist im T_{p₁,v} + im T_{p₂,v} = R(v), also zehndimensional (E1). Dieselbe Dimension hat H ⊗ v^⊥. Also ist ι_v auf ganz H ⊗ v^⊥ injektiv, und damit auch auf jedem Teilraum H ⊗ Kp mit 0 ≠ p ∈ v^⊥. Das gilt für jedes solche p, nicht nur für ein generisches. Dots Prüfpunkt iii trägt.

**hergeleitet.** Die Hebung von h_i ist e_i, also ι_v(h_i ⊗ p) = T_{p,v}(e_i) = Z_i(p,v) = Π(L_i(p) ⊗ B_i(v)). Mit L_i = s_i L_λ wird daraus Π(L_λ(p) ⊗ s_i B_i(v)). Das trägt.

## Punkt 4: Der Schluss in §1

**hergeleitet.**
1. Fixiere v wie in Punkt 2 und ein p ≠ 0 in v^⊥. Für jeden Typ λ sind die h_i mit i ∈ λ unabhängig (Punkt 1). Daher sind die h_i ⊗ p unabhängig, und ihre Bilder unter ι_v sind es auch (Punkt 3).
2. Alle diese Bilder liegen im Bild der linearen Abbildung S_λ(v) → Q, y ↦ Π(L_λ(p) ⊗ y). Also gilt a_λ ≤ dim S_λ(v). Umgekehrt gilt dim S_λ(v) ≤ a_λ trivial, also Gleichheit.
3. Jeder Term mit invertierbarem L_i gehört zu genau einem Typ. Mit der Direktheit aus Punkt 2 folgt N = Σ_λ a_λ = Σ_λ dim S_λ(v) = d.

**gerechnet.** Nach E2 ist N ≥ 28, nach E1 ist d ≤ 15, und 28 > 15. Für den Widerspruch genügt schon N ≥ 16. E1 allein (mindestens 14 Rang-drei-Terme) reicht nicht, man braucht E2.

**hergeleitet.** *Plausibilität.* Der Schluss sagt: Die rechten Auswertungen B_i(v) aller Terme mit invertierbarem L_i wären linear unabhängig. Das wären 28 oder 29 Vektoren in Y* mit dim Y* = 15. Die früheren Zählungen in M3h §§2–3 und im CA-Transfer, etwa „mindestens neun Typen“ oder der 28er-Raum, standen damit in einem leeren Fall. Das widerspricht keiner früheren Gegenlesung, denn diese hat nur Folgerungen in diesem Fall gelesen. Dot hat recht, dass Ausnahmegruppen, Eigenrichtungen und Scheitelrechnung (§3) für den Schluss nicht nötig sind.

## Punkt 5: Abgleich der Fallliste für ⟨3,3,15⟩ ≥ 93

**übernommen (Quelle) / gerechnet.**
- Längen ≤ 91 sind durch Fable 333 ausgeschlossen (6m + 2 ab m = 7); „Schwelle 18“ §4 und „Schwelle 16“ übernehmen das.
- Bei Länge 92 fällt g ≤ 2 (dünne Rückkehr, ab m = 7).
- Für g ≥ 3 gilt g + 2ε₁ + 2Δ + t = 8, also 2Δ ≤ 5 und Δ ∈ {0, 1, 2}.
- Δ = 2 fällt nach „Schwelle 18“ §3 ab m = 11.
- Δ = 1 fällt bei m = 15 nach M3d, mit der Gegenlesung in `opus-gegenlesung-m3d.md`. „Schwelle 16“ deckt Δ = 1 nur ab m = 16.
- Δ = 0 führt nach „Unter 16“ §1 und M3e §§1–3 zwingend auf den Typ 63 + 29, nach M3f auf N ∈ {28, 29}. Diesen Typ schließen die Punkte 1–4 aus.
- Für m ≥ 16 gilt „Schwelle 16“.

Die Fallliste ist vollständig. Dots Darstellung in §1, letzter Absatz, stimmt mit ihr überein. Eine Ungenauigkeit ohne Einfluss: Dot verlinkt den Bericht „Schwelle 18“ als „Schwelle 18 / unter 28“. Gemeint ist die Datei `chatgpt-333-unter-28.md`.

## Anmerkungen ohne Einfluss auf die Urteile

- **B1.** In Dots Rekonstruktion von §1 genügt für z ≠ 0 die Injektivität von Θ. Der Verweis auf die Unabhängigkeit der 29 Abbildungen ist ebenfalls richtig.
- **B2.** M3h §1 (Kopftabelle) folgert „jeder Typ hat höchstens fünf Terme“. Das stimmt (dim H = 5), wird aber für den Schluss nicht gebraucht.
- **B3.** Der kurze Schluss braucht aus M3h nur (1), §1 und (5). Die Gruppenzählung (3), die Sektorgrößen in §2, letzter Teil, und (6) werden nicht benutzt.

## Offen

**offen.**
- Die Eingänge E1–E5 sind übernommen. E1 und E2 sind in `opus-gegenlesung-m3e-m3g.md` gegengelesen. (MM) in E3, (RI) in E4 und die Ketten in E5 habe ich hier nicht erneut gelesen. Die Kopftabelle von `fable-333-plus-eins.md` nennt 6m + 2 einen nicht gegengelesenen Beweisentwurf; ob er inzwischen gegengelesen ist, habe ich nicht nachgesehen.
- Der Grundkörperwechsel in Punkt 1 setzt voraus, dass (MM) und seine Eingänge (S1 (5), Blockbeschreibung bei Δ = 0) für jeden Körper gelten. So sind sie formuliert. Ich habe das nicht über (MM) §2 hinaus verfolgt.

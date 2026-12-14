Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung: „Yang + 1 für ⟨4,2,m⟩ für alle m ≥ 10“

Leser: Claude Code nach `erkundung/n2n/auftrag-gegenlesung-n4-alle-m.md`. Gelesen wurde `erkundung/n2n/chatgpt-moonshot-n4-alle-m.md` (im Folgenden „der Bericht“) vollständig, gegen die Eingänge in `erkundung/n2n/chatgpt-n4-beweisfassung.md` (im Folgenden „Beweisfassung“). Ich bin Leser, nicht Autor. Dieser Text setzt keinen Status.

## 1. Urteil

**[hergeleitet] trägt.** §§1–5 des Berichts leiten R_K(⟨4,2,m⟩) ≥ 6m + 2 für jeden Körper K und jedes m ≥ 10 aus den Eingängen der Beweisfassung her. Ich habe jeden Schritt von Hand nachvollzogen und keinen Fehler gefunden. Eine Reparatur ist nicht nötig. Die Abbruchregel wurde nicht ausgelöst.

**[hergeleitet]** Das Urteil gilt relativ zu den Eingängen. Welche das sind, steht in Abschnitt 3. Der Schluss hängt an genau einer Zahl: dim U_* ≥ 5, also (P5). Mit dim U_* ≥ 4 schließt keiner der beiden Zweige (Abschnitt 8). (P5) kommt aus (P_s) und damit aus (I1) mit der scharfen Schranke 1.

**[hergeleitet] Antworten auf die vier Fragen des Auftrags, kurz:**

1. Richtungsvariation (§3): Ja. (S_t), (C) und (P5) gelten für jede maximalrangige Richtung als erste Sternrichtung. Mitgeschleppt wird nur x₀. Einzelheiten in Abschnitt 5.
2. Zweig δ = 1 (§4): Die gemeinsame Bildgerade gilt auch bei j = 1, der Basiswechsel x₃ ↦ x₂ + λx₃ ist zulässig, und U_* ⊆ M folgt. Einzelheiten in Abschnitt 6.
3. Reichweite: Die Aussage des Begleitchats stimmt. Das Argument braucht nur s ≥ 2 und δ ≤ 1. Es schließt δ = 0 ab m = 6 und δ = 1 ab m = 8 aus. Einzelheiten und eine Einschränkung in Abschnitt 7.
4. (P5) am Beispiel: Beispiele mit dim D ≥ 2 gibt es bei n = 2 und n = 3, ich habe sie gebaut und gerechnet. Dort halten alle Schranken. Für n = 4 hatte ich kein Beispiel mit D ≠ 0. Einzelheiten in Abschnitt 9.

**[offen]** Was diese Lesung nicht leistet, steht in Abschnitt 11. Die drei wichtigsten Punkte: Die Eingänge habe ich in derselben Sitzung schon einmal gelesen (Pull Request #1183), diese Lesung ist davon nicht unabhängig. (P5) selbst ist bei n = 4 an keinem Beispiel gerechnet. Und der kritische Fall von (I1), ein Schnitt der Dimension genau eins, kommt in keinem meiner Beispiele vor.

## 2. Lesestand und Gelesenes

**[übernommen (Quelle: `git log` auf `main`)]** Der Bericht kam mit dem Commit `7348bea33116daac979818bd3fc1f01966c0c684` ins Repo. Auf `main` liegt er zuerst im Merge-Commit `ce7761f4cf84bdeb36e16144b614cb6de9ac918a` (Pull Request #1184). Das ist mein Lesestand. Der Bericht nennt als eigenen Lesestand `f1bb8151edb5ccd674f28af5d4727bdbc32d84b6`. Die Beweisfassung ist in beiden Ständen zeichengleich (derselbe Git-Blob `e8e96827`).

**[übernommen (Quelle: eigene Arbeit in dieser Sitzung)]** Vollständig gelesen: der Bericht, die Beweisfassung (schon für die Gesamtlesung, jetzt die Abschnitte 2.2, 3.3, 3.4, 4.1, 4.3, 5.4, 6 noch einmal), der Auftrag, `CLAUDE.md`. Nachgeschlagen:

- `erkundung/n2n/begleitchat-lesenotiz-moonshots.md`, §1, wegen der Frage zur Reichweite. Beim Öffnen stand auch der Anfang von §2 (zu ⟨5,2,5⟩) auf dem Schirm. Daran habe ich nicht gearbeitet.
- `erkundung/n2n/fable-gesamtlesung-n4.md`, mein eigener Bericht zur Beweisfassung.
- `verfahren/README.md` für das Dateiformat und als Rechendaten `verfahren/3x2x5-r25-hk71.json`, `verfahren/3x2x7-r35-hk71.json`, `verfahren/3x2x8-r40-hk71.json`, `verfahren/4x2x4-r26-s001.json`.
- `erkundung/n2n/gegenproben-n4/normal_form.py` und `probe_identities.py`, weil das neue Programm sie benutzt.

**[offen]** Nicht gelesen: `erkundung/n2n/chatgpt-n4-fastgleichheit.md`. Der Bericht zieht sie nur im dritten Absatz von §5 heran, einem Vergleich mit dem älteren Weg über (HK) und (Qshort). Dieser Absatz gehört nicht zur Herleitung, und ich beurteile ihn nicht. Yang (arXiv:2609.14393v3) habe ich für diese Lesung nicht erneut aufgeschlagen. Was ich dazu sage, stammt aus der Gesamtlesung.

**[offen] Offenlegung.** Der Auftrag und die Lesenotiz des Begleitchats enthalten schon ein Urteil („keine Lücke gefunden“). Ich habe die Lesenotiz gesehen, bevor meine Lesung abgeschlossen war. Die Lesung ist also nicht blind dagegen. Ein Projektgedächtnis habe ich nicht benutzt.

## 3. Was der Bericht aus der Beweisfassung verbraucht

**[hergeleitet]** Die Tabelle nennt jeden Eingang, den §§1–5 benutzen, die Stelle in der Beweisfassung und wovon er abhängt. Die letzte Spalte ist der Punkt, auf den es für m ≥ 10 und für die Richtungsvariation ankommt.

| Eingang | Beweisfassung | hängt ab von |
|---|---|---|
| Yangs Satz 2, R ≥ 6m + 1 | §1 | m ≥ n = 4 |
| Normalform über F = K(z), (SN), dim Q = m + 1, b injektiv, 1 ∈ 𝒜 | §2.1 | Länge r = 6m + 1 und x₀. Nicht von der Ergänzung zu einer Basis |
| (1): h ≤ l + 3 | §2.2 | Länge r = 6m + 1. l und h sind basisunabhängig (Abschnitt 5) |
| 3 ≤ ρ ≤ l ≤ m + 1 | §2.2 | nichts weiter |
| (S_t): h ≥ 2ρ + δ + t | §2.2 | lineare Algebra, für jede maximalrangige erste Sternrichtung |
| (Zahl): 3ρ + 2δ ≤ m + 7, j ≤ 2δ | §2.2 | (1), (S_t) |
| (S_y), die Rückkehrabbildungen E_y | §3.1 | nur x₀ und D |
| (C): f_i G_j = f_j G_i | §3.3 | bilinear, gilt für jedes Richtungspaar |
| (Gdim) | §3.3 | nur x₀ und D |
| (I1), (P7), (P_s) | §3.4, über (R) aus §3.1 und (QS) aus §3.2 | s ≥ 2. Nicht von m, nicht von der Länge, nicht von der Basis |
| Blockform, (MP), (MPmix) | §4.1 | F unendlich, x₁ maximalrangig |
| (Def), (BS), (D1): δ ≤ 1 | §4.1, §5.4 | (1), (S_t), (MPmix). Nicht von m, nicht von s |
| Bildgerade und Basiswechsel | §4.3 | wie dort, siehe Abschnitt 6 |

**[hergeleitet]** Nicht benutzt werden (HK), (Qshort), (Qmin), (SS/SS6), (SI), §§5.1–5.3 und die Fallbilanz §6 der Beweisfassung. Das deckt sich mit der Angabe in §0 des Berichts.

**[übernommen (Quelle: `erkundung/n2n/fable-gesamtlesung-n4.md`)]** Alle Eingänge der Tabelle habe ich in der Gesamtlesung gelesen und dort nichts gefunden, was sie kippt. Für diese Lesung habe ich zusätzlich an jeder Zeile nachgesehen, ob irgendwo m ≤ 9 oder eine besondere Wahl von x₁ eingeht. Das ist nirgends der Fall. Insbesondere benutzt §5.4 der Beweisfassung für δ ≤ 1 nur (1), (S), (Def) und (MPmix) und sagt selbst, dass keine positive Kerndimension verlangt wird.

**[hergeleitet]** Der Bericht schreibt in §1, x₁ sei „zunächst generisch maximalrangig“. Benutzt wird davon nur „maximalrangig“. Weder (Zahl) noch (D1) noch §§3–4 brauchen mehr. δ hängt zwar im Allgemeinen von x₁ ab, aber jede Aussage wird für das einmal gewählte x₁ gemacht.

## 4. Lesung von §1 und §2

**[hergeleitet] §1, Kerngröße.** Aus j ≤ 2δ folgt k = ρ + j ≤ ρ + 2δ, aus (Zahl) ρ ≤ (m + 7 − 2δ)/3. Also s = m − k ≥ (2m − 7 − 4δ)/3. Für m ≥ 10 und δ ≤ 1 ist das mindestens 3. Richtig.

**[hergeleitet] §2, (P5).** (Gdim) gibt dim U_* = dim(𝒜 ⊙ b(D)) − s, (P_s) gibt für s ≥ 2 die rechte Seite ≥ 5. U_* = Σ_x G_x(D) hängt nur von x₀ ab, weil G_x linear in x ist und G_{x₀} = 0 gilt (E_y x₀ = y liegt in D). Richtig.

**[hergeleitet] §2, (Qlo).** Aus h ≤ l + 3 und h ≥ 2ρ + δ + t folgt q = l − ρ ≥ ρ + δ + t − 3. Richtig.

**[hergeleitet] §2, Lemma 1.** Nachgerechnet in vier Schritten:

- V = U/M hat Dimension t. Die Abbildung V² → Q/I, (v, w) ↦ c₃v − c₂w, hat als Bild im c₂ + im c₃. Das ist das Bild von L modulo I und hat Dimension l − ρ = q. Ihr Kern 𝓡 hat also Dimension 2t − q.
- (C) modulo I gibt f̄_i G₁ = f̄₁ G_i = 0 für i = 2, 3, also G₁(D) ⊆ M und g₁ = 0. Ebenso gibt f₃G₂ = f₂G₃ modulo I die Gleichung c₃g₂ = c₂g₃. Für jedes y ∈ D liegt (g₂y, g₃y) in 𝓡.
- Das Bild von U_* in V ist deshalb g₂(D) + g₃(D). Es liegt in der Summe der beiden Koordinatenprojektionen von 𝓡 und hat Dimension höchstens 2(2t − q).
- Dasselbe Bild hat Dimension mindestens p_* − dim M = p_* − (k − t).

Zusammen p_* − k + t ≤ 4t − 2q, also 2q ≤ 3t + k − p_*. Mit (Qlo) folgt t ≥ 2ρ + 2δ − k + p_* − 6. Richtig. Der Beweis benutzt weder U_* = U noch eine Schranke für ein einzelnes G_i(D).

**[hergeleitet] §2, (SSk) und (SSj).** Mit p_* ≥ 5 und k = ρ + j: t ≥ ρ + 2δ − j − 1. Richtig.

**[hergeleitet]** Der Satz „t ≤ ρ nach dem ersten Büschelkoeffizienten“ in §2 ist ein Vorgriff auf §4.1 (aus Z_i = 0 folgt M = N_U ⊕ K_C und t = ρ − dim K_C). In §3 wird er nicht gebraucht.

## 5. Zweig δ = 0 (§3), die Richtungsvariation

**[hergeleitet] Erster Schritt.** Bei δ = 0 ist F₂(N) = F₃(N) = 0, also N ⊆ D, also D = N und k = ρ. Das folgt schon aus der Definition von δ, (MP) braucht man dafür nicht. Für jedes maximalrangige x gilt D ⊆ ker F_x, und beide haben Dimension m − ρ. Also ker F_x = D.

**[hergeleitet] Was gilt in einer Basis (x₀, x, w, w′) mit x maximalrangig?** Ich gehe die Eingänge von Lemma 1 einzeln durch.

- *Fest bleiben, weil sie nur von x₀ abhängen:* u, J, Q, die ganze Familie x ↦ F_x, D, U, π, die E_y, die G_x und U_*. Ebenso ρ als Maximum über X.
- *l und h.* l ist die Dimension von Σ_x im F_x. Für h betrachtet der Bericht die Abbildung Λ²V_X ⊗ U → V_X ⊗ Q, (v ∧ w) ⊗ y ↦ v ⊗ f_w(y) − w ⊗ f_v(y), mit V_X = X/Fx₀. Sie ist wohldefiniert, weil F_{x₀} = 0 ist und der Ausdruck in (v, w) bilinear ist und für v = w verschwindet, auch in Charakteristik 2. Ich habe sie auf e₁∧e₂ ⊗ v₁ + e₁∧e₃ ⊗ v₂ + e₂∧e₃ ⊗ v₃ ausgewertet: Es kommt e₁ ⊗ (f₂v₁ + f₃v₂) + e₂ ⊗ (−f₁v₁ + f₃v₃) + e₃ ⊗ (−f₁v₂ − f₂v₃) heraus, Komponente für Komponente die Formel für H aus §2.2 der Beweisfassung. h ist also der Rang einer basisfrei erklärten Abbildung.
- *(1).* h ≤ l + 3 ist damit eine Aussage über zwei Invarianten und gilt in jeder Basis.
- *(S_t).* Der Beweis in §2.2 der Beweisfassung benutzt von der Basis nichts außer den Definitionen: Die Projektion des Sternbilds H̃(U, U, 0) auf die letzten beiden Komponenten hat Bild im f_x × im f_x, ihr Kern ist (f_w(N_x) + f_w′(N_x), 0, 0), und die Projektion modulo im f_x hat auf dem ganzen Bild von H̃ den Rang t_x. Das gibt h ≥ 2 rk f_x + δ_x + t_x für jede erste Richtung. Maximalrang braucht man nur, um rk f_x = ρ zu setzen.
- *(C).* f_w G_x(y) = [μ_y ⊙ a(w) ⊙ a(x)] ist symmetrisch in (w, x) und gilt für jedes Paar von Richtungen.
- *(P5).* Betrifft nur D und U_*.
- *δ_x.* Weil ker F_x = D ist, verschwinden alle F_w darauf, also δ_x = 0. Für den Schluss ist das nicht einmal nötig: (SSk) gibt mit jedem δ_x ≥ 0 mindestens t_x ≥ 2ρ − k − 1. δ = 0 geht nur über k = ρ ein.

**[hergeleitet]** Also t_x ≥ ρ − 1 = k − 1 und dim M_x ≤ 1 für jede maximalrangige Richtung x. M_x = {u : f_w(u) ∈ im f_x für alle w} hängt nur von x₀ und x ab, nicht von den beiden Ergänzungsrichtungen. Aus (C) folgt f_w G_x = f_x G_w, die rechte Seite liegt in im f_x, also G_x(D) ⊆ M_x und rk G_x ≤ 1. Das ist (Var). Richtig.

**[hergeleitet] Dritter Schritt.** Ein fester ρ-Minor μ(x), der nicht identisch verschwindet, reicht für alle drei Auswahlen: Zu einem echten Teilraum S ⊂ X nimm eine Linearform ℓ ≠ 0 mit ℓ(S) = 0. Das Polynom μ·ℓ ist nicht null und hat über dem unendlichen Körper F eine Stelle x mit μ(x)ℓ(x) ≠ 0. Dieses x ist maximalrangig und liegt nicht in S. Dreimal angewandt, mit S = ⟨x₀⟩, ⟨x₀, x₁′⟩, ⟨x₀, x₁′, x₂′⟩, entsteht eine Basis. Mit G_{x₀} = 0 und der Linearität ist U_* = Σ_i G_{x_i′}(D), also dim U_* ≤ 3 gegen (P5). Richtig.

**[hergeleitet] Antwort auf die erste Frage.** Aus der ursprünglichen Basiswahl wird nichts mitgeschleppt außer x₀ und den Zahlen ρ, l, h, q, s, k. Die Größen t, M und die Blockform werden für jede Richtung neu gebildet, und der Bericht verlangt nicht, dass sie übereinstimmen. Die Wahl der drei Richtungen geschieht über F = K(z), nicht über K. Für endliches K ist das nötig und richtig gemacht.

## 6. Zweig δ = 1 (§4)

**[hergeleitet] Blockform und (MP).** Wie in §4.1 der Beweisfassung. Der Schur-Komplementblock λZ_g − λ²C_g(1 + λA_g)⁻¹B_g verschwindet, die Koeffizienten von λ, λ², λ³ geben Z_g = 0, C_gB_g = 0, C_gA_gB_g = 0. (MPmix) folgt aus g = f₂ + f₃ und den beiden Einzelgleichungen, ohne Bedingung an die Größe von F. Aus Z_i = 0 folgen δ = dim T, q = dim(im C₂ + im C₃), M = N_U ⊕ K_C und t = ρ − dim K_C.

**[hergeleitet] Lemma 2, auch bei j = 1.** dim T = 1. Sind beide B_i ≠ 0, so ist im B_i = T für beide, und C_iB_i = 0 gibt C_i(T) = 0. Ist B₃ = 0 und B₂ ≠ 0, so ist T = im B₂, C₂(T) = 0 aus C₂B₂ = 0 und C₃(T) = 0 aus C₃B₂ = −C₂B₃ = 0. Der Fall B₂ = 0 ist symmetrisch. Die Dimension von N_U geht nirgends ein. Also T ⊆ K_C und t ≤ ρ − 1 für j = 1 und für j = 2. Richtig. Die Beweisfassung hat (Tline) nur für j = 2, dort über die Bijektion N_U → T². Der Bericht braucht für j = 1 stattdessen (MPmix), und nur in dem Fall, dass ein B_i null ist.

**[hergeleitet] §4.2.** j ≥ 1, weil T ≠ 0 ein B_i ≠ 0 und damit N_U ≠ 0 verlangt. j ≤ 2 aus (Zahl). (SSj) gibt t ≥ ρ + 1 − j. Für j = 1 wäre ρ ≤ t ≤ ρ − 1. Also j = 2, t = ρ − 1, dim K_C = 1, K_C = T. (Qlo) gibt q ≥ 2ρ − 3, Lemma 1 gibt 2q ≤ 3(ρ − 1) + (ρ + 2) − 5 = 4ρ − 6. Also q = 2ρ − 3, l = 3ρ − 3 und h = 3ρ. Richtig. Nebenbei erzwingt Lemma 1 hier p_* = 5 genau. Von (Sat) wird danach nur q = 2ρ − 3 benutzt.

**[hergeleitet] §4.3, der Basiswechsel.** rk C_i ≤ ρ − 1, weil T im Kern liegt. Wären beide Ränge ≤ ρ − 2, so wäre q ≤ 2ρ − 4. Also hat nach Umbenennen C₂ den Rang ρ − 1. Ein (ρ − 1)-Minor von C₂ + λC₃, der bei λ = 0 nicht verschwindet, ist ein Polynom ≠ 0 in λ, also gibt es λ ≠ 0 mit rk(C₂ + λC₃) = ρ − 1. Die Ersetzung x₃ ↦ x₂ + λx₃ lässt x₀, x₁, f₁, P, N_U, I, D und U_* unberührt. T = im B₂ + im(B₂ + λB₃) und K_C = ker C₂ ∩ ker(C₂ + λC₃) bleiben dieselben Räume, also auch M. (B₂, B₂ + λB₃) entsteht aus (B₂, B₃) durch einen Isomorphismus von T². Wegen j = 2 = dim T² ist die injektive Abbildung N_U → T² bijektiv, also ist jedes neue B_i surjektiv auf T. (MP) und (C) gelten in der neuen Basis, weil sie für alle Linearkombinationen gelten. Richtig. Das ist derselbe Basiswechsel wie in §4.3 der Beweisfassung. Neu ist nur, dass „ein C_i hat Rang ρ − 1“ jetzt für jedes ρ aus der Sättigung q = 2ρ − 3 kommt und nicht aus einer Profilliste.

**[hergeleitet] §4.3, der Schluss U_* ⊆ M.** Nach dem Basiswechsel ist ker C_i = T für i = 2, 3. C_iA_iB_i = 0 und im B_i = T geben A_i(T) ⊆ ker C_i = T. Dann: M = N_U ⊕ T. Für n ∈ N_U ist f_i(n) = (B_i n, 0) ∈ T. Für τ ∈ T ist f_i(τ) = (A_iτ, C_iτ) = (A_iτ, 0) ∈ T. Unter der Identifikation I ≃ P ist T = f₁(T), also f_i(M) ⊆ f₁(T) für i = 1, 2, 3, und f₁⁻¹(f₁(T)) = T ⊕ N_U = M. G₁(D) ⊆ M gilt immer (Abschnitt 4). Dann f₁G_i(D) = f_iG₁(D) ⊆ f_i(M) ⊆ f₁(T), also G_i(D) ⊆ M. Damit U_* ⊆ M mit dim M = 3, gegen (P5). Richtig.

**[hergeleitet] Antwort auf die zweite Frage.** Alle drei genannten Stellen halten. Die Reihenfolge im Bericht ist wesentlich und stimmt: erst Lemma 2 ohne Annahme über j, dann j = 2 aus (SSj), dann die Sättigung, dann der Basiswechsel, erst danach A_i(T) ⊆ T.

## 7. §5 und die Reichweite

**[hergeleitet] §5.** Nach §1 bleiben nur δ = 0, 1 mit s ≥ 2, §3 und §4 schließen beide aus. Mit Yangs Satz 2 und der Ganzzahligkeit folgt die Aussage. Die Kontrollrechnung zum Profil (ρ, l, h, δ, k) = (5, 11, 14, 1, 7) stimmt: q = 6, (SSk) verlangt t ≥ 4, (S_t) dann h ≥ 15 > 14.

**[hergeleitet] Reichweite.** §§3–4 benutzen von m nur zwei Dinge: die Eingänge aus Abschnitt 3, die für jedes m ≥ 4 gelten, und s ≥ 2 für (P5). Die Schranke aus §1 lautet s ≥ (2m − 7 − 4δ)/3.

- δ = 0: s ≥ (2m − 7)/3, also s ≥ 2 ab m = 6. Bei m = 5 gibt die Schranke nur s ≥ 1.
- δ = 1: s ≥ (2m − 11)/3, also s ≥ 2 ab m = 8. Bei m = 7 gibt sie s ≥ 1, bei m = 6 ebenfalls s ≥ 1.

Die Aussage des Begleitchats stimmt also.

**[hergeleitet] Was bei m = 6 und 7 übrig bleibt.** Im Zweig δ = 1 schließt §4 jedes Profil mit s ≥ 2 aus. Es bleibt s ≤ 1. Bei m = 6 ist ρ = 3 und s liegt in [1, 3], also s = 1 und j = 2. Bei m = 7 ist ρ ≤ 4. Für ρ = 3 wäre s ≥ 2, also ρ = 4, s = 1, j = 2. Das sind genau die fünf Restprofile der Tabelle in §6 der Beweisfassung, die dort in §6.1 und §6.2 mit (Qmin) behandelt werden. Für m = 6 und 7 ersetzt der Bericht also in der Fallbilanz die Schritte (K5) und §5.2 der Beweisfassung, nicht aber §6.1 und §6.2. Für m = 8 und 9 ersetzt er §§5.1–5.3 ganz.

**[offen] Einschränkung.** „Zweiter Weg“ heißt nicht „unabhängiger Weg“. Beide Wege stützen sich auf (P_s), also auf (I1), (QS) und (R). Die Kette der Beweisfassung benutzt (P_s) über (K5), (Gspan) und (G6), der Bericht über (P5). Ein Fehler in (I1) träfe beide.

## 8. Wie scharf (P5) gebraucht wird

**[hergeleitet]** Ich habe in beiden Zweigen p_* = dim U_* als Parameter mitgeführt.

- δ = 0: Lemma 1 gibt t_x ≥ ρ + p_* − 6, also dim M_x ≤ 6 − p_* und dim U_* ≤ 3(6 − p_*). Ein Widerspruch entsteht nur für p_* > 3(6 − p_*), also p_* ≥ 5. Mit p_* = 4 bliebe dim U_* ≤ 6 ohne Widerspruch.
- δ = 1, j = 1: Lemma 1 gibt t ≥ ρ + p_* − 5. Gegen t ≤ ρ − 1 ist das nur für p_* ≥ 5 ein Widerspruch.

**[hergeleitet]** Der Bericht hat also keinen Spielraum in (P5). (P5) hat seinerseits keinen Spielraum in (I1): Mit einem Schnitt der Dimension 2 statt höchstens 1 gäbe (P7) nur 6 und (P5) nur 4. Die Beweisfassung hatte bei (I1) dieselbe Lage. Ich habe (I1) und die Verkürzung zu (P_s) deshalb noch einmal von Hand durchgerechnet (Text von §3.4 der Beweisfassung) und nichts gefunden.

## 9. (P5) am Beispiel

**[hergeleitet] Beispiele mit dim D ≥ 2 gibt es bei n ≤ 3.** Die Beweise von (I1), (P7) und (P_s) benutzen weder n = 4 noch die Länge der Zerlegung. Für eine Zerlegung von ⟨n,2,m⟩ beliebiger Länge mit s ≥ 2 lauten sie, wenn man dim X = n einsetzt: dim(E_y(X) + E_y′(X)) ≥ 2n − 1, dim(𝒜 ⊙ b(D)) ≥ s + 2n − 3, dim U_* ≥ 2n − 3 und s ≤ m − (2n − 3). Diese Übertragung ist meine Lesart, sie steht nicht in der Beweisfassung. Zerlegungen mit s ≥ 2 entstehen als Spaltensummen: Zwei Zerlegungen von ⟨n,2,m₁⟩ und ⟨n,2,m₂⟩ auf getrennten Spaltengruppen geben eine von ⟨n,2,m₁ + m₂⟩ mit D = D₁ ⊕ D₂. Strassens Zerlegung und die drei benutzten Hopcroft-Kerr-Zerlegungen aus `verfahren/` (m = 5, 7, 8) haben jeweils s = 1.

**[hergeleitet] Was gerechnet wurde.** Das Programm `erkundung/n2n/gegenproben-n4/kernel_pairs.py` (Anleitung in `LIESMICH-kernpaare.md` daneben) baut solche Summen, verändert sie durch zufällige Flips, vergleicht jede Variante exakt über ℤ mit dem Matrixmultiplikationstensor und berechnet s, dim Σ_y E_y(X), dim U_* und das Minimum von dim(E_y(X) + E_y′(X)) über Ebenen in D. Ergebnisse:

| Zerlegung | n, m, Länge | s | dim Σ E_y(X) (Schranke) | dim U_* (Schranke) | kleinste Paarsumme (Schranke) |
|---|---|---:|---:|---:|---:|
| Strassen + Strassen | 2, 4, 14 | 2 | 4 (3) | 2 (1) | 4 (3) |
| drei Strassen-Blöcke | 2, 6, 21 | 3 | 6 (4) | 3 (1) | 4 (3) |
| ⟨3,2,5⟩ + ⟨3,2,5⟩ | 3, 10, 50 | 2 | 6 (5) | 4 (3) | 6 (5) |
| ⟨3,2,5⟩ + ⟨3,2,7⟩ | 3, 12, 60 | 2 | 6 (5) | 4 (3) | 6 (5) |
| ⟨3,2,5⟩ + ⟨3,2,7⟩ + ⟨3,2,8⟩ | 3, 20, 100 | 3 | 9 (6) | 6 (3) | 6 (5) |
| `4x2x4-r26-s001.json` | 4, 4, 26 | 0 | – | – | – |

Jede Zeile gilt für die Summe selbst und für alle gerechneten Flip-Varianten (zwischen drei und acht je Zeile). Die Zahlen änderten sich unter Flips nie. Für Strassen + Strassen über ℚ(z) und GF(2)(z) und für ⟨3,2,5⟩ + ⟨3,2,5⟩ über ℚ(z) wurden zusätzlich (S_y), (R), die Injektivität (QS) und der Schnitt aus (I1) exakt gerechnet: Alle Gleichungen gelten, die Quadrikenabbildung hat vollen Rang, der Schnitt ist 0.

**[hergeleitet] Was das zeigt und was nicht.** Die Schranken werden nirgends verletzt. Sie werden aber auch nirgends erreicht: In allen Beispielen ist E_y(X) ∩ E_y′(X) = 0, die Paarsumme hat die volle Dimension 2n. Bei Spaltensummen liegt das an der Bauart, die Bilder liegen in verschiedenen Spaltenblöcken. Die Flips haben daran nichts geändert. Der Fall, auf den es in (I1) ankommt, ein Schnitt der Dimension genau eins gegen zwei, wird also nicht berührt. Die Rechnung ist eine Stimmigkeitsprobe der Definitionen und der Übertragung auf n ≤ 3, kein Beleg für die Schärfe von (I1).

**[hergeleitet] Warum es bei n = 4 kein Beispiel gab.** Ein Beispiel mit s ≥ 2 verlangt nach (K5) m ≥ 7, in jeder Länge. Die einzige ⟨4,2,m⟩-Zerlegung unter `verfahren/` hat m = 4 und s = 0, auch nach Flips. Eine Spaltensumme bräuchte Blöcke mit n = 4 und s ≥ 1, die ich nicht habe. Der naheliegende Ersatz, zwei ⟨2,2,m⟩-Zerlegungen auf getrennten Zeilenpaaren, hat immer D = 0: Für x = (x₀′, 0) ist a(x) = (u′, 0). Liegt a(x) ⊙ b(y) = (u′ ⊙ b′(y), 0) in J = {(u′ ⊙ b′(y*), u″ ⊙ b″(y*))}, so ist b″(y*) = 0, also y* = 0, also b′(y) = 0 und y = 0.

**[offen]** (P5) selbst, also dim U_* ≥ 5 bei n = 4, ist damit an keinem Beispiel gerechnet. Ob es ⟨4,2,m⟩-Zerlegungen mit s ≥ 2 überhaupt gibt, weiß ich nicht. Auch Lemma 1 ließ sich nicht an Daten rechnen, weil es D ≠ 0 bei n = 4 braucht.

## 10. Kleinigkeiten am Bericht

**[hergeleitet]** Keine davon berührt das Urteil.

1. Der Titel und §0 nennen m ≥ 10. Das Argument reicht weiter (Abschnitt 7).
2. §3, zweiter Schritt, sagt „alle Voraussetzungen von Lemma 1 gelten erneut“ und begründet die Invarianz von l und h. Dass auch (S_t) in der neuen Basis gilt, wird nicht ausgeschrieben. Es stimmt (Abschnitt 5).
3. §3 nennt δ = 0 in der neuen Basis als Voraussetzung. Gebraucht wird es nicht (Abschnitt 5).
4. §2 verweist für t ≤ ρ auf §4. In §3 wird t ≤ ρ nicht benutzt.
5. (Sat) führt l = 3ρ − 3 und h = 3ρ auf. Benutzt wird danach nur q = 2ρ − 3.
6. §5, dritter Absatz, vergleicht mit dem Weg über (HK) und (Qshort). Er gehört nicht zur Herleitung, ich habe ihn nicht nachgerechnet.

## 11. Grenzen dieser Lesung

**[offen]**

- Eine Sitzung, ein Modell. Dieselbe Sitzung hat die Beweisfassung gelesen (Pull Request #1183). Wo dort etwas übersehen wurde, ist es hier mit übersehen.
- Das Urteil ist relativ zu den Eingängen aus Abschnitt 3. Yangs Satz 2 und Gleichung (1) sind nicht noch einmal am Original gelesen.
- (P5) ist bei n = 4 an keinem Beispiel gerechnet. Der kritische Fall von (I1) kommt in den Beispielen bei n ≤ 3 nicht vor. Der ganze Schluss hängt an (I1) in voller Schärfe.
- Die Übertragung von (I1), (P7), (P_s) auf allgemeines n in Abschnitt 9 ist meine Lesart und nicht gegengelesen.
- Die Rangrechnungen im neuen Programm laufen modulo 2³¹ − 1 an zwei zufälligen Stellen für z. Nur der Vergleich mit dem Tensor und die Läufe mit `--symbolic` sind exakt.
- Kein Lean, keine Arbeit an ⟨5,2,5⟩, kein Fremdmodell, keine Subagenten. Keine Änderung an anderen Dateien als diesem Bericht, `kernel_pairs.py` und `LIESMICH-kernpaare.md`.

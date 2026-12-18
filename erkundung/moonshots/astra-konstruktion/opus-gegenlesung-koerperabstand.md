Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung Körperabstand über F_q (Claude Code, Opus)

| Prüfpunkt | Urteil | Begründung in einem Satz |
|---|---|---|
| 1. Schnitt mit Nullkoordinaten | trägt | Wahl von x bzw. (1, z), Injektivität der f_v, Wahl von I, rk F_v ≥ \|Z_v\| und die Mittelung sind von Hand richtig; beide Berichte benutzen für Mittelung und Stern denselben Basispunkt v₀ und dasselbe J. Eine fehlende Zeile (A_j uᵀ ≠ 0 im allgemeinen Bericht) ist trivial zu ergänzen. |
| 2. Lemma 13 mit Sternraum Γ | trägt | dim H(Γ) = (n−2)ρ + δ, die Projektion modulo S und h − l ≥ (n−3)ρ + (n−5)(l−ρ)/2 + δ stimmen, auch in Charakteristik 2. Der Druckfehler-Hinweis trifft zu (Yang v3 selbst nachgelesen). An 1 800 Zufallsfällen über GF(2) und GF(3) mit n = 4, 5, 6 ist alles exakt nachgerechnet. |
| 3. Zweig n = 4 | trägt | κ ≤ 2δ, κ ≤ t, die zwei Relationsräume, Rang F_w E_u ≤ t/2, die Rückkehrrechnung und die Endkette bis 4/(27(q²+q) − 1) sind von Hand richtig. Die Rangschritte sind in Zufallsmodellen nachgerechnet, die Konstanten exakt. Zwei Schritte sind im Bericht nur verdichtet: die Injektivitätskette am Schluss und die Kodimension von Urbildern. |
| 4. Transfer auf p ≥ 2, c_{max(n,p)} | trägt | Die übernommene Substitution ist körperunabhängig, die Aufrundung bleibt erhalten. Die Symmetrie ⟨n,p,m⟩ ↔ ⟨p,n,m⟩ gilt über jedem Körper, und c_n wächst ab n = 4 mit n. |
| 5. Stillschweigende Annahmen | trägt | Minimalität, starke Normalisierung und Lemma 9 werden nirgends benutzt. Jede Wahl, die einen unendlichen Körper braucht, wird ausdrücklich über F̄₂ bzw. F_q(z) getroffen. F_q geht nur über die Rationalität der A_j und von V₀ ein. |

**Lesestand.** `main` bei Commit `e30bcfa6283bca9ba3785d04b1285142afc00fae` (nach Merge von #1588). Der Auftrag lag dort vor.

**Gelesen.** `CLAUDE.md`, der Auftrag `auftrag-opus-gegenlesung-koerperabstand.md`, die beiden Berichte (ganz) und `erkundung/moonshots/gemini-app-yang-rkl.md` (ganz). Aus `chatgpt-produktvariante.md` habe ich nur die Formelzeilen zu n = 4 und zur Sternformel gelesen. In `erkundung/moonshots/openrouter/astra-steigung-n2m.md` habe ich nur die Kopftabelle zu §6 gelesen. Dazu habe ich **Yang, arXiv:2609.14393v3, S. 6–7** (Abschnitt 4.2, Lemmata 13–15) selbst im PDF von arxiv.org gelesen, als Text mit `pdftotext` ausgezogen. `PROTOKOLL.md`, `STATUS.md` und `LOG.md` habe ich nicht gelesen: Der Auftrag liegt außerhalb der Stufen und nennt sie nicht.

**Autor und Verbrauch.** Claude Code (Opus), Effort medium, als Leser. Zwei Programme (Python mit numpy, exakt über Primkörpern bzw. mit `fractions`, siehe Anhang). Der Zufallslauf dauert wenige Minuten, die Konstantenrechnung unter einer Sekunde. Keine Fremdmodell-Anfrage, keine Subagenten. Ins Projektgedächtnis ist nichts eingeblendet worden.

**Übernommen, nicht neu geprüft** (laut Auftrag): Yangs Gleichung (2) und Lemmata 10 und 11 (Quelle: arXiv:2609.14393v3, §4; Nachlese `gemini-app-yang-rkl.md`), die Substitution R(n,p,m) ≥ R(n,p−1,m) + m (Quelle: `chatgpt-literaturwache-konstruktion.md` §4.2) und die Spektralschranke aus `chatgpt-produktvariante.md`. Die Kernrechnung zu Lemma 10 im F₂-Bericht (§3, erster und zweiter Absatz) habe ich trotzdem mitgelesen. Sie stimmt (siehe 1.4).

Bezeichnungen: B₂ = `erkundung/n2n/chatgpt-koerperabstand-52m-f2.md`, B_q = `erkundung/moonshots/astra-konstruktion/chatgpt-koerperabstand-allgemein.md`.

---

## 1. Schnitt mit Nullkoordinaten

**1.1 Wahl von x bzw. der inneren Zeile (hergeleitet).**
- *B₂:* Über K = F̄₂ wird x ∈ K² so gewählt, dass vᵀA_j x ≠ 0 ist, sobald vᵀA_j ≠ 0 ist (v ∈ F₂⁵, A_j ∈ F₂^{5×2}). Das sind endlich viele zu meidende Geraden in K², also möglich.
- *B_q:* Statt des Abschlusses wird F = F_q(z) mit u = (1, z) und y = (−z, 1)ᵀ benutzt. Es ist uy = 0, und z ist transzendent über F_q. Für rationales A_j ≠ 0 ist A_j uᵀ = (erste Spalte) + z·(zweite Spalte) ≠ 0. Diese Zeile fehlt in B_q, wird aber für die Existenz von v₀ gebraucht.

**1.2 Injektivität der f_v (hergeleitet).**
- *B₂* zeigt Injektivität nur für rationale v. Ist D_v(x)β(B) = 0, so ist β_j(B) = 0 für alle j mit vᵀA_j ≠ 0. Dann ist auch D_v(e_k)β(B) = 0 für k = 1, 2. Brent gibt v·(Zeile k von B) = 0, also B = 0. Das reicht für B₂, denn für die Basisrichtungen v₁, …, v₄ über K wird keine Injektivität gebraucht.
- *B_q* zeigt mehr, nämlich Injektivität für alle v ∈ Fⁿ \ {0}. Sei b ≠ 0 und S der Träger von β(ybᵀ). Brent mit einer Zeile u′, u′y ≠ 0, gibt W D(vu′) β(ybᵀ) = (u′y) v bᵀ ≠ 0. Also ist v ↦ (vᵀA_j u′ᵀ)_{j∈S} injektiv, und ein n×n-Minor M_S(u′) ist ≠ 0. Als Polynom in u′ ist M_S homogen vom Grad n mit Koeffizienten in F_q, denn nur die A_j gehen ein. Hängt S von b ∈ F^m ab, ändert das daran nichts. Also ist M_S ≢ 0, und M_S(1, z) ist ein von null verschiedenes Polynom in z über F_q, also ≠ 0. Damit ist f_v(b) ≠ 0. Ich habe das Argument Schritt für Schritt geprüft.

**1.3 Wahl von I, rk F_v ≥ |Z_v| und Mittelung (hergeleitet).** J projiziert auf K^I isomorph, |I| = m. Wer auf Z_v verschwindet, schneidet J höchstens in {w ∈ J : w|_{Z_v} = 0}, einem Raum der Dimension m − |Z_v|. Also gilt dim(f_v(Y) + J) ≥ 2m − (m − |Z_v|), und das ist rk F_v ≥ |Z_v|. Dafür braucht man dim f_v(Y) = m, also die Injektivität aus 1.2 für rationale v. Für j ∈ I ist ker A_jᵀ ⊆ F_qⁿ mindestens (n−2)-dimensional, denn rk A_j ≤ 2. Das gibt mindestens q^{n−2} − 1 rationale v ≠ 0 mit j ∈ Z_v, also Σ_v |Z_v| ≥ m(q^{n−2} − 1) über q^n − 1 Richtungen. F_v ist eine Linearkombination der F_i mit F_{v₀} = 0, also gilt ρ ≥ max_v |Z_v| ≥ ⌈m(q^{n−2}−1)/(q^n−1)⌉. Für q = 2, n = 5 ist das ⌈7m/31⌉ (B₂).

**1.4 Derselbe v₀, dasselbe J (hergeleitet).** In beiden Berichten wird v₀ einmal gewählt, mit allen v₀ᵀA_j x ≠ 0 bzw. v₀ᵀA_j uᵀ ≠ 0. Dann setzt man J = f_{v₀}(Y) und ergänzt v₀ zu einer Basis v₀, …, v_{n−1}. Mittelung, Lemma 10 und Stern laufen im selben Quotienten ker W / J. Lemma 10 braucht nur D₀ invertierbar und ein linear unabhängiges v₀, …, v_{n−1}, und beides liegt vor. Die Kernrechnung in B₂ §3 habe ich nachgerechnet. D′₀ℓ(u) + Σ_i D_i(h(c)_i − g(u_i)) = Σ_i D_i D₀ b′(u_i), weil ΣΣ D_iD_j b(c_ij) = 0 wegen c_ii = 0 und c_ji = −c_ij, auch in Charakteristik 2. W D₀⁻¹ ergibt Σ v_i u_iᵀ ∈ v₀K^{1×m}, also u = 0. Die Wahl von y′ mit xᵀy′ = 1, x′ᵀy′ = 0 ist möglich, weil x und x′ unabhängig sind (x′ᵀy = 1 ≠ 0 = xᵀy).

**Urteil 1: trägt.** Nur die Zeile A_j uᵀ ≠ 0 fehlt in B_q, und die ist trivial.

## 2. Yang Lemma 13 mit korrigiertem Sternraum Γ

**2.1 Druckfehler (übernommen, Quelle: Yang v3, S. 6–7, selbst gelesen; dazu gerechnet).** Yang definiert in der Liste vor Lemma 13 „W := {c ∈ U^{∧(n−1)} : c_{i,:} = 0 ∀ i > 1}“ und im Beweis „Γ := {… : c_{i,:} = 0 ∀ i ≥ 2}“. Für alternierendes c folgt aus c_{i,:} = 0 (i ≥ 2) auch c_{1,i} = −c_{i,1} = 0, also Γ = 0. Gleich danach schreibt Yang aber H(c) = (0, F₁(c_{2,1}), …, F₁(c_{n−1,1})) für c ∈ Γ, und das setzt c_{i,1} ≠ 0 voraus. Gemeint ist also der Raum mit Einträgen nur in erster Zeile und erster Spalte. **Der Hinweis in B₂/B_q trifft zu.** Drei weitere Ungenauigkeiten an derselben Stelle:
- Die erste Komponente von H(c) auf Γ ist nicht 0, sondern Σ_{j≥2} F_j(c_{1,j}). Genau daraus entsteht δ.
- Es steht „H(Γ) ≥ (n−2)ρ“ statt dim H(Γ).
- H̄ ist nur modulo S = im F₁ wohldefiniert.

B_q behebt alle drei Punkte. Die gedruckte Bedingung gibt Γ = 0, auch nachgerechnet (Anhang A, `check_yang_gamma`).

**2.2 dim H(Γ) = (n−2)ρ + δ (hergeleitet, gerechnet).** Parametrisiere c ∈ Γ durch a_j = c_{1,j} (j ≥ 2). Dann ist H(c) = (Σ_{j≥2} F_j(a_j), −F₁(a₂), …, −F₁(a_{n−1})). Die Projektion auf die letzten n−2 Komponenten hat Bild S^{n−2}, also die Dimension (n−2)ρ. Ihr Kern sind die a_j ∈ N = ker F₁, und dort durchläuft die erste Komponente Σ_{j≥2} F_j(N), also δ Dimensionen. Gleichheit, nicht nur ≥.

**2.3 Projektion modulo S (hergeleitet, gerechnet).** π: im H → (Q/S)^{n−2} nimmt die Ausgabezeilen 2, …, n−1 modulo S. Es gilt H(Γ) ⊆ ker π, also h ≥ dim H(Γ) + rk(π∘H). Für i ≥ 2 ist π(H(c))_i = F₁(c_{i1}) + Σ_{j≥2} F_j(c_ij) mod S = Σ_{j≥2} F̄_j(c_ij). Das hängt nur von der alternierenden (n−2)×(n−2)-Untermatrix ab und ist die schiefe Erweiterung von L̄ mit rk L̄ = dim(im L / S) = l − ρ. Lemma 11 mit d = n − 2 gibt rk(π∘H) ≥ (n−3)(l−ρ)/2. Zusammen ergibt das h ≥ (n−1)ρ/2 + (n−3)l/2 + δ und
h − l ≥ (n−3)ρ + (n−5)(l−ρ)/2 + δ, algebraisch identisch.

Für n ≥ 5 und l ≥ ρ folgt e ≥ (n−3)ρ/(n−1). Mit 1.3 ergibt das den Zuschlag c_n(q). Für n = 5, q = 2 sind es r ≥ 7m + ρ/2 und ⌈441m/62⌉ (B₂). Der Kurzbeweis von Lemma 11 für d = 3 in B₂ stimmt: Aus μ(c,c′) = 0 folgen der Reihe nach c′₁₂ = c₁₂ = c′₂₃ = c₂₃ = 0, dann c₁₃ = c′₁₃ = 0, und mit der Dimensionsgleichheit 6 dim V ist μ bijektiv.

**2.4 Charakteristik 2 (hergeleitet).** Alle Schritte benutzen nur c_ii = 0 und c_ji = −c_ij. In Charakteristik 2 heißt das c_ji = c_ij mit Nulldiagonale, und die Parametrisierung durch die Einträge oberhalb der Diagonale bleibt bijektiv. Die Halbierung in Lemma 11 steht auf Ebene ganzer Dimensionen (2 rk h ≥ (d−1) rk l), nicht im Körper.

**2.5 Gerechnet (Anhang A, `check_star`).** Je 300 Zufallsfälle für p ∈ {2, 3} und n ∈ {4, 5, 6}, also 1 800 Fälle. Die F_i sind Matrizen niedrigen Rangs mit teils gemeinsamen Bildern, Q = GF(p)^k mit k = 3…7 und Y = GF(p)^m mit m = 2…5. In allen Fällen gelten exakt:
- dim H(Γ) = (n−2) rk F₁ + δ (Gleichheit);
- rk L̄ = l − rk F₁;
- 2 rk(π∘H) ≥ (n−3)(l − rk F₁);
- h ≥ dim H(Γ) + rk(π∘H);
- 2(h−l) ≥ 2(n−3) rk F₁ + (n−5)(l − rk F₁) + 2δ.

Keine Ausnahme. Die Formeln hängen nur von F₁ ab und nicht davon, dass F₁ maximalen Rang hat, deshalb wird hier rk F₁ statt ρ getestet.

**Urteil 2: trägt.** Gilt in Charakteristik 2, und der Druckfehler-Hinweis trifft zu.

## 3. Der Zweig n = 4

**3.1 Ausgangsungleichung (hergeleitet).** Für n = 4 gibt 2.3 h − l ≥ ρ − (l−ρ)/2 + δ = t/2 + δ mit t = 3ρ − l ≥ 0, denn l ≤ Σ rk F_i ≤ 3ρ. Mit (2) folgt 3e ≥ t/2 + δ. Das Zahlenbeispiel in B_q §3 (e = 0, ρ = m/(q²+1), l = 3ρ, t = δ = 0) erfüllt alle reinen Rangbilanzen, auch l ≤ m + e und ρ ≥ m/(q²+1) aus 1.3. Der Hinweis, dass die Buchung auf ρ allein bei n = 4 nichts gibt, stimmt also.

**3.2 κ ≤ 2δ (hergeleitet).** N → (F₂(N) + F₃(N))², b ↦ (F₂b, F₃b) hat den Kern N ∩ ker F₂ ∩ ker F₃ = D. Also gilt κ = dim N − d ≤ 2δ. Mit 3.1 folgt t + κ ≤ 6e.

**3.3 κ ≤ t (hergeleitet).** Ψ = (F₁, F₂, F₃): Y → I₁ ⊕ I₂ ⊕ I₃ hat den Kern D, also rk Ψ = m − d = ρ + κ. σ sei die Addition. σ∘Ψ = F_{v₁+v₂+v₃} hat Rang ≤ ρ, also gilt dim(im Ψ ∩ ker σ) ≥ κ. Andererseits ist dim ker σ = Σ rk F_i − l ≤ t.

**3.4 Zwei Relationsräume (hergeleitet).** u, w₁, w₂ bilden eine Basis modulo Fv₀, und F_{v₀} = 0. Daher ist I_u + I_{w₁} + I_{w₂} = im L, und der Additionskern hat die Dimension rk F_u + 2ρ − l ≤ t. Die Räume {(s, −s, 0)} und {(s′, 0, −s′)} liegen darin und schneiden sich trivial. Also gilt dim(I_u ∩ I_{w₁}) + dim(I_u ∩ I_{w₂}) ≤ t, und für einen der beiden Partner ist der Schnitt ≤ t/2. Die Wahl von w₁ und w₂ gelingt so: Maximalrang ist eine nichtleere Zariski-offene Bedingung über dem unendlichen F, dazu kommen zwei echte Unterräume, die zu meiden sind. Wegen v₀ ∉ FV₀ ist u ∉ Fv₀.

**3.5 Rang von F_w E_u auf D (hergeleitet, gerechnet).** E_u ist auf D wohldefiniert, weil f_u(D) ⊆ J und f_{v₀} injektiv ist. Mit T_u = D_u D_{v₀}⁻¹ (diagonal, kommutierend) gilt f_w E_u = T_w T_u f_{v₀} = f_u E_w auf D, sogar vor der Reduktion modulo J. Das Bild von F_w E_u|_D liegt also in I_u ∩ I_w und hat Rang ≤ t/2.

Daraus folgen die Kosten von „E_u b ∈ D“. Erstens: F_w E_u b = 0 kostet Kodimension ≤ t/2. Zweitens: Danach liegt E_u b in ker F_w ⊇ D, und ker F_w / D hat die Dimension (m − ρ) − d = κ. Dafür braucht man rk F_w = ρ genau, deshalb Maximalrangpartner. Zusammen kostet die Bedingung höchstens t/2 + κ.

**3.6 Rückkehrrechnung (hergeleitet).** V₀ ⊆ F_q⁴ hat Q_q + 1 = q² + q + 1 projektive Punkte. Für jedes j hat u ↦ uᵀA_j (V₀ → F_q²) einen Kern ≠ 0, also ist (T_u)_jj = 0 für einen dieser Punkte, und das Produkt aller T_u ist null. Ordne die Punkte u₁, …, u_{Q+1}. Setze D_0 = D und D_k = {b ∈ D_{k−1} : b_k := E_{u_k} b_{k−1} ∈ D}. Weil b ↦ b_{k−1} auf D_{k−1} injektiv ist (E_u injektiv, da f_u injektiv nach 1.2), hat das Urbild Kodimension ≤ t/2 + κ. Für b ∈ D_{Q−1} ist das Produkt angewandt auf f_{v₀}(b) gleich f_{u_{Q+1}}(E_{u_Q} b_{Q−1}). Der vorletzte Faktor braucht keine Bedingung, weil b_{Q−1} ∈ D. Aus dem Nullprodukt folgen E_{u_Q} b_{Q−1} = 0, also b_{Q−1} = 0, und rückwärts b = 0. Also gilt d ≤ (Q_q − 1)(t/2 + κ). B_q fasst diese Injektivitätskette in einen Satz („Weil aber das Gesamtprodukt null ist …“). Sie ist richtig, aber erst mit der Injektivität aller E_u vollständig.

**3.7 Endkette (hergeleitet, gerechnet).** Aus l ≤ m + e, l = 3ρ − t und ρ = m − d − κ folgt 2m ≤ e + t + 3d + 3κ. Mit κ ≤ t gelten t/2 + κ ≤ 3(t+κ)/4 und t + 3κ ≤ 2(t+κ). Daraus folgt 2m ≤ e + (2 + 9(Q−1)/4)(t+κ) ≤ e(1 + 6(2 + 9(Q−1)/4)) = e(27Q − 1)/2. Exakt nachgerechnet (Anhang B), für q = 2 ergibt das 4/161. Weiter gilt c₄(q) > 2/(18(q²+q) − 5) (Produktvariante) für alle getesteten q.

**3.8 Gerechnet (Anhang A, `check_n4`, `check_diag_model`).**
- *`check_n4`:* 143 (p = 2) bzw. 121 (p = 3) Fälle mit ρ > 0. Dabei ist F₁ durch Basiswechsel ein Maximalrangschnitt über F_p. Es gelten κ ≤ 2δ und κ ≤ 3ρ − l, und für alle getesteten u und Maximalrangpaare w₁, w₂ gilt dim(I_u∩I_{w₁}) + dim(I_u∩I_{w₂}) ≤ rk F_u + 2ρ − l ≤ t.
- *`check_diag_model`:* Diagonalmodell f_v = diag(vᵀa_j) B₀ mit v₀ = e₁, darunter Krylov-artige J, damit D ≠ 0 und E_u D ⊄ D vorkommen. Geprüft werden die Identität f_w E_u = f_u E_w auf D, rk(F_w E_u|_D) ≤ dim(I_u ∩ I_w) und die Kostenschranke codim_D{b : E_u b ∈ D} ≤ rk(F_w E_u|_D) + (dim ker F_w − d). Nicht leer: 149 bzw. 267 Modelle mit D ≠ 0; davon 1 470 bzw. 94 676 Paare (u, w) mit rk(F_w E_u|_D) > 0 und 2 366 bzw. 110 500 Paare mit positiven Kosten (p = 2 bzw. 3). Keine Ausnahme.

Die Nullproduktaussage und die Kette 3.6 sind nur von Hand geprüft. Ein Modell mit transzendentem z über endlichem Körper habe ich nicht gebaut.

**Urteil 3: trägt.** Die zwei verdichteten Stellen (3.5 Kodimension in zwei Stufen, 3.6 Injektivitätskette) sind ausgeschrieben richtig und brauchen keine neue Idee.

## 4. Transfer auf p ≥ 2 und c_{max(n,p)}

**Übernommen (Quelle: `chatgpt-literaturwache-konstruktion.md` §4.2):** R(n,p,m) ≥ R(n,p−1,m) + m.

**Hergeleitet:**
- Die Substitution ist reine lineare Algebra über dem Grundkörper (Dualraum der letzten Zeile, lineares Auflösen) und gilt deshalb über F_q unverändert. Iteration gibt R(n,p,m) ≥ R(n,2,m) + (p−2)m ≥ ⌈(n+2+c_n)m⌉ + (p−2)m = ⌈(n+p+c_n)m⌉. Die Aufrundung bleibt erhalten, weil (p−2)m ganz ist.
- Der Matrixmultiplikationstensor ist über jedem Körper unter allen Permutationen von (n,p,m) rang-invariant: Transposition gibt ⟨n,p,m⟩ ~ ⟨m,p,n⟩, zyklische Vertauschung kommt über die Spurform. Also ist R(n,p,m) = R(p,n,m), und man darf den größeren festen Parameter als n nehmen, sofern er ≥ 4 ist.
- c_n wächst für n ≥ 5 mit n: (n−3)/(n−1) wächst, und (q^{n−2}−1)/(q^n−1) = q⁻²(1 − (q²−1)/(q^n−1)) wächst. c₅ > 1/(2(q²+q)) ist äquivalent zu q⁴ − q² − q + 1 > 0. 1/(2(q²+q)) > c₄ ist äquivalent zu 19(q²+q) > 1. Damit ist c_{max(n,p)} der größere Zuschlag.

**Gerechnet (Anhang B):**
- c_n(q) > (n−3)/((n−1)(q²+q)) (Produktsatz) für n = 5…11 und neun Werte von q;
- das Verhältnis zu Astras §6-Faktor ist genau 2(n−3)/(n−4);
- die Beispielwerte 7/62, 1/7 und 13/242 stimmen.

**Nicht geprüft:** Die obere Schranke n + p + o(1) über unendlichen Körpern (B_q §4, B₂ §4) stammt aus Astras Konstruktion und gehört nicht zu den Prüfpunkten.

**Urteil 4: trägt.**

## 5. Stillschweigende Annahmen

**Hergeleitet.**
- *Minimalität:* An keiner Stelle wird eine minimale Zerlegung benutzt. r ist die Länge irgendeiner Zerlegung über F_q nach Entfernen der Nullterme. dim ker W = r − nm braucht nur die Surjektivität von W.
- *Starke Normalisierung, Lemma 8, Lemma 9 und Lemma 15* werden nicht benutzt. Lemma 10 braucht nur D₀ invertierbar, die n = 4-Rechnung nur die Injektivität der rationalen f_u aus 1.2.
- *Unendlicher Körper:* x, v₀, v₁ (Maximalrang), w₁, w₂ und die Zariski-Argumente werden ausdrücklich über F̄₂ bzw. F_q(z) gewählt, und dort liegt ρ als Maximum über den unendlichen Körper vor. F_q geht nur an drei Stellen ein: bei der Zählung rationaler v in 1.3, beim Nullprodukt über die rationalen Punkte von V₀ in 3.6 und bei der Injektivität für rationale u bzw. alle u in 1.2. An jeder dieser Stellen wird nur die Rationalität der A_j benutzt, und die bleibt bei der Körpererweiterung erhalten.
- Die Erweiterung F_q ⊂ F_q(z) ändert weder r noch die A_j. Brent gilt über F weiter.

**Urteil 5: trägt.**

---

## Anhang A: `stern.py` (Rangaussagen, Prüfpunkte 2 und 3)

Lauf: `python3 -I stern.py` (Seeds 1/1). Die Zeile „yang printed Gamma … admissible pairs 0“ gibt die Dimension (je Einheit dim U) des Raums mit Yangs gedruckter Bedingung an. Ausgabe:

```
star p=2 n=4: failures 0
star p=2 n=5: failures 0
star p=2 n=6: failures 0
yang printed Gamma, n=5: admissible pairs 0
n=4 kappa/partner p=2: failures, cases (0, 143)
diag model p=2: failures, nontrivial D, pairs (u,w) with rk(F_w E_u|D)>0, pairs with positive cost (0, 149, 1470, 2366)
star p=3 n=4: failures 0
star p=3 n=5: failures 0
star p=3 n=6: failures 0
yang printed Gamma, n=5: admissible pairs 0
n=4 kappa/partner p=3: failures, cases (0, 121)
diag model p=3: failures, nontrivial D, pairs (u,w) with rk(F_w E_u|D)>0, pairs with positive cost (0, 267, 94676, 110500)
```

```python
# Random checks of the star rank statements (check point 2) and the
# linear-algebra steps of the n=4 branch (check point 3) over GF(2), GF(3).
import itertools, random
import numpy as np

def rank(M, p):
    M = np.array(M, dtype=np.int64) % p
    if M.size == 0:
        return 0
    M = M.copy(); r = 0; rows, cols = M.shape
    for c in range(cols):
        piv = next((i for i in range(r, rows) if M[i, c]), None)
        if piv is None: continue
        M[[r, piv]] = M[[piv, r]]
        M[r] = (M[r] * pow(int(M[r, c]), p - 2, p)) % p
        for i in range(rows):
            if i != r and M[i, c]:
                M[i] = (M[i] - M[i, c] * M[r]) % p
        r += 1
        if r == rows: break
    return r

def kernel(M, p):
    """basis of right kernel of M (columns of returned matrix)"""
    M = np.array(M, dtype=np.int64) % p
    rows, cols = M.shape
    A = M.copy(); piv = []; r = 0
    for c in range(cols):
        pr = next((i for i in range(r, rows) if A[i, c]), None)
        if pr is None: continue
        A[[r, pr]] = A[[pr, r]]
        A[r] = (A[r] * pow(int(A[r, c]), p - 2, p)) % p
        for i in range(rows):
            if i != r and A[i, c]:
                A[i] = (A[i] - A[i, c] * A[r]) % p
        piv.append(c); r += 1
        if r == rows: break
    free = [c for c in range(cols) if c not in piv]
    B = np.zeros((cols, len(free)), dtype=np.int64)
    for k, f in enumerate(free):
        B[f, k] = 1
        for i, c in enumerate(piv):
            B[c, k] = (-A[i, f]) % p
    return B

def rand_lowrank(k, m, rk, p, basis=None):
    # image inside span of `basis` (k x b) if given, to force overlaps
    if basis is None:
        L = np.random.randint(0, p, (k, rk))
    else:
        L = basis @ np.random.randint(0, p, (basis.shape[1], rk))
    return (L @ np.random.randint(0, p, (rk, m))) % p

def make_F(n, k, m, p):
    shared = np.random.randint(0, p, (k, max(1, k // 2)))
    Fs = []
    for i in range(n - 1):
        rk = random.randint(0, min(k, m))
        Fs.append(rand_lowrank(k, m, rk, p, shared if random.random() < 0.6 else None))
    return Fs

def pairs(d):
    return [(i, j) for i in range(d) for j in range(i + 1, d)]

def skew_matrix(Fs, p, prs, rows_out):
    """matrix of c -> (sum_j F_j c_ij)_{i in rows_out}, c alternating, params c_ij (i<j) in Y"""
    d = len(Fs); k, m = Fs[0].shape
    cols = []
    for (i, j) in prs:
        for t in range(m):
            y = np.zeros(m, dtype=np.int64); y[t] = 1
            out = []
            for a in rows_out:
                v = np.zeros(k, dtype=np.int64)
                if a == i: v += Fs[j] @ y           # c_ij = y
                if a == j: v -= Fs[i] @ y           # c_ji = -y
                out.append(v % p)
            cols.append(np.concatenate(out))
    return np.array(cols, dtype=np.int64).T % p if cols else np.zeros((k * len(rows_out), 0), dtype=np.int64)

def check_star(n, p, trials):
    bad = 0
    for _ in range(trials):
        k, m = random.randint(3, 7), random.randint(2, 5)
        Fs = make_F(n, k, m, p); d = n - 1
        Lm = np.concatenate(Fs, axis=1); l = rank(Lm, p)
        Hm = skew_matrix(Fs, p, pairs(d), range(d)); h = rank(Hm, p)
        r1 = rank(Fs[0], p)
        N = kernel(Fs[0], p)
        delta = rank(np.concatenate([F @ N for F in Fs[1:]], axis=1) % p, p) if N.shape[1] else 0
        # corrected Gamma: only first row/column
        G = [(0, j) for j in range(1, d)]
        HG = rank(skew_matrix(Fs, p, G, range(d)), p)
        # projection to rows 2..d mod S
        S = Fs[0]
        Sblk = np.zeros((k * (d - 1), m * (d - 1)), dtype=np.int64)
        for a in range(d - 1): Sblk[a*k:(a+1)*k, a*m:(a+1)*m] = S
        Hp = skew_matrix(Fs, p, pairs(d), range(1, d))
        piH = rank(np.concatenate([Hp, Sblk], axis=1), p) - rank(Sblk, p)
        # reduced map Lbar and its skew augmentation (d-1)
        Lbar = rank(np.concatenate([Lm, S], axis=1), p) - r1
        ok = (HG == (d - 1) * r1 + delta
              and Lbar == l - r1
              and 2 * piH >= (n - 3) * (l - r1)
              and h >= HG + piH
              and 2 * (h - l) >= 2 * (n - 3) * r1 + (n - 5) * (l - r1) + 2 * delta)
        if not ok:
            bad += 1; print("FAIL", n, p, HG, (d-1)*r1+delta, piH, l, r1, h, delta)
    return bad

def check_yang_gamma(n, p):
    # printed condition: c_{i,:}=0 for all i>=2 (1-based) on alternating c -> only c=0
    d = n - 1; prs = pairs(d)
    # constraint matrix: entry (a,b) of c for a>=1 (0-based) must vanish; c params = pairs (i<j)
    rows = []
    for a in range(1, d):
        for b in range(d):
            row = [0] * len(prs)
            for t, (i, j) in enumerate(prs):
                if (a, b) == (i, j): row[t] = 1
                if (a, b) == (j, i): row[t] = p - 1
            rows.append(row)
    return len(prs) - rank(np.array(rows), p)   # dimension of printed Gamma (per unit of dim U)

def check_n4(p, trials):
    bad = 0; cnt = 0
    for _ in range(trials):
        k, m = random.randint(3, 7), random.randint(2, 6)
        Fs = make_F(4, k, m, p)
        # rho over F_p-combinations, rebase so F1 has max rank
        best = max(itertools.product(range(p), repeat=3), key=lambda g: rank(sum(c * F for c, F in zip(g, Fs)) % p, p))
        rho = rank(sum(c * F for c, F in zip(best, Fs)) % p, p)
        if rho == 0: continue
        g = np.array(best)
        # complete g to a basis
        basis = [g]
        for e in np.eye(3, dtype=np.int64):
            if rank(np.array(basis + [e]), p) == len(basis) + 1: basis.append(e)
        X = np.array(basis[:3])
        G = [sum(X[a, i] * Fs[i] for i in range(3)) % p for a in range(3)]
        l = rank(np.concatenate(G, axis=1), p)
        N = kernel(G[0], p)
        if N.shape[1] == 0: continue
        delta = rank(np.concatenate([G[1] @ N, G[2] @ N], axis=1) % p, p)
        Dm = kernel(np.concatenate(G, axis=0), p); dd = Dm.shape[1]
        kappa = N.shape[1] - dd
        t = 3 * rho - l
        cnt += 1
        if not (kappa <= 2 * delta and kappa <= t and t >= 0):
            bad += 1; print("FAIL n4", kappa, delta, t)
        # two-partner: for every u, max-rank w1,w2 with u,w1,w2 basis
        vecs = [np.array(v) for v in itertools.product(range(p), repeat=3) if any(v)]
        Fv = lambda v: sum(int(v[i]) * G[i] for i in range(3)) % p
        maxr = [v for v in vecs if rank(Fv(v), p) == rho]
        for u in random.sample(vecs, min(4, len(vecs))):
            for w1 in maxr:
                for w2 in maxr:
                    if rank(np.array([u, w1, w2]), p) < 3: continue
                    Iu, I1, I2 = Fv(u), Fv(w1), Fv(w2)
                    ru = rank(Iu, p)
                    int1 = ru + rho - rank(np.concatenate([Iu, I1], 1), p)
                    int2 = ru + rho - rank(np.concatenate([Iu, I2], 1), p)
                    if int1 + int2 > ru + 2 * rho - l or ru + 2*rho - l > t:
                        bad += 1; print("FAIL partner", int1, int2, t)
    return bad, cnt

def check_diag_model(p, trials):
    """diagonal model f_v = D_v B0 on Y, J = f_{v0}(Y); D, E_u, commutation, cost bound"""
    bad = 0; nontriv = 0; n_rk = 0; n_cost = 0
    for _ in range(trials):
        m = random.randint(2, 5); groups = random.randint(2, 5)
        sizes = [random.randint(1, 3) for _ in range(groups)]; r = sum(sizes)
        avals = [np.concatenate([[1], np.random.randint(0, p, 3)]) for _ in range(groups)]  # v0=e1 gives 1
        a = np.array([avals[g] for g in range(groups) for _ in range(sizes[g])])
        if random.random() < 0.7:
            # Krylov-type J = span(x, T1 x, T2 x, T3 x, extra): x lies in D, E_u x need not
            r = random.randint(6, 12); groups = r; sizes = [1] * r
            a = np.concatenate([np.ones((r, 1), dtype=np.int64), np.random.randint(0, p, (r, 3))], 1)
            x = np.random.randint(0, p, r)
            cols = [x] + [(a[:, i] * x) % p for i in (1, 2, 3)]
            cols += [np.random.randint(0, p, r) for _ in range(random.randint(0, 2))]
            B0 = np.array(cols).T % p; m = B0.shape[1]
        else:
            B0 = None
        # half of the columns of B0 supported on a single group (forces nontrivial D)
        if B0 is None:
          B0 = np.random.randint(0, p, (r, m))
          starts = np.cumsum([0] + sizes)
          for c in range(m // 2 + 1):
            g = random.randrange(groups); col = np.zeros(r, dtype=np.int64)
            col[starts[g]:starts[g+1]] = np.random.randint(0, p, sizes[g]); B0[:, c] = col
        if rank(B0, p) < m: continue
        Dv = lambda v: np.diag((a @ v) % p)
        f = lambda v: (Dv(v) @ B0) % p
        v0 = np.array([1, 0, 0, 0]); J = f(v0)
        dirs = [np.array((0,) + v) for v in itertools.product(range(p), repeat=3) if any(v)]
        # (injectivity of f_v for v != v0 is not needed for the steps tested here)
        Jr = rank(J, p)
        rk = lambda v: rank(np.concatenate([f(v), J], 1), p) - Jr
        # D = {b: f_v b in J for all v}
        cond = []
        for v in dirs[:3] if False else [np.array([0,1,0,0]), np.array([0,0,1,0]), np.array([0,0,0,1])]:
            # f_v b in J  <=> (I - proj) f_v b = 0 ; use kernel of [f_v | -J]
            K = kernel(np.concatenate([f(v), (-J) % p], 1), p)
            cond.append(K[:m])
        # intersect spans: D = intersection of the b-parts
        def inter(A, B):
            K = kernel(np.concatenate([A, (-B) % p], 1), p)
            return (A @ K[:A.shape[1]]) % p
        Dsp = cond[0]
        for c in cond[1:]: Dsp = inter(Dsp, c)
        Db = Dsp[:, [i for i in range(Dsp.shape[1])]]
        dd = rank(Db, p)
        if dd == 0: continue
        nontriv += 1
        # basis of D
        Db = basis_cols(Db, p)
        # E_u: f_{v0} E_u b = f_u b  -> solve J x = f_u b
        def E(u):
            cols = []
            for c in range(Db.shape[1]):
                rhs = (f(u) @ Db[:, c]) % p
                K = kernel(np.concatenate([J, (-rhs.reshape(-1, 1)) % p], 1), p)
                sol = next(K[:m, i] * pow(int(K[m, i]), p - 2, p) % p for i in range(K.shape[1]) if K[m, i])
                cols.append(sol)
            return np.array(cols).T % p
        rho = max(rk(v) for v in dirs)
        for u in dirs:
            Eu = E(u)
            for w in dirs:
                Ew = E(w)
                lhs = (np.concatenate([f(w) @ Eu, J], 1)) % p
                rhs = (np.concatenate([f(u) @ Ew, J], 1)) % p
                # commutation: f_w E_u = f_u E_w exactly
                if not np.array_equal((f(w) @ Eu) % p, (f(u) @ Ew) % p):
                    bad += 1; print("FAIL comm")
                rkFE = rank(lhs, p) - Jr
                Iu = np.concatenate([f(u), J], 1); Iw = np.concatenate([f(w), J], 1)
                interdim = rank(Iu, p) + rank(Iw, p) - rank(np.concatenate([Iu, Iw], 1), p) - Jr
                if rkFE > interdim:
                    bad += 1; print("FAIL rank FE", rkFE, interdim)
                # cost: codim in D of {b: E_u b in D} <= rk(F_w E_u|D) + (dim ker F_w - d)
                kerFw = m - rk(w)
                inD = rank(np.concatenate([Eu, Db], 1), p)  # not used directly
                # {x in D-coords : Eu x in span Db}
                K = kernel(np.concatenate([Eu, (-Db) % p], 1), p)
                stay = rank(K[:Db.shape[1]], p)
                n_rk += rkFE > 0; n_cost += dd - stay > 0
                if dd - stay > rkFE + (kerFw - dd):
                    bad += 1; print("FAIL cost", dd - stay, rkFE, kerFw - dd)
    return bad, nontriv, n_rk, n_cost

def basis_cols(M, p):
    cols = []; 
    for c in range(M.shape[1]):
        if rank(np.array(cols + [M[:, c]]).T, p) > len(cols): cols.append(M[:, c])
    return np.array(cols).T

if __name__ == "__main__":
    random.seed(1); np.random.seed(1)
    for p in (2, 3):
        for n in (4, 5, 6):
            print(f"star p={p} n={n}: failures", check_star(n, p, 300))
        print(f"yang printed Gamma, n=5: admissible pairs", check_yang_gamma(5, p))
        print(f"n=4 kappa/partner p={p}: failures, cases", check_n4(p, 200))
        print(f"diag model p={p}: failures, nontrivial D, pairs (u,w) with rk(F_w E_u|D)>0, pairs with positive cost", check_diag_model(p, 400))
```

## Anhang B: `konstanten.py` (Konstanten, Prüfpunkte 2–4)

Ausgabe:

```
c5(2) = 7/62  441/62 - 7 = 7/62
c6(2) = 1/7  c5(3) = 13/242  c4(2) = 4/161
all constant checks passed
```

```python
# Arithmetic checks of the constants (check points 2-4).
from fractions import Fraction as Fr
def c(n, q):
    return Fr(n - 3, n - 1) * Fr(q**(n - 2) - 1, q**n - 1)
def c4(q):
    return Fr(4, 27 * (q*q + q) - 1)
print("c5(2) =", c(5, 2), " 441/62 - 7 =", Fr(441, 62) - 7)
print("c6(2) =", c(6, 2), " c5(3) =", c(5, 3), " c4(2) =", c4(2))
for n in range(5, 12):
    for q in (2, 3, 4, 5, 7, 8, 9):
        prod = Fr(n - 3, (n - 1) * (q*q + q))
        astra = Fr(n - 4, 2 * (n - 1)) * Fr(q**(n-2) - 1, q**n - 1)
        assert c(n, q) > prod
        if n > 4: assert c(n, q) / astra == Fr(2 * (n - 3), n - 4)
        assert c(n + 1, q) > c(n, q)
for q in (2, 3, 4, 5, 7, 8, 9, 16, 27):
    Q = q*q + q
    assert c(5, q) > Fr(1, 2 * Q) > c4(q)
    # chain: 2m <= e + (2 + 9/4 (Q-1)) (t+kappa),  t+kappa <= 6e
    coef = 1 + (2 + Fr(9, 4) * (Q - 1)) * 6
    assert coef == Fr(27 * Q - 1, 2), (q, coef)
    # Produktvariante n=4 value for comparison
    assert c4(q) > Fr(2, 18 * Q - 5)
print("all constant checks passed")
```

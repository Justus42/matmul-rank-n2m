Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung „Familie ⟨4,2,m⟩: Yang + 2 einheitlich ab m = 16“

Auftrag: `erkundung/n2n/auftrag-opus-gegenlesung-familie-4m.md`. Gegenstand: `erkundung/n2n/chatgpt-familie-4m-einheitlich.md` (im Folgenden „Bericht“).

## 0. Gesamturteil

**Urteil: trägt.** An keinem der sechs Prüfpunkte habe ich eine Lücke gefunden, die einen Schluss kippt. Eine Reparatur war nicht nötig. Relativ zu den übernommenen Eingängen (§8) gilt also: Für jeden Körper und jedes m ≥ 16 hat ⟨4,2,m⟩ keine Zerlegung der Länge 6m + 2. Zusammen mit G1 folgt R(⟨4,2,m⟩) ≥ 6m + 3. Der Schluss benutzt weder (HK) noch eine Annahme über D₀ noch eine Zahl, die nur bei m = 10 stimmt. In §7 stehen sieben Präzisierungen.

**hergeleitet.** Die Zusatzrechnung (§6) bestätigt die Zahlenseite. Mit genau den Bedingungen des Berichts ist der Rest für 16 ≤ m ≤ 40 leer, und bei m = 15 bleibt genau (8,17,21,0,7). Für m = 11, …, 15 bleiben 32, 19, 8, 4 und 1 Fünftupel. Die Spalte „roh“ aus `opus-familie-4m-yang2.md` ist in jedem dieser m eine Teilmenge davon. Die Differenz erklären Werkzeuge, die der Bericht nicht benutzt.

**übernommen (Quelle: Git).** Lesestand ist `e2eac2b3fb54ba0b40688a386b50f79bd9f5fc3f` („Ablage Familie 4m einheitlich, Nachtrag 525 Rest, Auftrag Gegenlesung“). Das ist der erste Commit auf `main`, der den Auftrag enthält. Er kam mit dem Merge `81c4059` (#1293) auf `main`, und von diesem Merge ist mein Zweig abgezweigt. Zwischen beiden Commits unterscheidet sich nur `erkundung/n2n/opus-gegenlesung-525-rest-tv.md`, das ich nicht gelesen habe.

**übernommen (Quelle: Dateien am Lesestand).** Gelesen habe ich:
- `CLAUDE.md`, den Auftrag;
- den Bericht vollständig;
- `opus-kette-4210-63.md` vollständig (Kettentabelle G1–G22, §4 zu G8);
- `chatgpt-4210-schlupf-zwei.md` vollständig, besonders §3;
- meine Gegenlesung `opus-gegenlesung-4210-schlupf-zwei.md` §§0–9;
- `opus-familie-4m-yang2.md` vollständig, dazu `opus-familie-4m-programme/familie.py` und `details.py`;
- zur Kontrolle der Eingänge: `chatgpt-laenge-6m2-m10.md` §§0–3.1, `chatgpt-moonshot-4210.md` §§2–4.2, `chatgpt-moonshot-n4-alle-m.md` §§1–2, `chatgpt-n4-beweisfassung.md` §§2.2–4.1, und in `chatgpt-4210-schlupf-eins.md` die Stellen zu (FR-V), (STR) und (VAR).

`begleitchat-lesenotiz-familie-4m.md` habe ich nicht gelesen. Die Lesung sollte nicht von fremden Urteilen über den Bericht ausgehen. Ins Projektgedächtnis eingeblendete Prüfurteile habe ich nicht gesehen.

**offen.** Diese Lesung ist keine Prüfung im Sinne von Abschnitt 5 des Protokolls und keine Lean-Formalisierung. Sie setzt keinen Status. Die Eingänge in §8 habe ich nicht erneut hergeleitet.

**Notation.** Wie im Bericht: k_U = m − s, j = k_U − ρ, q₀ = l − ρ, υ = l + 6 − h, p = 0, 3, 5 für s = 0, 1, ≥ 2. Für eine Scheibe Z ist q = dim R_Z(z) − m und ε der Hüllenzuwachs. Weiter γ = dim AD^∨ − dim D^∨ und d = Δ − γ.

## 1. Prüfpunkt 1: Lemma 1 (§2)

**Erste Lücke: keine.**

**hergeleitet ((ZB) ohne m und ohne D₀).** Jede Zeile von (ZB) habe ich auf ihre Herkunft zurückverfolgt:
- υ ≥ 0 und l ≤ m + 2 kommen aus G4 und aus L ⊆ Q.
- j ≤ 2δ, δ ≤ 2j, h ≥ 2ρ + δ + t und q₀ ≤ 2t sind (Zahl) und (S_t) aus Beweisfassung §2.2.
- q₀ ≤ 2ρ − max(δ, j) und δ ≤ 3 kommen aus der Büschelblockform (Kette §§4.2–4.3).
- Die erste (C+)-Ungleichung ist Moonshot alle m, Lemma 1.

In keiner dieser Herleitungen steht m außer in k_U = m − s und dim Q = m + 2, und D₀ kommt nicht vor. Lemma 1 von Moonshot alle m ist ein Relationsraumargument in U/M_* und gilt für jedes k und jedes p_*.

**hergeleitet (zweite (C+)-Ungleichung, beliebiges m, ohne D₀ = 0).** Für maximalrangiges x sei M_x = {u : f_w(u) ∈ im f_x für alle w}. Die Kopplung f_w G_x = f_x G_w gibt G_x(D) ⊆ M_x mit dim M_x = k_U − t_x. Auf einer nichtleeren offenen Menge ist t_x = t. Drei solche Richtungen ergänzen x₀ zu einer Basis, und wegen G_{x₀} = 0 gilt U_* = Σ G_{x_i}(D). Daraus folgt p ≤ p_* ≤ 3(k_U − t). Benutzt werden nur die Kopplung, G_{x₀} = 0 und die Halbstetigkeit von Rängen, also weder m noch D₀ (wie Kette §4.6).

**hergeleitet (Bildgeradeninvarianz, ohne D₀ = 0).** Ich bin die acht Schritte aus Kette §4.5 erneut durchgegangen. Benutzt werden (MP), (MPmix), (Line), die Kopplung und p_* ≥ 5 bei s ≥ 2. Die Schranke p_* ≥ 5 ist (P_s) mit (Gdim): dim(A b(D)) ≥ s + 5 aus (I1), (P7) und der Projektion auf s − 2 Koordinaten. (I1) und (P7) beruhen auf (QS) für ein beliebiges 0 ≠ y ∈ D. (QS) ist die Injektivität auf Sym²X mit dim X = 4 und hängt weder von m noch von D₀ ab. Der innere Kern D₀ tritt erst in (HK) und (Qshort) auf (Beweisfassung §3.5), und die benutzt der Bericht nicht.

**hergeleitet (die Zeilen von (AB)).** Mit a = ρ − t ≥ 0 und b = 2t − q₀ ≥ 0, also l = ρ + 2t − b und k_U = ρ + j:
- (S_t) als l + 6 − υ ≥ 2ρ + δ + t ergibt υ ≤ 6 − δ − a − b.
- q₀ ≤ 2ρ − max(δ, j) als 2t − b ≤ 2ρ − max(δ, j) ergibt max(δ, j) ≤ 2a + b.
- (C+) erste mit p = 5 als 2(2t − b) ≤ 3t + ρ + j − 5 ergibt 5 ≤ a + j + 2b.
- (C+) zweite mit p = 5 ergibt 5 ≤ 3(ρ + j − t) = 3(a + j).

**hergeleitet (s ≥ 2 ab m = 15).** (Lmin) folgt aus q₀ ≤ 2t ≤ 2(h − 2ρ − δ) mit h = l + 6 − υ. Mit ρ ≥ m − s − 2δ wird daraus l ≥ 3m − 3s − 4δ − 12 + 2υ. Bei s ≤ 1 und δ ≤ 3 folgt l ≥ 3m − 27, mit l ≤ m + 2 also m ≤ 14. Ab m = 15 gilt daher s ≥ 2 und p = 5. Die Zusatzrechnung findet bei m = 15 unter (ZB) als kleinstes s genau 2 (§6).

**hergeleitet (die vier δ-Fälle).** Angenommen υ ≥ 3. Dann gilt δ + a + b ≤ 3.
- δ = 0: Es folgt j = 0, a ≥ 2 und a + 2b ≤ a + 2(3 − a) = 6 − a ≤ 4 < 5.
- δ = 1: Die Bildgerade gibt 2a + b ≥ 4, zusammen mit a + b ≤ 2 also a = 2 und b = 0. Dann ist a + j + 2b ≤ 4.
- δ = 2: a + j + 2b ≤ a + (2a + b) + 2b ≤ 3(a + b) ≤ 3.
- δ = 3: a = b = 0 widerspricht δ ≤ 2a + b.

Die Zeile 5 ≤ 3(a + j) trägt nur bei δ = 0, die Bildgerade nur bei δ = 1. Lemma 1 trägt.

## 2. Prüfpunkt 2: (N) und (SB) in m-Form (§3.1)

**Erste Lücke: keine.**

**hergeleitet ((KW), (AK)).** Θ: L³ → AP/P ist wohldefiniert, weil q_i ℬ ⊆ P. Θ ist surjektiv und annulliert im H, denn die sechs Terme heben sich paarweise auf. Daraus folgt dim AP/P ≤ 3l − h. A ⊗ (𝒦/P) → A𝒦/AP ist surjektiv, also dim A𝒦/AP ≤ 4λ mit λ = m + 2 − l. Insgesamt dim A𝒦 ≤ (m + l) + (3l − h) + 4(m + 2 − l) = 5m + 8 − h. Das stimmt.

**hergeleitet ((N)).** Sei κ ∈ ker(MŴ) und ζ = Ŵκ ∈ ker M. Für generisches v mit invertierbarem q_v setze w = Σ q_{x_i} d_{y_i}. Dann gilt q_v w = Σ q_{x_i}(c_v b(y_i) + q_v d_{y_i}), weil Σ q_{x_i} c_v b(y_i) = c_v · Mζ = 0. Die Klammern liegen nach (B4) in 𝒦, also q_v w ∈ A𝒦. Außerdem Ŵw = −ζ. Weil 𝒦 ⊆ (A𝒦)/q_v, liegt die ganze Faser Ŵ^{-1}(ker M) in (A𝒦)/q_v. Die Menge der v mit q_v ker(MŴ) ⊆ A𝒦 ist ein Unterraum, der eine offene Menge enthält, also ganz X. Dualisieren ergibt AD^∨ ⊆ H^∨. Normiert wird nur mit den Einheiten u_t, deshalb hat M denselben Kern wie M_z. Dass Ŵ surjektiv ist, folgt aus W(ȧb) = I, also dim H^∨ = rk M = dim P = m + l.

**hergeleitet ((SB)).** Bei r = 6m + 2 ist dim D^∨ = r − dim A𝒦 = m − 6 + h + η₁ + η₂ und Δ = (m + l) − dim D^∨ = l + 6 − h − η₁ − η₂. Also gilt Δ + η₁ + η₂ = υ. Weder s noch D noch D₀ kommen vor. D^∨ ist der Annulator von A𝒦 und hat mit dem Rückkehrkern nichts zu tun. Die Annahme D₀ = 0 in Moonshot 4210 §2 dient nur dem Filter (RG) dort. Die §§3.1–3.2 von Moonshot 4210 sind schon in m und e allgemein geschrieben, und der Bericht setzt e = 2 richtig ein.

**hergeleitet ((F)).** Für φ ∈ R_z gilt φ = ψ ∘ M, also φŴ ∈ row(MŴ). Weiter ist ⟨φŴ, c_x b(y)⟩ = φ(W(ȧ(x)b(y))) = φ(x ⊗ y) und ⟨φŴ, q_x b(y)⟩ = φ(W(a(x)b(y))) = 0. Das stimmt.

## 3. Prüfpunkt 3: (RH) und (PZ+-a) in m-Form (§§3.2–3.3)

**Erste Lücke: keine.**

**hergeleitet ((RH)).** Der Beweis ist der aus Schlupf zwei §3.1. Ich habe ihn dort in meiner Gegenlesung §2 gelesen, mit 10 als einziger Stelle für m.
- Die Injektivität der Rückkehr V ⊗ D_V^+(v) → Y gibt n′ dim D_V^+(v) ≤ m.
- dim ℒ_V^+ = n′m − (m + l_V^+) = m(n′ − 1) − l_V^+.

Die Striktheit gilt für n′ ≥ 3 unabhängig von m. Im Gleichheitsfall wäre dim R_* = b_* = ρ_V^+, die Gruppenzerlegung gäbe dim ℒ_V^+ ≤ b_*, und (n′ − 1)b_* ≤ b_* erzwingt b_* = 0, also ℒ_V^+ = 0. Die Fassung im Bericht ist eine Skizze. Die ausgeschriebene Fassung ist (STR) in Schlupf eins §2.1 (Präzisierung 4).

**hergeleitet ((PZ+-a)).**
- Für jedes 0 ≠ w ∈ Z hat der Hüllenstern Rang q + ε. Daraus folgen dim N_w^+ = m − q − ε und, nach (RH) mit n′ = 2, q + ε ≥ ⌈m/2⌉.
- Der Transport ist richtig. Der Vektor x ⊗ E_y^+ w − w ⊗ E_y^+ x ist konstant und liegt in ℒ_Z(z), also liegt er in ℒ_Z^+ (Präzisierung 2). Damit ist N_{w₁}^+ ⊕ N_{w₂}^+ = Y₀^+ mit Dimension 2(m − q − ε).
- (VAR) im Bericht als Schur-Komplement: In Blockform T_w = diag(I_q, 0) hat T_w + τT_x Rang q + rk(τS − τ²R(I + τP)^{-1}Q′). Nach Division durch τ und Auswertung bei τ = 0 folgt rk S ≤ ρ − q, und S ist die Abbildung ker T_w → N_v^*.
- Danach gilt dim B_x ≤ (m − dim Y₀^+) + 2(ρ − q) = 2ρ − m + 2ε und l − q = dim G_z ≤ 4ρ − 2m + 4ε.
- Die rechte Seite ist 2[(2(q + ε) − m) + 2(ρ − q)] ≥ 0, also ist G_z = 0 eingeschlossen.

Der Koeffizient 4 vor ε stammt aus zwei Kernrichtungen und zwei Ergänzungsrichtungen, wie der Bericht sagt.

**hergeleitet (Frage des Auftrags: gilt der maximale Sternrang ρ auch für die nachträglich gewählte konstante Scheibe?).** Ja. Benutzt wird ρ an drei Stellen: in q ≤ ρ, in (VAR) für alle Kombinationen T_w + τT_x und in ρ_X^+ = ρ bei m = 16, υ = 0. Der Rang des intrinsischen Sterns an (v, x) ist rk[M(v, ·) | M(x, ·)] − m, also nach unten halbstetig in (v, x). Sein Maximum ρ_max über X × X wird auf einer nichtleeren Zariski-offenen Menge angenommen. Die Bedingung „max_x rk(v, x) = ρ_max“ an v ist ein nicht identisch verschwindendes Polynom in v mit Koeffizienten in k(z)[x]. Weil k unendlich ist, hat es eine konstante Nichtnullstelle. Der Bericht wählt x₀ in dieser Menge (§1). Dann ist ρ = rk f₁ = ρ_max. Alle (ρ + 1)-Minoren der Sternmatrix verschwinden also identisch als Polynome in (v, x) und damit auch über jeder Erweiterung, insbesondere über F(τ) in (VAR). Die Scheibe Z darf deshalb ganz speziell sein. Die übrigen Eingänge verlangen von x₀ nur endlich viele weitere offene Bedingungen (Einheit u, generische Werte von s, δ, t), und alle zusammen sind erfüllbar. Die Begründung im Bericht ist knapp, aber richtig (Präzisierung 1).

Wichtig ist auch, dass x₀ durch die Wahl von Z nicht verändert wird. Ändert man x₀, dann werden u, Ŵ, A, 𝒦, D^∨ und T nur koordinatenweise mit Einheiten umskaliert. Der Funktionalraum R_T ⊆ R_z, die Blockpartition und damit die Wahl von Z bleiben gleich.

## 4. Prüfpunkt 4: (BLOCK), RP links, statische Restriktion, Lemma 2 (§3.4)

**Erste Lücke: keine.**

**hergeleitet (allgemeiner Teil).** (BLOCK), (RP links), die statische Restriktion und (ENV) habe ich in Schlupf zwei §§3.3–3.4 gelesen (meine Gegenlesung §§4–5). m tritt dort nicht auf. Kneser arbeitet in F^r für beliebiges r, RP auf X* mit dim X = 4, und die Scheibenwahl ist Geometrie in k⁴. Die Blockpartition bleibt beim Ersetzen von z durch w erhalten, weil die Projektoren Einträge 0 und 1 haben.

**hergeleitet (Zusatz 1: d = 1 bei Δ ≤ 1 ergibt ε = 0).**
1. Aus Δ = γ + d ≤ 1 und d = 1 folgt γ = 0.
2. (BLOCK) gibt dim A_I = 1 für jeden Block, also q_x|_I ∈ F·1_I und a_t = u_t λ auf I.
3. Nach RP links und T_I ≠ 0 gilt S_I ≠ 0. Also ist V_{I,z} = Fℓ mit konstantem ℓ, und jede Zeile des Blocks ist statisch.
4. Die statische Restriktion gibt R_T|_{Z⊗Y} ⊆ C_Z für jede konstante Scheibe Z.
5. Die einzige Ergänzungszeile r_t hat den festen Koeffizientenraum ⟨A_t, C_t⟩ mit Dimension höchstens zwei. Sein Annulator in k⁴ hat Dimension mindestens zwei, und dort lässt sich Z wählen. Dann ist a_t|_Z ≡ 0.
6. Wegen R_z = R_T + F r_t folgt R_Z(z) = R_T|_Z ⊆ C_Z ⊆ R_Z(z). R_Z(z) ist also konstant, und ε = 0.

Eine weitere Bedingung an Z gibt es nicht, weil kein Block linke Dimension größer als eins hat. Der Zusatz trägt.

**hergeleitet (Zusatz 2: Δ = 0 ergibt Konstanz von R_z).**
1. Aus Δ = 0 folgt D^∨ = H^∨, also T = H^∨, γ = 0 und R_T = R_z.
2. Wie oben ist jeder Block statisch.
3. Statische Restriktion mit Z = X: Für ζ ∈ ker M_z ist (ȧb)(ζ)_t = (β_t/(α_t + zβ_t))(M_zζ)_t = 0 auf jedem Block. Nach (B4) gilt ζ = W((ȧb)(ζ)), und jedes φ_w ∈ R_w hat φ_w W mit Träger in der Vereinigung der Blöcke. Daraus folgt φ_w(ζ) = 0.
4. Sei C′ der Annulator der Koeffizienten einer polynomialen Basis von ker M_z. Er ist konstant und liegt in R_z. Es gilt R_w ⊆ C′ ⊗ k(w), und Umbenennen gibt R_z = C′ ⊗ F.

Der Zusatz trägt. Er ersetzt (KON) aus G17 und die Dualklassifikation G16 vollständig, denn die Fälle mit Δ ≤ 1 laufen nur über (BLOCK).

**hergeleitet (Vollständigkeit von Lemma 2 bei Δ ≤ 1).** Die Fälle sind:
- Δ = 0: ε = 0 für jede konstante Scheibe.
- Δ = 1, γ = 1, d = 0: ein Zweierblock, also eine Bedingung, und ε ≤ d = 0.
- Δ = 1, γ = 0, d = 1: Zusatz 1.

Damit gibt es bei Δ ≤ 1 stets eine Scheibe mit ε = 0.

## 5. Prüfpunkt 5: (FAM) und die Grenzfälle (§4)

**Erste Lücke: keine.**

**hergeleitet ((FAM)).** Aus (PZ+_m) folgt l ≤ q + 4ρ − 2m + 4ε ≤ 5ρ − 2m + 4υ, denn ε ≤ Δ − γ ≤ Δ ≤ υ. Mit (Lmin) folgen ρ ≥ m − 6 + δ − υ, l ≥ 3m − 30 + 5δ − υ und mit l ≤ m + 2 schließlich 2m ≤ 32 − 5δ + υ. Ab m ≥ 18 widerspricht das υ ≤ 2. Die Scheibe existiert, weil Δ ≤ υ ≤ 2 nach Lemma 1 gilt.

**hergeleitet (m = 17).**
1. (FAM) erzwingt δ = 0 und υ = 2. Daraus folgen j = 0, k_U = ρ ≥ 9 und l ≥ 3ρ − 8.
2. Mit l ≤ 19 folgen ρ = 9 und l = 19, also q₀ = 10 und h = 23.
3. Aus q₀ ≤ 2t und h ≥ 2ρ + t folgt t = 5. Außerdem ist s = 8 ≥ 2, also p = 5.
4. (C+) verlangt 20 ≤ 15 + 9 − 5 = 19. Widerspruch.

**hergeleitet (m = 16).**
1. (FAM) erzwingt δ = 0, also j = 0 und k_U = ρ.
2. Ist ρ ≥ 11 − υ, dann folgt l ≥ 21 − υ > 18. Mit ρ ≥ 10 − υ bleibt also nur ρ = 10 − υ.
3. Untere und obere Schranke an l fallen dann zusammen: 3(10 − υ) − 12 + 2υ = 18 − υ = 5(10 − υ) − 32 + 4υ. Also l = 18 − υ, q₀ = 8 und h = 24 − 2υ.
4. Aus q₀ ≤ 2t und h ≥ 2ρ + t folgt t = 4.

Damit bleiben drei Fälle:
- υ = 2: (8,16,20,0,8). (C+) verlangt 16 ≤ 15. Widerspruch.
- υ = 1: (9,17,22,0,7). Hier gilt Δ ≤ 1, also gibt es eine Scheibe mit ε = 0. (PZ+-a) verlangt l ≤ 5ρ − 32 = 13. Widerspruch. Die (C+)-Ungleichung allein schließt hier nicht, denn 16 ≤ 16.
- υ = 0: (10,18,24,0,6). Hier gilt Δ = 0, also ist R_z konstant, R_X^+ = R_z und ρ_X^+ = ρ (§3). Die Syzygie hat Dimension 3m − l = 30 > 0. Das strikte (RH) verlangt 30 < 30. Widerspruch. (PZ+) allein schließt hier nicht, denn l ≤ 5ρ − 32 = 18.

**hergeleitet (zweiter Weg bei υ = 0).** Dieser Fall schließt auch ohne Striktheit. Die erste Ungleichung von (RH) auf V = X gibt 4 dim D_X^+(v) ≤ m. Bei konstantem R_z ist D_X^+(v) der gemeinsame Kern zur Normierungsrichtung v. Für generisches konstantes v ist seine Dimension s, denn x₀ und v liegen beide in der offenen Menge, auf der die Kerndimension minimal ist. Es folgt 4s ≤ m, aber 24 ≤ 16 ist falsch. Das ist (FR) aus (KON) und steht im Bericht als erste (RH)-Ungleichung schon bereit (Präzisierung 5).

**hergeleitet.** Die Zahlenseite habe ich unabhängig nachgerechnet (§6). Mit genau den Bedingungen des Berichts ist der Rest für 16 ≤ m ≤ 40 leer. Zur Gegenprobe:
- ohne die Striktheit bei Δ = 0 bleibt bei m = 16 genau (10,18,24,0,6);
- ohne beide Sonderfälle bei Δ ≤ 1 bleiben (9,17,22,0,7) und (10,18,24,0,6);
- bei m = 17 ist der Rest in beiden Varianten leer.

Das ist genau die Rolle, die der Bericht den drei Werkzeugen zuschreibt. Einen Gleichheitsfall, der über eine gerundete Schranke verloren ginge, habe ich nicht gefunden. Gerundet wird nur in q + ε ≥ ⌈m/2⌉, und (FAM) benutzt diese Schranke nicht.

## 6. Prüfpunkt 6 und Zusatzrechnung

### 6.1 Entbehrliche Glieder

**Erste Lücke: keine.**

**hergeleitet.** Benutzt werden:
- G1 (`n4_rank_ge`, m ≥ 10) für Längen ≤ 6m + 1 und für Nullterme bei Länge 6m + 2;
- G2 und G3 in m-Form;
- G4;
- G6;
- G7 nur als (Line) innerhalb der Bildgerade;
- G8 (δ ≤ 3, (B+) erste Ungleichung, Bildgerade, (C+) zweite Ungleichung);
- G9 und G10;
- G15 ohne das Punktklassenlemma und ohne (ZS);
- G20 mit (RH), (PZ+-a), (BLOCK), RP links, statischer Restriktion und (ENV).

Keine dieser Stellen enthält eine Zahl, die nur bei m = 10 stimmt, und keine benutzt D₀.

**hergeleitet (Antwort auf die Frage des Auftrags).** Die Behauptung des Berichts stimmt:
- G11 und G12 sind entbehrlich, weil D₀ nirgends vorkommt.
- Von G13 werden weder k ≥ 5 noch h ≤ 4k − 10 gebraucht, und G14 auch nicht. Die Zahlbedingungen (ZB) sind eine Teilmenge der Bedingungen von G4–G10.
- G16 ersetzt Lemma 2.
- G17–G19 sowie G21 und G22 werden als Ausschlüsse einzelner Profile nicht gebraucht.
- G5 (ρ ≥ 3) wird ebenfalls nicht gebraucht.

Einen Vorbehalt zur Lesart gibt es (Präzisierung 4). Als Werkzeuge gehen Teile von G18 und G19 doch ein, nämlich (FR-V), (ROOT-V) und (STR) aus Schlupf eins §2.1, (VAR) aus Schlupf eins §3.2 und (RP) aus rho7 §2.1. Sie stecken in der Form, in der G20 und der Bericht sie neu führen. Ich habe sie in den Gegenlesungen zu Schlupf eins, rho7 und Schlupf zwei als m-frei gelesen. Gebraucht werden diese allgemeinen Teile, nicht die Profillisten dieser Glieder.

**hergeleitet (hängt ein Eingang doch an m = 10 oder D₀ = 0?).** Nein. Die einzigen Stellen der Kette, die an m = 10 hängen, sind die Brücke (dim Y = 10 = dim Sym²X), Astras Modell und die Einzelfallargumente von G17 Ansatz 2, G18 §§3.3/3.5, G19, G21 §2.5 und SAT4. Keine davon wird benutzt. D₀ = 0 steckt nur in (HK), im Filter (RG) von Moonshot 4210 §2 und in G13. Auch die braucht der Bericht nicht.

### 6.2 Zusatzrechnung

**hergeleitet.** Das Programm `erkundung/n2n/opus-gegenlesung-familie-4m-programme/zaehlung.py` ist reines Python 3. Aufruf im Programmverzeichnis: `python3 -I zaehlung.py`. Eine Laufzeit dauert etwa zehn Sekunden. Die volle Ausgabe steht in `ausgabe.txt` daneben. Es zählt Fünftupel (ρ, l, h, δ, s), zu denen es t, Δ, γ und ε gibt, sodass genau die folgenden Bedingungen des Berichts gelten:
- **Universum:** 0 ≤ s ≤ m, 0 ≤ ρ ≤ k_U, ρ ≤ l ≤ m + 2, dazu die Definitionsgrenzen h ≤ min(3k_U, 3l) und t ≤ k_U. Ohne diese beiden Grenzen ändert sich keine Menge.
- **(ZB)** vollständig, wie in §2 des Berichts, einschließlich δ ≤ 3, dazu (Lmin).
- **Zustände:** 0 ≤ Δ ≤ υ aus (SB) und 0 ≤ γ ≤ Δ. Bei Δ ≥ 3 gibt es keinen Test, aber das kommt nicht vor, denn (ZB) allein gibt für 11 ≤ m ≤ 40 schon υ ≤ 2.
- **Δ = 2:** (PZ+-a) für ein q mit 0 ≤ q ≤ ρ und ein ε mit 0 ≤ ε ≤ Δ − γ.
- **Δ ≤ 1:** (PZ+-a) mit ε = 0. Bei Δ = 0 zusätzlich das strikte (RH) auf X: 3m − l < 3ρ.

Die Schranken η₁ ≤ 3l − h und η₂ ≤ 4λ habe ich als Variante dazugenommen. Sie ändern keine Menge. Verglichen wird mit `familie.py` aus `opus-familie-4m-programme/` in den Varianten `raw`, das ist die Spalte „roh“, und `none` (ohne (HK)). Das Programm importiert diese Datei nur lesend.

Ergebnis (Ausgabe gekürzt, Rest je m in §9):

```text
m=11  (ZB)+(Lmin):  373 profiles, slack [207, 119, 47];  with (PZ+_m), Lemma 2, Delta<=1 cases:  32, slack [9, 6, 17]
      familie.py raw : base 295, rest 7 slack [0, 6, 1];  rest subset of ours: True
      familie.py none: base 332, rest 10 slack [0, 6, 4];  rest subset of ours: True
m=12  (ZB)+(Lmin):  410 profiles, slack [227, 131, 52];  with (PZ+_m), Lemma 2, Delta<=1 cases:  19, slack [4, 2, 13]
      familie.py raw : base 329, rest 4 slack [0, 2, 2];  rest subset of ours: True
      familie.py none: base 369, rest 7 slack [0, 2, 5];  rest subset of ours: True
m=13  (ZB)+(Lmin):  445 profiles, slack [247, 142, 56];  with (PZ+_m), Lemma 2, Delta<=1 cases:   8, slack [1, 1, 6]
      familie.py raw : base 362, rest 4 slack [0, 1, 3];  rest subset of ours: True
      familie.py none: base 404, rest 5 slack [0, 1, 4];  rest subset of ours: True
m=14  (ZB)+(Lmin):  477 profiles, slack [266, 152, 59];  with (PZ+_m), Lemma 2, Delta<=1 cases:   4, slack [1, 0, 3]
      familie.py raw : base 394, rest 2 slack [0, 0, 2];  rest subset of ours: True
      familie.py none: base 436, rest 2 slack [0, 0, 2];  rest subset of ours: True
m=15  (ZB)+(Lmin):  513 profiles, slack [285, 164, 64];  with (PZ+_m), Lemma 2, Delta<=1 cases:   1, slack [0, 0, 1]
      familie.py raw : base 430, rest 1 slack [0, 0, 1];  rest subset of ours: True;  ours minus theirs: []
      familie.py none: base 472, rest 1 slack [0, 0, 1];  rest subset of ours: True;  ours minus theirs: []
checks m=15..40: slack<=2 and s>=2 for all profiles of (ZB), rest empty for m>=16: True []
mode fr: {11: 27, 12: 17, 13: 7, 14: 3, 15: 1}
mode noRH: {15: [(8, 17, 21, 0, 7), (9, 15, 21, 0, 6)], 16: [(10, 18, 24, 0, 6)], 17: []}
mode plain: {15: [(8, 14, 19, 0, 7), (8, 17, 21, 0, 7), (9, 15, 21, 0, 6), (9, 17, 22, 0, 6)], 16: [(9, 17, 22, 0, 7), (10, 18, 24, 0, 6)], 17: []}
```

**hergeleitet (Vergleich mit „roh“).**

| m | Rest nach Bericht (υ = 0/1/2) | roh (υ = 0/1/2) | roh ⊆ Bericht | Differenz |
|---|---|---|---|---|
| 11 | 32 (9/6/17) | 7 (0/6/1) | ja | 25 |
| 12 | 19 (4/2/13) | 4 (0/2/2) | ja | 15 |
| 13 | 8 (1/1/6) | 4 (0/1/3) | ja | 4 |
| 14 | 4 (1/0/3) | 2 (0/0/2) | ja | 2 |
| 15 | 1 (0/0/1) | 1 (0/0/1) | ja | 0 |

Die roh-Werte für m = 11 bis 14 stimmen mit der Tabelle in `opus-familie-4m-yang2.md` §0 überein. m = 15 steht dort nicht, und ich habe es mit `familie.py` nachgerechnet. Die Differenz besteht ganz aus Fünftupeln, die `familie.py` mit Werkzeugen ausschließt, die der Bericht nicht benutzt (Ausgabe `attribution`):
- **υ = 0** (9, 4, 1 und 1 Fünftupel bei m = 11, 12, 13, 14): Der Bericht hat bei Δ = 0 nur 3m − l < 3ρ. `familie.py` benutzt (KON) mit 4s ≤ m, 3m − l < 3(ρ − δ) und Q20. Nimmt man nur 4s ≤ m dazu, was nach §5 aus der ersten (RH)-Ungleichung folgt, dann fallen die Reste auf 27, 17, 7, 3 und 1 (`mode fr`).
- **υ = 2 mit δ ≥ 1:** Die verbleibenden Zustände mit Δ = 2, γ = 0 fallen in `familie.py` durch das Führerkriterium (G22, mit Vorbehalt) oder durch die KT-Gleichheit (G21).
- **υ = 2, δ = 0, große s:** (4,5,9,0,7), (4,6,10,0,7), (5,8,12,0,6), (5,9,13,0,6), (6,12,16,0,5) bei m = 11, die drei mit s = 7 oder 6 bei m = 12 und (6,12,16,0,7) bei m = 13. Sie fehlen schon in der roh-Basis, wegen (HK) in der Fassung roh, zum Teil auch wegen (K5).

Umgekehrt gibt es kein Fünftupel in „roh“, das der Bericht ausschließt. Die Bedingungen des Berichts sind also nirgends stärker als die übertragenen Werkzeuge. Bei m = 15 stimmen beide Rechnungen überein: Es bleibt (8,17,21,0,7), wie der Bericht in §6 sagt. Für m ≥ 16 ist der Rest unter den Bedingungen des Berichts bis m = 40 leer, und das passt zum Prosabeweis in §4.

**offen.** Die Rechnung zählt Fünftupel und prüft keine Zerlegung. Die Existenzquantoren über t, q und ε sind notwendige Bedingungen, keine Realisierbarkeitsaussage.

## 7. Präzisierungen (keine Reparatur nötig)

**hergeleitet.**
1. **§1, Wahl von x₀.** Ein Satz fehlt: Die Bedingung „x₀ erreicht den globalen Maximalrang des intrinsischen Sterns“ ist ein nicht identisch verschwindendes Polynom in x₀ mit Koeffizienten in k(z)[x]. Weil k unendlich ist, hat es eine konstante Nichtnullstelle. Danach ist ρ = ρ_max, und alle (ρ + 1)-Minoren verschwinden identisch. Damit gelten q ≤ ρ für jede noch so spezielle konstante Scheibe, (VAR) über F(τ) und ρ_X^+ = ρ bei konstantem R_z.
2. **§3.3, Transport.** Der Satz „Die Gleichung gilt somit in der Hülle“ sollte ausgeschrieben werden. Der Vektor x ⊗ E_y^+ w − w ⊗ E_y^+ x ist konstant und liegt in ℒ_Z(z). Jede Zeile verschwindet auf ihm also identisch in z, und er liegt in ℒ_Z^+. Das ist dieselbe Präzisierung wie in meiner Gegenlesung zu Schlupf zwei.
3. **§3.4, Zweierblock mit beweglicher Ebene.** Nach RP links und T_I ≠ 0 gilt S_I ≠ 0, also dim S_I = 1. „dim S_I ≤ 1“ ist richtig, aber der Fall S_I = 0 kommt nicht vor.
4. **§5, Abhängigkeiten.** Die Liste „G11/G12/G13, G14, G17–G19, G21–G22 entbehrlich“ stimmt für die Profilausschlüsse. Als Werkzeuge gehen aber die allgemeinen Teile von G18 ((FR-V), (ROOT-V), (STR), (VAR)) und von G19 ((RP)) ein, in der Form aus G20 und §§3.2–3.4 des Berichts. Die Striktheit in §3.2 ist eine Skizze, ausgeschrieben steht sie in Schlupf eins §2.1. Die Liste sollte das so sagen. Umgekehrt ist das Punktklassenlemma aus G15 nicht nötig, weil Lemma 2 und RP links es ersetzen.
5. **§4, m = 16, υ = 0.** Hier gibt es einen zweiten Schluss ohne Striktheit. Die erste (RH)-Ungleichung auf X gibt bei konstantem R_z die Schranke 4s ≤ m, aber 4 · 6 = 24 > 16. Der Grenzfall hängt also nicht allein an der strikten Wurzelschranke.
6. **§2, Reichweite von Lemma 1.** Lemma 1 ist für m ≥ 15 formuliert. Nach der Zusatzrechnung gibt (ZB) allein schon für 11 ≤ m ≤ 40 überall υ ≤ 2. Unterhalb von 15 kommen dabei aber Fünftupel mit s ≤ 1 vor, und für sie ist p < 5. Für die Restliste bei m = 11 bis 14 heißt das: Lemma 2 ist überall anwendbar, und kein Fünftupel braucht ein Werkzeug für Δ ≥ 3.
7. **§0 und §6, m = 15.** Die Zusatzrechnung bestätigt, dass (8,17,21,0,7) unter genau den Bedingungen des Berichts das einzige Fünftupel bei m = 15 ist. Zulässig ist nur Δ = 2 mit γ = 0, mit q = 8 und ε = 2 wie im Bericht oder auch q = 7 und ε = 2. Mit 4s ≤ m allein fällt es nicht, denn υ = 2.

## 8. Übernommene Eingänge, nicht erneut geprüft

**übernommen (Quellen wie im Bericht).**
- G1: `n4_rank_ge` in `erkundung/n2n/lean/paket-n4/N4Large.lean`, als Satztext nach der Kettentabelle. Einen Lean-Build habe ich nicht gemacht.
- Die Normalform mit (B4) und (SN) (G2), (S_t) und (Zahl) (G6), (MP), (MPmix) und (Line) (G7), (QS), (I1), (P7) und (P_s) (G9), gelesen von Fable und Antigravity.
- Das Yang-Budget 3m + h ≤ l + 3 dim Q (G4), gelesen von Antigravity. Es folgt auch aus (SB).
- Der lineare Kneser-Satz, Mirandola–Zémor, arXiv:1501.06419v2, Theorem 3.3. Ich habe ihn für die Gegenlesung zu Schlupf zwei an der Quelle nachgelesen, für diese Lesung nicht erneut.
- (STR), (FR-V) und (VAR) aus Schlupf eins sowie (RP) aus rho7, in den jeweiligen Opus-Gegenlesungen gelesen.

## 9. Restliste je m für 11 bis 15

Grundlage sind genau die Bedingungen des Berichts: (ZB), (Lmin), (PZ+_m) mit Lemma 2 und die Sonderfälle bei Δ ≤ 1, ohne (HK) und ohne D₀ = 0. „Zustände“ nennt die zulässigen Δ mit den zulässigen γ. Die Spalte „roh“ sagt, ob das Fünftupel auch im Rest der Spalte „roh“ von `opus-familie-4m-yang2.md` steht.

**m = 11** (32 Fünftupel)

| (ρ,l,h,δ,s) | υ | k | j | t | Zustände | roh |
|---|---|---|---|---|---|---|
| (4,5,9,0,7) | 2 | 4 | 0 | 1 | Δ2: γ0 | – |
| (4,6,10,0,7) | 2 | 4 | 0 | 2 | Δ2: γ0 | – |
| (4,6,10,1,5) | 2 | 6 | 2 | 1 | Δ2: γ0 | – |
| (5,8,12,0,6) | 2 | 5 | 0 | 2 | Δ2: γ0 | – |
| (5,9,13,0,6) | 2 | 5 | 0 | 3 | Δ2: γ0 | – |
| (5,9,13,1,4) | 2 | 7 | 2 | 2 | Δ2: γ0 | – |
| (5,10,14,1,4) | 2 | 7 | 2 | 3 | Δ2: γ0 | – |
| (5,10,14,1,5) | 2 | 6 | 1 | 3 | Δ2: γ0 | – |
| (5,11,15,1,4) | 2 | 7 | 2 | 4 | Δ2: γ0 | – |
| (5,11,15,1,5) | 2 | 6 | 1 | 4 | Δ2: γ0 | – |
| (5,11,15,2,2) | 2 | 9 | 4 | 3 | Δ2: γ0 | – |
| (5,11,15,2,3) | 2 | 8 | 3 | 3 | Δ2: γ0 | – |
| (6,8,13,0,5) | 1 | 6 | 0 | 1 | Δ1: γ0,1 | ja |
| (6,11,15,0,5) | 2 | 6 | 0 | 3 | Δ2: γ0,1 | ja |
| (6,12,16,0,5) | 2 | 6 | 0 | 4 | Δ2: γ0,1 | – |
| (6,12,16,1,3) | 2 | 8 | 2 | 3 | Δ2: γ0,1 | – |
| (6,13,17,1,3) | 2 | 8 | 2 | 4 | Δ2: γ0 | – |
| (6,13,17,1,4) | 2 | 7 | 1 | 4 | Δ2: γ0 | – |
| (7,11,16,0,4) | 1 | 7 | 0 | 2 | Δ1: γ0,1 | ja |
| (7,12,17,0,4) | 1 | 7 | 0 | 3 | Δ1: γ0,1 | ja |
| (7,13,18,0,4) | 1 | 7 | 0 | 4 | Δ0; Δ1: γ0,1 | ja |
| (7,13,18,1,2) | 1 | 9 | 2 | 3 | Δ0; Δ1: γ0,1 | ja |
| (7,13,18,1,3) | 1 | 8 | 1 | 3 | Δ0; Δ1: γ0,1 | ja |
| (7,13,19,0,4) | 0 | 7 | 0 | 4, 5 | Δ0 | – |
| (7,13,19,1,2) | 0 | 9 | 2 | 3, 4 | Δ0 | – |
| (7,13,19,1,3) | 0 | 8 | 1 | 3, 4 | Δ0 | – |
| (7,13,19,2,0) | 0 | 11 | 4 | 3 | Δ0 | – |
| (7,13,19,2,1) | 0 | 10 | 3 | 3 | Δ0 | – |
| (7,13,19,2,2) | 0 | 9 | 2 | 3 | Δ0 | – |
| (7,13,19,2,3) | 0 | 8 | 1 | 3 | Δ0 | – |
| (8,12,18,0,3) | 0 | 8 | 0 | 2 | Δ0 | – |
| (8,13,19,0,3) | 0 | 8 | 0 | 3 | Δ0 | – |

**m = 12** (19 Fünftupel)

| (ρ,l,h,δ,s) | υ | k | j | t | Zustände | roh |
|---|---|---|---|---|---|---|
| (5,8,12,0,7) | 2 | 5 | 0 | 2 | Δ2: γ0 | – |
| (5,9,13,0,7) | 2 | 5 | 0 | 3 | Δ2: γ0 | – |
| (5,9,13,1,5) | 2 | 7 | 2 | 2 | Δ2: γ0 | – |
| (6,11,15,0,6) | 2 | 6 | 0 | 3 | Δ2: γ0 | ja |
| (6,12,16,0,6) | 2 | 6 | 0 | 4 | Δ2: γ0 | – |
| (6,12,16,1,4) | 2 | 8 | 2 | 3 | Δ2: γ0 | – |
| (6,13,17,1,4) | 2 | 8 | 2 | 4 | Δ2: γ0 | – |
| (6,13,17,1,5) | 2 | 7 | 1 | 4 | Δ2: γ0 | – |
| (6,14,18,1,4) | 2 | 8 | 2 | 5 | Δ2: γ0 | – |
| (6,14,18,1,5) | 2 | 7 | 1 | 5 | Δ2: γ0 | – |
| (6,14,18,2,2) | 2 | 10 | 4 | 4 | Δ2: γ0 | – |
| (6,14,18,2,3) | 2 | 9 | 3 | 4 | Δ2: γ0 | – |
| (7,11,16,0,5) | 1 | 7 | 0 | 2 | Δ1: γ0,1 | ja |
| (7,14,18,0,5) | 2 | 7 | 0 | 4 | Δ2: γ0,1 | ja |
| (8,13,19,0,4) | 0 | 8 | 0 | 3 | Δ0 | – |
| (8,14,19,0,4) | 1 | 8 | 0 | 3 | Δ0; Δ1: γ0,1 | ja |
| (8,14,20,0,4) | 0 | 8 | 0 | 3, 4 | Δ0 | – |
| (8,14,20,1,2) | 0 | 10 | 2 | 3 | Δ0 | – |
| (8,14,20,1,3) | 0 | 9 | 1 | 3 | Δ0 | – |

**m = 13** (8 Fünftupel)

| (ρ,l,h,δ,s) | υ | k | j | t | Zustände | roh |
|---|---|---|---|---|---|---|
| (6,11,15,0,7) | 2 | 6 | 0 | 3 | Δ2: γ0 | ja |
| (6,12,16,0,7) | 2 | 6 | 0 | 4 | Δ2: γ0 | – |
| (6,12,16,1,5) | 2 | 8 | 2 | 3 | Δ2: γ0 | – |
| (7,14,18,0,6) | 2 | 7 | 0 | 4 | Δ2: γ0 | ja |
| (7,15,19,0,6) | 2 | 7 | 0 | 5 | Δ2: γ0 | ja |
| (7,15,19,1,4) | 2 | 9 | 2 | 4 | Δ2: γ0 | – |
| (8,14,19,0,5) | 1 | 8 | 0 | 3 | Δ1: γ0,1 | ja |
| (9,15,21,0,4) | 0 | 9 | 0 | 3 | Δ0 | – |

**m = 14** (4 Fünftupel)

| (ρ,l,h,δ,s) | υ | k | j | t | Zustände | roh |
|---|---|---|---|---|---|---|
| (7,14,18,0,7) | 2 | 7 | 0 | 4 | Δ2: γ0 | ja |
| (7,15,19,0,7) | 2 | 7 | 0 | 5 | Δ2: γ0 | ja |
| (7,15,19,1,5) | 2 | 9 | 2 | 4 | Δ2: γ0 | – |
| (9,16,22,0,5) | 0 | 9 | 0 | 4 | Δ0 | – |

**m = 15** (1 Fünftupel)

| (ρ,l,h,δ,s) | υ | k | j | t | Zustände | roh |
|---|---|---|---|---|---|---|
| (8,17,21,0,7) | 2 | 8 | 0 | 5 | Δ2: γ0 | ja |

**offen.** Diese Listen sind notwendige Bedingungen und keine Realisierungen. Eine Aussage über R(⟨4,2,m⟩) für 11 ≤ m ≤ 15 folgt aus ihnen nicht.

## Verbrauch

Ein Rechenblock von unter 30 Minuten mit einigen Läufen von je etwa zehn Sekunden. Keine Subagenten, keine Fremdmodell-Anfragen, kein Lean.

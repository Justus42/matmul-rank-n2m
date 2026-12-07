Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung des Grad-1-Ausschlusses im Atomtest (IT)

Auftrag: `erkundung/steigung-150-31/auftrag-opus-gegenlesung-iteration.md`. Gegenstand: `erkundung/steigung-150-31/quadratisch/chatgpt-atomtest-iteration.md` (IT), gelesen auf `main` am 07.12.2026. Dieselbe Sitzung wie die erste Gegenlesung (`opus-gegenlesung-atomtest.md`). Keine Subagenten, keine Fremdmodelle, ein Rechenblock (unter zwei Sekunden).

**übernommen (Quelle)** — Bezeichnungen wie in IT §1: E_i = A_i + zB_i, D = E_0, l = LD⁻² ∈ 𝒬^⊥, R_i = lE_i. Dazu AT §1 bis §3 und R8 B.1 bis B.4.1.

## Ergebnis vorab

**hergeleitet (Prosa)** — Alle sieben Kontrollpunkte tragen. Einen Fehler habe ich nicht gefunden. Der Grad-1-Ausschluss (IT4) hängt an drei Bausteinen: der vollen Zerlegung IT-T7, der Symmetrie IT2 und der dualen Regel IT3. Alle drei folgen aus (IT-Br) und den Minorenrelationen, ohne durch 2 zu teilen. An zwei Stellen fehlt ein kurzer Satz (Kontrollpunkte 2 und 4). Er ändert nichts am Ergebnis, daher steht bei beiden „trägt“. IT9 beantwortet meine offene Frage aus der ersten Gegenlesung, aber nur für einen Ausnahmeblock aus drei Summanden auf drei Fasern. Ob t_λ = 0 im Grad 0 gilt, bleibt **offen** und war nicht Gegenstand.

| Kontrollpunkt | Urteil |
|---|---|
| 1 Zerlegung IT-T7 | trägt |
| 2 IT-M, IT2, Basiswechsel | trägt (Begründung zur Invarianz von IT-T7 ergänzen) |
| 3 duale Regel IT3 | trägt |
| 4 Grad 1, IT4 | trägt (Identifikation der Geraden wie in meiner ersten Gegenlesung) |
| 5 Grad 0, IT5 bis IT7 | trägt |
| 6 drei einfache Ω-Fasern, IT8 bis IT14 | trägt |
| 7 Skript §6.1 | trägt, Ausgabe byte-gleich mit §6.2 |

## Kontrollpunkt 1: Zerlegung IT-T7

**hergeleitet (Prosa)** — Aus W_out(B_iq_zξ) = W_out(B_iqξ) − zW_out(B_ipξ) = e_i⊗ξ folgt, dass W_out auf B₀J + B₁J + B₂J die Abbildung Σ B_iq_zξ_i ↦ Σ e_i⊗ξ_i ist. Liegt eine Summe Σ B_iq_zξ_i in C, so sind alle ξ_i null. Damit sind die drei Räume jeweils m-dimensional, ihre Summe ist direkt und schneidet C nur in null. W_out ist surjektiv auf den 3m-dimensionalen Ausgaberaum, also gilt dim C = r − 3m. Die Dimensionen addieren sich zu r, die Summe ist also der ganze Raum. Das ist die Rohfassung von AG T7 und benutzt nur (IT-Br).

**Urteil:** trägt.

## Kontrollpunkt 2: IT-M, IT2 und konstanter Wechsel der linken Zeilen

**hergeleitet (Prosa)** — Ausmultipliziert ergibt E_i(B_kq_z − E_kp) − E_k(B_iq_z − E_ip) genau (E_iB_k − E_kB_i)q_z, und die z-Terme von E_iB_k − E_kB_i heben sich weg. Δ_ik p liegt in E_iC + E_kC. Wegen im q ⊂ J + im p liegt auch Δ_ik im q in 𝒬. IT1 folgt aus E_iC ⊂ 𝒬 und l(𝒬) = 0. Die letzte Gleichung gilt, weil L(K″) = 0 und K″ = D⁻²𝒬. IT2 ist l(Δ_ik j) = 0. Alles ist charakteristikfrei.

**hergeleitet (Prosa)** — Basiswechsel mit G ∈ GL₃(F₀) auf den linken Zeilen: J ändert sich nicht, weil β fest bleibt. Die Ausgabe wird auf dem Zeilenindex invertierbar transformiert, also bleibt C = ker W_out gleich. Ebenso gilt Σ E_i′C = Σ E_iC = 𝒬. IT-T7 begründet IT nur knapp mit „die Ausgabekomponenten werden invertierbar transformiert“. Der fehlende Satz lautet: Es gilt Σ B_i′J = Σ B_iJ, und die neuen Ausgabeidentitäten W_out′(B_i′q_zξ) = e_i⊗ξ machen die Zerlegung im neuen Rahmen wieder direkt. R_i′ ist eine Kombination der R_k, und Δ_ik′ ist eine Kombination der Δ_ab, also bleiben IT1 und IT2 gültig. D, l und h₀ werden nicht angefasst. Die Rechnung benutzt nach dem Wechsel nirgends, dass eine der neuen Zeilen gleich D ist; insbesondere ist in IT6 die neue Zeile 0 nicht D.

**Urteil:** trägt. Der Satz zur Invarianz von IT-T7 ist zu ergänzen.

## Kontrollpunkt 3: duale Regel IT3

**hergeleitet (Prosa)** — Es gelte sA_r + tB_r = 0 auf supp l mit (s, t) ≠ 0 in F₀². Drei Fälle:
- t = 0: Dann ist A_r = 0, E_r = zB_r und λ = 1/z.
- t ≠ 0 und s = 0: Dann ist B_r = 0 und λ = 0.
- t ≠ 0 und s ≠ 0: Dann ist E_r = (1 − zs/t)A_r. Weil z transzendent ist, gilt 1 − zs/t ≠ 0, und λ = −(s/t)/(1 − zs/t).

An Stellen, an denen beide Zeilen null sind, gilt B_r = λE_r trivial. Es gibt also einen einzigen Skalar λ ∈ F mit B_r = λE_r auf supp l. Weil die Multiplikation diagonal ist und l nur supp l sieht, folgt R_iB_rj = l(E_iB_rj) = λR_i(E_rj) = 0, da E_rJ ⊂ C. Mit IT2 annulliert R_r jedes B_iJ und C, nach IT-T7 also alles. Damit ist l_tE_{r,t} = 0 an jeder Stelle, und l_t = 0, wo A_{r,t} und B_{r,t} nicht beide verschwinden. Dass r keine Basiszeile ist, schadet nicht: Man ergänzt r zu einer Basis, und IT2 ist linear in den Indizes.

**Urteil:** trägt.

## Kontrollpunkt 4: Grad 1, IT4

**hergeleitet (Prosa)** — Normalform auf dem ganzen Träger: Nach AT5 gilt supp l ⊂ B ∪ {Y-Stellen mit a_μ = θ}. Wie in meiner ersten Gegenlesung (Kontrollpunkt 6) ist die Gerade a_μ = θ dieselbe wie die Nullgerade von ρ(z), weil B mindestens zwei verschiedene Fasern hat. IT begründet das mit „dieselbe a-Gerade“, was diese Identifikation stillschweigend voraussetzt. Auf einer Y-Stelle der Geraden gilt damit ρ(z)ᵗE_t(z) = 0, in den neuen Koordinaten also E₀ + zE₁ = 0. Daraus folgen A₀ = 0, B₁ = 0 und A₁ = −B₀, wie auf B. Genauer gilt dort sogar A₀ = B₀ = A₁ = B₁ = 0, denn der konstante Vertreter y erfüllt ρ₀ᵗy = ρ₁ᵗy = 0. Insbesondere ist B₁ = 0 auf ganz supp l.

**hergeleitet (Prosa)** — IT3 mit r = Zeile 1, s = 0, t = 1 gibt lE₁ = lα = 0. Ist α_t = 0 an einer Ω-Stelle, so sind beide Rohspalten Vielfache des dritten Basisvektors, also ist der Rang höchstens eins. Daher ist α_t ≠ 0 auf jeder Stelle von B, und l verschwindet auf allen Ω-Stellen des Trägers. Für den Widerspruch: l(B₀Dch₀) = L(D⁻¹B₀ch₀) = L(bch₀) ≠ 0 mit den ursprünglichen B₀ und D. Andererseits ist B₀Dch₀ auf Ω getragen, wo l null ist. Der Schluss braucht weder einen Spezialrahmen noch eine Bedingung an Nullstellen einer neuen Normierungszeile auf Y. Er teilt nirgends durch 2 und hängt nicht von der Zahl der Fasern ab.

**Urteil:** trägt. Die Identifikation der Geraden ist wie bei AT §3.3 in einem Satz zu ergänzen.

## Kontrollpunkt 5: Grad 0, IT5 bis IT7

**hergeleitet (Prosa)** — Auf B folgt aus ρᵗ(A_t + zB_t) = 0, dass ρᵗA_t = ρᵗB_t = 0 gilt. Auf Y-Stellen der Geraden gilt ρᵗy = 0. Beides gibt α_t ∈ V₀ ⊗ F₀², einen Raum der Dimension vier. Ist der Spann höchstens dreidimensional, so existiert eine Relation (u, v) über F₀. Dafür gibt es zwei Fälle.

**hergeleitet (Prosa)** — Fall u, v abhängig: Die Relation ist (su₀, tu₀), und IT3 gibt lE_r = 0. An Ω-Stellen spannen A_t und B_t den Raum V₀ auf, also ist E_{r,t} ≠ 0 und l|_Ω = 0. Das widerspricht IT-L. Fall u, v unabhängig: −v, u und eine beliebige Ergänzung (etwa ρ) bilden eine Basis der linken Zeilen. Auf dem Träger ist dann A₁ = B₀, also E₁ = B₀ + zB₁. Aus l(E_iE₁j) = R_i(E₁j) = 0 und IT2 folgt (R₀ + zR₁)B_iJ = 0. Mit IT-T7 ist l(A₀ + 2zB₀ + z²B₁) = 0. Bei 2 ≠ 0 folgt aus dem Koeffizientenvergleich α_t = 0 auf supp l. SC verbietet Nullsummanden, also ist l = 0, ein Widerspruch.

**hergeleitet (Prosa)** — Bei 2 = 0 bleiben A₀ = B₁ = 0 und A₁ = B₀ = β_t, also α_t = β_t·[[0,1],[1,0]]. Solche Stellen haben Rang zwei, gehören also nicht zu Y. Ihr Punkt [E_t(z)] ist in den gewählten Koordinaten (z : 1 : 0), für alle diese Stellen derselbe; sie liegen also in einer einzigen a-Faser. Auf dieser Faser ist b₀ konstant (FE). Mit ch₀ ∈ Z ⊂ K″ folgt L(b₀ch₀) = b₀·L(ch₀) = 0, ein Widerspruch. Die Charakteristik-2-Stelle ist richtig behandelt, ohne Division durch 2.

**Urteil:** trägt.

## Kontrollpunkt 6: drei einfache Ω-Fasern, IT8 bis IT14

**hergeleitet (Prosa)** — Kettenprüfung, Einzelrechnungen nur stichprobenweise:
- **§4.1 Dimensionen.** IT schreibt N_B = {v ∈ M_B : a_iv ∈ M_B}. Das ist dasselbe wie R8s χ_BN̂, denn M_B ⊂ M_Ω und a_iχ_B = χ_Ba_i. Daraus folgen dim M_B = 2 und Z_B = N_B = F·z₀ mit z₀ an allen drei Stellen ungleich null. Das Argument „b₀ affin auf höchstens zwei Punkten“ stimmt.
- **IT8.** h₀|_B und xh₀|_B sind unabhängig, und c_λ ist auf B invertierbar, also gilt c|_BJ_B = M_B und dim J_B = 2. Wegen c_λπ(J) ⊂ K″ auf Ω gilt π(J)|_B ⊂ J_B. Weil π(J) = im p ⊗ F und J ⊂ im q + im p ist J_B konstant. Mit D²c_λ = Δ_{0λ} ist 𝒬_B konstant.
- **IT9.** Angenommen, U_B ≠ 0. Dann ist U_B = Z_B, und DZ_B ist die konstante Linie χ_B(C ∩ F^Ω) = F·v₀. Es gilt Dv₀ ∈ 𝒬_B. Weil 𝒬_B konstant ist, liefert der Koeffizientenvergleich B₀v₀ ∈ 𝒬_B. Damit liegt b₀ch₀|_B in M_B, also ist L(bch₀) = 0, ein Widerspruch. Die Herleitung ist eigenständig und benutzt nicht den beanstandeten Schluss aus U ∩ Z = 0. Sie schließt meine offene Frage aus der ersten Gegenlesung (ob χ_BU = 0), aber **nur** für drei einfache Summanden. Dort steckt die Konstanz von 𝒬_B (IT8) wesentlich drin.
- **§4.2.** Aus d_Y = 0 folgt K″|_Y = K′|_Y, also a_iC_Y ⊂ C_Y. Auf Y gilt a_i ∈ F₀, weil y₀ ≠ 0 wegen SC. Die Faserindikatoren zerlegen C_Y in konstante Summanden C_y. Die Lifts sind wegen IT9 eindeutig modulo B-Anteil null, und es gilt v|_B = Σ F_y(v|_y). Die Zeile l_B hat drei Einträge ungleich null: Die 2×2-Determinante z_sz_t(x_t − x_s) ist nicht null. Die Einschränkung l|_B ist proportional zu l_B, weil L auf Ω nur B trägt.
- **IT10.** (E_i − a_i(y)D)v liegt in 𝒬. Außerhalb von y verschwindet der Y-Anteil wegen des Lifts, auf y wegen E_i = a_i(y)D. Der Koeffizientenvergleich in z ist zulässig, weil l_B und F_y konstant sind.
- **IT11 und IT12.** IT10 sagt genau, dass beide Spalten von T_B(F_y(w)) Vielfache von y sind. Die Unabhängigkeit der drei Ω-Matrizen (gegen FP4) und l_B ohne Nulleinträge machen T_B injektiv, also ist rk F_y = dim T_BF_y(C_y). Die Fallunterscheidung nach dem Rang von ρ ist richtig. Y-Fasern außerhalb der Geraden haben y ∉ V₀, also F_y = 0. Sie fallen deshalb aus der Summe heraus, obwohl L dort nicht getragen ist.
- **IT13.** Dass x³, xc und bc auf V unabhängig sind, folgt aus AT §3.1 und der Auswertung bei G(h₀). Die Abbildung u ↦ xu mod V hat Rang mindestens zwei, weil x² und c auf F^E/V über u ↦ xu genau x³ und xc ergeben. Es gilt G(a_ij) = (r_i + s_ix)G(j), also G(S) = V + xV.
- **Obere Schranke und IT14.** G(D⁻¹k) = 0 für k ∈ C ∩ F^Ω (IT9, und L ist nur auf B ∪ Y getragen). Der Y-Wert eines Einzellifts ist wegen L(S) = 0 durch seinen B-Teil bestimmt. Daraus folgen dim G(S) ≤ Σ rk F_y und IT14. Mit dim C_y ≤ 1 für einfache Y-Fasern entfällt der Fall drei plus vier.

**offen** — Für mehrfach besetzte Ω-Fasern und für die Rang-eins-Ausnahmefaser mit rk F_y = 2 gibt IT selbst keine Aussage. Das ist richtig als offen markiert.

**Urteil:** trägt.

## Kontrollpunkt 7: Skript §6.1

**hergeleitet (Prosa)** — Ich habe den Codeblock aus IT §6.1 maschinell ausgeschnitten (38 Zeilen) und mit Python 3 und sympy 1.14.0 ausgeführt (`python3 -I`, 1,8 s). Die 13 Ausgabezeilen stimmen byte-gleich mit dem Textblock aus §6.2 überein (`cmp` ohne Unterschied). Inhaltlich belegt die Rechnung, wie IT selbst sagt, nur das Scheitern des lokalen Versuchs: Der generische Rang von 𝒬 ist sieben, und rank(C₀, B₀q, B₁q) = 7 statt 11. Auf das Skript stützt sich keiner der Ausschlüsse in §2 bis §4.

**Urteil:** trägt.

## Offenlegung

**hergeleitet (Prosa)** — Gelesen: `CLAUDE.md` (über die Sitzung), der Auftrag, IT ganz. AT §1 bis §3, R8 B.1 bis B.4.1 und meine erste Gegenlesung kenne ich aus derselben Sitzung (dort gelesen beziehungsweise geschrieben). Aus der ersten Gegenlesung sind außerdem Teile von Fable, AG und AG-Kurz im Gesprächskontext. Ich habe sie hier nicht benutzt. Keine Datei der Sperrliste geöffnet, `PROTOKOLL.md` nicht gelesen. Kein Projektgedächtnis eingeblendet.

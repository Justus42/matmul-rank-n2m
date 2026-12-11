> **Claude-Antwort**
>
> - Modell: claude-fable-5-2
> - Datum: 11.12.2026, 13:58
> - Batch: Auftrag claude:msgbatch_01CJKhgRutwpw9CN86cMp3Ds, abgegeben 11.12.2026, 13:20, fertig 11.12.2026, 13:33
> - Eingelesene Dateien: speichert die Bridge nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 39.250 · Ausgabe 71.707 (davon Denken 65.687)
> - Geschätzte Kosten (Batch, 50 % des Standardpreises, Stand 05.12.2026): ~1,59 US-$ (Eingabe 39.250 × 4 $/M, Ausgabe inkl. Denken 71.707 × 20 $/M; Preisstand 05.12.2026); Schätzung der Bridge, Anthropic liefert keine Kosten
> - Denkstufe: high (effort)
> - Datenregel: laut Anthropic kein Training; Batch: Eingabe und Ergebnis bis 29 Tage ab Abgabe gespeichert (markierte Inhalte bis 2 Jahre); kein ZDR
> - stop_reason: end_turn

---

Außerhalb der Stufen, ungeprüft, kein Status.

# Antwort: Schnittterm χ und das Paketbudget (VD₀)

Gelesen: `CLAUDE.md` und die vier beigefügten Dateien. Nichts ausgeführt, nichts aus dem Projektgedächtnis eingeblendet.

**Ergebnis vorweg.** Ich liefere keines der drei Ergebnisse in Reinform. Es gibt keinen Beweis einer χ-Schranke und keinen bedingten Beweis mit einer Aussage kleiner als (VD₀). Auch eine nachrechenbare Blockkonfiguration als Gegenbefund habe ich nicht. Stattdessen zeige ich zwei Identitäten: χ trägt keine Information jenseits des Schlupfs von (V5), und dieser Schlupf ist global genau η, zerlegt. Der χ-Weg ist damit eine Umformulierung von (VD₀) und kein Hebel. Dazu kommen die genaue Stelle, an der es hängt, zwei neue Hebel und ein Prüfstein auf Relationsebene.

Durchgehend gilt Δ_A = 0, d = 0, blocktreu, verschiedene Rohgeraden. Notation wie in FB und VQ, Λ_I = span{λ_i : i ∈ I} für die normalisierten Lifts.

## 1. Schlupfidentität für (V5)

**hergeleitet (Prosa)** — Bei d = 0 ist λ_ω = Σ_P μ_{ω,P}·(z_ω)_P mit P = a_ω + μ_{ω,P}·c_ω. Aus z_ω = a_ω⊗q_ω folgt Σ_P μ_{ω,P} ζ_{ω,P} = 0, also

λ_ω = c_ω⊗y_ω mit y_ω = Σ_P μ_{ω,P}² ζ_{ω,P}, und 𝒮(e_ω) = c_ω⊗c_ω⊗y_ω.

Das ist FB §2.1 mit K = 0, nur ausgeschrieben.

Für I ⊆ Ω, s = |I|, sei HW_I = H_∞⊗W_I. Es gilt Λ_I ⊆ V_I ∩ V∞ ⊆ V∞ ∩ HW_I, denn y_i ∈ W_I und Σ_P P⊗x_P = Σ_P (P − a₀)⊗x_P, falls Σ x_P = 0. Weil V + H_∞⊗W = E ist, gilt E/V ≅ (H_∞⊗W)/V∞, und die Klassen θ_i = [c_i⊗q_i] liegen im Bild von HW_I. Setze

- σ_a(I) = dim(V_I ∩ V∞) − (s − r_I),
- σ_c(I) = dim(V∞ ∩ HW_I) − dim(V_I ∩ V∞),
- σ_b(I) = dim((HW_I + V∞)/V∞) − s.

Alle drei sind ≥ 0. Aus dim W_I = b_I − dim(V_I ∩ V∞) und dim((HW_I + V∞)/V∞) = 2·dim W_I − dim(V∞ ∩ HW_I) folgt durch Einsetzen

**(X1) ε(I) := 2b_I − 4s + 3r_I = 3σ_a(I) + σ_c(I) + σ_b(I).**

(V5) ist die Aussage ε(I) ≥ 0, und (X1) benennt ihren Schlupf.

Global, für I = Ω:
- σ_b(Ω) = 0, weil die θ_ω schon eine Basis von E/V sind.
- σ_a(Ω) + σ_c(Ω) = dim(V∞ ∩ HW_Ω) − u ≤ dim V∞ − u = η.
- Also ε(Ω) = 3σ_a(Ω) + σ_c(Ω) ≤ 3η. Das ist die Rechnung aus SU §1.3, jetzt mit benanntem Schlupf.
- Kontrolle an HK3 (d = η = 0, alle sechs Blöcke aktiv und eindimensional): ε(Ω) = 12 − 12 + 0 = 0.

## 2. Was daraus für χ folgt

**hergeleitet (Prosa)** — Aus (S5) und der Definition von ε folgt für beliebige I, J:

**(X2) 2χ(I,J) = ε(I) + ε(J) − ε(I∪J) + 4|I∩J| − 3(r_I + r_J − r_{I∪J}).**

Daraus vier Folgerungen:

1. **χ ist keine eigene Größe.** Eine obere Schranke für χ ist dasselbe wie eine untere Schranke für ε(I∪J). Auf Ω heißt das nach §1: eine untere Schranke für 3σ_a + σ_c, also für die Vektoren von V∞ im aktiven Kanalraum, die keine Lifts sind.
2. **Die summierbare Fassung ist (VD₀) mit Gewichten.** Eine Abschätzung ε(Ω) ≥ κ·𝔥₂ gäbe 𝔥₂ ≤ (3/κ)·η, für κ = 3/4 also (VD₀). Wegen σ_a + σ_c ≤ η ist das aber nur (VD₀) mit Gewichten 3 und 1 und nicht kleiner.
3. **Lokaler Schlupf überträgt sich nicht.** σ_b(I) kann lokal positiv sein und ist global null: θ-Klassen von Termen außerhalb I füllen das Bild von HW_I auf. Auch σ_a + σ_c ist nicht monoton in I. Eine Liftkombination von J-Termen kann in HW_I liegen, ohne in Λ_I zu liegen. Deshalb gibt die Summe lokaler Bilanzen nichts.
4. **χ(I,J) hängt von der Basis von G₂ ab.** Haben w₁, w₂ ∈ G₂ die Träger I₁, I₂, so haben w₁ + w₂ und w₁ + 2w₂ beide den Träger I₁∪I₂ (über einem Körper mit mehr als zwei Elementen). Dann ist χ = b_{I₁∪I₂}, und (S5) wird leer. Eine Schranke „χ klein“ kann also nur für eine ausgezeichnete Basis gemeint sein. Invariant ist allein der Gesamtträger, und dort greift Punkt 2.

**Nebenbefund zur Zielmarke, hergeleitet (Prosa), bitte nachrechnen.** Aus 𝔥₂ ≤ 4η + c·(ℓ − m), (M11) und ℓ − m = 5m − r folgt (7 − c)·r ≥ (34 − 5c)·m. Das liegt genau dann über 63/13, wenn c < 1/2 ist. Bei c = 1/2 kommt genau 63/13 heraus, bei c = 2 die 24/5 aus (S4). Die Marke „c < 1“ im Auftrag gilt für das Budget c·d aus (M13), nicht für c·(ℓ − m). In der Fassung ε(Ω) ≥ κ·𝔥₂, kombiniert mit (S4), entspricht das κ > 3/5.

## 3. Die genaue Stelle, an der es hängt

**offen** — (VD₀) sagt: dim(V∞/Λ_Ω) ≥ 𝔥₂/4. Pakete müssen also Vektoren in V∞ außerhalb des Liftspanns erzwingen. (V5), χ und (P1), (P2), (P5), (P6) benutzen von T und N nur die Blocktreue und die Gleichung 𝓑λ_ω = (0, u_ω). Solche Vektoren können sie nicht erzeugen. Hier müssen T und N wirklich eingehen.

**hergeleitet (Prosa)** — Kandidaten gibt es, je ω drei weitere Rang-eins-Vektoren in V∞ ∩ (c_ω⊗W):

- λ′_ω = −(g(b_ω)² − g(b_ω)·T + N) z_ω = c_ω⊗(g(b_ω)q_ω + p_ω).
  - Nachrechnen: g(b)²z − g(b)l + n mit b = g(b)a + c.
  - Das ist die Quadrik Q(β) = β² − βT + N bei β = g(b_ω). Für Y-Terme ist Q(β_s)z_s = 0. Die Ω-Terme sind genau die mit Q(g(b))z ≠ 0. Der rechte Faktor ist der Vektor aus (P4).
- λ″_ω = Tλ_ω − z_ω = c_ω⊗Σ_P μ_{ω,P}² T_P ζ_{ω,P}, weil π_g Tλ_ω = q_ω.
- λ‴_ω = Nλ_ω − Tz_ω + g(b_ω)z_ω = c_ω⊗(Σ_P μ_{ω,P}² N_P ζ_{ω,P} − q_ω), weil π_g Nλ_ω = −p_ω.

Also gilt η ≥ dim(span{λ_ω, λ′_ω, λ″_ω, λ‴_ω : ω ∈ Ω}/Λ_Ω). Bei η = 0 liegen alle drei Familien in Λ_Ω, insbesondere T(Λ_Ω) ⊆ Λ_Ω + span{z_ω}.

**offen** — Die kleinste Fassung der fehlenden Aussage ist **(NL₀)**: Bei η = 0 gibt es kein Paket. Sie ist der Fall η = 0 von (VD₀) und für sich genommen kein Ersatz. Ein Angriff wäre, die Paketidentität c⊗c⊗w = Σ_ω v_ω(c)·c_ω⊗c_ω⊗y_ω mit T zu transportieren und mit der Abgeschlossenheit T(Λ_Ω) ⊆ Λ_Ω + span{z_ω} sowie (P3) gegen die θ-Basis zu führen. Das habe ich nicht geschlossen.

## 4. Neuer Hebel: Die Karte g ist frei, das Büschel ist die Einschränkung eines Netzes

**hergeleitet (Prosa)** — Die Vektoren z_ω, die Blöcke X_P, T, N und V hängen nicht von g ab. Wähle feste Vertreter P und sei 𝔄_f der Operator mit 𝔄_f = f(P) auf X_P. In der Karte g ist A_f = 𝔄_f·𝔄_g⁻¹, also

M_f e_ω = (1/g(a_ω))·𝔄_g⁻¹·Σ_P (f(P)g(a_ω) − f(a_ω)g(P))·(z_ω)_P.

Für P auf L_ω ist P∧a_ω = ν_{ω,P}·ℒ_ω mit einem festen Erzeuger ℒ_ω von Λ²L_ω. Daher gilt

**(X3) M_f e_ω = (n_ω(e)/g(a_ω))·𝔄_g⁻¹·λ°_ω, mit λ°_ω = Σ_P ν_{ω,P}·(z_ω)_P und e = ker f ∩ ker g.**

Folgen:
- Der Relationsraum R° = {ρ : Σ ρ_ω λ°_ω = 0} hängt nicht von g ab. Das R der Karte g ist R° bis auf eine Diagonalskalierung.
- Alle Büschel sind Einschränkungen des Netzes 𝕄(e) = Λ°·diag(n_ω(e)), e ∈ A, auf die Gerade ker g.
- 𝔥₂(g) ist die Dimension der kubischen Kurven ρ auf ker g mit Werten in R°, deren Koordinate ρ_ω bei L_ω ∩ ker g verschwindet.
- (M11) gilt in jeder zulässigen Karte, und r, ℓ, d + η hängen nicht von g ab. **(VD₀) wird daher nur für eine generische Gerade g gebraucht**, solange dort d(g) = 0 gilt. Das ist eine offene Bedingung an g.

Ein Paket, das (VD₀) verletzt, muss also auf jeder generischen Geraden vorkommen. Das ist eine echte Zusatzbedingung: Die Schnittpunkte L_ω ∩ ker g ändern mit g ihre Doppelverhältnisse.

**offen** — Stammt jedes solche beständige Paket von einem ebenen Paket? Gemeint sind quadratische Formen v_ω auf A mit Σ_ω n_ω(x)·v_ω(x)·λ°_ω = 0 für alle x. Wenn ja, wäre (VD₀) eine Aussage über Kurven in R° ⊗ S³A* mit Geradenteilern. Dort stehen Blockpunkte als Auswertungsstellen zur Verfügung.

## 5. Prüfstein: Hesse-Konfiguration

**hergeleitet (Prosa), nur auf Relationsebene** — Charakteristik ≠ 3, dritte Einheitswurzeln im Körper. Das Hesse-Büschel F₁ = x³ + y³ + z³, F₂ = xyz hat vier Dreiecke T_k = α_k F₁ + β_k F₂, zusammen zwölf Geraden. Sei I diese Geradenmenge. R_I sei zweidimensional mit Basis ρ¹, ρ² und (ρ¹_ω, ρ²_ω) = κ_ω·(α_k, β_k) für ω im Dreieck k, κ_ω ≠ 0.

- Die Kurve ρ(x) = F₁(x)ρ¹ + F₂(x)ρ² hat ρ_ω = κ_ω·T_k, teilbar durch n_ω. Das ist ein ebenes Paket, also 𝔥₂(g) ≥ 1 auf jeder Geraden g.
- Jede Relationsrichtung tritt dreimal auf. Relationen haben Träger 12 oder 9, keine hat ≤ 3 Geraden. Grad ≤ 2 ist unmöglich, weil eine Abbildung vom Grad 2 keine dreifachen Fasern hat.
- Jede Gerade trägt drei Wendepunkte (je vier Geraden, vier Richtungen, d_P ≤ 2) und zwei Ecken (je zwei Geraden gleicher Richtung, d_P ≤ 1). Also b_I ≤ 9·2 + 12·1 = 30.
- (V5) verlangt b_I ≥ 21. Das Fenster 21 ≤ b_I ≤ 30 ist offen, mit 0 ≤ ε(I) ≤ 18.

Die Bedingungen, die nur R und die Geraden sehen, schließen Pakete also auch bei beständiger Karte nicht aus: Index ≥ 2, die Trägerbedingungen aus (P5) und (P6), die Richtungszählung aus VQ, (V5).

**offen** — Ob es dazu Blockdaten gibt, habe ich nicht entschieden. Das ist der Rechenauftrag für Claude Code, über F₇ oder F₁₃:

1. Unbekannte: ζ_{ω,P} ∈ Z_P an den 21 Punkten, dazu a_ω auf L_ω.
2. Gleichungen: blockweise Σ_{ω∋P} ρ^k_ω ν_{ω,P} ζ_{ω,P} = 0 für k = 1, 2; je Gerade Σ_P ν_{ω,P} ζ_{ω,P} = 0 in W_I; mindestens drei aktive Punkte je Gerade.
3. Prüfen: Sind die zwölf Klassen [c_ω⊗q_ω] modulo V_I unabhängig?
4. Ausgeben: b_I, σ_a, σ_c, σ_b.

Deutung:
- Gibt es eine Lösung mit σ_a = σ_c = 0, dann ist auch der lokale Schlupfweg widerlegt, und nur T und N aus §3 können helfen.
- Gibt es keine Lösung, dann ist der Grund des Scheiterns der Kandidat für das fehlende Lemma.

Billige Vorkontrollen an HK-Daten: (X1) auf Ω und (X3) durch Wechsel von g.

## Urteil

Der χ-Weg ist erschöpft: Nach (X2) ist χ nur der umgeschriebene Schlupf von (V5), nach (X1) ist dieser global höchstens 3η und sieht T und N nicht. Tragfähig sind stattdessen die Nichtlift-Vektoren λ′, λ″, λ‴ aus §3 und die generische Karte aus §4, beides offen.

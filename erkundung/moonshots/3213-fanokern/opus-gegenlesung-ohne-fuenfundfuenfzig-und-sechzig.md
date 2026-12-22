Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung: die 13.3-Kette ohne die 55 und ohne die 60

**Autor:** Claude Code (Opus). **Auftrag:** [auftrag-opus-gegenlesung-ohne-fuenfundfuenfzig-und-sechzig.md](auftrag-opus-gegenlesung-ohne-fuenfundfuenfzig-und-sechzig.md). **Lesestand:** `main` bei `bcd9583` (Merge #1941). **Gegenstände:** [chatgpt-13-3-ohne-fuenfundfuenfzig.md](chatgpt-13-3-ohne-fuenfundfuenfzig.md) (im Folgenden **Atlas**) mit Prüfer [chatgpt-13-3-ohne-fuenfundfuenfzig/](chatgpt-13-3-ohne-fuenfundfuenfzig/) und [chatgpt-13-3-punktdirektheit.md](chatgpt-13-3-punktdirektheit.md) (im Folgenden **PD**). Eigene Skripte und Ausgaben: [opus-gegenlesung-ohne-fuenfundfuenfzig-und-sechzig/](opus-gegenlesung-ohne-fuenfundfuenfzig-und-sechzig/).

**Belegarten.** *hergeleitet*: von mir von Hand nachvollzogen oder neu hergeleitet. *nachgerechnet*: eigener Lauf (Skript im Ordner). *übernommen*: an der genannten Fundstelle nachgeschlagen, dort nicht von mir nachvollzogen. Eine Kennzeichnung gilt bis zur nächsten. Eigene Schlüsse über die Gegenstände hinaus sind höchstens **vermutet**. Ich setze keinen Status.

**Blob-Abgleich (nachgerechnet, `git ls-files -s` auf `bcd9583`).** Alle 17 Stichproben stimmen mit den in PD und Atlas zitierten Blob-IDs überein: `fable-beweisarchitektur-m13.md` 9b4fc26, `opus-binaerer-schritt-m10-12.md` 6fe7a00, `chatgpt-m15-frobenius-koszul.md` c70aced, Atlas 11cc075, PD-Auftrag c4016ef, `codex-astra-e11-c12-f2.md` 1024f2c, `chatgpt-e11-f2-letzter-datensatz.md` babb6c3, `fable-c12-neuer-ansatz.md` 08844e0, `opus-c12-j1-lauf.md` 11abbec, `opus-c12-j1-lauf/search4orb-j1.cpp` 1a9ef49, `chatgpt-c12-restfaelle.md` b86d8c1, `chatgpt-c12-atomreste.md` c8ea68f, `chatgpt-c12-gemeinsamer-lift.md` 7c713f0, `opus-c12-eingaenge.md` 1555d48, `codex-astra-c12-rest3.md` 1969750, `gegenlesung-c12-nr2-nr7.md` 3f53263, `K5Restrict.lean` 83164f2. Die in PD §3.3 zitierten Programmzeilen stehen so in den Dateien (`projection.cpp` Z. 118, `trio.cpp` Z. 123, `zwei.cpp` Z. 138, `nr1-rest/projection.cpp` Z. 241/246, `singulaere-projektion/search.cpp` Z. 117, `search4orb-j1.cpp` Z. 141).

---

## Teil 1: Urteil

### Übersicht

| Nr. | Prüfpunkt | Urteil |
|---|---|---|
| 1 | Satz P: H_v^map ≅ H, dim = n, Lesart von k_H | trägt |
| 2 | Satz P: Vererbung in beide Richtungen | trägt |
| 3 | Satz P: der gewählte 59er hat die Auswertung (id⊗q)(S_v) | trägt mit Präzisierung |
| 4 | PD §1.3: Quotient genau 59, echte binäre Zerlegung | trägt |
| 5 | PD §2: nur C₁₂, Ausschluss von B₁₂ (24 > 23) | trägt |
| 6 | PD §3.2: B4 → Punktsumme 18 | trägt |
| 7 | PD §3.3: Einsetzpreise mit Restbreite 2 und 9 | trägt mit Korrektur |
| 8 | PD §3, §3.4: C₁₂-Fälle Nr. 1–8 ohne 55, 60, E₁₁-Nichtexistenz | trägt mit Präzisierung |
| 9 | Atlas §3: PV §4 mit 54 + A₁₁ + \|Ω\| ≥ 14 | trägt mit Präzisierung |
| 10 | Atlas §2.1: S24 (Rang F = 24) | trägt |
| 11 | Atlas §2.2: 60er-Quotient in P3 §4.1 ohne die 60 | trägt mit Präzisierung |
| 12 | Atlas: `run.sh` selbst gelaufen | trägt (Lauf gleich) |
| — | **Gesamturteil** | **trägt mit den Vorbehalten am Ende von Teil 1** |

### 1. Satz P: H_v^map, dim = n, k_H

**Übernommen.** Rahmen aus `erkundung/char2-allgemein/chatgpt-restprofile-9-11.md` §0: bewegter SC/FE-Rahmen über F = k(z), a = (1, a₁, a₂), J = Bild der q-Auswertung, H = {h ∈ J : a₁h, a₂h ∈ J}, n = dim H, k_H = dim HP₁. `opus-binaerer-schritt-m10-12.md` §2.1 (letzte Zeile) und §2.2: n und s der Profillisten sind dim `f0N` und dim `V0` desselben bewegten Rahmens; λ_{0,t} ≠ 0 an allen Stellen (`Moves.a0_ne_zero`). FA §3, Satz I: dim S ist der Rang der Auswertung V → E an generischem v, und die Spalten von S sind die Werte ℓ_v(t)ρ_v(t)ᵀ = z(t)(v).

**Hergeleitet.** Eine Abbildung T : X_F → A_F besteht aus drei Linearformen (T₀, T₁, T₂). Weil l_t(v) im Rahmen die Form (1, a_{1,t}, a_{2,t}) hat, ist die Keilbedingung l_t ∧ T(q_t) = 0 gleichwertig mit T₁(q_t) = a_{1,t}T₀(q_t) und T₂(q_t) = a_{2,t}T₀(q_t) (die dritte Minore folgt aus den beiden ersten, weil die erste Koordinate eins ist). Mit h = (T₀(q_t))_t heißt das h ∈ J, a₁h ∈ J, a₂h ∈ J. Die q-Auswertung X* → F^r ist injektiv mit Bild J (dim J = m). Also bestimmt h die drei Formen eindeutig, und T ↦ h ist ein Isomorphismus H_v^map → H. Dasselbe ist die Bedingung aus FA Satz I („Funktionale e_i ⊗ y − e₀ ⊗ y_i verschwinden auf allen z(t)(v)“). Ferner ist HP₁ = H + a₁H + a₂H das Bild des Spanns aller Koordinatenformen T_i unter der injektiven q-Auswertung. Daher ist k_H die Dimension dieses Spanns. Beides liest PD §1.1 richtig.

Die Keilbedingung ist unter einem äußeren Wechsel g ∈ GL(A_F) äquivariant (T ↦ gT) und unter Stellenskalierung invariant. Die Dimension des generischen Kerns hängt nicht von der Parametrisierung des transzendenten inneren Punkts ab. Das deckt die Umrechnung auf den Lean-Rahmen (v(z) = p + zq, äußerer Wechsel S₀) ab, wie PD §1.2 („Kontrolle der Rahmenwahl“) sagt.

**Urteil: trägt.**

### 2. Satz P: Vererbung in beide Richtungen

**Hergeleitet.** (a) *T(r) = 0.* Ist f(⟨r⟩) ≥ 2, so liegen zwei unabhängige Elemente von V ∩ (A ⊗ ⟨r⟩)³ vor. Ihre Auswertung Σ_c λ_c(v) d_c liegt in A_F ⊗ r. Wegen g = 0 ist die Auswertung auf V injektiv (dim S = 25 − g = dim V), also entstehen zwei unabhängige Vektoren P ⊗ r, Q ⊗ r in S_v mit P, Q unabhängig über F. Für T ∈ H_v^map folgt P ∧ T(r) = Q ∧ T(r) = 0, also T(r) ∈ ⟨P⟩ ∩ ⟨Q⟩ = 0. Benutzt wird nur die Injektivität auf diesem zweidimensionalen Schnitt, nicht die Reinheit der Pfade.

(b) *Hin- und Rückrichtung.* Mit S_v′ = (id ⊗ q)(S_v) (Punkt 3) gilt für T = T′∘q: wedge(id⊗T)(S_v) = wedge(id⊗T′)((id⊗q)S_v) = wedge(id⊗T′)(S_v′). Also liegt T genau dann in H_v^map, wenn T′ in H_v′^map liegt. Jedes T ∈ H_v^map faktorisiert nach (a) über q, und zwar eindeutig, weil q surjektiv ist. Damit ist T′ ↦ T′∘q ein Isomorphismus H_v′^map → H_v^map, also n′ = n. Die Koordinatenformen von T′∘q sind die zurückgezogenen Formen von T′, und der Rückzug (X/U)* → X* ist injektiv; also k_H′ = k_H.

**Urteil: trägt.** Nebenbei folgt k_H ≤ 12 für den ursprünglichen 64er, sobald f(⟨r⟩) ≥ 2 ist: alle Koordinatenformen verschwinden auf r (siehe Teil 2, Punkt 1).

### 3. Satz P: projizierte Auswertung des gewählten 59ers

**Hergeleitet.** Die Abbildung „Produkt ↦ ausgewerteter Pfad“ ist auf dem Produktraum F^{3×2} ⊗ F^{2×m} linear (ev_v ∘ Π) und vertauscht mit der Rechtsprojektion q. S_v ist ihr Bild auf R, S_v′ ihr Bild auf R′ = (id⊗q)(R). Eine Basis von R′ kann man aus den 64 projizierten Originalprodukten auswählen, denn diese spannen R′ auf. Für jede solche Basis ist S_v′ = ev′(Π′(R′)) = (id⊗q)(ev(Π(R))) = (id⊗q)(S_v). Der Wert hängt also nicht von der Basiswahl ab, nur vom Spann R′.

**Präzisierung.** PD §1.3 sagt richtig, dass nicht „fünf Produkte verschwinden“ müssen. Man sollte ergänzen, dass die 59 Stellen eine Teilmenge der 64 ursprünglichen Stellen mit projizierter Rechter sind. Dann ist auch klar, dass alle linken Faktoren binär und unverändert bleiben (Y/Ω-Typ, Lemma F). Das braucht PD §2 implizit.

**Urteil: trägt mit Präzisierung.**

### 4. PD §1.3: Quotient genau 59, echte binäre Zerlegung

**Hergeleitet.** Der Kern von id⊗q auf R ist R ∩ (F^{3×2} ⊗ F² ⊗ U). Π bildet F^{3×2} ⊗ F² ⊗ U (Dimension 12j) surjektiv auf (A ⊗ U)³ (Dimension 9j) ab, mit Kern τ(A ⊗ U) (Dimension 3j). Wegen R = Π⁻¹(V) liegt jedes Urbild eines Elements von V ∩ (A⊗U)³ in R. Also hat der Kern genau die Dimension 3j + f(U), und dim R′ = 64 − 3 − f(U) bei j = 1. Mit der Untergrenze 59 (über jedem Körper, `stand.yml` r-3212, B-036) folgt f(U) ≤ 2; bei f(U) = 2 ist dim R′ = 59. R′ enthält τ(A ⊗ X/U) (Projektion der Zielscheiben), wird von binären Rang-eins-Tensoren aufgespannt und liefert mit einer Basis aus ihnen eine binäre Brent-Zerlegung der Länge 59. Sie ist minimal über jedem Körper, also gelten die Rahmeneingänge (keine Nullterme).

**Urteil: trägt.**

### 5. PD §2: nur C₁₂, Ausschluss von B₁₂

**Hergeleitet (DIM).** Bei m = 12, r = 59 ist x = 5r − 24m = 7 und ρ_J = 36 − dim S = 13 + g. Mit s = 0 (Lemma F, OF §1.2 F2) und h* = ρ_J − 3n + s ergibt x = v + g + 2(d+e) + h* genau n = 3 + g + d + e und h* = 4 − 2g − 3(d+e). Das sind PDs Formeln. n′ = 4 (Punkt 2) gibt g + d + e = 1. Aus 2g ≤ d + e (FA §2, nachvollzogen dort; Eingänge Lemma F, s = 0, DIM; kein Rang) folgt g = 0, d + e = 1, h* = 1.

**Übernommen (OF §3.1, §3.4).** Die Profile mit s = 0 bei m = 12 sind A₁₂, B₁₂ = (0,0,1,1,4,4,0), C₁₂ = (0,1,0,1,4,4,0), (1,0,0,2,4,4,0) und (2,0,0,0,5,5,0), hier in der Reihenfolge (g,d,e,h*,v,n,s) von OF §3.4; die Tabelle OF §3.1 schreibt dieselben Tupel als (v,g,d,e,h*,n,s), z. B. C₁₂ = (4,0,1,0,1,4,0). Die Zuordnung B₁₂ ↔ (d,e) = (0,1), C₁₂ ↔ (1,0) stimmt mit PD überein. B₁₂ fällt über F₂: Bei d = 0 und s = 0 ist jeder quadratische H-Kernvektor rein diagonal (`chatgpt-restprofile-9-11.md` §2.1, nach OF von Fable gegengelesen), D_H = 0 nach Lemma F, also L = 6n = 24; zugleich HP₂ ⊆ JP₁ = S mit dim S = 23. Kein Rang-Eingang.

**Hergeleitet.** Das Profil (4,1,0,0,2,4,0) in Tabellenschreibweise (g = 1) fällt doppelt: an 2g ≤ d + e und nach OF §3.2 an 24 > 22. Der Schluss auf C₁₂ hängt deshalb nicht allein an der Frobenius–Koszul-Schranke. A₁₂ (n = 3) tritt wegen n′ = 4 nicht auf; sein Ausschluss (mit Lemma S bis Breite 11) wird nicht gebraucht.

**Urteil: trägt.**

### 6. PD §3.2: B4 → Punktsumme 18

**Übernommen.** Fables (B4) (`fable-c12-neuer-ansatz.md` §2) ist Lemma S mit R(⟨3,2,12−j⟩) = 5(12−j), bei j = 1 also die 55. Dot hat sie in `chatgpt-c12-singulaere-projektion.md` §2 für die Schranke ≥ 21 − j benutzt. Fable benutzt sie außerdem in (B5) (R_t injektiv, |Ω₀| ≤ 15).

**Hergeleitet (Quelle der Tensor-Direktheit).** PDs Ersatz braucht B = ⊕_P P ⊗ W_P mit W_P = ⊕_c W_{P,c} und Σ_P dim W_P = 21. Ich habe das bis zur Quelle verfolgt:
- Farbdirektheit B = B₁ ⊕ B₂ ⊕ B₃, dim 21: Fable Satz A (A2), (A5) und (B2). Dort folgen E_Y ⊆ B, dim E_Y = |Y| − dim V_Y = 21 und dim B ≤ 21 aus Brent und der Zählung; kein Rang.
- Punktzerfall B_c = ⊕_P P ⊗ W_{P,c}: `chatgpt-c12-f2-e11-hebel.md` §2, letzter Absatz. Grundlage ist bei u = 2 die Lage d_Ω = q_Ω = 1, und dort ist S_Y = C_Y unter den Punktmultiplikatoren invariant (`codex-astra-e11-c12-f2.md` §2: „Bei dΩ=1 ist S_Y=C_Y unter a invariant, zerfällt also nach Punkten“). Kein Rang.
- k ≤ 3 und Σ_P dim Ξ(W_P) = 21 − k ≥ 18: `opus-c12-j1-lauf.md` §1 Punkte 1–3, von mir nachvollzogen. Liegt x₀ in W_P für eine Punktmenge S, sind die P ⊗ x₀ (P ∈ S) Elemente verschiedener direkter Summanden, also unabhängig; damit ist S linear unabhängig in F₂³.
- Der Filter X.n = 3h − a₀ kommt aus der Gleichungszahl a₀ = 3 + j des Bildes Ξ(X) und daraus, dass die rechten Y-Werte X erzeugen (Astra Rest 3 §1, Dot §2), nicht aus Lemma S.

**Nachgerechnet.** [`j1-nachlauf.sh`](opus-gegenlesung-ohne-fuenfundfuenfzig-und-sechzig/j1-nachlauf.sh) übersetzt `search4orb-j1.cpp` (Zeile 141: `if(sum<18||X.n!=3*h-4)return;`) und vergleicht die volle Ausgabe mit `ausgabe-j1-voll.txt`: byte-gleich, Schlusszeilen `compatible 0` in beiden Grad-Fällen, 26 s ([Log](opus-gegenlesung-ohne-fuenfundfuenfzig-und-sechzig/j1-nachlauf.txt)). Den Fall j = 0 (`search.cpp`, Summe ≥ 21, X.n = 3h − 3) habe ich nicht neu laufen lassen; er braucht B4 nicht.

**Hergeleitet (Verwendungsgrenze).** (B5) und |Ω₀| ≤ 11 (Fables Satz C/F) hängen an B4. Astra Rest 3 §1 schreibt ausdrücklich, dass „die Schranken für die Zahl der inaktiven Stellen und Satz F nicht gebraucht“ werden. In den übrigen tragenden Dateien zu Nr. 1–8 habe ich weder (B5) noch Satz F gefunden (Volltextsuche nach `B5`, `Satz F`, `|Ω₀|`, `höchstens einem`, `Punktdirekt`).

**Urteil: trägt.** `opus-c12-j1-lauf.md` nennt unter „Grenzen“ noch „Fables (B1)–(B4)“ als Struktureingänge. Tatsächlich gebraucht werden nur (B1), (B2) und der Punktzerfall.

### 7. PD §3.3: Einsetzpreise mit Restbreite 2 und 9

**Hergeleitet.** f ist monoton in U. Liegen 19, 20 oder 21 unabhängige gute Pfade über einem Rechtsraum der Dimension ≤ 10, vergrößert man ihn auf 10 und erhält f ≤ 59 − 30 − R(⟨3,2,2⟩). Der Labeltest (`chatgpt-c12-atomreste.md` §1, Absatz „reine Werte“; `chatgpt-c12-nr1-rest.md` §3) braucht sechs Pfade über höchstens drei Rechtsdimensionen: 59 − 9 − R(⟨3,2,9⟩) = 5 < 6. Die Restbreiten 2 und 9 sind richtig gelesen. Die alte Formulierung „21 ≤ 2j − 1 mit den Rangwerten bis 11“ (`chatgpt-c12-gemeinsamer-lift.md` §2) hätte bei j = 1 die 55 enthalten. Durch die Monotonie ist sie entbehrlich. Programme: Die zitierten Filter `sum≥…` und `X.n≥3h−4` stehen so in den Dateien. Sonstige Rangformeln (`2*j`, `5*k`, `55`) kommen in `lift.cpp`, `tl.cpp`, `tl_fast.cpp`, `trio.cpp`, `zwei.cpp`, `projection.cpp`, `h3.cpp` und den Grad-2-Prüfern nicht vor (Volltextsuche).

**Übernommen.** 45 = `five_mul_le_rank` in `K5Restrict.lean` (Blob 83164f2), über `ZMod 2`, k ≤ 9. Das ist die zugelassene binäre 45.

**Korrektur.** R_F₂(⟨3,2,2⟩) = 11 ist ein Eingang, der nicht in der Eingangsliste des Auftrags steht (59, 54, 45, 50, Lemma S). PD nennt ihn in §0 offen („die alten Ränge 6 und 11“), FA §0 ebenso. Eine eigene Fundstelle im Repo (Lean-Satz oder `stand.yml`-Eintrag) habe ich nicht gefunden. Er ist ein klassischer kleiner Rang (nach meiner Kenntnis Hopcroft–Kerr für ⟨2,2,n⟩; nicht am Primärtext nachgesehen). Genauer braucht man:
- 21 gute Pfade (`projection.cpp`, `zwei.cpp`): R(⟨3,2,1⟩) = 6 genügt bereits (Vergrößerung auf 11: 59 − 33 − 6 = 20 < 21). Der Rang 6 folgt aus einer Abflachung.
- 20 gute Pfade (`trio.cpp`, Dreier + Einzel): R(⟨3,2,2⟩) ≥ 10.
- 19 gute Pfade (zwei Dreier in Nr. 1, `nr1-rest/projection.cpp` Z. 241): R(⟨3,2,2⟩) ≥ 11, scharf.

Die Eingangsliste von PD §4 sollte „R(⟨3,2,1⟩) = 6, R(⟨3,2,2⟩) = 11“ ausdrücklich führen. An der Frage „ohne 55 und 60“ ändert das nichts.

**Urteil: trägt mit Korrektur (Eingangsliste).**

### 8. PD §3, §3.4: Abhängigkeit der C₁₂-Fälle Nr. 1–8

Geprüft ist nur die **Abhängigkeitsfrage**, nicht die Richtigkeit der Fallbeweise. Die Grundlage ist eine Volltextsuche über alle in PD §3.4 genannten Dateien und ihre mittelbaren Eingänge (`chatgpt-c12-l0-reste.md`, `chatgpt-c12-lemma-b.md`, `antigravity-c12-reste.md`, `codex-astra-e11-u2-luecke.md`, `chatgpt-e11-f2-letzter-datensatz.md`, `codex-astra-e11-c12-f2.md`, `chatgpt-c12-f2-e11-hebel.md`). Gesucht habe ich nach `55`, `60`, `Lemma S`, `Einsetz`, `R_F₂`, `⟨3,2,k⟩`, `2j−1`, `B4`, `B5`, `Satz F`, `f₁`, `Punktdirekt`, `höchstens einem`, `E₁₁ fällt/leer`. Jeder Treffer ist unten zugeordnet. Zusätzlich habe ich in jedem Fall einen Rang-Eingang bis zur Quelle verfolgt.

**Gemeinsamer Rahmen (übernommen, hergeleitet).** Astra §§1–3 (`codex-astra-e11-c12-f2.md`) leitet |Ω| = ρ + u + d_Ω + q_Ω, u ≤ d_Ω + q_Ω ≤ 2 und die Paarliste (10,18), (11,20), (11,21), (12,23) aus Brent, K35a, Θ-Injektivität und dem formalen Multiplikationsrang her. (10,18) fällt in §3 über Fano-Kubiken und Θ. In §§1–3 steht keine Rangzahl einer kleineren Breite. u = 0 bei k_H = 11 fällt in `chatgpt-c12-f2-e11-hebel.md` §3 über U_F und die zwölf Normalenspalten, ebenfalls ohne Rang.

| Nr. | verfolgter Rang-Eingang | Quelle | Befund |
|---|---|---|---|
| 1 (12,23), u=0 | (a) Labeltest „sechs gute Pfade in Rechtsdimension ≤ 3“; (b) „rechter Spann ≥ 11 bei 19/20 guten Paaren“ | (a) `chatgpt-c12-nr1-rest.md` Z. 70 (Verweis), `chatgpt-c12-atomreste.md` §1 → 59 − 9 − 45 → `five_mul_le_rank` (Lean, ZMod 2); (b) `chatgpt-c12-nr1-rest.md` Z. 63 → 59 − 30 − R(⟨3,2,2⟩) = 18 (dort schon so formuliert) | keine 55/60; zusätzlicher Eingang R(⟨3,2,2⟩) = 11 (Punkt 7). Die q-Relation aus `chatgpt-c12-l0-reste.md` §3 (p-Relation zurückgezogen, `chatgpt-c12-nr1-luecke.md`) ist rein strukturell. |
| 2 (12,23), u=1 | „21 ≤ 2j − 1, Rangwerte bis 11“ | `chatgpt-c12-gemeinsamer-lift.md` §2 → ersetzt durch Monotonie + Restbreite 2 (oder Restbreite 1 mit Rang 6) | Die 55 stand formal im Text, wird aber nicht gebraucht (Punkt 7). Grad 2: `chatgpt-c12-nr2-grad2.md` ohne Rangzahl. Die kubischen Kerne ⟨Q⟩, P₁Q stammen aus `chatgpt-c12-f2-e11-hebel.md` §5 (k_H = 12, formal). |
| 3 (12,23), u=2 | einziger Zahlwert: Produktrang 59, Pfadrang 23 | `codex-astra-c12-rest3.md` §1 („Bei Produktrang 59 und Pfadrang 23 enthält der Produktspann alle Ziele“), §2 Summe ≥ 21 bei j = 0 | nur das hypothetische Profil selbst; ausdrücklich ohne Satz F und ohne Ω-Schranken. Lemma B (`chatgpt-c12-lemma-b.md`, `opus-moonshot-c12.md` §3.1) ohne Rang. |
| 4 (11,21), u=2, U nicht annullierbar | Punktsumme ≥ 21 − j | `chatgpt-c12-singulaere-projektion.md` §2 → (B4) → ersetzt durch 21 − k ≥ 18 (`opus-c12-j1-lauf.md` §1) → Tensor-Direktheit (Punkt 6) → Fable (A2) (Brent) und Punktzerfall (d_Ω = 1) | keine 55; Lauf nachgerechnet (Punkt 6). |
| 5 (11,21), u=2, S annullierbar | Budget Σ dim A_P ≥ 22 | `chatgpt-c12-restfaelle.md` §4.1 → dim(HP₂)_Y = 20 aus U ∩ HP₂ = ⟨U_F⟩ und `chatgpt-c12-f2-e11-hebel.md` §3 (formale Budgets) | Handrechnung mit K35a; kein Rang kleinerer Breite. Bei nicht annullierbarem U Fünferfall wie Nr. 4. |
| 6 (11,20), u=2 | Fano-Auswertung: Quadrik mit sechs binären Nullstellen | `chatgpt-c12-restfaelle.md` §4.2 → einzige quadratische Fano-Relation (Summe aller sieben) | kein Rang; Fünferteil wie Nr. 4. |
| 7 (11,20), u=1 | (a) Kontraktionstest „Spann enthält invertierbare 2×2-Matrix“; (b) ⟨2,2,3⟩-Zielspanntest | (a) `opus-c12-nr7-a1.md` §2.2: Kontraktion von ⟨3,2,12⟩ mit L und r ergibt I₂ ⊗ Z; (b) `chatgpt-c12-restfaelle.md` §2 → `chatgpt-e11-f2-letzter-datensatz.md` §5: „drei Zielrichtungen, höchstens zwei Produkttypen“ | reine Zielspann-Argumente; auch (b) nennt keine Rangzahl für ⟨2,2,3⟩. Die E₁₁-Datei liefert hier eine **Methode**, ihre Schlussfolgerung §6 („E₁₁ fällt“) wird nicht benutzt. |
| 8 (11,21), u=1, f ∉ HP₂ | 21 gute Paare, Frobenius-Kürzung, 9 Paare (r₄, Ziel) | `antigravity-c12-nr7-nr8.md` §1.2–1.3 (+ `opus-c12-nr7-a1.md` A1 §1.2) | Die Zahl 21 kommt aus dim S_Y = 22 und der Atomstruktur, nicht aus Lemma S. Keine Rangzahl. |

**Hergeleitet (E₁₁).** Der einzige Treffer mit „R = 55“ in diesem Dateikreis ist die Kopfzeile und §6 von `chatgpt-e11-f2-letzter-datensatz.md`. Diese Stellen ziehen die Folgerung aus dem E₁₁-Ausschluss und werden von keiner C₁₂-Datei als Eingang zitiert. Zitiert werden dort nur §§3–5 als Methode („Drei-Rechtsformen-Beweis“, Wedge, ⟨2,2,3⟩-Projektion). PDs Unterscheidung „E₁₁-Hebel als Methode ≠ E₁₁-Nichtexistenz“ (PD §3.1) trifft zu.

**Präzisierungen.**
- Die Quellenspalte in PD §3.4 ist unvollständig. Für Nr. 1 fehlen `chatgpt-c12-l0-reste.md` §3 (q-Relation) und `antigravity-c12-reste.md` §5.2 (mindestens vier Rahmen auf der Momentengeraden), für Nr. 3 `chatgpt-c12-lemma-b.md`. Rang-Eingänge enthalten sie nicht.
- `chatgpt-c12-restfaelle.md` §3 schließt Nr. 8 nicht selbst ab (letzter Absatz: „Noch fehlt der Widerspruch …“). Der Abschluss steht in `antigravity-c12-nr7-nr8.md` §1. PD führt beide auf; das ist richtig, sollte aber so gelesen werden.
- Unverändert bleiben die beiden Grad-eins-Zellen von Nr. 2 (`lift.cpp`, `tl_fast.cpp`) als Programme ohne unabhängigen Nachbau. PD §5 sagt das selbst.

**Urteil: trägt mit Präzisierung.** Unter den gelesenen Quellen brauchen die tragenden C₁₂-Ausschlüsse weder R(⟨3,2,11⟩) ≥ 55 noch R(⟨3,2,12⟩) ≥ 60 noch die Nichtexistenz von E₁₁. Ob die Fallbeweise selbst tragen, habe ich nicht geprüft.

### 9. Atlas §3: PV §4 ohne die 55

**Nachgerechnet.** `pvcheck.py` (über `run.sh`, Punkt 12): 288 Fälle G = 11 und 144 Fälle G = 12 mit Bildrang elf. In allen 144 G = 12-Fällen hat der Relationslinksraum Rang 2 und enthält genau zwei Y-Matrizen.

**Hergeleitet.** Liegt die Linke jedes gehobenen Relationstensors in einem zweidimensionalen Raum mit Basis aus zwei Rang-eins-Matrizen Y₁, Y₂, dann ist er Y₁ ⊗ B′ + Y₂ ⊗ B″. Das sind höchstens zwei Y-Produkte, und die Länge ist ≤ 52 + 2 = 54 mit ≤ 13 Ω. Linksränge bleiben unter Rechtsprojektion gleich, also auch die Ω-Zahl.

**Übernommen und abgeglichen (Lean, `paket-m11-rest/M11Rest.lean`).** `eleven_not_A11` hat die Voraussetzung `Fintype.card (OmegaT alg) = 12`, nicht „Profil A₁₁“. Die Brücke ist `eleven_omega_rval`: Jeder binäre 54er hat entweder genau zwölf Ω-Stellen oder einen binären Rahmen `alg′` mit bewegtem Rahmen im Profil E₁₁. Der Rahmen ist ein Basiswechsel mit Skalarerweiterung und erhält die Linksränge, also |Ω|.

**Übernommen und nachvollzogen (Astra §2, §6, `codex-astra-e11-c12-f2.md`).** Im Profil E₁₁ gilt |Ω| = 12 + u + d_Ω + q_Ω mit u ≤ d_Ω + q_Ω ≤ 2. Bei u = 2 ist |Ω| ≥ 14 sofort. Bei u ≤ 1 zeigt der erste Absatz von §6: Wären alle ersten Fehlertripel null, so lägen wegen w_Y = b₀u_Y alle zweiten in U³; das Annullatorverbot macht sie null, und die lineare H-Relation widerspricht Θ. Ein nichtnulliges erstes Tripel hat Komponentenrang ≥ 2, also dim ℒ = 2 und d_Ω = q_Ω = 1. Damit ist |Ω| ≥ 14. Der Schritt braucht ℓ₀ = 0 nicht. Der letzte Datensatz (11,21,1,1,1) wird nicht erreicht.

**Präzisierung.** Der Atlas schreibt „A₁₁ (12 Ω) ist ausgeschlossen“. Lean schließt genau die 54er mit |Ω| = 12 aus. Die Lesart „jeder 54er mit ≤ 13 Ω fällt“ braucht `eleven_omega_rval` als Brücke: entweder |Ω| = 12, oder E₁₁ mit |Ω| ≤ 13, gegen Astra §6. Damit ruht PV §4 jetzt auf Astra §6, erster Absatz. Das ist Prosa, laut `stand.yml` (Eintrag `e11-c12-f2-rest`) nicht gegengelesen, und in Lean nicht vorhanden (offener Teil von E₁₁ in `paket-m11`). Bisher ruhte die Stelle auf der 55, also mittelbar auf ganz E₁₁. Der neue Eingang ist kleiner, aber er muss vor einer Formalisierung eigens gegengelesen werden. Der Fall G ≤ 11 (Länge ≤ 53 gegen 54, B-043) ist aus PV übernommen.

**Urteil: trägt mit Präzisierung.**

### 10. Atlas §2.1: S24

**Hergeleitet.** Für eine Ω-Stelle mit unabhängigen p, q und Ausrichtung ℰ(ρ_c) = ℓ_c ⊗ α_c erzwingt die Additivität ℰ(x) + ℰ(y) = ℰ(x+y) bei unabhängigen p, q gleiche α. Dann ist F = p⊗p⊗α + q⊗q⊗α + (p+q)⊗(p+q)⊗α = (p⊗q + q⊗p)⊗α in Charakteristik 2. Für einen reinen Pfad P ⊗ x ist diag(F) = (P∘P) ⊗ α = P ⊗ α = ℰ(x), weil P binär ist. Spannen die reinen Rechten X auf und ist ℰ surjektiv, so ist diag ∘ F surjektiv auf A ⊗ M (Dimension 12). Mit E_alt ⊆ Bild F (Dimension 12, Kern von diag) folgt rang F = 24 = dim Sym²(A) ⊗ M und dim ker F = 1. Wegen ℰ(K) = 0 liegt V ∩ (A ⊗ K)³ in ker F, also f(K) ≤ 1. Die Zusätze f₁ ≤ 1 und f₂ ≤ 3 außerhalb K setzen voraus, dass ein reiner K-Pfad ker F erzeugt. Der Atlas sagt das („in dieser Lage“). Das Keilrang-Lemma (Rang ≥ 2 bzw. ≥ 3) habe ich nachvollzogen.

**Übernommen.** Dass die Ω-Werte E_alt erzeugen (Normalenargument P3 §3.3 mit der Keilsurjektivität auf der τ-Ausgabe), habe ich nicht unabhängig nachvollzogen.

**Urteil: trägt.** Nach PD gilt f₁ ≤ 1 ohnehin allgemein; S24 bleibt für die Sättigung des 60er-Quotienten (Punkt 11) und für f₂ ≤ 3 im ausgerichteten Zweig nützlich.

### 11. Atlas §2.2: der 60er-Quotient in P3 §4.1 ohne die 60

**Hergeleitet.** Das Lemma „V = ker λ ⊂ D, w ∈ D ∩ ker q mit λ(w) = 1 ⇒ q(V) = q(D)“ ist richtig (v ↦ v + λ(v)w). q(D) = ∏ q(D_c), und jedes D_c wird von einfachen Farbtensoren erzeugt; also ist der projizierte Pfadraum rein. Im Quotienten nach K = ker ℰ faktorisiert ℰ zu einem Isomorphismus X/K → A ⊗ M. Die Ausrichtung bleibt erhalten, und R̄ enthält die projizierte Zielausgabe; also gilt S24 dort. Mit dim V̄ = 25 − f(K) (Punkt 4) und rang F̄ = 24 ≤ dim V̄ folgt f(K) ≤ 1. Der reine K-Pfad der billigen Relation gibt f(K) ≥ 1. Also dim R̄ = 36 + 24 = 60 ohne R(⟨3,2,12⟩) ≥ 60.

**Präzisierung.** Hergeleitet ist die **Länge** 60 des konkreten Quotienten. Nicht hergeleitet ist, dass dieser 60er minimal (optimal) ist. Ohne R ≥ 60 ist er womöglich ein nicht minimales Verfahren. Profil- und DIM-Aussagen, die minimale Länge voraussetzen (Profillisten bei r = 5m, Lemma-F-Rahmen ohne Nullterme), darf ein späterer Schritt deshalb nicht ungeprüft auf ihn anwenden. Der Atlas sagt das in §2.2 („Einordnung“) sinngemäß. Der anschließende Opus-Bericht zum Zweig (0,0,1) liegt auf `main` noch nicht vor (`opus-13-3-pi-drei-quotient.md` fehlt, nur der Auftrag liegt dort). Dieselbe Vorsicht gilt für FA §6.3 („der Quotient nach einem Paarvektor ist ein 60er“): Die Dimension 60 folgt jetzt aus f(⟨y⟩) = 1 (PD §4), die Optimalität nicht.

**Urteil: trägt mit Präzisierung.**

### 12. `run.sh` des Atlas

**Nachgerechnet.** [`atlas-nachlauf.sh`](opus-gegenlesung-ohne-fuenfundfuenfzig-und-sechzig/atlas-nachlauf.sh) vergleicht zuerst die 16 Eingabedateien unter `input/` mit den Originalen auf `main`. Bis auf Leerzeilen und Leerraum sind alle gleich (`quot.cpp` ↔ `chatgpt-13-3-pi-vier/quot.cpp`, `p1/p2/p3/sk`-Budgets, die fünf P2S-Skripte, die sechs Referenzlisten ↔ `chatgpt-13-3-pi-drei/refs/`). Danach läuft `PYTHONSAFEPATH=1 ./run.sh`: Exitcode 0, alle drei Referenzausgaben byte-gleich, 12 s Wandzeit, Python 3.11 und g++ der Umgebung ([Log](opus-gegenlesung-ohne-fuenfundfuenfzig-und-sechzig/atlas-run.txt)). `run.sh` schreibt nur in ein temporäres Verzeichnis.

**Hergeleitet.** Die Registerprüfung (`audit.py`) lockert f₁ auf 2 und f₂ auf 4. Mit PD gilt wieder f₁ = 1. Die Zeilenmenge mit (f₁, f₂) = (1, 4) ist dann eine Teilmenge der gelaufenen. Die einzige neue Form κ = 2, j = 2, r = (1,1,2) bleibt die einzige zusätzliche Zeile. Ihr unabhängiger Ausschluss (Atlas §5.3, letzter Absatz, über §2.3) ist übernommen, nicht von mir nachvollzogen.

**Urteil: trägt.**

### Prüfung, ob f(U) ≤ 1 die gebrauchte Form ist

**Hergeleitet.** Satz P liefert f(⟨r⟩) ≤ 1 für **binäre** Linien r im ursprünglichen V (Breite 13). Für eine nicht binäre Linie wäre der Quotient nicht binär. Die B-Stellen des Atlas benutzen genau diese Form, wie ich an diesen Stellen nachgelesen habe:
- SK §2.2: „zwei reine Tensoren über einer binären Rechtslinie“, „x injektiv wegen der trivialen Punktschnitte“;
- P1 §5, Z. 61, 65: gemeinsamer Nichtnullvektor zweier binärer Rechtsspanne U_T;
- P2R Z. 16, 24: zwei unabhängige reine Pfade über derselben rechten Linie;
- PR Z. 98, 112, 183 sowie ST Z. 166: reine Farbpfade über derselben Nichtnullrechten bzw. eine binäre Kerngerade.

Eine Verwendung von f₁ für Linien über dem Erweiterungskörper habe ich nicht gefunden. Die f₂-Verwendungen in der Kette (Suche nach `f₂`, `f_2`, `55` in 26 Kettendateien) liegen alle in Atlas-Zeilen, die schon ersetzt oder als kleine Breite eingeordnet sind: P1 §6, P2R §5, E13 §5, PV §4; in P1R Z. 18–41 im Breite-4-Quotienten (Ränge 11, 15, 20); in N3 nur als Eingangsliste, benutzt werden in §5 nur f₁ und f₄.

### Gesamturteil

**Trägt mit Vorbehalten.** Unter den gelesenen Quellen kommt die auf `main` vorhandene 13.3-Kette ohne R_F₂(⟨3,2,11⟩) ≥ 55 und ohne R_F₂(⟨3,2,12⟩) ≥ 60 aus. Damit hängt sie auch nicht mehr an der Nichtexistenz von E₁₁ (11,21). Der Atlas allein reichte nicht (sein eigener Befund in §7). PD schließt die dort benannte Lücke, die allgemeine Punktdirektheit f₁ ≤ 1 vor der binären Ausrichtung. Der Weg führt über Satz P, den geerbten 59er und den C₁₂-Profilausschluss. Satz P und der Schluss auf C₁₂ sind kurz und von Hand nachvollziehbar.

Die Kette ruht danach auf diesen Eingängen:
1. den **C₁₂-Fallbeweisen** Nr. 1–8 als Profilausschluss, einschließlich der beiden nur programmgetragenen Grad-eins-Zellen von Nr. 2 (`lift.cpp`, `tl_fast.cpp`). Die Abhängigkeit habe ich geprüft, ihre Richtigkeit nicht;
2. **Astra §6, erster Absatz** (`codex-astra-e11-c12-f2.md`) für PV §4. Das ist Prosa, nicht gegengelesen, nicht in Lean;
3. den Rängen 54, 59 (jeder Körper), 45, 50 (binär) sowie den kleinen Rängen **R(⟨3,2,1⟩) = 6 und R(⟨3,2,2⟩) = 11**. Der letzte steht nicht in der Eingangsliste des Auftrags und hat im Repo keine eigene Fundstelle;
4. Lean `eleven_omega_rval` und `eleven_not_A11` für A₁₁.

Was fehlt, liegt außerhalb dieser Frage: Die Kette selbst ist bei π′ = 3 nicht geschlossen (Zweig (0,0,1), der Bericht fehlt auf `main`). Ein späterer Schritt dort darf den 60er-Quotienten nicht als optimales Verfahren behandeln, sonst kehrt die 60 zurück (Punkt 11). Die Vollständigkeit des Atlas habe ich nur stichprobenhaft geprüft (Suche nach f₁, f₂ und 55 in den Kettendateien), nicht Zeile für Zeile.

---

## Teil 2: Was sich ergibt (vermutet)

1. **Ein kürzerer Weg über k_H (vermutet).** Satz P zeigt mehr als PD nutzt: Ist f(⟨r⟩) ≥ 2, verschwinden **alle** Koordinatenformen aller H-Abbildungen auf r. Also liegt r im gemeinsamen Kern der H-Formen, und k_H ≤ 12. Ließe sich für jeden 64er im Profil 13.3 k_H = 13 zeigen, so folgte f₁ ≤ 1 sofort, ohne jeden C₁₂-Fallbeweis. Bekannt ist k_H ≥ 11 (SK §2.2, Lemma D). Liegt k_H bei 11 oder 12, so haben höchstens 13 − k_H binäre Linien f ≥ 2. Nur Linien im gemeinsamen H-Kern K_H kommen in Frage; bei k_H = 12 ist das höchstens eine Linie. Zudem erbt der 59er k_H′ = k_H ∈ {11, 12}. Bei bekanntem k_H des 13.3-Profils fiele also schon ein Teil der C₁₂-Paare weg: k_H = 12 lässt nur (12,23) zu (Nr. 1–3), k_H = 11 nur (11,20) und (11,21).
2. **Satz P für Ebenen (vermutet).** Für dim U = 2 sagt Lemma S mit 54 nur f(U) ≤ 4. Satz P überträgt sich nicht wörtlich, weil zwei Pfade über verschiedenen Rechten nicht dieselbe Rechte treffen. Eine Variante wäre: Enthält V ∩ (A⊗U)³ zu jeder Rechten r ∈ U zwei unabhängige Linksanteile, dann gilt T(U) = 0, und der 54er-Quotient erbt n = 4 in Breite 11 (dort E₁₁ oder A₁₁ mit n = 3 nach OF §3.1). Das würde die f₂-Stellen gleichartig behandeln wie PD die f₁-Stellen. Mit der 54 allein bleibt f₂ ≤ 4, die PV-, E13-, P1- und P2R-Ersetzungen des Atlas wären dann vereinheitlicht.
3. **Nächste Prüfstellen (vermutet).** (a) Astra §6, erster Absatz, gegenlesen lassen; das ist jetzt die einzige Stelle aus dem E₁₁-Umfeld in der 13.3-Kette, und sie ist klein. (b) Eine Rechenkontrolle von Satz P an echten binären Verfahren: an einem Hopcroft–Kerr-65er für m = 13 eine binäre Linie mit f ≥ 2 suchen, projizieren und n, k_H beider Verfahren über einem großen Körper GF(2^k) vergleichen. Satz P gilt für jede Länge, die Minimalität geht nur in §1.3 ein. (c) Für den offenen Zweig (0,0,1) vorab festlegen, welche Eigenschaften des 60er-Quotienten ohne Minimalität gelten (Satz P liefert z. B. n̄ = n ohne Optimalität).

---

## Gelesen, Offenlegung, Verbrauch

**Gelesen.** `CLAUDE.md` (eingeblendet), der Auftrag, `PROTOKOLL.md` nur den Kopf. Ganz gelesen: beide Gegenstände; PDs Auftrag. Abschnitte: FA §§0–3; `chatgpt-restprofile-9-11.md` §0; `opus-binaerer-schritt-m10-12.md` §§1–3; `codex-astra-e11-c12-f2.md` §§1–3, 6; `chatgpt-c12-f2-e11-hebel.md` §§1–3; `fable-c12-neuer-ansatz.md` §§1–2; `opus-c12-j1-lauf.md`; `chatgpt-c12-singulaere-projektion.md` §§1–2; `codex-astra-c12-rest3.md` §§1–2; `chatgpt-c12-gemeinsamer-lift.md` §2; `chatgpt-c12-atomreste.md` §§1–2; `chatgpt-c12-nr1-rest.md` §3; `chatgpt-c12-restfaelle.md` §§3–4; `chatgpt-e11-f2-letzter-datensatz.md` §5; `antigravity-c12-nr7-nr8.md` §1 (Überblick); `opus-c12-nr7-a1.md` §2.2; `gegenlesung-c12-nr2-nr7.md` Teil 1 (Fallabdeckung); `opus-moonshot-c12.md` Tabelle und §1; SK §2.2; `lage-n2m.md` §3; `M11Rest.lean` (`eleven_not_A11`, `eleven_rank_of_noE11`), `eleven_omega_rval`, `K5Restrict.lean` (`five_mul_le_rank`); `stand.yml` (r-3211, r-3212, C₁₂-Einträge). Volltextsuchen wie in Punkt 8 und im Abschnitt zur Form f(U) ≤ 1 beschrieben. In `versuche/` nur die Dateinamen der C₁₂- und E₁₁-Einträge; ich beginne keinen eigenen Ansatz, darum keine neue Ablage. `STATUS.md`, `LOG.md`, `pruefvermerke/` und `archiv/` habe ich nicht gelesen.

**Offenlegung.** Aus dem Projektgedächtnis war nichts eingeblendet. `stand.yml` und `lage-n2m.md` enthalten Stand- und Gegenlesevermerke; ich habe sie nur zur Lage der Eingänge benutzt, nicht als Beleg.

**Verbrauch.** Eine Sitzung, keine Subagenten, keine Fremdmodell-Anfragen, kein Lean-Bau. Zwei Rechenblöcke: Atlas-`run.sh` 12 s, j = 1-Nachlauf 26 s. Gesamtdauer etwa drei Stunden.

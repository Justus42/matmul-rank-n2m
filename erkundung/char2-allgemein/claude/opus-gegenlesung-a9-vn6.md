Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung von `chatgpt-a9-vn6.md` mit Nachrechnung (A₉, ρ = 3, Charakteristik 2, Tripel (6, 4, 0), Teilfall j = 1, p_H = 6, D = ∅)

Gegenstand: `erkundung/char2-allgemein/claude/chatgpt-a9-vn6.md` (kurz VQ). Auftrag: `erkundung/char2-allgemein/claude/auftrag-opus-gegenlesung-a9-vn6.md`. Kürzel (alle Pfade unter `erkundung/char2-allgemein/claude/`): VN = `chatgpt-a9-sechs-vier-null.md`, OV = `opus-gegenlesung-a9-sechs-vier-null.md`, SD = `chatgpt-a9-sieben-zwei-defekte.md`, RS = `chatgpt-a9-r-hoechstens-sechs.md`, GB = `claudecode-a9-groebner.md`. KK, LR, SC/FE, DQ, OL und die Quelle des Begriffs „Y-Punkt“ habe ich nicht gelesen. Wo VQ sich auf sie stützt, sage ich das.

## Übersicht

| Kontrollpunkt | Urteil | Korrektur |
|---|---|---|
| 1. VQ1: A_{n_H}^{−1} w_L = Q_L(n_H)² ⊗ ν_L / G_L(n_H) bei w_L = δ_L² ⊗ ν_L | stimmt, auch bei Fernschnitt | Keine sachliche Korrektur. Ergänzen: δ_L = e₀ × n_L, und A_L × δ_L = n_L gilt exakt für jeden affinen Punkt A_L ∈ L. Also ist Q_L(n) = n × n_L exakt, nicht nur bis auf Skalar, und unabhängig von A_L. Wesentlich ist, dass A_n mit n(P) für den normierten Blockpunkt (P₀ = 1) multipliziert; mit unnormierten Punkten bricht die Formel (Gegenprobe). |
| 2a. VQ2: Quartikkern ∝ 1/D_L(n_H) | stimmt, auch bei Fernschnitt | Klarstellen: Proportional zu 1/D_L sind die Koordinaten in der Basis Q_L² ⊗ ν_L. In der Basis A_{n_H}^{−1} w_L, also in den w-Koordinaten, sind es G_L/D_L. Der Satz „die tatsächlichen Kernkoordinaten c_L/G_L(n_H)“ meint die erste Basis. |
| 2b. Gleichwertigkeit mit c_L D_L(n_H) = t_H G_L(n_H) | stimmt in folgender Form | VQ2 für ein H ist gleichwertig mit j_* ∈ A_{n_H} U_H. VQ2 für alle vier H ist also gleichwertig mit j_* ∈ ⋂_H A_{n_H} U_H. Daraus folgt nicht, dass die vier Räume A_{n_H} U_H übereinstimmen. VQ sagt das selbst („Dies allein sagt noch nicht j_* ∈ D⁺“). |
| 2c. Nachrechnung VQ1, VQ2 | keine Abweichung | Gerechnet über GF(2⁴), GF(2⁵), GF(2⁸), GF(2¹⁶), mit und ohne Fernschnitt, mit fünf Gegenproben (§6, Anhang C). |
| 3a. Interpolation der G_L aus vier Werten | stimmt | Ergänzen: (i) G_L(e₀) = 1 legt c_L fest; das ist die monische Normierung von VQ. (ii) Vier verschiedene Bilder auf L bedeutet: L meidet die sechs Punkte H ∩ H′. (iii) Hauptkorrektur zur Einordnung: Im generischen Fall legt VQ2 den Normalen und dem Tupel (t_H) keine abgeschlossene Bedingung auf. VQ2 parametrisiert dann nur die Markierungen als Wurzeln von sechs Kubiken. Als Filter wirkt im Vorfilter nur die Dreifachpunktbedingung, also vier Gleichungen. |
| 3b. 18 Markierungsinzidenzen in 17 Blockdimensionen erzwingen einen Punkt mit ≥ 3 Λ-Markierungen | stimmt | Schärfer: Höchstens vier Λ-Markierungen je Punkt (kubische Unisolvenz). Es gilt τ₃ + 2τ₄ = 1 + e′. Dabei zählt τ_m die Punkte mit m Markierungen und e′ die Blockdimensionen außerhalb der Markierungsrichtungen. Jede Λ-Gerade durch einen Zweierblock markiert ihn. Im Minimaltyp τ₃ = 1, e′ = 0 ist die ganze Blockzerlegung durch die Vorfilterdaten festgelegt. |
| 3c. Einfacher geometrischer Widerspruch aus VQ2 und kubischer Unisolvenz? | keiner; es gibt explizite Beispiele | Über GF(2⁵) und GF(2⁸) gibt es Konfigurationen, die alle Vorfilterbedingungen erfüllen, darunter 46 im Minimaltyp mit direkter Blockzerlegung (§3.3). Zwei übersehene Punkte benenne ich: Eine vierte Λ-Gerade durch den Dreifachpunkt bekommt ihn aus VQ2 automatisch als Wurzel. Am Dreifachpunkt sind T_P und N_P skalar. Beides ist kein Widerspruch. |
| 4a. VQ3: Normierungen λ_L = 1, μ_{H₁} = 1, Relationsbasis mit ≤ 2 aktiven H | zulässig | Keine Korrektur. |
| 4b. VQ3: fehlt eine für die Notwendigkeit gebrauchte Bedingung? | keine fehlt | Drei Präzisierungen. (i) Die Rahmen (a_L, b_L) sind durch die Pfade festgelegt, also Unbekannte und nicht frei wählbar. (ii) „[a_L] kein Y-Punkt“ muss aus dem Rahmen folgen, sonst streichen; das kann ich nicht nachprüfen. (iii) Am Dreifachpunkt die Skalarität von T_P, N_P ausdrücklich als frühen Filter führen. Nicht kodiert ist die Begleiteigenbasis; VQ sagt das. RE1 habe ich nur gegen SD1 und RS7 abgeglichen, nicht gegen KK. |
| 5. Machbarkeit | Vorfilter billig, aber schwach; Gesamtsystem stark überbestimmt | Vorfilter: 47 Unbekannte, 24 + 4 Gleichungen, erwartete Dimension 19. Eine Elimination oder Suche nur auf dem Vorfilter lohnt nicht. Sinnvoll ist ein späterer Rechenauftrag zur Gleichheit der Räume A_{n_H} U_H im Minimaltyp, als Suche über GF(8) oder GF(16). GF(2) und GF(4) scheiden wegen p_H = 6 aus. Eine Elimination des Gesamtsystems halte ich nach GB für außer Reichweite. |
| Rechenblock | keine Abweichung | Siehe §6. Probe (nur Hinweis): In allen 46 Minimaltyp-Beispielen ist dim(A_{n_H} U_H ∩ A_{n_{H′}} U_{H′}) = 1 für jedes Paar, statt 3. |

**hergeleitet (Prosa)** — Gesamturteil: VQ1 und VQ2 stimmen. Die Herleitungen in VQ §1.1 und §1.2 tragen Schritt für Schritt, und die Nachrechnung auf Zufallsdaten zeigt keine Abweichung, auch nicht bei Fernschnitt. Die Interpolation und die Dreifachpunktbedingung stimmen ebenfalls. Der „geometrische Vorfilter“ filtert aber kaum. VQ2 ist im generischen Fall eine Parametrisierung der Markierungen und keine Bedingung an die zehn Normalen. Der Vorfilter hat deshalb über dem algebraischen Abschluss eine Lösungsmenge der erwarteten Dimension 19, und schon über GF(2⁵) und GF(2⁸) finden sich Beispiele. Einen einfachen Widerspruch aus VQ2 und kubischer Unisolvenz gibt es deshalb nicht. Das reduzierte System VQ3 ist nach meiner Lesung ein richtiges notwendiges System; seine Normierungen sind zulässig. Die eigentliche Einschränkung steckt in der gemeinsamen Dreierbasis D⁺, also darin, dass die vier Räume A_{n_H} U_H übereinstimmen. Das sind rund 60 Bedingungen. In allen Proben ist schon der Schnitt zweier solcher Räume nur eindimensional. Das ist nur ein Hinweis.

## 0. Lesestand und Offenlegung

**übernommen (Quelle)** — `main` bei Commit `1d9899a62597a5c84b0dbcf8af7e7817ba1d20e8`. Blobs: `CLAUDE.md` `1152cc52`, Auftrag `b3eaa49a`, VQ `ee9b5990`, VN `d0e67050`, OV `a7344894`, SD `d13a057f`, RS `c569d3fe`, GB `a56b2abe`.

**hergeleitet (Prosa)** — Gelesen: `CLAUDE.md`, der Auftrag, VQ ganz und VN ganz. Aus OV die Übersichtstabelle, das Gesamturteil und §0, dazu Anhang A und Anhang B bis zum Beginn des synthetischen Blockmodells. Die Überschriftenliste von OV habe ich gesehen. Aus SD §1 mit dem Vorspann (SD1), §1.1–§1.4 und §2 bis SD8. Aus RS §1.1–§1.3 und den Anfang von §1.5 (RS7); über eine Stichwortsuche auch einige Zeilen der Tabelle in §1.4 und die beiden offenen Absätze am Ende von SD. Aus GB den Kopf, §2, §3 und §4. Das geht leicht über die Abschnittsangaben des Auftrags hinaus. Inhaltlich benutzt habe ich daraus nur SD1 (Form von F_{L,P}) und RS7, beide zum Abgleich von RE1. Nicht geöffnet: `PROTOKOLL.md`, `STATUS.md`, `LOG.md`, `pruefung-*.md`, die Übergaben, `erkundung/lage-n2m.md`, KK und alle anderen Dateien. Eingeblendet war nichts außer `CLAUDE.md` und dem Auftrag. Keine Subagenten, keine Fremdmodelle, ein Rechenblock von zusammen etwa fünf Minuten.

## 1. Kontrollpunkt 1: VQ1

**hergeleitet (Prosa)** — Rahmen wie in VQ §1. Für ein Λ mit drei Markierungen spannen die Quadrate P_{Li}² den Raum Γ²(ker n_L) auf. Also ist U_L = Γ²(ker n_L) ⊗ ν_L, und U_L ∩ V∞ wird von δ_L² ⊗ ν_L erzeugt, mit δ_L ∈ ker n_L ∩ ker e₀. Es ist δ_L = e₀ × n_L = (0, n_{L,2}, n_{L,1}). **Charakteristik 2:** n_L(δ_L) = n_{L,1}n_{L,2} + n_{L,2}n_{L,1} = 0. Für A_L = (1, A₁, A₂) auf L gilt A_L × δ_L = (A₁n_{L,1} + A₂n_{L,2}, n_{L,1}, n_{L,2}) = n_L, denn n_{L,0} = A₁n_{L,1} + A₂n_{L,2}. Mit a × (b × c) = (a·c)b − (a·b)c folgt Q_L(n) = n × n_L = n(δ_L)A_L + n(A_L)δ_L. Das ist exakt und hängt nicht von der Wahl von A_L ab.

**hergeleitet (Prosa)** — Schreibe P(t) = A_L + tδ_L. Dann ist P(t)² = A_L² + t(A_L⊗δ_L + δ_L⊗A_L) + t²δ_L² ein Polynom vom Grad zwei mit Tensorkoeffizienten. Lagrange-Interpolation an t₁, t₂, t₃ ist also exakt: P(s)² = Σ_i ℓ_i(s) P_{Li}² mit ℓ_i(s) = ∏_{j≠i}(s + t_j)/(t_i + t_j). Der Leitkoeffizient gibt δ_L² = Σ_i P_{Li}²/∏_{j≠i}(t_i + t_j). Für n(δ_L) ≠ 0 ist Q = n(δ_L)P(s) mit s = n(A_L)/n(δ_L). Wegen n(P_{Lj}) = n(δ_L)(s + t_j) folgt Q² = Σ_i ∏_{j≠i} n(P_{Lj}) P_{Li}²/∏_{j≠i}(t_i + t_j). Für n(δ_L) = 0 ist Q = n(A_L)δ_L und n(P_{Lj}) = n(A_L) für alle j; die Formel gilt dann direkt. A_{n_H} multipliziert den Block an P_{Li} mit n_H(P_{Li}), dem Wert am normierten Blockpunkt. Daraus folgt

  G_L(n_H) · A_{n_H}^{−1} w_L = Σ_i ∏_{j≠i} n_H(P_{Lj}) P_{Li}² ⊗ ν_L / ∏_{j≠i}(t_i + t_j) = Q_L(n_H)² ⊗ ν_L.

Das ist VQ1. Gebraucht werden G_L(n_H) ≠ 0 (H meidet die Markierungen) und ν_L ∈ G_{P_{Li}} (Markierung). Kontrolle: Für n = e₀ ist G_L = 1, Q_L = δ_L und A_{e₀} = id. Eine Umskalierung n_L ↦ σn_L multipliziert beide Seiten mit σ⁴.

**gerechnet (Programm)** — Über GF(2⁴), GF(2⁸) und GF(2¹⁶) je 300, 300 und 100 Zufallsfälle, jeweils ohne und mit Fernschnitt n_H(δ_L) = 0. Gerechnet wurde A_{n_H}^{−1} w_L direkt: w_L wird in der Basis P_{Li}² ⊗ ν_L dargestellt, dann wird jede Koordinate durch n_H(P_{Li}) geteilt. Verglichen mit der rechten Seite von VQ1: keine Abweichung. Ebenfalls ohne Abweichung: Q_L(n) = n(δ)A + n(A)δ = n × n_L und A_L × δ_L = n_L. Gegenprobe (a), A_n mit unnormierten Blockpunkten σ_iP_{Li}: in keinem Fall Übereinstimmung. Gegenprobe (b), G_L im Zähler: Übereinstimmung genau in den Fällen G_L(n_H) = 1. Das sind über GF(2⁴) 20 bzw. 64 von 300 Fällen, über GF(2¹⁶) keine; bei Fernschnitt ist G_L = n_H(A_L)³, daher die höhere Zahl. Das passt.

## 2. Kontrollpunkt 2: VQ2

**hergeleitet (Prosa)** — Auf H mit A_H × δ_H = n_H (wie in §1) ist Q_L(n_H) = n_L × n_H = r_L A_H + s_L δ_H mit (r_L, s_L) = (n_L(δ_H), n_L(A_H)). Paart man die letzte Faktorrichtung mit A_H^[2] und δ_H^[2], so verschwinden beide Paarungen an ν_H. Sie sind unabhängig, also ein Modell von F³/Fν_H. Dabei geht ν_L in (s_L², r_L²) über. **Charakteristik 2:** Σ n_{L,i}² A_{H,i}² = n_L(A_H)²; der gemischte Koeffizient von Q² ist r_Ls_L. Die Projektion von Q_L² ⊗ ν_L hat die sechs Einträge (r²s², r⁴, rs³, r³s, s⁴, r²s²). Das ist eine feste injektive Einbettung des Quartikvektors (r⁴, r³s, r²s², rs³, s⁴). Für sechs verschiedene Punkte ist der Kern eindimensional mit Koordinaten 1/∏_{M≠L}(r_Ls_M + s_Lr_M). Das ist die homogene Form der Identität Σ_L f(x_L)/∏_{M≠L}(x_L − x_M) = 0 für deg f ≤ 4. Nach Binet–Cauchy ist (A_H × δ_H)·(n_L × n_M) = s_Lr_M + s_Mr_L, also r_Ls_M + s_Lr_M = det(n_H, n_L, n_M). In der Basis Q_L² ⊗ ν_L ist der Kern also ∝ 1/D_L(n_H). Mit VQ1 ist Σ_L y_L Q_L² ⊗ ν_L = Σ_L y_L G_L(n_H) · A_{n_H}^{−1} w_L. In den w-Koordinaten ist der Kern daher ∝ G_L(n_H)/D_L(n_H). Das ist VQ2 mit t_H ≠ 0. Gewichte: D_L hat Grad fünf in n_H, G_L Grad drei, also hat t_H Gewicht zwei. Das stimmt mit VQ überein.

**hergeleitet (Prosa)** — Gleichwertigkeit. Bei D = ∅ ist Ŵ_H der Spann der sechs u_{H,L} = A_{n_H}^{−1} w_L (VN3, ε_H = 0, X_H = 0). U_H = Γ²(ker n_H) ⊗ ν_H ist genau der Kern der Projektion des letzten Faktors modulo Fν_H auf Γ²(ker n_H) ⊗ F³. Für j = Σ c_L w_L gilt deshalb: A_{n_H}^{−1} j ∈ U_H genau dann, wenn (c_L) im Quartikkern liegt, also genau dann, wenn VQ2 für dieses H mit einem t_H gilt. Für alle vier H zugleich heißt das j ∈ ⋂_H A_{n_H} U_H. Die gemeinsame Kerngerade J ist also genau durch VQ2 mit einem gemeinsamen c beschrieben. Dass die vier Räume A_{n_H} U_H übereinstimmen, ist eine zusätzliche Bedingung; VQ führt sie in VQ3 als gemeinsame Defektpfade.

**gerechnet (Programm)** — Über GF(2⁵), GF(2⁸) und GF(2¹⁶) je 200, 200 und 60 Zufallsfälle: sechs Λ-Normalen, eine H-Normale mit p_H = 6, je drei zufällige affine Markierungen, die H meiden. Jeweils ohne und mit Fernschnitt; beim Fernschnitt ist L₀ parallel zu H. A_{n_H}^{−1} w_L wird direkt gerechnet, nicht mit VQ1. Ergebnis ohne Abweichung: Der Kern der Projektion modulo Fν_H ist eindimensional und hat keine Nullkoordinate. In der u-Basis ist er proportional zu G_L/D_L, in der Basis Q_L² ⊗ ν_L proportional zu 1/D_L. Der zugehörige Vektor liegt in U_H. Gegenproben: 1/D_L in der u-Basis (G_L vergessen) und ein zufälliges c liegen in keinem Fall im Kern bzw. in U_H.

## 3. Kontrollpunkt 3: Vorfilter

### 3.1 Interpolation

**hergeleitet (Prosa)** — Wegen n_L(P_{Li}) = 0 hängt G_L(n) nur von n mod Fn_L ab. In den Koordinaten (α, β) = (n(A_L), n(δ_L)) ist G_L = ∏_i(α + t_{Li}β). Das ist eine binäre Kubik, monisch in α; G_L(e₀) = 1 ist genau diese Normierung. D_L(n) = ∏_{M≠L} n(n_L × n_M) hängt ebenfalls nur von n mod Fn_L ab; es ist die Quintik mit den Nullstellen in den fünf Punkten L ∩ M. Zwei H haben genau dann dasselbe Bild modulo Fn_L, wenn L durch H ∩ H′ geht. Vier verschiedene Bilder bedeutet also: L meidet die sechs Punkte H ∩ H′. Dann ist die Kubik mit den vorgegebenen Werten s_H D_L(n_H), s_H = 1/t_H, eindeutig. c_L ist der Kehrwert ihres α³-Koeffizienten; dieser muss nichtnull sein. Die Markierungen sind ihre drei Wurzeln. Monik schließt eine Wurzel im Fernpunkt aus; die Wurzeln sind also endlich, also affine Markierungen. VQ §1.2 ist in diesem Punkt richtig. Auch der Hinweis, man dürfe die Verschiedenheit der Bilder nicht aus p_H = 6 folgern, stimmt: p_H = 6 betrifft Schnittpunkte zweier Λ, nicht H ∩ H′. Höchstens ein Λ geht durch einen Punkt H ∩ H′; sonst wäre dort ein Λ-Doppelpunkt auf H. Bei zusammenfallenden Bildern gibt die Verträglichkeit genau eine Gleichung t_H = λ² t_{H′}, mit n_H ≡ λ n_{H′} mod Fn_L.

**hergeleitet (Prosa)** — Einordnung (Korrektur). Im generischen Fall (vier verschiedene Bilder auf jedem L) legt VQ2 den zehn Normalen und dem Tupel (t_H) keine abgeschlossene Bedingung auf. Zu jeder Wahl gibt es genau eine Lösung (G_L, c_L). Über dem algebraischen Abschluss hat jede Kubik Wurzeln, generisch drei verschiedene. Über einem endlichen Körper ist das Zerfallen eine offene Bedingung mit relativer Häufigkeit ≈ 1/6 je L, keine Gleichung. VQ2 ist im Vorfilter also eine Parametrisierung der Markierungstripel, kein Filter. VQ sagt das in der Sache („die sechs Markierungstripel interpolieren statt separat suchen“). Die Bezeichnung „nützlicher geometrischer Vorfilter“ verdeckt es aber.

### 3.2 18 Inzidenzen in 17 Dimensionen

**hergeleitet (Prosa)** — Der Schluss stimmt. Sei m_P die Zahl der Λ, die P markieren. Verschiedene Normalen haben nicht proportionale ν_L (Frobenius). Deshalb ist dim G_P ≥ min(m_P, 2). Gilt m_P ≤ 2 überall, so wäre 17 = Σ_P dim G_P ≥ Σ_P m_P = 18, ein Widerspruch. Drei Markierungen an einem Punkt sind möglich: Dann ist G_P = (P^[2])^⊥ zweidimensional und enthält jedes ν_L mit n_L(P) = 0. Schärfer gilt dreierlei:

- m_P ≤ 4. Fünf konkurrente Λ hätten kollineare Normalen auf einer Geraden ℓ; mit einer Konik q durch die übrigen fünf Normalen verschwände ℓq auf allen zehn. Das widerspricht der kubischen Unisolvenz.
- Mit e′ = Σ_P (dim G_P − min(m_P, 2)), also unmarkierten Blöcken und Zusatzrichtungen an einfach markierten Punkten, gilt τ₃ + 2τ₄ = 1 + e′.
- Jede Λ-Gerade durch einen Zweierblock markiert ihn. Die Forderung „genau drei Markierungen“ verbietet also jedem Λ, einen Zweierblock außerhalb seiner Markierungen zu treffen.

Im Minimaltyp ist τ₃ = 1, τ₄ = 0 und e′ = 0. Dann trägt jeder einfach markierte Block nur ν_L, und es gibt keinen unmarkierten Block. Die Blockzerlegung ist dann durch Normalen und Markierungen festgelegt, ohne weitere Unbekannte.

### 3.3 Gibt es einen einfachen Widerspruch?

**gerechnet (Programm)** — Nein, jedenfalls keinen aus diesen Bedingungen allein. Ich habe Konfigurationen gebaut, die alle Bedingungen des Vorfilters aus VQ §1.3 erfüllen:

- zehn verschiedene Normalen mit kubischem Rang zehn,
- p_H = 6 für alle H und G_L(n_H) ≠ 0,
- je drei verschiedene affine Markierungen,
- VQ2,
- ein Punkt P mit mindestens drei Λ-Markierungen.

Konstruktion: P und drei Λ durch P vorgeben, die übrigen Normalen zufällig. Die Bedingung „P ist Wurzel der interpolierten Kubik“ ist für jedes der drei Λ linear in (s_H). Drei solche Zeilen legen (s_H) projektiv fest. Danach wird getestet, ob alle sechs Kubiken zerfallen. Ergebnisse:

- GF(2⁸): bei Startwert 6 gab es 40 Treffer in 108 273 Versuchen, bei Startwert 1 gab es 40 Treffer in 112 909 Versuchen.
- GF(2⁵): bei Startwert 6 gab es 3 Treffer in 21 750 Versuchen, danach 20 000 Versuche ohne Treffer; bei Startwert 1 keinen in den ersten 20 000 Versuchen.
- GF(2³): bei beiden Startwerten keiner in 20 000 Versuchen.

In allen Treffern stimmt die Identität c_L D_L(n_H) = t_H G_L(n_H) nach. 48 Treffer über GF(2⁸) haben den Minimaltyp, 46 davon mit direkter, spurfreier Blockzerlegung vom Rang 17. In diesen 46 Fällen gilt:

- W hat Dimension sechs.
- Jedes A_{n_H} U_H hat Rang drei und liegt in V∞.
- j_* = Σ c_L w_L liegt in allen vier A_{n_H} U_H.
- Gegenprobe mit einem gestörten c_L: in keinem.

Das ist eine durchgehende Kontrolle von VQ1 und VQ2 in einem echten Blockmodell. Ein Beispiel steht in Anhang C. Ein Treffer über einem kleinen Körper zeigt nur, dass diese Bedingungen dort verträglich sind. Über den Rahmen sagt er nichts.

**gerechnet (Programm)** — Übersehen, aber kein Widerspruch: Unter den Treffern über GF(2⁸) markieren bei beiden Startwerten in 16 von 40 Fällen vier Λ den Punkt P, über GF(2⁵) in allen drei. Eine zufällige Normale geht über GF(2⁸) nur mit Wahrscheinlichkeit 1/256 durch P. Die Kontrollrechnung (`diag_vn6.py`) zeigt den Grund. Gehen vier Λ durch P, so haben ihre vier Wurzelbedingungen bei P zusammen Rang drei, in allen 528 Stichproben über GF(2⁸) und GF(2¹⁶). In 527 davon haben schon die ersten drei Zeilen Rang drei; dann folgt die vierte Bedingung aus den ersten drei. Erzwingt VQ2 also P als Markierung von drei Λ durch P, so ist P auch Wurzel der Kubik jedes weiteren Λ durch P. Das passt zur Geometrie: Der Zweierblock an P enthält ν jeder Geraden durch P. Eine Prosaherleitung dieser Rangaussage habe ich nicht.

**hergeleitet (Prosa)** — Zweiter übersehener Punkt, aus VQ3 und nicht aus VQ2: An einem Punkt mit m_P ≥ 3 sind die e_{L,P} drei paarweise nicht proportionale Eigenvektoren im zweidimensionalen X_P. Also sind T_P und N_P skalar. Dann ist x² + T_Px + N_P = (x + τ_{L,Q})(x + τ_{L,R}) für jedes L durch P dasselbe Polynom. Außerdem gilt (k₁)_P = T_P k_P und (k₂)_P = N_P k_P. Das gibt pro weiterem Λ durch P zwei Gleichungen an die Rahmen, ist aber aus Normalen und Markierungen allein kein Widerspruch.

## 4. Kontrollpunkt 4: VQ3

**hergeleitet (Prosa)** — λ_L = 1: Die Pfadbedingungen T z_L = λ(a⊗b + b⊗a)⊗ν und N z_L = λ b²⊗ν sind homogen in z_L. Die Paarzeile λ_L(a_L, b_L) ⊗ ν_L skaliert mit, die Relationskoeffizienten skalieren invers, und in RE1 steht nur das Produkt r_L λ_L. Zulässig. Die Normierung w_L = δ_L² ⊗ ν_L ist davon unabhängig; das RS1-Lift v_L ist dann ein festes nichtnulliges Vielfaches von w_L, nicht w_L selbst. VQ3 setzt die beiden nirgends gleich.

**hergeleitet (Prosa)** — μ_{H₁} = 1: k ist nur bis auf Skalar bestimmt (ker B = Fk). k ↦ σk multipliziert alle μ_H mit σ, alle Defektpaarzeilen mit σ, die Defektkoeffizienten r_H mit σ^{−1} und d_r mit σ^{−1}. RE1 bleibt erhalten. Zulässig. Ebenso die Umstellung auf s_H = 1: Aus c_H s_H in RS7 wird r_H in VQ3, weil die Defektzeile durch s_H geteilt ist.

**hergeleitet (Prosa)** — Relationsbasis: Bei e = 0, t = 4, h = 1 ist C = {Σ_H g_H c_H = 0} ⊆ F^Δ dreidimensional (RS3, RS4), und die Λ-Ergänzung ist eindeutig. Mit g_{H₀} ≠ 0 liegen die drei Tupel e_H + (g_H/g_{H₀}) e_{H₀} im Kern. **Charakteristik 2:** g_H + (g_H/g_{H₀})g_{H₀} = 2g_H = 0. Sie sind unabhängig und haben je höchstens zwei aktive H. Für g_H = 0 entsteht eine Einheitsrelation, das ist zulässig. RE1 ist linear in r, wenn d_r linear mitgeführt wird. Die Forderung auf einer Basis ist daher gleichwertig mit der Forderung auf ganz R. Zulässig.

**hergeleitet (Prosa)** — RE1, soweit ich es abgleichen kann: Für P ∈ L und l_L(P) = (P_i + a_i)/(b_i + a_ib₀) ist P_i + a_i = (b_i + a_ib₀)/(τ + b₀), wenn P ∝ τa + b mit P₀ = 1. Also ist l_L(P) = 1/(τ + b₀) und F_{L,P}(x) = (x + τ)/(τ + b₀). Das ist die Form aus SD1, unabhängig vom Liftindex. Die rechte Seite stimmt mit RS7 überein, nach der Umnormierung s_H = 1. Den Abgleich mit KK §1.1 kann ich nicht machen, weil KK nicht auf meiner Leseliste steht.

**hergeleitet (Prosa)** — Der Rest des Systems ist richtig hergeleitet:

- Pfadgleichheiten: A_{n_H}Z_H = k, A_{n_H}Y_H = k₁, A_{n_H}C_H = k₂ folgen aus A_{n_H}h_H = s_H K₂ mit μ_H = λ_H/s_H.
- Rang acht von (w₁, …, w₆, k, k₁, k₂): gleichwertig mit dim(D⁺ ∩ W) = 1, sobald dim D⁺ = 3 und dim W = 6. Zusammen mit j_* ∈ ⟨k, k₁, k₂⟩ folgt dim W = 6.
- π₀ = 0 für k, k₁, k₂ ist automatisch, denn π₀A_n = π_n verschwindet auf U_H.
- Die Eigenwertvorschriften gelten an jeder Markierung, weil z_L dort nichtnull ist (VN §1, übernommen). Der Koeffizientenvergleich in x gibt T_P e = (τ_Q + τ_R)e und N_P e = τ_Qτ_R e.
- Die H-Pfade folgen durch Vertauschen mit A_{n_H}. A_{n_H} ist invertierbar, weil H leer ist.

**offen** — Was ich an VQ3 präzisieren würde. Keiner der Punkte zerstört die Notwendigkeit, wenn man ihn wie hier liest:

1. „Wähle einen Rahmen a_L, b_L“: Der Rahmen ist durch den Pfad festgelegt. z_L = λ a² ⊗ ν bestimmt a (a₀ = 1) und λ, N z_L bestimmt b (Frobenius). Die Rahmen sind also Unbekannte, drei je Gerade. Wählt man sie frei, so würden die Eigenwertbedingungen mit falschen τ gestellt, und das System wäre nicht mehr notwendig. Frei ist nur der Liftindex i; er existiert immer, weil b + b₀a ≠ 0 die Fernrichtung von L ist.
2. „[a_L] kein Y-Punkt“: Den Begriff kenne ich aus meiner Leseliste nicht. Folgt die Bedingung nicht aus dem Rahmen, muss sie gestrichen werden. Für Λ genügt die übernommene volle Stützung von z_L; sie gibt τ endlich.
3. Am Punkt mit m_P ≥ 3: T_P, N_P skalar (§3.3), ausdrücklich als frühen Filter führen. VQ3 enthält das schon implizit, über die Erhaltung der linearen Abhängigkeiten.
4. Nicht kodiert ist die volle Begleiteigenbasis aus SC/FE. Weglassen erhält die Notwendigkeit; VQ sagt das selbst.

## 5. Kontrollpunkt 5: Machbarkeit

**hergeleitet (Prosa)** — Zählung des Vorfilters, mit den Markierungen als Unbekannten:

| Größe | Anzahl |
|---|---|
| Normalen (je zwei affine Koordinaten) | 20 |
| Markierungsparameter (drei je Λ) | 18 |
| c_L, t_H bis auf gemeinsame Skalierung | 9 |
| **Unbekannte** | **47** |
| VQ2 (6 × 4) | 24 |
| Dreifachpunkt (Konkurrenz und drei Markierungen an P) | 4 |
| **Gleichungen** | **28** |
| Ungleichungen: Rang zehn, D_L(n_H) ≠ 0, G_L(n_H) ≠ 0, c, t ≠ 0, verschiedene Markierungen | offen, nicht zählend |
| erwartete Dimension über dem Abschluss | 19 |

Der Grad einer VQ2-Gleichung ist bei polynomialer Geradenkarte höchstens 16. Eine Elimination auf dem Vorfilter kann bestenfalls die Lösungsmenge der Dimension 19 beschreiben. Leere ist nicht zu erwarten, und die Beispiele in §3.3 gibt es schon. Eine Suche auf dem Vorfilter allein findet über GF(2⁸) etwa alle 2 700 Versuche einen Treffer und sagt nichts. Beides lohnt sich nicht.

**hergeleitet (Prosa)** — Zählung der Fortsetzung im Minimaltyp, ohne zusätzliche Blockunbekannte:

- Gemeinsame Defektpfade. Für H₂, H₃, H₄ sind je drei Vektorgleichungen in V∞ (Dimension acht) zu erfüllen, also 72 Gleichungen. Dem stehen je ein Punkt a_H, ein b_H und ein μ_H gegenüber, also 12 Unbekannte. Netto sind das 60 Bedingungen an die Geometrie: 3 × 15 für die Gleichheit der Räume A_{n_H} U_H in Gr(3, 8) und 3 × 5 für die Gleichheit der Kegelschnitte.
- Operatorvorschriften. An 15 Einerblöcken in K und am Dreifachpunkt kommen rund 38 Gleichungen dazu. Dem stehen 18 Λ-Rahmenparameter gegenüber.
- Dazu Rang B = 16 und die Paarraumbedingungen.

Das System ist gegenüber einer Geometrie der Dimension 19 um mehr als 60 überbestimmt. Andere Blocktypen (τ₃ + 2τ₄ = 1 + e′ mit e′ ≥ 1) bringen je höchstens drei Parameter pro Zusatzdimension.

**gerechnet (Programm)** — Probe, nur als Hinweis: In allen 46 Minimaltyp-Beispielen über GF(2⁸) ist dim(A_{n_H} U_H ∩ A_{n_{H′}} U_{H′}) = 1 für alle sechs Paare, und dim(A_{n_H} U_H ∩ W) = 1. Die vier Räume schneiden sich also genau in J. Sie stimmen in keinem Fall überein. Die Dreierbasis scheitert hier schon am ersten Paar.

**hergeleitet (Prosa)** — Einschätzung für einen späteren Rechenauftrag:

1. Eine Elimination des Gesamtsystems halte ich für außer Reichweite. GB §3–§4 berichtet, dass schon 19 Variablen vom Grad 12 in Singular und msolve nicht abschlossen. Hier kommen Blockkoordinaten hinzu, die rational in Normalen und Markierungen sind, über die Inverse einer 17 × 17-Basismatrix.
2. Sinnvoll ist eine Suche über GF(8) oder GF(16) im Minimaltyp, als Programm in C oder einer anderen schnellen Sprache. Normalen wählen, (s_H) linear aus dem Dreifachpunkt bestimmen, Markierungen durch Wurzelsuche, dann der Rangtest auf A_{n_H} U_H = A_{n_{H′}} U_{H′} für ein Paar. GF(2) und GF(4) scheiden aus: Auf H liegen nur q + 1 Punkte, gebraucht werden sechs verschiedene Schnittpunkte. Über GF(8) liegen grob 10^10 geordnete Wahlen vor; nach der Symmetrie einer Konfiguration aus Punkt und drei Geraden bleiben grob 10^8 bis 10^9, je mit wenigen kleinen Rangrechnungen. Ob der Rahmen diese affine Symmetrie wirklich hat, habe ich nicht kontrolliert.
3. Weder Leere noch Treffer schließen etwas. Treffer wären Kandidaten für die übrigen Stufen von VQ3.
4. Lohnender als die Suche scheint mir eine Prosaaussage über den Schnitt zweier Räume A_{n_H} U_H. Die Probe deutet an, dass er im Minimaltyp genau J ist.

## 6. Rechenblock

**gerechnet (Programm)** — `check_vn6.py` (Anhang B) mit Startwert 6 vollständig (Anhang C), mit Startwert 1 als Wiederholung. Dazu `diag_vn6.py` mit Startwert 7. Laufzeit 127 s bzw. etwa 120 s für die beiden Läufe von `check_vn6.py`, etwa eine Sekunde für `diag_vn6.py`. Kontrollen:

- VQ1 direkt gegen die Formel, ohne und mit Fernschnitt: keine Abweichung.
- VQ2 in beiden Basen, Zugehörigkeit zu U_H: keine Abweichung.
- Vorfilter: VQ2-Identität in allen Treffern; Blockmodell im Minimaltyp mit j_* ∈ A_{n_H} U_H für alle H.

Gegenproben:

- unnormierte Blockpunkte: nie Übereinstimmung;
- G_L im Zähler: nur bei G_L = 1;
- 1/D_L in der u-Basis: nie;
- zufälliges c: nie in U_H;
- gestörtes c_L: nie in A_{n_H} U_H.

Alle Gegenproben trennen. Nicht modelliert: Operatoren, Rahmen, Paarzeilen, RE1, die Begleiteigenbasis. Keine Konfiguration des Tripels (6, 4, 0) ist realisiert.

## Anhang A: Lauf und benötigte Dateien

**gerechnet (Programm)** — Die Skripte brauchen keine weitere Datei aus dem Repo oder von außen. Nur die Standardbibliothek von Python 3 wird benutzt (`random`, `sys`, `time`); getestet mit Python 3.13.18. Zum Nachrechnen:

1. Den ersten Codeblock aus Anhang B als `check_vn6.py` speichern, den zweiten als `diag_vn6.py` im selben Ordner. `diag_vn6.py` importiert `check_vn6.py`.
2. `python3 check_vn6.py 6` und `python3 diag_vn6.py 7` starten.

Das Argument ist der Startwert des Zufallsgenerators; mit 6 bzw. 7 entsteht die Ausgabe in Anhang C. Der Lauf mit Startwert 1 ist dort ohne die Beispielzeilen wiedergegeben.

## Anhang B: Code

```python
#!/usr/bin/env python3
# Checks for the counter-reading of chatgpt-a9-vn6.md (characteristic 2, rho = 3, triple (6,4,0),
# subcase j = 1, p_H = 6, D = empty: four empty defect lines).
# Linear algebra and small searches over GF(2^k) only. Operators T, N, frames, pair relations and
# RE1 are NOT modelled; no configuration of the triple (6,4,0) is realised.
#   (1) VQ1: A_{n_H}^{-1} w_L = Q_L(n_H)^2 (x) nu_L / G_L(n_H) for w_L = delta_L^2 (x) nu_L,
#       Q_L(n) = n x n_L, also with intersection at infinity (n_H(delta_L) = 0).
#   (2) VQ2: kernel of the quartic projection (last factor mod F nu_H) on the six transferred
#       vectors: proportional to 1/D_L(n_H) in the basis Q_L^2 (x) nu_L, to G_L/D_L in the
#       basis A^{-1} w_L; also with intersection at infinity.
#   (3) Prefilter: interpolation of G_L from four values, one triple marking point P on three
#       Lambda lines (a linear condition on s_H = 1/t_H), splitting of the six cubics.
#       End-to-end check in the minimal block type (one triple point, all other marked blocks
#       one-dimensional, no unmarked block): j_* = sum c_L w_L lies in every A_{n_H} U_H.
#       Probe (hint only): dim of A_{n_H} U_H cap A_{n_H'} U_H' and of D+ cap W.
# Counter-checks: unnormalised block points in A_n, G_L in the numerator, kernel 1/D_L in the
# basis A^{-1} w_L (G_L forgotten), random c, perturbed c_L.
import random, sys, time

T0 = time.time()
POLY = {3: 0b1011, 4: 0b10011, 5: 0b100101, 8: 0x11D, 16: 0x1100B}

class GF:
    def __init__(s, k):
        s.k = k; s.q = 1 << k; s.exp = [0] * (2 * s.q); s.log = [0] * s.q
        x = 1
        for i in range(s.q - 1):
            s.exp[i] = x; s.log[x] = i
            x <<= 1
            if x & s.q: x ^= POLY[k]
        for i in range(s.q - 1, 2 * s.q): s.exp[i] = s.exp[i - (s.q - 1)]
        assert len(set(s.exp[:s.q - 1])) == s.q - 1   # primitive polynomial
    def mul(s, a, b):
        return 0 if a == 0 or b == 0 else s.exp[s.log[a] + s.log[b]]
    def inv(s, a):
        assert a; return s.exp[(s.q - 1) - s.log[a]]
    def div(s, a, b): return s.mul(a, s.inv(b))
    def rnd(s): return random.randrange(s.q)
    def rndnz(s): return random.randrange(1, s.q)
    def prod(s, xs):
        r = 1
        for x in xs: r = s.mul(r, x)
        return r

# ------------------------------------------------------------------ linear algebra over GF(2^k)
def rref(F, M):
    M = [r[:] for r in M]; piv = []; r = 0
    ncol = len(M[0]) if M else 0
    for c in range(ncol):
        p = next((i for i in range(r, len(M)) if M[i][c]), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]
        iv = F.inv(M[r][c]); M[r] = [F.mul(iv, v) for v in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c]:
                f = M[i][c]; M[i] = [a ^ F.mul(f, b) for a, b in zip(M[i], M[r])]
        piv.append(c); r += 1
        if r == len(M): break
    return M[:r], piv

def rank(F, M): return len(rref(F, M)[0]) if M else 0

def nullspace(F, M, n):
    if not M: return [[int(i == j) for j in range(n)] for i in range(n)]
    R, piv = rref(F, M); free = [c for c in range(n) if c not in piv]; out = []
    for f in free:
        v = [0] * n; v[f] = 1
        for i, c in enumerate(piv): v[c] = R[i][f]
        out.append(v)
    return out

def solve_cols(F, cols, t):
    """coefficients x with sum x_i cols_i = t, or None"""
    n = len(cols)
    M = [[cols[c][r] for c in range(n)] + [t[r]] for r in range(len(t))]
    R, piv = rref(F, M)
    if n in piv: return None
    x = [0] * n
    for i, c in enumerate(piv): x[c] = R[i][n]
    return x

def lin(F, coeffs, vecs):
    out = [0] * len(vecs[0])
    for c, v in zip(coeffs, vecs):
        if c:
            for i, x in enumerate(v): out[i] ^= F.mul(c, x)
    return out

def scal(F, c, v): return [F.mul(c, x) for x in v]
def dot(F, a, b):
    s = 0
    for x, y in zip(a, b): s ^= F.mul(x, y)
    return s
def sq(F, v): return [F.mul(x, x) for x in v]
def cross(F, a, b):  # char 2: no signs
    return [F.mul(a[1], b[2]) ^ F.mul(a[2], b[1]), F.mul(a[2], b[0]) ^ F.mul(a[0], b[2]),
            F.mul(a[0], b[1]) ^ F.mul(a[1], b[0])]
def det3(F, a, b, c): return dot(F, a, cross(F, b, c))
def proj_eq(F, a, b):  # a, b proportional (both nonzero)
    i = next(k for k in range(len(a)) if a[k])
    if not b[i]: return False
    return all(F.mul(a[k], b[i]) == F.mul(b[k], a[i]) for k in range(len(a)))

def tens(F, P, Q, g):  # P (x) Q (x) g as 27-vector, index 9i+3j+l
    return [F.mul(F.mul(P[i], Q[j]), g[l]) for i in range(3) for j in range(3) for l in range(3)]
def sqt(F, P, g): return tens(F, P, P, g)
def symt(F, P, Q, g): return [a ^ b for a, b in zip(tens(F, P, Q, g), tens(F, Q, P, g))]
def trace_row(): return [1 if (i == j == l) else 0 for i in range(3) for j in range(3) for l in range(3)]
def contract0(F, t):  # pi_0: contraction of the first factor with e0
    return t[0:9]

# ------------------------------------------------------------------ geometry helpers
def rand_normal(F):
    while True:
        n = [F.rnd(), F.rnd(), F.rnd()]
        if n[1] or n[2]: return n            # not the line at infinity
def delta(F, n): return [0, n[2], n[1]]      # e0 x n in char 2
def affpt(F, n):                              # affine point A, A0 = 1, n(A) = 0
    if n[1]: return [1, F.div(n[0], n[1]), 0]
    return [1, 0, F.div(n[0], n[2])]
def on_line(F, A, d, t): return [a ^ F.mul(t, b) for a, b in zip(A, d)]
def normalize(F, v):
    i = next(k for k in range(3) if v[k]); iv = F.inv(v[i]); return [F.mul(iv, x) for x in v]
def D_L(F, nH, L, normals):  # prod_{M != L} det(nH, nL, nM)
    return F.prod(det3(F, nH, normals[L], normals[M]) for M in range(len(normals)) if M != L)
def cubic_rank(F, normals):
    mons = [(3,0,0),(2,1,0),(2,0,1),(1,2,0),(1,1,1),(1,0,2),(0,3,0),(0,2,1),(0,1,2),(0,0,3)]
    def ev(n, m):
        r = 1
        for i, e in enumerate(m):
            for _ in range(e): r = F.mul(r, n[i])
        return r
    return rank(F, [[ev(n, m) for m in mons] for n in normals])
def quot_rows(F, nu):  # 2x3 matrix with kernel F nu
    return nullspace(F, [nu], 3)
def proj_last(F, M, t):  # last factor mod F nu_H, 27 -> 18
    out = []
    for i in range(3):
        for j in range(3):
            blk = t[9 * i + 3 * j: 9 * i + 3 * j + 3]
            out += [dot(F, r, blk) for r in M]
    return out

# ------------------------------------------------------------------ (1) VQ1
def test_VQ1(F, trials, fern):
    bad = [0, 0, 0, 0]; cnt = 0; ctr_norm = 0; ctr_num = 0
    while cnt < trials:
        nL = rand_normal(F); d = delta(F, nL); nu = sq(F, nL)
        A = on_line(F, affpt(F, nL), d, F.rnd())         # arbitrary affine point on L
        ts = random.sample(range(F.q), 3)
        Ps = [on_line(F, A, d, t) for t in ts]
        if fern:
            lam = F.rndnz(); nH = [F.rnd(), F.mul(lam, nL[1]), F.mul(lam, nL[2])]
            if nH[0] == F.mul(lam, nL[0]): continue
            assert dot(F, nH, d) == 0
        else:
            nH = rand_normal(F)
            if rank(F, [nH, nL]) < 2 or dot(F, nH, d) == 0: continue
        vals = [dot(F, nH, P) for P in Ps]
        if 0 in vals: continue
        cnt += 1
        G = F.prod(vals)
        w = sqt(F, d, nu)
        cols = [sqt(F, P, nu) for P in Ps]
        x = solve_cols(F, cols, w)
        if x is None: bad[0] += 1; continue
        Ainv_w = lin(F, [F.div(xi, v) for xi, v in zip(x, vals)], cols)
        Q = cross(F, nH, nL)
        Q2 = [F.mul(dot(F, nH, d), a) ^ F.mul(dot(F, nH, A), b) for a, b in zip(A, d)]
        bad[1] += (Q != Q2)
        bad[2] += (cross(F, A, d) != nL)
        rhs = scal(F, F.inv(G), sqt(F, Q, nu))
        bad[3] += (Ainv_w != rhs)
        # counter-check (a): A_n with unnormalised block points sigma_i P_i
        sig = [F.rndnz() for _ in Ps]
        if any(s != 1 for s in sig):
            Aw2 = lin(F, [F.div(xi, F.mul(s, v)) for xi, s, v in zip(x, sig, vals)], cols)
            ctr_norm += (Aw2 == rhs)
        # counter-check (b): G_L in the numerator
        ctr_num += (scal(F, G, sqt(F, Q, nu)) == Ainv_w)
    return bad, ctr_norm, ctr_num

# ------------------------------------------------------------------ (2) VQ2
def lambda_setup(F, fern):
    """six Lambda normals, one H normal with p_H = 6 and H empty w.r.t. random markings."""
    while True:
        nH = rand_normal(F)
        normals = [rand_normal(F) for _ in range(6)]
        if fern:   # L_0 parallel to H: n_H(delta_{L0}) = 0
            lam = F.rndnz(); normals[0] = [F.rnd(), F.mul(lam, nH[1]), F.mul(lam, nH[2])]
        allN = normals + [nH]
        if any(rank(F, [a, b]) < 2 for i, a in enumerate(allN) for b in allN[i + 1:]): continue
        if any(D_L(F, nH, L, normals) == 0 for L in range(6)): continue   # p_H = 6
        marks = []
        ok = True
        for nL in normals:
            A = affpt(F, nL); d = delta(F, nL)
            ts = random.sample(range(F.q), 3); Ps = [on_line(F, A, d, t) for t in ts]
            if any(dot(F, nH, P) == 0 for P in Ps): ok = False; break
            marks.append(Ps)
        if ok: return nH, normals, marks

def test_VQ2(F, trials, fern):
    bad = [0] * 5; ctr = [0, 0]
    for _ in range(trials):
        nH, normals, marks = lambda_setup(F, fern)
        nuH = sq(F, nH); M = quot_rows(F, nuH)
        if fern: assert dot(F, nH, delta(F, normals[0])) == 0
        u = []; G = []; D = []; Qs = []
        for L, nL in enumerate(normals):
            nu = sq(F, nL); d = delta(F, nL)
            cols = [sqt(F, P, nu) for P in marks[L]]
            x = solve_cols(F, cols, sqt(F, d, nu))
            vals = [dot(F, nH, P) for P in marks[L]]
            u.append(lin(F, [F.div(xi, v) for xi, v in zip(x, vals)], cols))   # A^{-1} w_L directly
            G.append(F.prod(vals)); D.append(D_L(F, nH, L, normals))
            Qs.append(sqt(F, cross(F, nH, nL), nu))
        # kernel in basis u_L = A^{-1} w_L
        rows = list(map(list, zip(*[proj_last(F, M, v) for v in u])))
        ker = nullspace(F, rows, 6)
        bad[0] += (len(ker) != 1)
        if len(ker) != 1: continue
        y = ker[0]
        bad[1] += (0 in y)
        target = [F.div(g, dd) for g, dd in zip(G, D)]                     # c_L ~ G_L / D_L
        bad[2] += (not proj_eq(F, y, target))
        # kernel in basis Q_L^2 (x) nu_L
        rowsQ = list(map(list, zip(*[proj_last(F, M, v) for v in Qs])))
        kQ = nullspace(F, rowsQ, 6)
        bad[3] += not (len(kQ) == 1 and proj_eq(F, kQ[0], [F.inv(dd) for dd in D]))
        # A^{-1} j_* lies in U_H = Gamma^2(ker n_H) (x) nu_H
        AH = affpt(F, nH); dH = delta(F, nH)
        UH = [sqt(F, AH, nuH), symt(F, AH, dH, nuH), sqt(F, dH, nuH)]
        v = lin(F, target, u)
        bad[4] += (rank(F, UH + [v]) != 3)
        # counter-checks: 1/D_L in the u basis (G forgotten); random c
        ctr[0] += proj_eq(F, y, [F.inv(dd) for dd in D])
        c = [F.rndnz() for _ in range(6)]
        ctr[1] += (rank(F, UH + [lin(F, c, u)]) == 3)
    return bad, ctr

# ------------------------------------------------------------------ (3) prefilter + block model
def build_instance(F, max_tries):
    """10 normals (6 Lambda, 4 H) with a triple marking point P on Lambda_0..2, t_H from the
    linear root condition, markings from interpolation; returns dict or None."""
    for tries in range(1, max_tries + 1):
        P = [1, F.rnd(), F.rnd()]
        lam = []
        for _ in range(3):
            R = [1, F.rnd(), F.rnd()]
            lam.append(cross(F, P, R))
        lam += [rand_normal(F) for _ in range(3)]
        Hs = [rand_normal(F) for _ in range(4)]
        allN = lam + Hs
        if any(not (n[1] or n[2]) for n in allN): continue
        if any(rank(F, [a, b]) < 2 for i, a in enumerate(allN) for b in allN[i + 1:]): continue
        if cubic_rank(F, allN) != 10: continue
        if any(dot(F, nH, P) == 0 for nH in Hs): continue
        Dv = [[D_L(F, nH, L, lam) for nH in Hs] for L in range(6)]
        if any(0 in row for row in Dv): continue                           # p_H = 6
        Cmat = []; okV = True; frames = []
        for L in range(6):
            A = affpt(F, lam[L]); d = delta(F, lam[L]); frames.append((A, d))
            ab = [(dot(F, nH, A), dot(F, nH, d)) for nH in Hs]
            V = [[F.mul(F.mul(a, a), a), F.mul(F.mul(a, a), b), F.mul(F.mul(a, b), b), F.mul(F.mul(b, b), b)]
                 for a, b in ab]
            if rank(F, V) < 4: okV = False; break                          # four distinct images
            # g~ = V^{-1} diag(D) s  -> columns: solve V x = D_H e_H
            cols = []
            for h in range(4):
                rhs = [Dv[L][h] if k == h else 0 for k in range(4)]
                cols.append(solve_cols(F, [[V[r][c] for r in range(4)] for c in range(4)], rhs))
            Cmat.append([[cols[h][k] for h in range(4)] for k in range(4)])   # 4x4: coeff k, s_h
        if not okV: continue
        rows = []
        for L in range(3):
            A, d = frames[L]
            diff = [p ^ a for p, a in zip(P, A)]
            p = F.div(diff[1], d[1]) if d[1] else F.div(diff[2], d[2])
            assert on_line(F, A, d, p) == P
            mon = [F.mul(F.mul(p, p), p), F.mul(p, p), p, 1]
            rows.append([dot(F, mon, [Cmat[L][k][h] for k in range(4)]) for h in range(4)])
        ns = nullspace(F, rows, 4)
        if len(ns) != 1 or 0 in ns[0]: continue
        s = ns[0]
        marks = []; cL = []; ok = True
        for L in range(6):
            g = [dot(F, Cmat[L][k], s) for k in range(4)]
            if g[0] == 0: ok = False; break
            c = F.inv(g[0]); g = [F.mul(c, x) for x in g]
            roots = [a for a in range(F.q) if (F.mul(F.mul(a, a), a) ^ F.mul(g[1], F.mul(a, a)) ^ F.mul(g[2], a) ^ g[3]) == 0]
            if len(roots) != 3: ok = False; break
            A, d = frames[L]
            marks.append([on_line(F, A, d, r) for r in roots]); cL.append(c)
        if not ok: continue
        tH = [F.inv(x) for x in s]
        return dict(P=P, lam=lam, Hs=Hs, marks=marks, c=cL, t=tH, tries=tries)
    return None

def check_VQ2_identity(F, I):
    bad = 0
    for h, nH in enumerate(I['Hs']):
        for L in range(6):
            G = F.prod(dot(F, nH, P) for P in I['marks'][L])
            bad += (F.mul(I['c'][L], D_L(F, nH, L, I['lam'])) != F.mul(I['t'][h], G))
            bad += (G == 0)
    return bad

def marking_type(F, I):
    pts = {}
    for L in range(6):
        for P in I['marks'][L]: pts.setdefault(tuple(P), []).append(L)
    return pts

class Blocks:
    def __init__(s, F, blocks):
        s.F = F; s.blocks = blocks; s.vecs = []; s.owner = []
        for bi, (P, Gs) in enumerate(blocks):
            for g in Gs: s.vecs.append(sqt(F, P, g)); s.owner.append(bi)
        s.dim = len(s.vecs)
    def coords(s, t): return solve_cols(s.F, s.vecs, t)
    def tensor(s, x): return lin(s.F, x, s.vecs)
    def A(s, n, x):
        return [s.F.mul(dot(s.F, n, s.blocks[s.owner[c]][0]), x[c]) for c in range(s.dim)]

def block_model(F, I):
    pts = marking_type(F, I)
    mult = sorted(len(v) for v in pts.values())
    if max(mult) != 3 or mult.count(3) != 1: return None, mult
    blocks = []
    for P, Ls in pts.items():
        P = list(P)
        if len(Ls) >= 2: blocks.append((P, nullspace(F, [sq(F, P)], 3)))
        else: blocks.append((P, [sq(F, I['lam'][Ls[0]])]))
    B = Blocks(F, blocks)
    if B.dim != 17: return None, mult
    ok_tr = all(dot(F, trace_row(), v) == 0 for v in B.vecs)
    if not ok_tr or rank(F, B.vecs) != 17: return None, mult
    return B, mult

def test_blocks(F, I, B):
    out = {}
    lam, Hs, c = I['lam'], I['Hs'], I['c']
    wc = [B.coords(sqt(F, delta(F, n), sq(F, n))) for n in lam]
    assert all(x is not None for x in wc)
    out['dimW'] = rank(F, wc)
    j = lin(F, c, wc)
    Dp = []
    for nH in Hs:
        nu = sq(F, nH); AH = affpt(F, nH); dH = delta(F, nH)
        U = [B.coords(t) for t in (sqt(F, AH, nu), symt(F, AH, dH, nu), sqt(F, dH, nu))]
        assert all(x is not None for x in U)
        Dp.append([B.A(nH, x) for x in U])
    out['rankD'] = [rank(F, D) for D in Dp]
    out['Vinf'] = all(not any(contract0(F, B.tensor(x))) for D in Dp for x in D)
    out['j_in_D'] = [rank(F, D + [j]) == 3 for D in Dp]
    out['pair'] = [6 - rank(F, Dp[a] + Dp[b]) for a in range(4) for b in range(a + 1, 4)]
    out['DcapW'] = [3 + 6 - rank(F, D + wc) for D in Dp]
    cc = c[:]; cc[random.randrange(6)] ^= F.rndnz()
    j2 = lin(F, cc, wc)
    out['ctr_j_in_D'] = [rank(F, D + [j2]) == 3 for D in Dp]
    return out

# ------------------------------------------------------------------ main
def main():
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 6
    random.seed(seed)
    print("seed", seed)
    for k in (4, 8, 16):
        F = GF(k)
        for fern in (False, True):
            bad, cn, cg = test_VQ1(F, 300 if k < 16 else 100, fern)
            print(f"VQ1 GF(2^{k}) fern={fern}: bad[solve,Q-formula,A x delta = n_L,VQ1] = {bad}; "
                  f"counter unnormalised blocks matches {cn}, counter G in numerator matches {cg}")
    for k in (5, 8, 16):
        F = GF(k)
        for fern in (False, True):
            bad, ctr = test_VQ2(F, 200 if k < 16 else 60, fern)
            print(f"VQ2 GF(2^{k}) fern={fern}: bad[dimker!=1,zero coord,G/D,1/D in Q-basis,in U_H] = {bad}; "
                  f"counter 1/D in u-basis matches {ctr[0]}, random c in U_H {ctr[1]}")
    for k, ninst, maxt in ((3, 3, 20000), (5, 20, 20000), (8, 40, 20000)):
        F = GF(k); t1 = time.time()
        found = []; tries = 0
        for _ in range(ninst):
            I = build_instance(F, maxt)
            if I is None: break
            found.append(I); tries += I['tries']
        print(f"prefilter GF(2^{k}): {len(found)} instances, {tries} tries in total, {time.time() - t1:.1f}s")
        types = {}; nb = 0; res = []
        for I in found:
            nb += check_VQ2_identity(F, I)
            B, mult = block_model(F, I)
            key = tuple(sorted(mult, reverse=True)); types[key] = types.get(key, 0) + 1
            if B is not None: res.append(test_blocks(F, I, B))
        print(f"  VQ2 identity violations {nb}; marking multiplicity types {types}")
        print(f"  minimal block type realised (direct, trace-free, dim 17): {len(res)}")
        if res:
            agg = lambda key: sorted(set(tuple(r[key]) if isinstance(r[key], list) else r[key] for r in res))
            print(f"  dim W {agg('dimW')}; rank A_n U_H {agg('rankD')}; A_n U_H in V_inf {agg('Vinf')}")
            print(f"  j_* in A_n U_H for all four H: {sum(all(r['j_in_D']) for r in res)}/{len(res)}")
            print(f"  dim(A U_H cap A U_H') over the six pairs: {agg('pair')}")
            print(f"  dim(A U_H cap W): {agg('DcapW')}")
            print(f"  counter perturbed c: j in some A U_H: {sum(any(r['ctr_j_in_D']) for r in res)}/{len(res)}")
        if found and k == 8:
            I = found[0]
            print("  example over GF(2^8) (field elements as integers, poly 0x11D):")
            print("   P =", I['P']); print("   Lambda normals =", I['lam']); print("   H normals =", I['Hs'])
            print("   markings =", I['marks']); print("   c =", I['c'], " t =", I['t'])
    print(f"total time {time.time() - T0:.1f}s")

if __name__ == "__main__":
    main()
```

```python
#!/usr/bin/env python3
# Diagnostic for the prefilter (hint only): root condition at a point P where three or four
# Lambda lines meet. Uses the helpers of check_vn6.py (same directory).
import random, sys
sys.path.insert(0, '.')
from check_vn6 import *

def root_rows(F, P, lam, Hs, through):
    Dv = [[D_L(F, nH, L, lam) for nH in Hs] for L in range(6)]
    if any(0 in r for r in Dv): return None
    rows = []
    for L in through:
        A = affpt(F, lam[L]); d = delta(F, lam[L])
        ab = [(dot(F, nH, A), dot(F, nH, d)) for nH in Hs]
        V = [[F.mul(F.mul(a, a), a), F.mul(F.mul(a, a), b), F.mul(F.mul(a, b), b), F.mul(F.mul(b, b), b)] for a, b in ab]
        if rank(F, V) < 4: return None
        cols = [solve_cols(F, [[V[r][c] for r in range(4)] for c in range(4)], [Dv[L][h] if k == h else 0 for k in range(4)]) for h in range(4)]
        diff = [p ^ a for p, a in zip(P, A)]
        p = F.div(diff[1], d[1]) if d[1] else F.div(diff[2], d[2])
        mon = [F.mul(F.mul(p, p), p), F.mul(p, p), p, 1]
        rows.append([dot(F, mon, cols[h]) for h in range(4)])
    return rows

def run(F, nconc, trials):
    stats = {}
    for _ in range(trials):
        P = [1, F.rnd(), F.rnd()]
        lam = [cross(F, P, [1, F.rnd(), F.rnd()]) for _ in range(nconc)] + [rand_normal(F) for _ in range(6 - nconc)]
        Hs = [rand_normal(F) for _ in range(4)]
        allN = lam + Hs
        if any(not (n[1] or n[2]) for n in allN): continue
        if any(rank(F, [a, b]) < 2 for i, a in enumerate(allN) for b in allN[i + 1:]): continue
        if any(dot(F, h, P) == 0 for h in Hs): continue
        if nconc == 3 and any(dot(F, lam[L], P) == 0 for L in range(3, 6)): continue
        rows = root_rows(F, P, lam, Hs, range(nconc))
        if rows is None: continue
        key = (rank(F, rows), rank(F, rows[:3]))
        stats[key] = stats.get(key, 0) + 1
    return stats

seed = int(sys.argv[1]) if len(sys.argv) > 1 else 7
random.seed(seed)
for k in (8, 16):
    F = GF(k)
    for nc in (3, 4):
        print(f"GF(2^{k}) {nc} concurrent Lambda lines: (rank all rows, rank first three rows) -> count", run(F, nc, 300))
```

## Anhang C: Rohausgabe

**gerechnet (Programm)** — `python3 check_vn6.py 6`, vollständig:

```text
seed 6
VQ1 GF(2^4) fern=False: bad[solve,Q-formula,A x delta = n_L,VQ1] = [0, 0, 0, 0]; counter unnormalised blocks matches 0, counter G in numerator matches 20
VQ1 GF(2^4) fern=True: bad[solve,Q-formula,A x delta = n_L,VQ1] = [0, 0, 0, 0]; counter unnormalised blocks matches 0, counter G in numerator matches 64
VQ1 GF(2^8) fern=False: bad[solve,Q-formula,A x delta = n_L,VQ1] = [0, 0, 0, 0]; counter unnormalised blocks matches 0, counter G in numerator matches 0
VQ1 GF(2^8) fern=True: bad[solve,Q-formula,A x delta = n_L,VQ1] = [0, 0, 0, 0]; counter unnormalised blocks matches 0, counter G in numerator matches 6
VQ1 GF(2^16) fern=False: bad[solve,Q-formula,A x delta = n_L,VQ1] = [0, 0, 0, 0]; counter unnormalised blocks matches 0, counter G in numerator matches 0
VQ1 GF(2^16) fern=True: bad[solve,Q-formula,A x delta = n_L,VQ1] = [0, 0, 0, 0]; counter unnormalised blocks matches 0, counter G in numerator matches 0
VQ2 GF(2^5) fern=False: bad[dimker!=1,zero coord,G/D,1/D in Q-basis,in U_H] = [0, 0, 0, 0, 0]; counter 1/D in u-basis matches 0, random c in U_H 0
VQ2 GF(2^5) fern=True: bad[dimker!=1,zero coord,G/D,1/D in Q-basis,in U_H] = [0, 0, 0, 0, 0]; counter 1/D in u-basis matches 0, random c in U_H 0
VQ2 GF(2^8) fern=False: bad[dimker!=1,zero coord,G/D,1/D in Q-basis,in U_H] = [0, 0, 0, 0, 0]; counter 1/D in u-basis matches 0, random c in U_H 0
VQ2 GF(2^8) fern=True: bad[dimker!=1,zero coord,G/D,1/D in Q-basis,in U_H] = [0, 0, 0, 0, 0]; counter 1/D in u-basis matches 0, random c in U_H 0
VQ2 GF(2^16) fern=False: bad[dimker!=1,zero coord,G/D,1/D in Q-basis,in U_H] = [0, 0, 0, 0, 0]; counter 1/D in u-basis matches 0, random c in U_H 0
VQ2 GF(2^16) fern=True: bad[dimker!=1,zero coord,G/D,1/D in Q-basis,in U_H] = [0, 0, 0, 0, 0]; counter 1/D in u-basis matches 0, random c in U_H 0
prefilter GF(2^3): 0 instances, 0 tries in total, 3.1s
  VQ2 identity violations 0; marking multiplicity types {}
  minimal block type realised (direct, trace-free, dim 17): 0
prefilter GF(2^5): 3 instances, 21750 tries in total, 17.0s
  VQ2 identity violations 0; marking multiplicity types {(4, 2, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1): 1, (4, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1): 1, (4, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1): 1}
  minimal block type realised (direct, trace-free, dim 17): 0
prefilter GF(2^8): 40 instances, 108273 tries in total, 105.0s
  VQ2 identity violations 0; marking multiplicity types {(4, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1): 15, (3, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1): 24, (4, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1): 1}
  minimal block type realised (direct, trace-free, dim 17): 24
  dim W [6]; rank A_n U_H [(3, 3, 3, 3)]; A_n U_H in V_inf [True]
  j_* in A_n U_H for all four H: 24/24
  dim(A U_H cap A U_H') over the six pairs: [(1, 1, 1, 1, 1, 1)]
  dim(A U_H cap W): [(1, 1, 1, 1)]
  counter perturbed c: j in some A U_H: 0/24
  example over GF(2^8) (field elements as integers, poly 0x11D):
   P = [1, 74, 48]
   Lambda normals = [[104, 151, 192], [196, 248, 174], [20, 219, 254], [120, 61, 71], [74, 3, 201], [158, 204, 146]]
   H normals = [[24, 145, 13], [89, 246, 253], [112, 198, 203], [241, 133, 6]]
   markings = [[[1, 82, 70], [1, 92, 12], [1, 74, 48]], [[1, 150, 47], [1, 86, 86], [1, 74, 48]], [[1, 238, 59], [1, 74, 48], [1, 20, 67]], [[1, 74, 48], [1, 203, 79], [1, 172, 153]], [[1, 91, 98], [1, 93, 122], [1, 74, 38]], [[1, 227, 67], [1, 164, 211], [1, 53, 145]]]
   c = [98, 45, 95, 4, 199, 122]  t = [148, 228, 91, 1]
total time 127.0s
```

**gerechnet (Programm)** — `python3 diag_vn6.py 7`, vollständig:

```text
GF(2^8) 3 concurrent Lambda lines: (rank all rows, rank first three rows) -> count {(3, 3): 223}
GF(2^8) 4 concurrent Lambda lines: (rank all rows, rank first three rows) -> count {(3, 3): 227, (3, 2): 1}
GF(2^16) 3 concurrent Lambda lines: (rank all rows, rank first three rows) -> count {(3, 3): 300}
GF(2^16) 4 concurrent Lambda lines: (rank all rows, rank first three rows) -> count {(3, 3): 300}
```

**gerechnet (Programm)** — `python3 check_vn6.py 1`, ohne die fünf Beispielzeilen (sie beginnen mit drei Leerzeichen):

```text
seed 1
VQ1 GF(2^4) fern=False: bad[solve,Q-formula,A x delta = n_L,VQ1] = [0, 0, 0, 0]; counter unnormalised blocks matches 0, counter G in numerator matches 15
VQ1 GF(2^4) fern=True: bad[solve,Q-formula,A x delta = n_L,VQ1] = [0, 0, 0, 0]; counter unnormalised blocks matches 0, counter G in numerator matches 72
VQ1 GF(2^8) fern=False: bad[solve,Q-formula,A x delta = n_L,VQ1] = [0, 0, 0, 0]; counter unnormalised blocks matches 0, counter G in numerator matches 0
VQ1 GF(2^8) fern=True: bad[solve,Q-formula,A x delta = n_L,VQ1] = [0, 0, 0, 0]; counter unnormalised blocks matches 0, counter G in numerator matches 2
VQ1 GF(2^16) fern=False: bad[solve,Q-formula,A x delta = n_L,VQ1] = [0, 0, 0, 0]; counter unnormalised blocks matches 0, counter G in numerator matches 0
VQ1 GF(2^16) fern=True: bad[solve,Q-formula,A x delta = n_L,VQ1] = [0, 0, 0, 0]; counter unnormalised blocks matches 0, counter G in numerator matches 0
VQ2 GF(2^5) fern=False: bad[dimker!=1,zero coord,G/D,1/D in Q-basis,in U_H] = [0, 0, 0, 0, 0]; counter 1/D in u-basis matches 0, random c in U_H 0
VQ2 GF(2^5) fern=True: bad[dimker!=1,zero coord,G/D,1/D in Q-basis,in U_H] = [0, 0, 0, 0, 0]; counter 1/D in u-basis matches 0, random c in U_H 0
VQ2 GF(2^8) fern=False: bad[dimker!=1,zero coord,G/D,1/D in Q-basis,in U_H] = [0, 0, 0, 0, 0]; counter 1/D in u-basis matches 0, random c in U_H 0
VQ2 GF(2^8) fern=True: bad[dimker!=1,zero coord,G/D,1/D in Q-basis,in U_H] = [0, 0, 0, 0, 0]; counter 1/D in u-basis matches 0, random c in U_H 0
VQ2 GF(2^16) fern=False: bad[dimker!=1,zero coord,G/D,1/D in Q-basis,in U_H] = [0, 0, 0, 0, 0]; counter 1/D in u-basis matches 0, random c in U_H 0
VQ2 GF(2^16) fern=True: bad[dimker!=1,zero coord,G/D,1/D in Q-basis,in U_H] = [0, 0, 0, 0, 0]; counter 1/D in u-basis matches 0, random c in U_H 0
prefilter GF(2^3): 0 instances, 0 tries in total, 2.9s
  VQ2 identity violations 0; marking multiplicity types {}
  minimal block type realised (direct, trace-free, dim 17): 0
prefilter GF(2^5): 0 instances, 0 tries in total, 7.3s
  VQ2 identity violations 0; marking multiplicity types {}
  minimal block type realised (direct, trace-free, dim 17): 0
prefilter GF(2^8): 40 instances, 112909 tries in total, 100.9s
  VQ2 identity violations 0; marking multiplicity types {(3, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1): 24, (4, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1): 13, (4, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1): 3}
  minimal block type realised (direct, trace-free, dim 17): 22
  dim W [6]; rank A_n U_H [(3, 3, 3, 3)]; A_n U_H in V_inf [True]
  j_* in A_n U_H for all four H: 22/22
  dim(A U_H cap A U_H') over the six pairs: [(1, 1, 1, 1, 1, 1)]
  dim(A U_H cap W): [(1, 1, 1, 1)]
  counter perturbed c: j in some A U_H: 0/22
  example over GF(2^8) (field elements as integers, poly 0x11D):
total time 112.8s
```

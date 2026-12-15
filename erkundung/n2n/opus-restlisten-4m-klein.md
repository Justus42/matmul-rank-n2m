Außerhalb der Stufen, ungeprüft, kein Status.

# Restlisten für ⟨4,2,m⟩, m = 6 bis 9, bei Länge 6m + 2

Auftrag: `erkundung/n2n/auftrag-opus-restlisten-4m-klein.md`.
Lesestand: `6473d53ed27eebec9b92dafb5abdbc67dbbf27f9` („Ablage 4211, Gegenlesung 4212, zwei Opus-Auftraege“). Das ist der erste Commit auf `main`, der die Auftragsdatei enthält. Abgezweigt habe ich vom Kopf `cc2afa1` (Merge #1310). Zwischen beiden Commits hat sich keine der hier benutzten Quellen geändert.

Dies ist eine Bestandsaufnahme. Sie enthält keine Beweise. Alle Zahlen stammen von meinem Programm `erkundung/n2n/opus-restlisten-4m-klein-programme/restlisten.py` (Ausgabe `ausgabe.txt`, Tabellen `tabellen.md`). Ein „Muster passt“ heißt nur: Die Zahlvoraussetzungen eines vorhandenen Ausschlussmusters sind in jedem verbleibenden Zustand erfüllt. Ob der Beweis bei diesem m wirklich durchläuft, hat niemand nachgesehen.

## 0. Ergebnis

| m | grobe Sichtung (Begleitchat) | nach allen Zahlentests | davon υ = 0 / 1 / 2 / 3 / 4 | Muster passt | neues Werkzeug nötig |
|---|---:|---:|---|---:|---:|
| 6 | 78 | 66 | 10 / 29 / 21 / 5 / 1 | 12 | 54 |
| 7 | 65 | 56 | 9 / 23 / 22 / 2 / – | 18 | 38 |
| 8 | 54 | 49 | 10 / 18 / 21 / – / – | 22 | 27 |
| 9 | 39 | 38 | 5 / 12 / 21 / – / – | 23 | 15 |

- **Was zusätzlich fällt (m = 6, 7, 8, 9: 12, 9, 5, 1 Profile):** In der groben Sichtung fehlten drei Tests: G5 (ρ ≥ 3), die Zahl κ = 3ρ − h ≥ 0 bei δ = 1, j = 2, und die Rangschranke der Bildebene l − ρ ≤ 2(ρ − 2) bei δ = 2, j ≥ 3. Liste in §3.1.
- **Lemma 1 (υ ≤ 2):** Der Beweis braucht nur s ≥ 2, nicht m ≥ 15. Bei m = 6 bis 9 rechnet das Programm nach: Jedes Profil mit s ≥ 2 hat υ ≤ 2. Profile mit υ = 3 oder 4 haben alle s ≤ 1. Für sie greift weder (P5) noch Lemma 2 im Zustand Δ ≥ 3 (§1.3).
- **Kalibrierung:** Das Programm ordnet jedes Restprofil der Berichte für m = 11 bis 14 entweder einem Zahlentest oder einem Muster zu, und zwar demselben, das der jeweilige Bericht benutzt hat. Bei m = 11 bis 14 bleibt kein Profil „neu“ (§2.3).
- **Wo neue Werkzeuge fehlen:** in vier Bereichen. Erstens der konstante Zustand Δ = 0 bei 4s ≤ m. Zweitens Schlupf 1 bei 4s ≤ m oder bei einer Trägerbilanz, die nicht scharf ist. Drittens Schlupf 2, wenn Δ ≤ 1 möglich ist oder wenn δ = 2 und j = 2 gilt. Viertens bei m = 6 und 7 alles mit Δ ≥ 3.
- **Aufteilung:** m = 8 in vier ChatGPT-Aufträge mit 15, 13, 12 und 9 Profilen. m = 9 in vier Aufträge mit 6, 11, 12 und 9 Profilen (§4).

## 1. Die Tests und ob sie bei m = 6 bis 9 gelten (Aufgabe 1)

### 1.1 Eingang

**übernommen.** Die Untergrenze 6m + 2 für m ≥ 6 ist `n4_rank_ge_six` (Lean in der Erkundung, `N4Small.lean`). Damit hat eine Zerlegung der Länge 6m + 2 keine Nullterme, wie es G1 für m ≥ 10 verlangt. Normalform, (SN), (B4) und die Profilgrößen (G2, G3) enthalten m nur als Dimension von Y.

**übernommen.** (QS) sagt: d₀ ≥ 1 ⇒ d₀ + 9 ≤ m. Bei m ≤ 9 folgt d₀ = 0. Dann wird (HK) zu s ≤ 3k − h, also h ≤ 4k − m. (P-sub) spielt keine Rolle.

### 1.2 Tabelle der Tests

Die Spalte „gelesen“ nennt die Gegenlesung, die den Test in der benutzten Form deckt. „m-frei“ heißt: Ich finde in der Herleitung keinen Schritt, der m ≥ 10 oder einen festen Wert von m braucht.

| Nr. | Test | Quelle | gelesen | gilt bei m = 6–9? |
|---|---|---|---|---|
| T1 | (ZB): υ ≥ 0, l ≤ m + 2, j ≤ 2δ, δ ≤ 2j, 0 ≤ t ≤ ρ, h ≥ 2ρ + δ + t, q₀ ≤ 2t, (B+), (C+) mit p = 0, 3, 5 für s = 0, 1, ≥ 2, Bildgeradeninvarianz (s ≥ 2, δ = 1 ⇒ q₀ ≤ 2ρ − 4), δ ≤ 3 | Familie §2 | Opus #1295; G8 Opus #1269 | ja, m-frei. (P5) und die Bildgeradeninvarianz brauchen s ≥ 2. |
| T2 | (Lmin) l ≥ 3ρ + 2δ − 12 + 2υ | Familie §2 | Opus #1295 | ja; folgt aus T1 |
| T3 | Zustände (Δ, γ, ε): (SB) Δ + η₁ + η₂ = υ, η₁ ≤ 3l − h, η₂ ≤ 4λ | Familie §3.1 | Opus #1295 | ja, m-frei |
| T4 | Lemma 2 und (PZ+_m) bei Δ ≤ 2: q + ε ≥ ⌈m/2⌉, l − q ≤ 4ρ − 2m + 4ε, q ≤ ρ, ε ≤ Δ − γ; bei Δ ≤ 1 eine Scheibe mit ε = 0; bei Δ = 0 ist R_z konstant und 3m − l < 3ρ | Familie §§3.2–3.4 | Opus #1295 | ja für Δ ≤ 2. Bei Δ ≥ 3 gibt es keinen Test, siehe §1.3. |
| T5 | (HK) mit d₀ = 0: s ≤ 3k − h | 4215 §3 | Opus #1301 | ja, mit (QS) |
| T6 | Konstanter Zustand (Δ = 0): FR 4s ≤ m und SV 3m − l ≤ 3(ρ − δ) | 4210 gesättigt §2; 4212 §2 | Opus #1229, #1309 (Prüfpunkt 1) | ja, m-frei. Die grobe Sichtung prüft das nur bei υ = 0. Ich wende es auf jeden Zustand mit Δ = 0 an. |
| T7 | G5: ρ ≥ 3 (Yang Lemma 14) | n4-Beweisfassung §2.2; Kette G5 | Fable #1183 | ja, m-frei. Steht nicht in der Auftragsliste; die Familie braucht ihn nicht. Er streicht 7, 6, 3, 0 Profile (§3.1). |
| T8 | κ = 3ρ − h ≥ 0 bei δ = 1, j = 2 (KL, H′) | 4212 §4.1; 4211 §5.1 | Opus #1309 (4212) | ja. KL braucht nur δ = 1, j = 2 und dim V = 3, auch bei s ≤ 1. |
| T9 | (R3): ⌈(l − ρ)/2⌉ ≤ d_pair ≤ h − 2ρ − 1 | 4212 §4.2 | Opus #1309 | ja; erfüllt bei allen verbleibenden Profilen |
| T10 | Bildebene, Blockform: δ = 2, j ≥ 3 ⇒ l − ρ ≤ 2(ρ − 2); bei Gleichheit h ≤ 3ρ | 4212 §§5.1–5.2 | Opus #1309 | ja. Die Ungleichung steht so nicht in 4212, sie ist der Schritt „rk C′ᵢ ≤ ρ − 2, die beiden C-Bilder spannen L₀“. |

**hergeleitet (Lesung).** Die Muster aus 4211–4214 und ihre Zahlvoraussetzungen:

| Muster | Zahlvoraussetzungen | Quelle, gelesen |
|---|---|---|
| **Kette + K7** | δ = 1, j = 2, beide Sättigungen (Δ = υ in jedem Zustand), R3 scharf: ⌈(l − ρ)/2⌉ = h − 2ρ − 1. Dann c = 1, dim E₀ = m + 1, dim E₁ = n = m + 2 − ρ. Bei κ = 1 widersprechen KQ und W2, falls n ≥ 3. Bei κ = 2 fallen die Dimensionen um 2 pro Schritt, solange W2 greift. Das Ende kommt über K7: dim Eᵢ ≤ 6, oder dim Eᵢ = 7 mit dim(Eᵢ₊₂ ∩ B) ≥ 2 und der Koordinate. | Rest6, 4213, 4214, 4212 §4: Opus #1267, #1306, #1309; 4211 §5 noch nicht gegengelesen |
| **κ = 0 + P5** | δ = 1, j = 2, κ = 0, s ≥ 2 | 4212 §4.1, Opus #1309 |
| **SL** (j = 1) | δ = 1, j = 1. Für jedes c′ mit l − ρ ≤ 2(ρ − c′): Bei c′ = 1 gilt die Kette bzw. κ = 0. Bei c′ = 2 muss ⌈(l − ρ)/2⌉ ≥ ρ − 2 und s ≥ 2 sein (P5). | Rest6 §3, 4212 §4.4, Opus #1309 |
| **Bildebene δ = 2** | δ = 2, j ≥ 3, l = 3ρ − 4, h = 3ρ, beide Sättigungen. Dann ker H′ = 0, c = 2, E₁ ist A-invariant mit dim E₁ = m − ρ + 4 und Kodimension 2 in E₁ ∩ B, Widerspruch zu SN. | 4212 §5 (Rangblock 6), Opus #1309; 4211 §6 (Rangblock 5) noch nicht gegengelesen |
| **Schlupf-1-Werkzeuge** | υ = 1, kein Zustand Δ = 0 überlebt T6. Auf der Scheibe Z ⊆ S^⊥ mit ε = 0, q ∈ [max(⌈m/2⌉, l + 2m − 4ρ), ρ]: dim N_v = m − q < s, oder Nullverlust m − q = s mit 4s > m, oder VZ bei q = ρ (4s > m, oder g = l − q = 2(2q − m), dann ist R_z konstant und T6 widerspricht). Bei q < ρ: RP/EXT mit 4s > m und scharfer Trägerbilanz ⌈g/2⌉ = 2d + (2q − m), g − 1 > (2q − m) + 2(d − 1), d = m − q − s. Bei dim S ≤ 1: dasselbe, wenn kein q < ρ vorkommt; sonst die Dreierscheibe (3s > m, oder 4s > m und s ≥ ⌊m/3⌋). | 4213 §3.2 (Opus #1306); 4212 §3 (Opus #1309); VZ aus 4211 §4.1, noch nicht gegengelesen |

**offen.** 4211 ist am Lesestand nicht gegengelesen. Zwei Bausteine kommen nur dort vor. Erstens VZ in der Form „G_z = S_Z ⊗ J₀, also R_z konstant“ bzw. „B_z ⊆ J₀“. Zweitens die Bildebene mit einem anderen Rangblock als 6 (4211: Rangblock 5). Das Programm benutzt beide. Fällt einer weg, wandern Profile von „Muster passt“ zu „neu“. Bei m = 6 bis 9 betrifft VZ 22 der 27 Schlupf-1-Profile mit Muster. Die Bildebene betrifft alle 14 Profile vom Typ Bildebene, denn dort ist der Rangblock ρ − 2 ∈ {1, 2, 3}, nie 4 wie in 4212. Das Kettenende auf E₁ (fünf Profile) steht schon in Rest6 (n = 7, Opus #1267) und hängt nicht an 4211.

### 1.3 Lemma 1 und die Fälle υ ≥ 3

**hergeleitet.** Lemma 1 ist in der Familie (§2) „für m ≥ 15“ formuliert. Der Beweis hat zwei Teile. Teil 1: m ≥ 15 ⇒ s ≥ 2. Teil 2: s ≥ 2 ⇒ υ ≤ 2, über (AB) mit p = 5. Teil 2 benutzt m nicht. Bei m = 6 bis 9 gilt also υ ≤ 2 für jedes Profil mit s ≥ 2. Das Programm bestätigt das in der (ZB)-Grundmenge: Bei s ≥ 2 kommt nie υ > 2 vor. Bei s ≤ 1 ist υ ≤ 4 (m = 6), ≤ 3 (m = 7) und ≤ 2 (m = 8, 9).

**hergeleitet.** Was bei υ ≥ 3 fehlt:
1. Lemma 2 braucht Δ ≤ 2. Bei Δ = 3 müsste die Zweierscheibe drei Bedingungen in k⁴ erfüllen. Die vierdimensionale Geometrie aus Familie §3.4 garantiert das nicht. Also gibt es weder (PZ+) noch eine Scheibe mit kleinem ε.
2. Bei Δ ≤ 2 und υ ≥ 3 ist η₁ + η₂ ≥ 1. Es gibt also keine Sättigung, und die Konduktorbilanz DM/PW ist nicht scharf.
3. s ≤ 1 heißt p ≤ 3. Damit fallen (P5), die Bildgeradeninvarianz und alle Schlüsse „G(D) ⊆ U_C, dim ≤ 3 < 5“ weg.

## 2. Restlisten (Aufgabe 2)

### 2.1 Verfahren

1. Familienzählung (`zaehlung.py`, nur gelesen) mit T1–T4 und den η-Schranken.
2. T5 (HK mit d₀ = 0).
3. T6 auf jeden Zustand mit Δ = 0. Ein Profil ohne Zustand fällt.
4. T7, T8, T10 als Zahlentests. T9 streicht kein weiteres Profil.
5. Musterabgleich wie in §1.2. Wenn kein Muster passt, steht im Programm der genaue Grund.

### 2.2 Übersicht nach Schlupf und Werkzeugtyp

| m | υ | Muster passt | neues Werkzeug nötig |
|---|---|---|---|
| 6 | 0 | – | 10 konstanter Zustand |
| 6 | 1 | 8 Schlupf-1 | 21: 7 mit überlebendem Δ = 0, 12 mit 4s ≤ m, 2 mit Trägerbilanz nicht scharf |
| 6 | 2 | 1 Kette, 2 SL, 1 Bildebene | 13 mit Δ ≤ 1 möglich, 3 mit δ = 2, j = 2, 1 mit κ = 0 bei s = 1 |
| 6 | 3, 4 | – | 6 mit Δ ≥ 3 möglich |
| 7 | 0 | – | 9 konstanter Zustand |
| 7 | 1 | 7 Schlupf-1 | 16: 4 mit Δ = 0, 8 mit 4s ≤ m, 4 Trägerbilanz |
| 7 | 2 | 3 Kette, 1 κ = 0, 4 SL, 3 Bildebene | 6 mit Δ ≤ 1, 4 mit δ = 2, j = 2, 1 mit κ = 0 bei s = 1 |
| 7 | 3 | – | 2 mit Δ ≥ 3 |
| 8 | 0 | – | 10 konstanter Zustand |
| 8 | 1 | 7 Schlupf-1 | 11: 5 mit Δ = 0, 4 mit 4s ≤ m, 2 Trägerbilanz |
| 8 | 2 | 5 Kette, 2 κ = 0, 4 SL, 4 Bildebene | 4 mit δ = 2, j = 2, 2 mit Δ ≤ 1 |
| 9 | 0 | – | 5 konstanter Zustand |
| 9 | 1 | 5 Schlupf-1 | 7: 1 mit Δ = 0, 4 mit 4s ≤ m, 2 Trägerbilanz |
| 9 | 2 | 6 Kette, 3 κ = 0, 3 SL, 6 Bildebene | 2 mit δ = 2, j = 2, 1 mit Δ ≤ 1 |

Die Gruppe „Schlupf 1, Δ = 0 überlebt“ gehört inhaltlich zum konstanten Zustand. Der Zustand Δ = 0 besteht FR und SV, und erst danach kämen die Schlupf-1-Werkzeuge.

### 2.3 Kalibrierung an m = 11 bis 14

**gerechnet.** Ich habe dasselbe Programm (mit (HK) samt (QS) und (P-sub) für d₀ ≥ 1) auf m = 11 bis 14 laufen lassen. Alle 24, 13, 4 und 2 Profile der HK-Listen fallen dort entweder durch T6 oder passen zu einem Muster. Das Muster ist jedes Mal das, das 4211 bis 4214 tatsächlich benutzen: Nr. 3, 10 in 4211 über KQ/W2, Nr. 9 Kette n = 7, Nr. 6, 7 Bildebene, Nr. 12, 13 RP/EXT, Nr. 15, 16 VZ, und so weiter. Kein Profil bleibt „neu“. Die Abbildung von Zahlen auf Muster ist also nicht zu streng. Ob sie zu großzügig ist, prüft diese Kalibrierung nicht.

### 2.4 Vollständige Listen

Die Begründung ist die gekürzte Programmausgabe. κ = 3ρ − h hat nur bei δ = 1 eine Bedeutung; bei δ ≠ 1 steht die Zahl nur der Vollständigkeit halber da. q ist der Sternrang der nach Lemma 2 gewählten Scheibe, g = l − q, J₀ = Y₀^⊥ mit dim J₀ = 2q − m, d = m − q − s.

#### m = 6

| (ρ,l,h,δ,s) | υ | j | κ | Δ | Typ | Begründung (Programmausgabe) |
|---|---:|---:|---:|---|---|---|
| (5, 5, 11, 0, 1) | 0 | 0 | 4 | 0 | neu: konstanter Zustand | Δ = 0 erzwungen, FR und SV erfüllt |
| (5, 6, 12, 0, 1) | 0 | 0 | 3 | 0 | neu: konstanter Zustand | Δ = 0 erzwungen, FR und SV erfüllt |
| (5, 6, 12, 1, 0) | 0 | 1 | 3 | 0 | neu: konstanter Zustand | Δ = 0 erzwungen, FR und SV erfüllt |
| (5, 7, 13, 0, 1) | 0 | 0 | 2 | 0 | neu: konstanter Zustand | Δ = 0 erzwungen, FR und SV erfüllt |
| (5, 7, 13, 1, 0) | 0 | 1 | 2 | 0 | neu: konstanter Zustand | Δ = 0 erzwungen, FR und SV erfüllt |
| (5, 8, 14, 0, 1) | 0 | 0 | 1 | 0 | neu: konstanter Zustand | Δ = 0 erzwungen, FR und SV erfüllt |
| (5, 8, 14, 1, 0) | 0 | 1 | 1 | 0 | neu: konstanter Zustand | Δ = 0 erzwungen, FR und SV erfüllt |
| (6, 6, 12, 0, 0) | 0 | 0 | 6 | 0 | neu: konstanter Zustand | Δ = 0 erzwungen, FR und SV erfüllt |
| (6, 7, 13, 0, 0) | 0 | 0 | 5 | 0 | neu: konstanter Zustand | Δ = 0 erzwungen, FR und SV erfüllt |
| (6, 8, 14, 0, 0) | 0 | 0 | 4 | 0 | neu: konstanter Zustand | Δ = 0 erzwungen, FR und SV erfüllt |
| (3, 3, 8, 1, 1) | 1 | 2 | 1 | 1 | Schlupf-1-Werkzeuge | dim S ≤ 1 wie dim S = 2; q=3: VZ, G_z = S_Z⊗J₀, R_z konstant, FR/SV |
| (3, 3, 8, 1, 2) | 1 | 1 | 1 | 1 | Schlupf-1-Werkzeuge | dim S ≤ 1 wie dim S = 2; q=3: VZ, B_z ⊆ J₀, FR-konstant |
| (3, 3, 8, 2, 0) | 1 | 3 | 1 | 1 | Schlupf-1-Werkzeuge | dim S ≤ 1 wie dim S = 2; q=3: VZ, G_z = S_Z⊗J₀, R_z konstant, FR/SV |
| (3, 3, 8, 2, 1) | 1 | 2 | 1 | 1 | Schlupf-1-Werkzeuge | dim S ≤ 1 wie dim S = 2; q=3: VZ, G_z = S_Z⊗J₀, R_z konstant, FR/SV |
| (4, 4, 9, 0, 2) | 1 | 0 | 3 | 1 | neu: Schlupf 1 | dim S ≤ 1: Dreierscheibenkern = D(v), 4s > m; q=3: Trägerbilanz nicht scharf (⌈g/2⌉=1, Schranke 2, d=1, J0=0); q=4: Nullverlust, FR-konstant |
| (4, 4, 9, 1, 0) | 1 | 2 | 3 | 1 | neu: Schlupf 1 | dim S ≤ 1: offen; q=3: 4s ≤ m, FR-konstant greift nicht; q=4: VZ ohne Widerspruch (g=0, 2 dim J₀=4, 4s<=m) |
| (4, 4, 9, 1, 1) | 1 | 1 | 3 | 1 | neu: Schlupf 1 | dim S ≤ 1: offen; q=3: 4s ≤ m, FR-konstant greift nicht; q=4: VZ ohne Widerspruch (g=0, 2 dim J₀=4, 4s<=m) |
| (4, 5, 10, 0, 2) | 1 | 0 | 2 | 1 | neu: Schlupf 1 | dim S ≤ 1: Dreierscheibenkern = D(v), 4s > m; q=3: Trägerbilanz nicht scharf (⌈g/2⌉=1, Schranke 2, d=1, J0=0); q=4: Nullverlust, FR-konstant |
| (4, 5, 10, 1, 0) | 1 | 2 | 2 | 1 | neu: Schlupf 1 | dim S ≤ 1: offen; q=3: 4s ≤ m, FR-konstant greift nicht; q=4: VZ ohne Widerspruch (g=1, 2 dim J₀=4, 4s<=m) |
| (4, 5, 10, 1, 1) | 1 | 1 | 2 | 1 | neu: Schlupf 1 | dim S ≤ 1: offen; q=3: 4s ≤ m, FR-konstant greift nicht; q=4: VZ ohne Widerspruch (g=1, 2 dim J₀=4, 4s<=m) |
| (4, 6, 11, 1, 0) | 1 | 2 | 1 | 1 | neu: Schlupf 1 | dim S ≤ 1: offen; q=3: 4s ≤ m, FR-konstant greift nicht; q=4: VZ ohne Widerspruch (g=2, 2 dim J₀=4, 4s<=m) |
| (4, 6, 11, 1, 1) | 1 | 1 | 1 | 1 | neu: Schlupf 1 | dim S ≤ 1: offen; q=3: 4s ≤ m, FR-konstant greift nicht; q=4: VZ ohne Widerspruch (g=2, 2 dim J₀=4, 4s<=m) |
| (4, 6, 11, 2, 0) | 1 | 2 | 1 | 1 | neu: Schlupf 1 | dim S ≤ 1: offen; q=3: 4s ≤ m, FR-konstant greift nicht; q=4: VZ ohne Widerspruch (g=2, 2 dim J₀=4, 4s<=m) |
| (4, 6, 11, 2, 1) | 1 | 1 | 1 | 1 | neu: Schlupf 1 | dim S ≤ 1: offen; q=3: 4s ≤ m, FR-konstant greift nicht; q=4: VZ ohne Widerspruch (g=2, 2 dim J₀=4, 4s<=m) |
| (4, 7, 12, 1, 0) | 1 | 2 | 0 | 1 | neu: Schlupf 1 | dim S ≤ 1: offen; q=3: 4s ≤ m, FR-konstant greift nicht; q=4: VZ ohne Widerspruch (g=3, 2 dim J₀=4, 4s<=m) |
| (4, 7, 12, 1, 1) | 1 | 1 | 0 | 1 | neu: Schlupf 1 | dim S ≤ 1: offen; q=3: 4s ≤ m, FR-konstant greift nicht; q=4: VZ ohne Widerspruch (g=3, 2 dim J₀=4, 4s<=m) |
| (4, 7, 12, 2, 0) | 1 | 2 | 0 | 1 | neu: Schlupf 1 | dim S ≤ 1: offen; q=3: 4s ≤ m, FR-konstant greift nicht; q=4: VZ ohne Widerspruch (g=3, 2 dim J₀=4, 4s<=m) |
| (4, 7, 12, 2, 1) | 1 | 1 | 0 | 1 | neu: Schlupf 1 | dim S ≤ 1: offen; q=3: 4s ≤ m, FR-konstant greift nicht; q=4: VZ ohne Widerspruch (g=3, 2 dim J₀=4, 4s<=m) |
| (4, 8, 13, 1, 1) | 1 | 1 | -1 | 1 | Schlupf-1-Werkzeuge | dim S ≤ 1 wie dim S = 2; q=4: VZ, G_z = S_Z⊗J₀, R_z konstant, FR/SV |
| (4, 8, 13, 2, 0) | 1 | 2 | -1 | 1 | Schlupf-1-Werkzeuge | dim S ≤ 1 wie dim S = 2; q=4: VZ, G_z = S_Z⊗J₀, R_z konstant, FR/SV |
| (4, 8, 13, 2, 1) | 1 | 1 | -1 | 1 | Schlupf-1-Werkzeuge | dim S ≤ 1 wie dim S = 2; q=4: VZ, G_z = S_Z⊗J₀, R_z konstant, FR/SV |
| (4, 8, 13, 3, 0) | 1 | 2 | -1 | 1 | Schlupf-1-Werkzeuge | dim S ≤ 1 wie dim S = 2; q=4: VZ, G_z = S_Z⊗J₀, R_z konstant, FR/SV |
| (5, 5, 10, 0, 1) | 1 | 0 | 5 | 0,1 | neu: Schlupf 1 | Zustand Δ = 0 übersteht FR und SV |
| (5, 6, 11, 0, 1) | 1 | 0 | 4 | 0,1 | neu: Schlupf 1 | Zustand Δ = 0 übersteht FR und SV |
| (5, 7, 12, 0, 1) | 1 | 0 | 3 | 0,1 | neu: Schlupf 1 | Zustand Δ = 0 übersteht FR und SV |
| (5, 7, 12, 1, 0) | 1 | 1 | 3 | 0,1 | neu: Schlupf 1 | Zustand Δ = 0 übersteht FR und SV |
| (5, 8, 13, 0, 1) | 1 | 0 | 2 | 0,1 | neu: Schlupf 1 | Zustand Δ = 0 übersteht FR und SV |
| (5, 8, 13, 1, 0) | 1 | 1 | 2 | 0,1 | neu: Schlupf 1 | Zustand Δ = 0 übersteht FR und SV |
| (6, 8, 13, 0, 0) | 1 | 0 | 5 | 0,1 | neu: Schlupf 1 | Zustand Δ = 0 übersteht FR und SV |
| (3, 3, 7, 1, 1) | 2 | 2 | 2 | 1,2 | neu: Δ ≤ 1 bei υ = 2 | Δ ∈ [1, 2] |
| (3, 4, 8, 1, 1) | 2 | 2 | 1 | 2 | Kette + K7 | R3 scharf d_pair=1, c=1, κ=1, n=5: KQ: dim E₂ ≥ 4, W2: ≤ 3 |
| (3, 4, 8, 1, 2) | 2 | 1 | 1 | 2 | SL (Gerade/Ebene) | c'=1: Gerade: R3 scharf d_pair=1, c=1, κ=1, n=5: KQ: dim E₂ ≥ 4, W2: ≤ 3; c'=2: Ebene: Koszul-Kern 0, P5 |
| (3, 5, 9, 1, 1) | 2 | 2 | 0 | 2 | neu: κ = 0 bei s ≤ 1 | κ = 0, aber s ≤ 1: P5 fehlt |
| (3, 5, 9, 1, 2) | 2 | 1 | 0 | 2 | SL (Gerade/Ebene) | c'=1: Gerade: κ = 0, P5; c'=2: Ebene: Koszul-Kern 0, P5 |
| (3, 5, 9, 2, 0) | 2 | 3 | 0 | 2 | Bildebene δ = 2 | Bildebene, c = 2, E₁ invariant, Dim. 7 mit codim-2 cut: SN |
| (3, 5, 9, 2, 1) | 2 | 2 | 0 | 2 | neu: δ = 2, j = 2 | Bildebene braucht j ≥ 3 |
| (3, 6, 10, 2, 1) | 2 | 2 | -1 | 2 | neu: δ = 2, j = 2 | Bildebene braucht j ≥ 3 |
| (3, 7, 11, 2, 1) | 2 | 2 | -2 | 2 | neu: δ = 2, j = 2 | Bildebene braucht j ≥ 3 |
| (4, 5, 9, 0, 2) | 2 | 0 | 3 | 1,2 | neu: Δ ≤ 1 bei υ = 2 | Δ ∈ [1, 2] |
| (4, 6, 10, 0, 2) | 2 | 0 | 2 | 1,2 | neu: Δ ≤ 1 bei υ = 2 | Δ ∈ [1, 2] |
| (4, 6, 10, 1, 0) | 2 | 2 | 2 | 1,2 | neu: Δ ≤ 1 bei υ = 2 | Δ ∈ [1, 2] |
| (4, 6, 10, 1, 1) | 2 | 1 | 2 | 1,2 | neu: Δ ≤ 1 bei υ = 2 | Δ ∈ [1, 2] |
| (4, 7, 11, 1, 0) | 2 | 2 | 1 | 1,2 | neu: Δ ≤ 1 bei υ = 2 | Δ ∈ [1, 2] |
| (4, 7, 11, 1, 1) | 2 | 1 | 1 | 1,2 | neu: Δ ≤ 1 bei υ = 2 | Δ ∈ [1, 2] |
| (4, 8, 12, 1, 0) | 2 | 2 | 0 | 1,2 | neu: Δ ≤ 1 bei υ = 2 | Δ ∈ [1, 2] |
| (4, 8, 12, 1, 1) | 2 | 1 | 0 | 1,2 | neu: Δ ≤ 1 bei υ = 2 | Δ ∈ [1, 2] |
| (4, 8, 12, 2, 0) | 2 | 2 | 0 | 1,2 | neu: Δ ≤ 1 bei υ = 2 | Δ ∈ [1, 2] |
| (4, 8, 12, 2, 1) | 2 | 1 | 0 | 1,2 | neu: Δ ≤ 1 bei υ = 2 | Δ ∈ [1, 2] |
| (5, 7, 11, 0, 1) | 2 | 0 | 4 | 0,1,2 | neu: Δ ≤ 1 bei υ = 2 | Δ ∈ [0, 1, 2] |
| (5, 8, 12, 0, 1) | 2 | 0 | 3 | 0,1,2 | neu: Δ ≤ 1 bei υ = 2 | Δ ∈ [0, 1, 2] |
| (3, 5, 8, 1, 1) | 3 | 2 | 1 | 2,3 | neu: Δ ≥ 3 | Δ ≥ 3 möglich (upsilon=3), kein Test |
| (3, 6, 9, 1, 1) | 3 | 2 | 0 | 2,3 | neu: Δ ≥ 3 | Δ ≥ 3 möglich (upsilon=3), kein Test |
| (3, 7, 10, 2, 1) | 3 | 2 | -1 | 2,3 | neu: Δ ≥ 3 | Δ ≥ 3 möglich (upsilon=3), kein Test |
| (4, 8, 11, 1, 0) | 3 | 2 | 1 | 1,2,3 | neu: Δ ≥ 3 | Δ ≥ 3 möglich (upsilon=3), kein Test |
| (4, 8, 11, 1, 1) | 3 | 1 | 1 | 1,2,3 | neu: Δ ≥ 3 | Δ ≥ 3 möglich (upsilon=3), kein Test |
| (3, 7, 9, 1, 1) | 4 | 2 | 0 | 2,3,4 | neu: Δ ≥ 3 | Δ ≥ 3 möglich (upsilon=4), kein Test |

#### m = 7

| (ρ,l,h,δ,s) | υ | j | κ | Δ | Typ | Begründung (Programmausgabe) |
|---|---:|---:|---:|---|---|---|
| (5, 9, 15, 1, 0) | 0 | 2 | 0 | 0 | neu: konstanter Zustand | Δ = 0 erzwungen, FR und SV erfüllt |
| (5, 9, 15, 1, 1) | 0 | 1 | 0 | 0 | neu: konstanter Zustand | Δ = 0 erzwungen, FR und SV erfüllt |
| (6, 6, 12, 0, 1) | 0 | 0 | 6 | 0 | neu: konstanter Zustand | Δ = 0 erzwungen, FR und SV erfüllt |
| (6, 7, 13, 0, 1) | 0 | 0 | 5 | 0 | neu: konstanter Zustand | Δ = 0 erzwungen, FR und SV erfüllt |
| (6, 8, 14, 0, 1) | 0 | 0 | 4 | 0 | neu: konstanter Zustand | Δ = 0 erzwungen, FR und SV erfüllt |
| (6, 8, 14, 1, 0) | 0 | 1 | 4 | 0 | neu: konstanter Zustand | Δ = 0 erzwungen, FR und SV erfüllt |
| (6, 9, 15, 0, 1) | 0 | 0 | 3 | 0 | neu: konstanter Zustand | Δ = 0 erzwungen, FR und SV erfüllt |
| (6, 9, 15, 1, 0) | 0 | 1 | 3 | 0 | neu: konstanter Zustand | Δ = 0 erzwungen, FR und SV erfüllt |
| (7, 9, 15, 0, 0) | 0 | 0 | 6 | 0 | neu: konstanter Zustand | Δ = 0 erzwungen, FR und SV erfüllt |
| (4, 4, 9, 0, 3) | 1 | 0 | 3 | 1 | Schlupf-1-Werkzeuge | dim S ≤ 1 wie dim S = 2; q=4: Nullverlust, FR-konstant |
| (4, 4, 9, 1, 1) | 1 | 2 | 3 | 1 | neu: Schlupf 1 | dim S ≤ 1: offen; q=4: VZ ohne Widerspruch (g=0, 2 dim J₀=2, 4s<=m) |
| (4, 4, 9, 1, 2) | 1 | 1 | 3 | 1 | Schlupf-1-Werkzeuge | dim S ≤ 1 wie dim S = 2; q=4: VZ, B_z ⊆ J₀, FR-konstant |
| (4, 5, 10, 1, 1) | 1 | 2 | 2 | 1 | neu: Schlupf 1 | dim S ≤ 1: offen; q=4: VZ ohne Widerspruch (g=1, 2 dim J₀=2, 4s<=m) |
| (4, 5, 10, 1, 2) | 1 | 1 | 2 | 1 | Schlupf-1-Werkzeuge | dim S ≤ 1 wie dim S = 2; q=4: VZ, B_z ⊆ J₀, FR-konstant |
| (4, 6, 11, 1, 1) | 1 | 2 | 1 | 1 | Schlupf-1-Werkzeuge | dim S ≤ 1 wie dim S = 2; q=4: VZ, G_z = S_Z⊗J₀, R_z konstant, FR/SV |
| (4, 6, 11, 1, 2) | 1 | 1 | 1 | 1 | Schlupf-1-Werkzeuge | dim S ≤ 1 wie dim S = 2; q=4: VZ, B_z ⊆ J₀, FR-konstant |
| (4, 6, 11, 2, 0) | 1 | 3 | 1 | 1 | Schlupf-1-Werkzeuge | dim S ≤ 1 wie dim S = 2; q=4: VZ, G_z = S_Z⊗J₀, R_z konstant, FR/SV |
| (4, 6, 11, 2, 1) | 1 | 2 | 1 | 1 | Schlupf-1-Werkzeuge | dim S ≤ 1 wie dim S = 2; q=4: VZ, G_z = S_Z⊗J₀, R_z konstant, FR/SV |
| (5, 5, 10, 0, 2) | 1 | 0 | 5 | 1 | neu: Schlupf 1 | dim S ≤ 1: Dreierscheibenkern = D(v), 4s > m; q=4: Trägerbilanz nicht scharf (⌈g/2⌉=1, Schranke 3, d=1, J0=1); q=5: Nullverlust, FR-konstant |
| (5, 6, 11, 0, 2) | 1 | 0 | 4 | 1 | neu: Schlupf 1 | dim S ≤ 1: Dreierscheibenkern = D(v), 4s > m; q=4: Trägerbilanz nicht scharf (⌈g/2⌉=1, Schranke 3, d=1, J0=1); q=5: Nullverlust, FR-konstant |
| (5, 7, 12, 0, 2) | 1 | 0 | 3 | 1 | neu: Schlupf 1 | dim S ≤ 1: Dreierscheibenkern = D(v), 4s > m; q=4: Trägerbilanz nicht scharf (⌈g/2⌉=2, Schranke 3, d=1, J0=1); q=5: Nullverlust, FR-konstant |
| (5, 7, 12, 1, 0) | 1 | 2 | 3 | 1 | neu: Schlupf 1 | dim S ≤ 1: offen; q=4: 4s ≤ m, FR-konstant greift nicht; q=5: VZ ohne Widerspruch (g=2, 2 dim J₀=6, 4s<=m) |
| (5, 7, 12, 1, 1) | 1 | 1 | 3 | 1 | neu: Schlupf 1 | dim S ≤ 1: offen; q=4: 4s ≤ m, FR-konstant greift nicht; q=5: VZ ohne Widerspruch (g=2, 2 dim J₀=6, 4s<=m) |
| (5, 8, 13, 0, 2) | 1 | 0 | 2 | 1 | neu: Schlupf 1 | dim S ≤ 1: Dreierscheibenkern = D(v), 4s > m; q=4: Trägerbilanz nicht scharf (⌈g/2⌉=2, Schranke 3, d=1, J0=1); q=5: Nullverlust, FR-konstant |
| (5, 8, 13, 1, 0) | 1 | 2 | 2 | 1 | neu: Schlupf 1 | dim S ≤ 1: offen; q=4: 4s ≤ m, FR-konstant greift nicht; q=5: VZ ohne Widerspruch (g=3, 2 dim J₀=6, 4s<=m) |
| (5, 8, 13, 1, 1) | 1 | 1 | 2 | 1 | neu: Schlupf 1 | dim S ≤ 1: offen; q=4: 4s ≤ m, FR-konstant greift nicht; q=5: VZ ohne Widerspruch (g=3, 2 dim J₀=6, 4s<=m) |
| (5, 9, 14, 1, 0) | 1 | 2 | 1 | 0,1 | neu: Schlupf 1 | Zustand Δ = 0 übersteht FR und SV |
| (5, 9, 14, 1, 1) | 1 | 1 | 1 | 0,1 | neu: Schlupf 1 | Zustand Δ = 0 übersteht FR und SV |
| (5, 9, 14, 2, 0) | 1 | 2 | 1 | 1 | neu: Schlupf 1 | dim S ≤ 1: offen; q=4: 4s ≤ m, FR-konstant greift nicht; q=5: VZ ohne Widerspruch (g=4, 2 dim J₀=6, 4s<=m) |
| (5, 9, 14, 2, 1) | 1 | 1 | 1 | 1 | neu: Schlupf 1 | dim S ≤ 1: offen; q=4: 4s ≤ m, FR-konstant greift nicht; q=5: VZ ohne Widerspruch (g=4, 2 dim J₀=6, 4s<=m) |
| (6, 8, 13, 0, 1) | 1 | 0 | 5 | 0,1 | neu: Schlupf 1 | Zustand Δ = 0 übersteht FR und SV |
| (6, 9, 14, 0, 1) | 1 | 0 | 4 | 0,1 | neu: Schlupf 1 | Zustand Δ = 0 übersteht FR und SV |
| (3, 3, 7, 1, 2) | 2 | 2 | 2 | 2 | Kette + K7 | R3 scharf d_pair=0, c=1, κ=2, Kette [8, 6, 4, 2]: K7 auf E1 (Dim. 6) mit E3∩B (Dim. 1) |
| (3, 4, 8, 1, 2) | 2 | 2 | 1 | 2 | Kette + K7 | R3 scharf d_pair=1, c=1, κ=1, n=6: KQ: dim E₂ ≥ 5, W2: ≤ 4 |
| (3, 4, 8, 1, 3) | 2 | 1 | 1 | 2 | SL (Gerade/Ebene) | c'=1: Gerade: R3 scharf d_pair=1, c=1, κ=1, n=6: KQ: dim E₂ ≥ 5, W2: ≤ 4; c'=2: Ebene: Koszul-Kern 0, P5 |
| (3, 5, 9, 1, 2) | 2 | 2 | 0 | 2 | κ = 0 + P5 | G(D) ⊆ U_C, P5 |
| (3, 5, 9, 1, 3) | 2 | 1 | 0 | 2 | SL (Gerade/Ebene) | c'=1: Gerade: κ = 0, P5; c'=2: Ebene: Koszul-Kern 0, P5 |
| (3, 5, 9, 2, 0) | 2 | 4 | 0 | 2 | Bildebene δ = 2 | Bildebene, c = 2, E₁ invariant, Dim. 8 mit codim-2 cut: SN |
| (3, 5, 9, 2, 1) | 2 | 3 | 0 | 2 | Bildebene δ = 2 | Bildebene, c = 2, E₁ invariant, Dim. 8 mit codim-2 cut: SN |
| (3, 6, 10, 2, 2) | 2 | 2 | -1 | 2 | neu: δ = 2, j = 2 | Bildebene braucht j ≥ 3 |
| (3, 7, 11, 2, 2) | 2 | 2 | -2 | 2 | neu: δ = 2, j = 2 | Bildebene braucht j ≥ 3 |
| (4, 5, 9, 0, 3) | 2 | 0 | 3 | 1,2 | neu: Δ ≤ 1 bei υ = 2 | Δ ∈ [1, 2] |
| (4, 6, 10, 1, 1) | 2 | 2 | 2 | 1,2 | neu: Δ ≤ 1 bei υ = 2 | Δ ∈ [1, 2] |
| (4, 7, 11, 1, 1) | 2 | 2 | 1 | 2 | Kette + K7 | R3 scharf d_pair=2, c=1, κ=1, n=5: KQ: dim E₂ ≥ 4, W2: ≤ 3 |
| (4, 7, 11, 1, 2) | 2 | 1 | 1 | 2 | SL (Gerade/Ebene) | c'=1: Gerade: R3 scharf d_pair=2, c=1, κ=1, n=5: KQ: dim E₂ ≥ 4, W2: ≤ 3; c'=2: Ebene: Koszul-Kern 0, P5 |
| (4, 8, 12, 1, 1) | 2 | 2 | 0 | 2 | neu: κ = 0 bei s ≤ 1 | κ = 0, aber s ≤ 1: P5 fehlt |
| (4, 8, 12, 1, 2) | 2 | 1 | 0 | 2 | SL (Gerade/Ebene) | c'=1: Gerade: κ = 0, P5; c'=2: Ebene: Koszul-Kern 0, P5 |
| (4, 8, 12, 2, 0) | 2 | 3 | 0 | 2 | Bildebene δ = 2 | Bildebene, c = 2, E₁ invariant, Dim. 7 mit codim-2 cut: SN |
| (4, 8, 12, 2, 1) | 2 | 2 | 0 | 2 | neu: δ = 2, j = 2 | Bildebene braucht j ≥ 3 |
| (4, 9, 13, 2, 1) | 2 | 2 | -1 | 2 | neu: δ = 2, j = 2 | Bildebene braucht j ≥ 3 |
| (5, 8, 12, 0, 2) | 2 | 0 | 3 | 1,2 | neu: Δ ≤ 1 bei υ = 2 | Δ ∈ [1, 2] |
| (5, 9, 13, 0, 2) | 2 | 0 | 2 | 1,2 | neu: Δ ≤ 1 bei υ = 2 | Δ ∈ [1, 2] |
| (5, 9, 13, 1, 0) | 2 | 2 | 2 | 0,1,2 | neu: Δ ≤ 1 bei υ = 2 | Δ ∈ [0, 1, 2] |
| (5, 9, 13, 1, 1) | 2 | 1 | 2 | 0,1,2 | neu: Δ ≤ 1 bei υ = 2 | Δ ∈ [0, 1, 2] |
| (4, 8, 11, 1, 1) | 3 | 2 | 1 | 2,3 | neu: Δ ≥ 3 | Δ ≥ 3 möglich (upsilon=3), kein Test |
| (4, 9, 12, 1, 1) | 3 | 2 | 0 | 2,3 | neu: Δ ≥ 3 | Δ ≥ 3 möglich (upsilon=3), kein Test |

#### m = 8

| (ρ,l,h,δ,s) | υ | j | κ | Δ | Typ | Begründung (Programmausgabe) |
|---|---:|---:|---:|---|---|---|
| (6, 7, 13, 0, 2) | 0 | 0 | 5 | 0 | neu: konstanter Zustand | Δ = 0 erzwungen, FR und SV erfüllt |
| (6, 8, 14, 0, 2) | 0 | 0 | 4 | 0 | neu: konstanter Zustand | Δ = 0 erzwungen, FR und SV erfüllt |
| (6, 9, 15, 0, 2) | 0 | 0 | 3 | 0 | neu: konstanter Zustand | Δ = 0 erzwungen, FR und SV erfüllt |
| (6, 9, 15, 1, 0) | 0 | 2 | 3 | 0 | neu: konstanter Zustand | Δ = 0 erzwungen, FR und SV erfüllt |
| (6, 9, 15, 1, 1) | 0 | 1 | 3 | 0 | neu: konstanter Zustand | Δ = 0 erzwungen, FR und SV erfüllt |
| (6, 10, 16, 0, 2) | 0 | 0 | 2 | 0 | neu: konstanter Zustand | Δ = 0 erzwungen, FR und SV erfüllt |
| (6, 10, 16, 1, 0) | 0 | 2 | 2 | 0 | neu: konstanter Zustand | Δ = 0 erzwungen, FR und SV erfüllt |
| (6, 10, 16, 1, 1) | 0 | 1 | 2 | 0 | neu: konstanter Zustand | Δ = 0 erzwungen, FR und SV erfüllt |
| (7, 9, 15, 0, 1) | 0 | 0 | 6 | 0 | neu: konstanter Zustand | Δ = 0 erzwungen, FR und SV erfüllt |
| (7, 10, 16, 0, 1) | 0 | 0 | 5 | 0 | neu: konstanter Zustand | Δ = 0 erzwungen, FR und SV erfüllt |
| (4, 4, 9, 1, 2) | 1 | 2 | 3 | 1 | Schlupf-1-Werkzeuge | dim S ≤ 1 wie dim S = 2; q=4: VZ, G_z = S_Z⊗J₀, R_z konstant, FR/SV |
| (4, 4, 9, 1, 3) | 1 | 1 | 3 | 1 | Schlupf-1-Werkzeuge | dim S ≤ 1 wie dim S = 2; q=4: VZ, B_z ⊆ J₀, FR-konstant |
| (5, 5, 10, 0, 3) | 1 | 0 | 5 | 1 | neu: Schlupf 1 | dim S ≤ 1: RH auf Dreierscheibe, 3s > m; q=4: Trägerbilanz nicht scharf (⌈g/2⌉=1, Schranke 2, d=1, J0=0); q=5: Nullverlust, FR-konstant |
| (5, 6, 11, 0, 3) | 1 | 0 | 4 | 1 | neu: Schlupf 1 | dim S ≤ 1: RH auf Dreierscheibe, 3s > m; q=4: Trägerbilanz nicht scharf (⌈g/2⌉=1, Schranke 2, d=1, J0=0); q=5: Nullverlust, FR-konstant |
| (5, 7, 12, 0, 3) | 1 | 0 | 3 | 1 | Schlupf-1-Werkzeuge | dim S ≤ 1: RH auf Dreierscheibe, 3s > m; q=4: RP / EXT (Dim. S = 2); q=5: Nullverlust, FR-konstant |
| (5, 7, 12, 1, 1) | 1 | 2 | 3 | 1 | neu: Schlupf 1 | dim S ≤ 1: offen; q=4: 4s ≤ m, FR-konstant greift nicht; q=5: VZ ohne Widerspruch (g=2, 2 dim J₀=4, 4s<=m) |
| (5, 7, 12, 1, 2) | 1 | 1 | 3 | 1 | neu: Schlupf 1 | dim S ≤ 1: offen; q=4: 4s ≤ m, FR-konstant greift nicht; q=5: VZ ohne Widerspruch (g=2, 2 dim J₀=4, 4s<=m) |
| (5, 8, 13, 1, 1) | 1 | 2 | 2 | 1 | neu: Schlupf 1 | dim S ≤ 1: offen; q=4: 4s ≤ m, FR-konstant greift nicht; q=5: VZ ohne Widerspruch (g=3, 2 dim J₀=4, 4s<=m) |
| (5, 8, 13, 1, 2) | 1 | 1 | 2 | 1 | neu: Schlupf 1 | dim S ≤ 1: offen; q=4: 4s ≤ m, FR-konstant greift nicht; q=5: VZ ohne Widerspruch (g=3, 2 dim J₀=4, 4s<=m) |
| (5, 9, 14, 1, 1) | 1 | 2 | 1 | 1 | Schlupf-1-Werkzeuge | dim S ≤ 1 wie dim S = 2; q=5: VZ, G_z = S_Z⊗J₀, R_z konstant, FR/SV |
| (5, 9, 14, 1, 2) | 1 | 1 | 1 | 1 | Schlupf-1-Werkzeuge | dim S ≤ 1 wie dim S = 2; q=5: VZ, G_z = S_Z⊗J₀, R_z konstant, FR/SV |
| (5, 9, 14, 2, 0) | 1 | 3 | 1 | 1 | Schlupf-1-Werkzeuge | dim S ≤ 1 wie dim S = 2; q=5: VZ, G_z = S_Z⊗J₀, R_z konstant, FR/SV |
| (5, 9, 14, 2, 1) | 1 | 2 | 1 | 1 | Schlupf-1-Werkzeuge | dim S ≤ 1 wie dim S = 2; q=5: VZ, G_z = S_Z⊗J₀, R_z konstant, FR/SV |
| (6, 8, 13, 0, 2) | 1 | 0 | 5 | 0,1 | neu: Schlupf 1 | Zustand Δ = 0 übersteht FR und SV |
| (6, 9, 14, 0, 2) | 1 | 0 | 4 | 0,1 | neu: Schlupf 1 | Zustand Δ = 0 übersteht FR und SV |
| (6, 10, 15, 0, 2) | 1 | 0 | 3 | 0,1 | neu: Schlupf 1 | Zustand Δ = 0 übersteht FR und SV |
| (6, 10, 15, 1, 0) | 1 | 2 | 3 | 0,1 | neu: Schlupf 1 | Zustand Δ = 0 übersteht FR und SV |
| (6, 10, 15, 1, 1) | 1 | 1 | 3 | 0,1 | neu: Schlupf 1 | Zustand Δ = 0 übersteht FR und SV |
| (3, 3, 7, 1, 3) | 2 | 2 | 2 | 2 | Kette + K7 | R3 scharf d_pair=0, c=1, κ=2, Kette [9, 7, 5, 3]: K7 + Koordinate auf E1 (Dim. 7) mit E3∩B (Dim. 2) |
| (3, 4, 8, 1, 3) | 2 | 2 | 1 | 2 | Kette + K7 | R3 scharf d_pair=1, c=1, κ=1, n=7: KQ: dim E₂ ≥ 6, W2: ≤ 5 |
| (3, 4, 8, 1, 4) | 2 | 1 | 1 | 2 | SL (Gerade/Ebene) | c'=1: Gerade: R3 scharf d_pair=1, c=1, κ=1, n=7: KQ: dim E₂ ≥ 6, W2: ≤ 5; c'=2: Ebene: Koszul-Kern 0, P5 |
| (3, 5, 9, 1, 3) | 2 | 2 | 0 | 2 | κ = 0 + P5 | G(D) ⊆ U_C, P5 |
| (3, 5, 9, 2, 1) | 2 | 4 | 0 | 2 | Bildebene δ = 2 | Bildebene, c = 2, E₁ invariant, Dim. 9 mit codim-2 cut: SN |
| (3, 5, 9, 2, 2) | 2 | 3 | 0 | 2 | Bildebene δ = 2 | Bildebene, c = 2, E₁ invariant, Dim. 9 mit codim-2 cut: SN |
| (3, 6, 10, 2, 3) | 2 | 2 | -1 | 2 | neu: δ = 2, j = 2 | Bildebene braucht j ≥ 3 |
| (3, 7, 11, 2, 3) | 2 | 2 | -2 | 2 | neu: δ = 2, j = 2 | Bildebene braucht j ≥ 3 |
| (4, 6, 10, 1, 2) | 2 | 2 | 2 | 2 | Kette + K7 | R3 scharf d_pair=1, c=1, κ=2, Kette [9, 6, 4, 2]: K7 auf E1 (Dim. 6) mit E3∩B (Dim. 1) |
| (4, 7, 11, 1, 2) | 2 | 2 | 1 | 2 | Kette + K7 | R3 scharf d_pair=2, c=1, κ=1, n=6: KQ: dim E₂ ≥ 5, W2: ≤ 4 |
| (4, 7, 11, 1, 3) | 2 | 1 | 1 | 2 | SL (Gerade/Ebene) | c'=1: Gerade: R3 scharf d_pair=2, c=1, κ=1, n=6: KQ: dim E₂ ≥ 5, W2: ≤ 4; c'=2: Ebene: Koszul-Kern 0, P5 |
| (4, 8, 12, 1, 2) | 2 | 2 | 0 | 2 | κ = 0 + P5 | G(D) ⊆ U_C, P5 |
| (4, 8, 12, 1, 3) | 2 | 1 | 0 | 2 | SL (Gerade/Ebene) | c'=1: Gerade: κ = 0, P5; c'=2: Ebene: Koszul-Kern 0, P5 |
| (4, 8, 12, 2, 0) | 2 | 4 | 0 | 2 | Bildebene δ = 2 | Bildebene, c = 2, E₁ invariant, Dim. 8 mit codim-2 cut: SN |
| (4, 8, 12, 2, 1) | 2 | 3 | 0 | 2 | Bildebene δ = 2 | Bildebene, c = 2, E₁ invariant, Dim. 8 mit codim-2 cut: SN |
| (4, 9, 13, 2, 2) | 2 | 2 | -1 | 2 | neu: δ = 2, j = 2 | Bildebene braucht j ≥ 3 |
| (4, 10, 14, 2, 2) | 2 | 2 | -2 | 2 | neu: δ = 2, j = 2 | Bildebene braucht j ≥ 3 |
| (5, 8, 12, 0, 3) | 2 | 0 | 3 | 1,2 | neu: Δ ≤ 1 bei υ = 2 | Δ ∈ [1, 2] |
| (5, 9, 13, 1, 1) | 2 | 2 | 2 | 1,2 | neu: Δ ≤ 1 bei υ = 2 | Δ ∈ [1, 2] |
| (5, 10, 14, 1, 1) | 2 | 2 | 1 | 2 | Kette + K7 | R3 scharf d_pair=3, c=1, κ=1, n=5: KQ: dim E₂ ≥ 4, W2: ≤ 3 |
| (5, 10, 14, 1, 2) | 2 | 1 | 1 | 2 | SL (Gerade/Ebene) | c'=1: Gerade: R3 scharf d_pair=3, c=1, κ=1, n=5: KQ: dim E₂ ≥ 4, W2: ≤ 3; c'=2: Ebene: Koszul-Kern 0, P5 |

#### m = 9

| (ρ,l,h,δ,s) | υ | j | κ | Δ | Typ | Begründung (Programmausgabe) |
|---|---:|---:|---:|---|---|---|
| (7, 9, 15, 0, 2) | 0 | 0 | 6 | 0 | neu: konstanter Zustand | Δ = 0 erzwungen, FR und SV erfüllt |
| (7, 10, 16, 0, 2) | 0 | 0 | 5 | 0 | neu: konstanter Zustand | Δ = 0 erzwungen, FR und SV erfüllt |
| (7, 11, 17, 0, 2) | 0 | 0 | 4 | 0 | neu: konstanter Zustand | Δ = 0 erzwungen, FR und SV erfüllt |
| (7, 11, 17, 1, 0) | 0 | 2 | 4 | 0 | neu: konstanter Zustand | Δ = 0 erzwungen, FR und SV erfüllt |
| (7, 11, 17, 1, 1) | 0 | 1 | 4 | 0 | neu: konstanter Zustand | Δ = 0 erzwungen, FR und SV erfüllt |
| (5, 5, 10, 0, 4) | 1 | 0 | 5 | 1 | Schlupf-1-Werkzeuge | dim S ≤ 1 wie dim S = 2; q=5: Nullverlust, FR-konstant |
| (5, 6, 11, 0, 4) | 1 | 0 | 4 | 1 | Schlupf-1-Werkzeuge | dim S ≤ 1 wie dim S = 2; q=5: Nullverlust, FR-konstant |
| (5, 7, 12, 1, 2) | 1 | 2 | 3 | 1 | Schlupf-1-Werkzeuge | dim S ≤ 1 wie dim S = 2; q=5: VZ, G_z = S_Z⊗J₀, R_z konstant, FR/SV |
| (5, 7, 12, 1, 3) | 1 | 1 | 3 | 1 | Schlupf-1-Werkzeuge | dim S ≤ 1 wie dim S = 2; q=5: VZ, B_z ⊆ J₀, FR-konstant |
| (6, 8, 13, 0, 3) | 1 | 0 | 5 | 1 | neu: Schlupf 1 | dim S ≤ 1: Dreierscheibenkern = D(v), 4s > m; q=5: Trägerbilanz nicht scharf (⌈g/2⌉=2, Schranke 3, d=1, J0=1); q=6: Nullverlust, FR-konstant |
| (6, 9, 14, 0, 3) | 1 | 0 | 4 | 1 | neu: Schlupf 1 | dim S ≤ 1: Dreierscheibenkern = D(v), 4s > m; q=5: Trägerbilanz nicht scharf (⌈g/2⌉=2, Schranke 3, d=1, J0=1); q=6: Nullverlust, FR-konstant |
| (6, 10, 15, 0, 3) | 1 | 0 | 3 | 1 | Schlupf-1-Werkzeuge | dim S ≤ 1: Dreierscheibenkern = D(v), 4s > m; q=5: RP / EXT (Dim. S = 2); q=6: Nullverlust, FR-konstant |
| (6, 10, 15, 1, 1) | 1 | 2 | 3 | 1 | neu: Schlupf 1 | dim S ≤ 1: offen; q=5: 4s ≤ m, FR-konstant greift nicht; q=6: VZ ohne Widerspruch (g=4, 2 dim J₀=6, 4s<=m) |
| (6, 10, 15, 1, 2) | 1 | 1 | 3 | 1 | neu: Schlupf 1 | dim S ≤ 1: offen; q=5: 4s ≤ m, FR-konstant greift nicht; q=6: VZ ohne Widerspruch (g=4, 2 dim J₀=6, 4s<=m) |
| (6, 11, 16, 1, 1) | 1 | 2 | 2 | 1 | neu: Schlupf 1 | dim S ≤ 1: offen; q=5: 4s ≤ m, FR-konstant greift nicht; q=6: VZ ohne Widerspruch (g=5, 2 dim J₀=6, 4s<=m) |
| (6, 11, 16, 1, 2) | 1 | 1 | 2 | 1 | neu: Schlupf 1 | dim S ≤ 1: offen; q=5: 4s ≤ m, FR-konstant greift nicht; q=6: VZ ohne Widerspruch (g=5, 2 dim J₀=6, 4s<=m) |
| (7, 11, 16, 0, 2) | 1 | 0 | 5 | 0,1 | neu: Schlupf 1 | Zustand Δ = 0 übersteht FR und SV |
| (3, 3, 7, 1, 4) | 2 | 2 | 2 | 2 | Kette + K7 | R3 scharf d_pair=0, c=1, κ=2, Kette [10, 8, 6, 4, 2]: K7 auf E2 (Dim. 6) mit E4∩B (Dim. 1) |
| (3, 4, 8, 1, 4) | 2 | 2 | 1 | 2 | Kette + K7 | R3 scharf d_pair=1, c=1, κ=1, n=8: KQ: dim E₂ ≥ 7, W2: ≤ 6 |
| (3, 5, 9, 1, 4) | 2 | 2 | 0 | 2 | κ = 0 + P5 | G(D) ⊆ U_C, P5 |
| (3, 5, 9, 2, 2) | 2 | 4 | 0 | 2 | Bildebene δ = 2 | Bildebene, c = 2, E₁ invariant, Dim. 10 mit codim-2 cut: SN |
| (3, 5, 9, 2, 3) | 2 | 3 | 0 | 2 | Bildebene δ = 2 | Bildebene, c = 2, E₁ invariant, Dim. 10 mit codim-2 cut: SN |
| (4, 6, 10, 1, 3) | 2 | 2 | 2 | 2 | Kette + K7 | R3 scharf d_pair=1, c=1, κ=2, Kette [10, 7, 5, 3]: K7 + Koordinate auf E1 (Dim. 7) mit E3∩B (Dim. 2) |
| (4, 7, 11, 1, 3) | 2 | 2 | 1 | 2 | Kette + K7 | R3 scharf d_pair=2, c=1, κ=1, n=7: KQ: dim E₂ ≥ 6, W2: ≤ 5 |
| (4, 7, 11, 1, 4) | 2 | 1 | 1 | 2 | SL (Gerade/Ebene) | c'=1: Gerade: R3 scharf d_pair=2, c=1, κ=1, n=7: KQ: dim E₂ ≥ 6, W2: ≤ 5; c'=2: Ebene: Koszul-Kern 0, P5 |
| (4, 8, 12, 1, 3) | 2 | 2 | 0 | 2 | κ = 0 + P5 | G(D) ⊆ U_C, P5 |
| (4, 8, 12, 2, 1) | 2 | 4 | 0 | 2 | Bildebene δ = 2 | Bildebene, c = 2, E₁ invariant, Dim. 9 mit codim-2 cut: SN |
| (4, 8, 12, 2, 2) | 2 | 3 | 0 | 2 | Bildebene δ = 2 | Bildebene, c = 2, E₁ invariant, Dim. 9 mit codim-2 cut: SN |
| (4, 9, 13, 2, 3) | 2 | 2 | -1 | 2 | neu: δ = 2, j = 2 | Bildebene braucht j ≥ 3 |
| (4, 10, 14, 2, 3) | 2 | 2 | -2 | 2 | neu: δ = 2, j = 2 | Bildebene braucht j ≥ 3 |
| (5, 9, 13, 1, 2) | 2 | 2 | 2 | 2 | Kette + K7 | R3 scharf d_pair=2, c=1, κ=2, Kette [10, 6, 4, 2]: K7 auf E1 (Dim. 6) mit E3∩B (Dim. 1) |
| (5, 10, 14, 1, 2) | 2 | 2 | 1 | 2 | Kette + K7 | R3 scharf d_pair=3, c=1, κ=1, n=6: KQ: dim E₂ ≥ 5, W2: ≤ 4 |
| (5, 10, 14, 1, 3) | 2 | 1 | 1 | 2 | SL (Gerade/Ebene) | c'=1: Gerade: R3 scharf d_pair=3, c=1, κ=1, n=6: KQ: dim E₂ ≥ 5, W2: ≤ 4; c'=2: Ebene: Koszul-Kern 0, P5 |
| (5, 11, 15, 1, 2) | 2 | 2 | 0 | 2 | κ = 0 + P5 | G(D) ⊆ U_C, P5 |
| (5, 11, 15, 1, 3) | 2 | 1 | 0 | 2 | SL (Gerade/Ebene) | c'=1: Gerade: κ = 0, P5; c'=2: Ebene: Koszul-Kern 0, P5 |
| (5, 11, 15, 2, 0) | 2 | 4 | 0 | 2 | Bildebene δ = 2 | Bildebene, c = 2, E₁ invariant, Dim. 8 mit codim-2 cut: SN |
| (5, 11, 15, 2, 1) | 2 | 3 | 0 | 2 | Bildebene δ = 2 | Bildebene, c = 2, E₁ invariant, Dim. 8 mit codim-2 cut: SN |
| (6, 11, 15, 0, 3) | 2 | 0 | 3 | 1,2 | neu: Δ ≤ 1 bei υ = 2 | Δ ∈ [1, 2] |

## 3. Abgleich mit der groben Sichtung

### 3.1 Was zusätzlich fällt

| m | G5 (ρ ≥ 3) | κ < 0 (δ = 1, j = 2) | Bildebenenrang (δ = 2, j ≥ 3, l − ρ > 2ρ − 4) |
|---|---|---|---|
| 6 | (2,2,6,1,2), (2,2,6,1,3), (2,2,6,2,0), (2,2,6,2,1), (2,3,7,2,1), (2,3,7,2,2), (2,4,8,2,2) | (3,6,10,1,1), (3,7,10,1,1), (3,7,11,1,1), (4,8,13,1,0) | (3,6,10,2,0) |
| 7 | (2,2,6,1,3), (2,2,6,2,1), (2,2,6,2,2), (2,3,7,2,2), (2,3,7,2,3), (2,4,8,2,3) | (4,9,13,1,1) | (3,6,10,2,1), (4,9,13,2,0) |
| 8 | (2,2,6,1,4), (2,2,6,2,2), (2,2,6,2,3) | – | (3,6,10,2,2), (4,9,13,2,1) |
| 9 | – | – | (4,9,13,2,2) |

Ohne G5 blieben 72, 61, 52 und 38 Profile.

### 3.2 Was T6 an Zuständen streicht

T6 streicht bei υ = 1 und υ = 2 den Zustand Δ = 0 überall dort, wo FR oder SV verletzt ist. Ein ganzes Profil fällt dadurch nicht, das hatte schon die grobe Sichtung erfasst. Für die Zuordnung zählt es aber: Erst ohne Δ = 0 greifen die Schlupf-1-Werkzeuge.

## 4. Aufteilung in ChatGPT-Aufträge (Aufgabe 3)

### 4.1 m = 8 (49 Profile)

| Auftrag | Werkzeugtyp | Profile | Zahl |
|---|---|---|---:|
| A8-1 | konstanter Zustand: Δ = 0 besteht FR und SV. Gebraucht wird ein neuer Schluss für konstantes R_z bei 4s ≤ m. Dazu die Schlupf-1-Profile, deren Δ = 0-Zustand überlebt; deren Δ = 1-Zweig gehört in A8-2. | υ = 0: (6,7,13,0,2), (6,8,14,0,2), (6,9,15,0,2), (6,9,15,1,0), (6,9,15,1,1), (6,10,16,0,2), (6,10,16,1,0), (6,10,16,1,1), (7,9,15,0,1), (7,10,16,0,1); υ = 1: (6,8,13,0,2), (6,9,14,0,2), (6,10,15,0,2), (6,10,15,1,0), (6,10,15,1,1) | 15 |
| A8-2 | Schlupf 1, Zweig Δ = 1: 7 Profile mit passendem Muster (m-Fassung ausschreiben), 4 mit „VZ ohne Widerspruch, 4s ≤ m“, 2 mit nicht scharfer Trägerbilanz | Muster: (4,4,9,1,2), (4,4,9,1,3), (5,7,12,0,3), (5,9,14,1,1), (5,9,14,1,2), (5,9,14,2,0), (5,9,14,2,1); neu: (5,7,12,1,1), (5,7,12,1,2), (5,8,13,1,1), (5,8,13,1,2), (5,5,10,0,3), (5,6,11,0,3) | 13 |
| A8-3 | Schlupf 2, δ = 1: Kette + K7, κ = 0 + P5, SL. Dazu (5,9,13,1,1) mit Zuständen Δ = 1, 2: Bei Δ = 2 endet die Kette [9, 5, 3] ohne K7; Δ = 1 ginge mit den Schlupf-1-Werkzeugen, falls sie bei η = 1 gelten. | Kette: (3,3,7,1,3), (3,4,8,1,3), (4,6,10,1,2), (4,7,11,1,2), (5,10,14,1,1); κ = 0: (3,5,9,1,3), (4,8,12,1,2); SL: (3,4,8,1,4), (4,7,11,1,3), (4,8,12,1,3), (5,10,14,1,2); neu: (5,9,13,1,1) | 12 |
| A8-4 | Schlupf 2, δ = 2 (und ein δ = 0): Bildebene mit ρ = 3, 4; neu bei j = 2; dazu (5,8,12,0,3) mit Zuständen Δ = 1, 2 | Bildebene: (3,5,9,2,1), (3,5,9,2,2), (4,8,12,2,0), (4,8,12,2,1); neu (j = 2): (3,6,10,2,3), (3,7,11,2,3), (4,9,13,2,2), (4,10,14,2,2); neu (δ = 0): (5,8,12,0,3) | 9 |

### 4.2 m = 9 (38 Profile)

| Auftrag | Werkzeugtyp | Profile | Zahl |
|---|---|---|---:|
| A9-1 | konstanter Zustand | υ = 0: (7,9,15,0,2), (7,10,16,0,2), (7,11,17,0,2), (7,11,17,1,0), (7,11,17,1,1); υ = 1 mit Δ = 0: (7,11,16,0,2) | 6 |
| A9-2 | Schlupf 1, Zweig Δ = 1 | Muster: (5,5,10,0,4), (5,6,11,0,4), (5,7,12,1,2), (5,7,12,1,3), (6,10,15,0,3); neu (VZ, 4s ≤ m): (6,10,15,1,1), (6,10,15,1,2), (6,11,16,1,1), (6,11,16,1,2); neu (Trägerbilanz): (6,8,13,0,3), (6,9,14,0,3) | 11 |
| A9-3 | Schlupf 2, δ = 1 | Kette: (3,3,7,1,4), (3,4,8,1,4), (4,6,10,1,3), (4,7,11,1,3), (5,9,13,1,2), (5,10,14,1,2); κ = 0: (3,5,9,1,4), (4,8,12,1,3), (5,11,15,1,2); SL: (4,7,11,1,4), (5,10,14,1,3), (5,11,15,1,3) | 12 |
| A9-4 | Schlupf 2, δ = 2 (und ein δ = 0) | Bildebene: (3,5,9,2,2), (3,5,9,2,3), (4,8,12,2,1), (4,8,12,2,2), (5,11,15,2,0), (5,11,15,2,1); neu (j = 2): (4,9,13,2,3), (4,10,14,2,3); neu (δ = 0, Δ = 1, 2): (6,11,15,0,3) | 9 |

A9-3 enthält nur Profile mit passendem Muster. Er wäre ein reiner Übertragungsauftrag und der leichteste der acht. Randfälle, die in 4211–4214 nicht vorkamen, sind d_pair = 0 (bei ρ = l = 3) und ρ = 3, 4 bei der Bildebene (Rangblock 1 bzw. 2). Das sollte der Auftrag ausdrücklich prüfen lassen.

### 4.3 m = 6 und m = 7: was bei Schlupf 3 und 4 fehlt

| m | Profil | υ | Zustände Δ | j | κ |
|---|---|---:|---|---:|---:|
| 6 | (3,5,8,1,1) | 3 | 2, 3 | 2 | 1 |
| 6 | (3,6,9,1,1) | 3 | 2, 3 | 2 | 0 |
| 6 | (3,7,10,2,1) | 3 | 2, 3 | 2 | – |
| 6 | (4,8,11,1,0) | 3 | 1, 2, 3 | 2 | 1 |
| 6 | (4,8,11,1,1) | 3 | 1, 2, 3 | 1 | 1 |
| 6 | (3,7,9,1,1) | 4 | 2, 3, 4 | 2 | 0 |
| 7 | (4,8,11,1,1) | 3 | 2, 3 | 2 | 1 |
| 7 | (4,9,12,1,1) | 3 | 2, 3 | 2 | 0 |

**hergeleitet.** Alle acht haben s ≤ 1. Es fehlt Folgendes:

1. **Ein Ersatz für Lemma 2 bei Δ ≥ 3.** Gebraucht wird eine konstante Zweierscheibe mit beschränktem ε oder eine andere Hüllenschranke. Nach (BLOCK) ist Σ(dim A_I − 1) ≤ γ ≤ Δ. Die Wahlbedingungen an Z ⊂ k⁴ sind dann bis zu drei bzw. vier Treff- oder Enthaltenseinsbedingungen. Zwei sind immer erfüllbar, drei nicht immer. Ein erster Schritt wäre eine Klassifikation der Blockstruktur bei Δ = 3, ähnlich der alten G16-Klassifikation bei Δ ≤ 1.
2. **Ein Schluss ohne Sättigung.** In den Zuständen Δ ≤ 2 ist η₁ + η₂ ≥ 1, also gilt SAT nicht. Ohne SAT gilt DM nicht in der benutzten Form, und c = 1 ist nicht erzwungen. Gebraucht wird eine Kette, die einen Budgetdefekt verträgt, oder ein direkter Ausschluss über η₁ bzw. η₂.
3. **Ein Ersatz für (P5) bei s ≤ 1.** Bei κ = 0 liegt G(D) in U_C, aber dim U_C = 3 ≥ p_* (p_* = 3 bei s = 1). Der Widerspruch fehlt. Das betrifft auch Schlupf 2: (3,5,9,1,1) bei m = 6 und (4,8,12,1,1) bei m = 7.

Bei m = 6 und 7 kommen dazu die großen Gruppen bei Schlupf 0, 1 und 2 aus §2.2 mit 48 bzw. 36 neuen Profilen. Eine Aufteilung wie bei m = 8 und 9 ergäbe bei m = 6 etwa sechs Aufträge, bei m = 7 etwa fünf. Ich schlage vor, zuerst m = 8 und 9 zu bearbeiten. Die Werkzeuge für den konstanten Zustand bei 4s ≤ m und für Schlupf 1 bei 4s ≤ m werden dort ohnehin gebraucht und übertragen sich dann wahrscheinlich auf m = 6 und 7.

## 5. Offen und Grenzen

1. **Muster heißt nicht Beweis.** Für jedes Profil mit „Muster passt“ muss die m-Fassung ausgeschrieben werden: KL, R3, DM/PW, KQ/W2, K7 bzw. Bildebene, CS, VZ, RP/EXT. Besonders bei kleinen Zahlen (ρ = 3, n = 4 oder 5, d_pair = 0, E₀ = 7 bei m = 6) können Randfälle auftreten, die in 4211–4214 nicht vorkamen.
2. **Schlupf-1-Werkzeuge bei υ = 2 und η = 1:** Ich habe nicht geprüft, ob CS, VZ und RP/EXT auch dann gelten, wenn Δ = 1 und ein Budgetdefekt η = 1 vorliegt. Die Programmausgabe nennt für die Profile „Δ ≤ 1 bei υ = 2“ bei jedem Zustand, ob die Zahlen passen würden (Zeilen `hint` in `ausgabe.txt`). Das ist kein Ausschluss.
3. **G5** steht nicht in der Auftragsliste. Ich habe ihn aufgenommen, weil er ein gegengelesenes Glied der Kette ist und m-frei gilt (n4-Beweisfassung §2.2). Ohne G5 kommen die Profile aus §3.1 zurück.
4. **4211** ist nicht gegengelesen (§1.2, offen).
5. Die Bedingung Q20 (m + l ≥ 20 bei s = 2) aus der alten G17 habe ich nicht verwendet. Sie steht nicht in der Auftragsliste, und ihre Herleitung habe ich nicht gelesen. Ob Q20 bei m = 6 bis 9 etwas streicht, müsste man an der Quelle prüfen.
6. Die Vollständigkeit der Familienzählung übernehme ich aus der Gegenlesung #1295. Das Programm liest `zaehlung.py` nur.

## 6. Programm

`erkundung/n2n/opus-restlisten-4m-klein-programme/restlisten.py`, Aufruf im Ordner:

```
python3 -I restlisten.py > ausgabe.txt
python3 -I restlisten.py md > tabellen.md
```

Das Programm importiert `../opus-gegenlesung-familie-4m-programme/zaehlung.py` und ändert es nicht. Laufzeit unter einer Sekunde. `ausgabe.txt` enthält je m die Grundzahlen, die Lemma-1-Prüfung, die Klassen, jedes verbleibende Profil mit Begründung, die gestrichenen Profile mit Grund, die Zusammenfassung nach Schlupf und Typ, die Hinweise zu „Δ ≤ 1 bei υ = 2“ und die Zählung ohne G5. Die Kalibrierung an m = 11 bis 14 (§2.3) liefert ein Einzeiler:

```
python3 -I -c "import sys; sys.path.insert(0,'.'); import restlisten as R; print([(m,r['P']) for m in (11,12,13,14) for r in R.residue(m)[1] if r['hk'] and R.classify(m,r)[0]=='N'])"
```

Er gibt `[]` aus.

## Verbrauch

Ein Rechenblock, unter 30 Minuten. Keine Subagenten, keine Fremdmodell-Anfragen. Gelesen: CLAUDE.md, der Auftrag, `LANDKARTE.md` Strang 5, `chatgpt-familie-4m-einheitlich.md`, `chatgpt-4211-rest.md` bis `chatgpt-4214-rest.md` (die Teile mit Zahlentests und Werkzeugtabellen), Anfang von `opus-gegenlesung-4212.md`, Inhaltsübersicht von `opus-gegenlesung-4213-4214.md`, `opus-familie-4m-yang2.md` §§0–1, die Programme unter `begleitchat-hk-teilraum/` und `opus-gegenlesung-familie-4m-programme/` und Stellen aus `chatgpt-n4-beweisfassung.md`, `chatgpt-4215-letztes-profil.md` und `opus-kette-4210-63.md`. Prüfvermerke und Begleitchat-Lesenotizen habe ich nicht gelesen. Prüfurteile aus dem Projektgedächtnis waren nicht eingeblendet.

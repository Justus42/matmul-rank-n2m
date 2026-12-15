Außerhalb der Stufen, ungeprüft, kein Status.

# Familie ⟨4,2,m⟩ bei Länge 6m+2: welche Glieder der Kette G1–G22 tragen über m = 10 hinaus

Auftrag: `erkundung/n2n/auftrag-opus-familie-4m-yang2.md`.
Lesestand: der erste Commit auf `main`, der den Auftrag enthält, ist `82202eeb4c7c0726b3eaa0fbd2aace5066c533e7` („Auftraege Familie 4m und Yang-Lemmata“). Er kam mit dem Merge `1745cdf` (#1285) auf `main`. Von diesem Merge ist der Zweig dieses Berichts abgezweigt.

Alle Zahlen dieses Berichts stammen von meinen Programmen unter `erkundung/n2n/opus-familie-4m-programme/` (Abschnitt 6). Alle Übertragungen auf m ≠ 10 sind meine Lesung der Quellen: Ich setze jede Konstante, die in den Quellen von m abhängt, als Funktion von m ein. Neu hergeleitet ist dabei nichts. Ob ein Glied mit der eingesetzten Konstante wirklich gilt, hat niemand nachgesehen (Abschnitt 5).

## 0. Übersicht je m

Länge 6m+2, also e = 2. „Profile nach Filter“ ist die Zahl der Fünftupel (ρ, l, h, δ, s), die alle Zahlbedingungen von G4–G13 in ihrer m-Form erfüllen, aufgeteilt nach dem Yang-Schlupf υ = 0, 1, 2, …. „Rest“ ist die Zahl der Fünftupel, die auch nach allen übertragbaren Ausschlüssen (Abschnitt 2.3) noch einen zulässigen Zustand (Δ, η₁, η₂, γ) haben.

Für m ≥ 11 stehen zwei Zahlen. „D₀=0“ setzt voraus, dass sich G11/G12 auf das jeweilige m übertragen lässt, also h ≤ 4k − m gilt. „roh“ benutzt nur (HK) und (QS) ohne Brücke und Astra, also h ≤ 4k − m + min(s, m − 9). Für m ≤ 9 erzwingt (QS) schon D₀ = 0, für m = 10 erzwingen es G11 und G12.

| m | 6m+2 | beste bekannte Obergrenze: 2 ≠ 0 / jeder Körper | Profile nach Filter (υ = 0/1/2/…) | Rest nach übertragbaren Ausschlüssen | Einschätzung |
|---|---|---|---|---|---|
| 5 | 32 | 32 / 33 | – | – | Scheidet bei 2 ≠ 0 aus: Die Obergrenze ist 6m+2. In Charakteristik 2 ist die Obergrenze 33 = 6m+3 (eigener Strang, nicht hier). |
| 6 | 38 | 39 / 39 | 127 (58/42/20/6/1) | 54 (9/22/17/5/1) | Yang+2 wäre exakt (R = 39 in jedem Körper). Die Profile reichen aber bis υ = 4, und für Δ ≥ 3 fehlt jedes Werkzeug. Sehr hoher Aufwand. |
| 7 | 44 | 45 / 45 | 169 (87/58/22/2) | 43 (7/20/14/2) | Yang+2 wäre exakt. υ = 3 kommt noch vor (2 Profile). Hoher Aufwand. |
| 8 | 50 | 51 / 51 | 200 (112/66/22) | 29 (4/16/9) | Yang+2 wäre exakt. υ ≤ 2 wie bei m = 10, der Rest aber viermal so groß. Unter den kleinen m der beste Kandidat. |
| 9 | 56 | 58 / 59 | 226 (128/73/25) | 22 (3/11/8) | Nicht exakt. Bei ρ = 4 greift der KT-Gleichheitsschluss nicht. Mittlerer bis hoher Aufwand. |
| 10 | 62 | 64 / 65 | 238 (139/75/24) | 7 (1/6) | Durch die Kette G1–G22 erledigt (dort gegengelesen, ungeprüft). Kontrolle der Zahlen: 238 = 139 + 75 + 24. |
| 11 | 68 | 70 / 70 | D₀=0: 237 (140/73/24); roh: 295 (171/93/31) | D₀=0: 5 (0/5); roh: 7 (0/6/1) | Neuer D₀-Schluss nötig, weil die Brücke bei m ≠ 10 fehlt. Dazu Analoga von G18 §3.5 und G19. Mittlerer Aufwand. |
| 12 | 74 | 77 / 77 | D₀=0: 236 (142/71/23); roh: 329 (188/105/36) | D₀=0: 2 (0/2); roh: 4 (0/2/2) | Wie m = 11, aber kleiner. |
| 13 | 80 | 83 / 84 | D₀=0: 228 (137/68/23); roh: 362 (207/115/40) | D₀=0: 1 (0/1); roh: 4 (0/1/3) | Wie m = 11, aber kleiner. |
| 14 | 86 | 90 / 90 | D₀=0: 217 (134/63/20); roh: 394 (226/125/43) | D₀=0: 0; roh: 2 (0/0/2) | Unter D₀=0 schließen allein die übertragbaren Tests. Offen bleibt nur der D₀-Zweig mit zwei Profilen bei υ = 2. |

Keine Obergrenze für m = 6, …, 14 ist gleich 6m+2. Gleich 6m+3 in jedem Körper ist sie genau für m = 6, 7, 8. Für m = 5 bei 2 ≠ 0 ist sie gleich 6m+2.

Ohne jede Annahme über (HK) (Abschnitt 4.2) schließen die übertragbaren Tests für jedes gerechnete m mit 16 ≤ m ≤ 200. Ab m = 17 genügt dafür (PZ+) allein.

## 1. Frage 1: Wie hängt jedes Glied G1–G22 von m ab?

Grundlage ist die Gliedertabelle in `erkundung/n2n/opus-kette-4210-63.md` §1 mit den Quellen, die sie nennt. Ich teile jedes Glied in eine von drei Klassen ein:

- **W** (wörtlich): Das Glied gilt für jedes m ohne Änderung, nach meiner Lesung.
- **P** (parametrisch): Das Glied enthält Zahlen, die von m abhängen. Es überträgt sich, wenn man diese Zahlen als Funktion von m schreibt. Das ist eine kleine neue Rechnung, aber kein neues Argument. Die m-Form steht in der Spalte daneben.
- **Z** (an m = 10 gebunden): Das Argument benutzt Zahlen, die nur bei m = 10 stimmen, oder es behandelt eine Liste von Profilen, die nur bei m = 10 entsteht. Für anderes m braucht es eine neue Rechnung oder ein neues Argument.

| Glied | Inhalt (kurz) | Klasse | m-Form oder Grund |
|---|---|---|---|
| G1 | untere Schranke 6m+2, keine Nullterme bei Länge 6m+2 | W | Laut `erkundung/stand.yml` liegen Lean-Sätze für m = 6, …, 9 (`N4Small`) und m ≥ 10 (`N4Large`, `n4_rank_ge`) in der Erkundung. Die Lean-Dateien habe ich nicht selbst gelesen. |
| G2 | Normalform über F = k(z) | P | dim 𝒦 = 2m+e = 2m+2, dim Q = m+e = m+2, λ = m+2−l |
| G3 | Profilgrößen, h basisinvariant | W | |
| G4 | Budget 3m + h ≤ l + 3 dim Q | P, Ergebnis W | 3m+h ≤ l + 3(m+2) ergibt h ≤ l+6. Das m kürzt sich, die Schranke ist unabhängig von m. |
| G5 | ρ ≥ 3 | W | Yang Lemma 14 |
| G6 | (S_t), (Zahl) | W | |
| G7 | (MP), (MPmix), (Line) | W | Moonshot alle m, Lemma 2 |
| G8 | δ ≤ 3, (B+), Bildgerade q ≤ 2ρ−4, (C+) zweite Ungleichung | W | Nur von e = 2 abhängig, nach meiner Lesung von Länge 62 §2. Die Bildgeradeninvarianz habe ich nur für m = 10 gelesen. Ich sehe darin keine Zahl, die von m abhängt. |
| G9 | Mehrkernschranke | P | s ≥ 2 ⇒ p_* ≥ 5 und k ≥ 5, also s ≤ m−5 (K5). s = 1 ⇒ p_* = 3. |
| G10 | (C+) erste Ungleichung 2q ≤ 3t + k − p | W | Mit k = m−s. Ist in Moonshot alle m schon allgemein formuliert. |
| G11 | (HK), (QS), Brücke | P und Z | (HK): s − D₀-Rang ≤ 3k − h, also h ≤ 4k−m+d. (QS): d > 0 ⇒ d+9 ≤ m. Damit ist d = 0 für m ≤ 9 erzwungen, d ≤ 1 für m = 10, d ≤ m−9 für m ≥ 11. Die **Brücke** benutzt dim Y = 10 = dim S²X und ist an m = 10 gebunden (Z). |
| G12 | Astras Schluss im erzwungenen Modell | Z | Gilt nur für das Modell, das die Brücke bei m = 10 erzwingt. Für m ≥ 11 fehlt ein Ersatz. Für m ≤ 9 wird er nicht gebraucht, weil (QS) d = 0 gibt. |
| G13 | k ≥ 5, h ≤ min(3k, 4k−10) | P | k ≥ 5 bei s ≥ 2, h ≤ min(3k, 4k−m). Das gilt für m ≤ 10 und für m ≥ 11 unter D₀=0. Für m ≥ 11 ohne D₀=0 gilt h ≤ 4k−m+min(s, m−9). |
| G14 | Zahlenfilter 238 (139/75/24) | neue Rechnung | Abschnitt 2 dieses Berichts |
| G15 | (KW), (AK), (N), (DS), (SB), Punktklassenlemma, (ZS) | W | Moonshot 4210 §§3–4.3 ist schon in m und e allgemein geschrieben, z. B. dim H^∨ = m+l. (DS)/(SB) geben Δ+η₁+η₂ = υ, η₁ ≤ 3l−h, η₂ ≤ 4λ. |
| G16 | Dualklassifikation bei Δ ≤ 1 | W | Nach meiner Lesung keine Zahl, die von m abhängt |
| G17 | υ = 0 | P und Z | **Ansatz 1** (KON) ist P: freie Rückkehr 4s ≤ m, strikte Wurzelschranke 3m−l < 3(ρ−δ), bei s = 2 die Bedingung Q20 als m+l ≥ 20. **Ansatz 2** ist Z: Er behandelt das Restprofil (8,12,18,0,2) mit (LAST) und dem Polynomlemma, also Zahlen von m = 10. |
| G18 | υ = 1 | P und Z | (PZ) ist P: ⌈m/2⌉ ≤ q_Z ≤ ρ und 0 < l − q_Z ≤ 4ρ−2m. Die Z3-Zahlen in §3.3 und die vier ρ = 6-Profile in §3.5 sind Z. |
| G19 | die zwei ρ = 7-Profile bei Δ = 1 | Z | Behandelt die zwei Profile (7,11,16,0,3), (7,12,17,0,3) von m = 10 |
| G20 | υ = 2: Δ = 2, η₁ = η₂ = 0 | P | (RH) auf der Hülle: 3m−l−E < 3(ρ+E) mit E ≤ 2Δ. (PZ+): q_Z+ε ≥ ⌈m/2⌉ und l−q_Z ≤ 4ρ−2m+4ε mit ε ≤ Δ−γ. BLOCK und Mirandola–Zémor hängen nicht von m ab. |
| G21 | 14 → 6 | P und Z | Das KT-Fenster l > 5ρ−2m+4 und (KT) l ≤ 3ρ−4 sind P. (RECT) und (ESS) hängen nicht von m ab. (E-BUD) e_E ≤ 2d+8−m ist P. Der Gleichheitsfall l = 3ρ−4 schließt damit genau bei ρ ≤ m−6. **§2.5** (ρ = 5, l = 11, das 7/6-Argument) und **§3 SAT4** bei (5,9,13,1,3) sind Z. |
| G22 | die sechs Restprofile | P (mit Vorbehalt) | Den Führerschluss verallgemeinere ich über das K-Kriterium aus `chatgpt-4210-laenge63.md` §3. Für die Länge der Kette gilt n = m+2−ρ. Die Rechnung lautet d_M = 2m−2e+ρ+1, (PW) d_M + z_M ≥ 3m+3c_*−2e, z_M ≤ m−ρ+2c_*, also c_* ≤ 1 unabhängig von m. Das Kriterium: κ = 3ρ−h ≤ 1, oder κ = 2 und ρ ≤ m−4. Es braucht η₁ = η₂ = 0, δ = 1, j = 2 oder (j = 1, c = 1) und (R3*): h−2ρ−1 = ⌈q/2⌉. **Vorbehalt:** Die rest6-Lesung deckt nur die sechs Profile von m = 10 ab. Das K-Kriterium selbst ist nur durch die Opus-Nachzählung gegangen. Ketten mit n bis m−1 sind darin nicht eigens gelesen. |

Kurz: Die Zahlenebene G2–G13 überträgt sich bis auf die Brücke (G11) und Astra (G12) vollständig. Die Zustandsebene G15–G22 überträgt sich in ihren allgemeinen Werkzeugen: KON, PZ, PZ+, RH, KT, E-BUD und das K-Kriterium. An m = 10 gebunden sind die Einzelfallbehandlungen: G17 Ansatz 2, G18 §3.3/§3.5, G19, G21 §2.5 und SAT4. Sie erledigen genau die Profile, die bei m = 10 nach den allgemeinen Werkzeugen übrig bleiben (Abschnitt 2.4).

## 2. Frage 2: Profilfilter in m-Form

### 2.1 Bedingungen

Mit k = m−s, j = k−ρ, q = l−ρ und einem ganzen t, 0 ≤ t ≤ min(k, ρ):

| Name im Programm | Bedingung | Glied |
|---|---|---|
| rho>=3 | ρ ≥ 3 | G5 |
| budget | h ≤ l+6 | G4 |
| star | h ≥ 2ρ+δ+t, q ≤ 2t | G6 |
| j<=2delta | j ≤ 2δ | G6 |
| delta<=3 | δ ≤ 3 | G8 |
| B+1 | l ≤ 3ρ − max(δ, j) | G8 |
| B+2 | t ≤ ρ − max(0, j−δ) | G8 |
| line | δ = 1 ⇒ t ≤ ρ−1 | G7 |
| imgline | δ = 1, s ≥ 2 ⇒ q ≤ 2ρ−4 | G8 |
| K5 | s ≥ 2 ⇒ s ≤ m−5 | G9 |
| C+1 | 2q ≤ 3t + k − p_* | G10 |
| C+2 | p_* ≤ 3(k−t) | G8 |
| HK | h ≤ 4k−m (D₀=0) bzw. h ≤ 4k−m+min(s, m−9) (roh, m ≥ 11) | G11–G13 |

Dazu gelten die Definitionsbereiche 0 ≤ δ ≤ 2j, ρ ≤ l ≤ m+2 und h ≤ min(3k, 3l). p_* ist 0, 3 oder 5 für s = 0, 1 oder ≥ 2.

### 2.2 Kontrolle m = 10

Drei Rechnungen geben dieselbe Menge, und zwar 238 Fünftupel mit Schlupf 139/75/24:

- das Skript aus `chatgpt-moonshot-4210.md` §5, unverändert übernommen (`original_m10`),
- der schnelle Filter (`base_fast`),
- der Filter über den vollen Definitionsbereich (`survivors`).

Damit stimmt die m-Form bei m = 10 mit der Vorlage überein.

### 2.3 Übertragbare Ausschlüsse

Diese Tests hängen nur von (ρ, l, h, δ, s, Δ, η₁, η₂, γ) und m ab. Für jedes Fünftupel prüft das Programm alle Zustände mit Δ+η₁+η₂ = υ, η₁ ≤ 3l−h, η₂ ≤ 4λ und 0 ≤ γ ≤ Δ. Ein Fünftupel bleibt im Rest, wenn ein Zustand keinen Test verletzt.

| Test | Bedingung für den Ausschluss | Glied |
|---|---|---|
| h<=3rho | δ = 1 und h > 3ρ | G22 (KL/SL) |
| SL-invariance | δ = 1, j = 1 und kein zulässiger c-Wert | G22 (SL) |
| Delta0-const | Δ = 0 und KON verletzt (4s ≤ m, 3m−l < 3(ρ−δ), Q20) | G17 Ansatz 1 |
| Delta1-PZ | Δ = 1 und weder KON noch (PZ) | G16, G18 |
| PZ+ | Δ ≤ 2 und kein q_Z, ε' ≤ Δ−γ mit (PZ+) | G20 |
| hull-root | γ = 0 und (RH) für kein E ≤ 2Δ | G20 |
| KT | γ = 0, Δ = 2, l > 5ρ−2m+4 und l > 3ρ−4 | G21 |
| KT-equality | wie KT, aber l = 3ρ−4, und ρ ≤ m−6 (bei m = 10 auch ρ = 5) | G21 |
| conductor | η₁ = η₂ = 0, δ = 1, j = 2 oder (j = 1, c-Werte = {1}), (R3*), κ ≤ 1 oder (κ = 2, ρ ≤ m−4) | G22 / K-Kriterium |

Die Ausnahme ρ = 5 bei m = 10 im KT-Gleichheitsfall ist §2.5 von rest14 und damit an m = 10 gebunden. Sie geht nur bei m = 10 ein.

### 2.4 Rest je m

(Liste: (ρ, l, h, δ, s), Schlupf υ, zulässige Zustände (Δ, η₁, η₂) mit γ-Werten.)

**m = 10, Kontrolle.** Es bleiben (8,12,18,0,2) mit υ = 0 und (6,8,13,0,4), (6,9,14,0,4), (6,10,15,1,2), (6,10,15,1,3), (7,11,16,0,3), (7,12,17,0,3) mit υ = 1, Δ = 1, γ ≤ 1. Das sind genau die Profile, die in der Kette G17 Ansatz 2, G18 §3.5 und G19 einzeln behandeln. Die υ = 2-Profile fallen alle schon unter den übertragbaren Tests, also unter G20, G21 ohne §2.5/SAT4 und G22. Der Abgleich passt zur Kette.

**m = 11.**
- Unter D₀=0 bleiben (6,8,13,0,5), (7,11,16,0,4), (7,12,17,0,4), (7,13,18,1,2), (7,13,18,1,3), alle mit υ = 1, Δ = 1, γ ≤ 1. Es ist dieselbe Bauart wie der υ = 1-Rest von m = 10: Die ersten drei sind die m = 10-Profile mit s+1, die beiden letzten entsprechen (6,10,15,1,2/3).
- Roh kommen (7,13,18,0,4) mit υ = 1 und (6,11,15,0,5) mit υ = 2, Δ = 2, γ ≤ 1 hinzu.

**m = 12.**
- Unter D₀=0 bleiben (7,11,16,0,5) und (8,14,19,0,4) mit υ = 1, Δ = 1.
- Roh kommen (6,11,15,0,6) mit υ = 2, γ = 0 und (7,14,18,0,5) mit υ = 2, γ ≤ 1 hinzu.

**m = 13.**
- Unter D₀=0 bleibt (8,14,19,0,5) mit υ = 1, Δ = 1.
- Roh kommen (6,11,15,0,7), (7,14,18,0,6) und (7,15,19,0,6) hinzu, alle mit υ = 2, Δ = 2, γ = 0.

**m = 14.**
- Unter D₀=0 ist der Rest leer.
- Roh bleiben (7,14,18,0,7) und (7,15,19,0,7) mit υ = 2, Δ = 2, γ = 0. Beide haben s = 7. Sie brauchen d ≥ 4, denn h > 4k−m = 14. Nach (QS) ist d ≤ 5 zulässig.

**m = 9 (22).**
- υ = 0: (7,11,17,0,2), (7,11,17,1,0), (7,11,17,1,1).
- υ = 1: (5,6,11,0,4), (5,7,12,1,2), (5,7,12,1,3), (6,8,13,0,3), (6,9,14,0,3), (6,10,15,0,3), (6,10,15,1,1), (6,10,15,1,2), (6,11,16,1,1), (6,11,16,1,2), (7,11,16,0,2).
- υ = 2: (4,8,12,1,3), (4,8,12,2,1), (4,8,12,2,2), (5,11,15,1,2), (5,11,15,1,3), (5,11,15,2,0), (5,11,15,2,1), (6,11,15,0,3).

**m = 8 (29).**
- υ = 0: (6,10,16,1,0), (6,10,16,1,1), (7,9,15,0,1), (7,10,16,0,1).
- υ = 1: 16 Profile mit ρ = 5, 6.
- υ = 2: 9 Profile mit ρ = 3, 4, 5.

Die volle Liste steht in der Ausgabe von `details.py`.

**m = 7 (43) und m = 6 (54).** Die vollen Listen stehen in der Ausgabe von `details.py`. Bei m = 7 bleiben zwei Profile mit υ = 3: (4,8,11,1,1) und (4,9,12,1,1). Bei m = 6 bleiben fünf Profile mit υ = 3 und eines mit υ = 4: (3,7,9,1,1).

### 2.5 Welche Bedingung trägt wie viel

Lässt man genau eine Bedingung des Filters weg, kommen so viele Fünftupel dazu (`details.py`, Variante D₀=0):

| m | budget | star | j≤2δ | B+1 | imgline | K5 | C+1 | HK | übrige |
|---|---|---|---|---|---|---|---|---|---|
| 6 | 185 | 660 | 75 | 20 | 0 | 16 | 0 | 0 | ρ≥3: 7, δ≤3: 3 |
| 8 | 715 | 2134 | 170 | 27 | 8 | 2 | 17 | 13 | ρ≥3: 7, δ≤3: 4 |
| 10 | 1707 | 4635 | 274 | 28 | 9 | 0 | 18 | 60 | ρ≥3: 7, δ≤3: 6 |
| 12 | 3177 | 8191 | 345 | 34 | 3 | 0 | 11 | 133 | ρ≥3: 5, δ≤3: 8 |
| 14 | 5058 | 12810 | 388 | 32 | 1 | 0 | 3 | 219 | ρ≥3: 2, δ≤3: 7 |

B+2, line und C+2 tragen bei keinem m allein etwas bei. Die Bedingung (HK) wird mit wachsendem m wichtiger. Das ist der Grund, warum die rohe Variante für m ≥ 11 deutlich mehr Fünftupel durchlässt.

Schaltet man genau einen Zustandstest ab, kommen so viele Fünftupel in den Rest zurück:

| m | h≤3ρ | Δ0-KON | Δ1-PZ | PZ+ | KT | KT-Gleichheit | conductor |
|---|---|---|---|---|---|---|---|
| 6 | 5 | 10 | 16 | 0 | 0 | 0 | 1 |
| 8 | 0 | 10 | 29 | 6 | 6 | 0 | 7 |
| 9 | 0 | 12 | 21 | 9 | 3 | 3 | 8 |
| 10 | 0 | 7 | 15 | 16 | 2 | 6 | 6 |
| 12 | 0 | 4 | 3 | 15 | 0 | 3 | 3 |
| 14 | 0 | 1 | 2 | 13 | 0 | 0 | 1 |

SL-invariance und hull-root bringen bei keinem m allein etwas zurück. Kleinste schließende Testmengen, aus Einzelrechnungen, die nicht im Repo liegen:
- m = 14 unter D₀=0: {Δ0-KON, Δ1-PZ, PZ+, conductor}.
- m = 15, 16 unter D₀=0: {Δ0-KON, PZ+} oder {PZ+, hull-root}.
- m = 16 roh: {Δ0-KON, Δ1-PZ, PZ+} oder {Δ1-PZ, PZ+, hull-root}.
- m ≥ 17, beide Varianten: {PZ+} allein.

## 3. Frage 3: Obergrenzen

Quelle ist der Lille-Katalog (fmm.univ-lille.fr), Seiten 2x4xm, abgerufen am 15.12.2026. ⟨2,4,m⟩ und ⟨4,2,m⟩ haben denselben Rang (zyklische Symmetrie und Transposition). Die Formel von Hopcroft–Kerr ⌈13m/2⌉ gilt in jedem Körper.

| m | Lille | Herkunft laut Lille | Koeffizienten | jeder Körper | 6m+2 / 6m+3 | Folge |
|---|---|---|---|---|---|---|
| 5 | 32 | AlphaEvolve | −2, −1, −1/2, 0, 1/2, 1, 2 (braucht 1/2) | 33 (HK) | 32/33 | Scheidet bei 2 ≠ 0 aus |
| 6 | 39 | Hopcroft–Kerr | nach Spezialisierung 0, ±1, ±2, ganz | 39 | 38/39 | Yang+2 exakt |
| 7 | 45 | AlphaEvolve | 0, ±1 | 45 | 44/45 | Yang+2 exakt |
| 8 | 51 | AlphaEvolve | 0, ±1 | 51 | 50/51 | Yang+2 exakt |
| 9 | 58 | ⟨2,4,4:26⟩ + ⟨2,4,5:32⟩ | braucht 1/2 | 59 (26+33) | 56/57 | Lücke 2 bzw. 3 |
| 10 | 64 | ⟨1,1,2⟩ ⊗ ⟨2,4,5:32⟩ | braucht 1/2 | 65 (26+39) | 62/63 | Lücke 2 bzw. 3 |
| 11 | 70 | Perminov, GitHub, Feb. 2026 | 0, ±1 | 70 | 68/69 | Lücke 2 |
| 12 | 77 | ⟨2,4,5:32⟩ + ⟨2,4,7:45⟩ | braucht 1/2 | 77 (26+51) | 74/75 | Lücke 3 |
| 13 | 83 | ⟨2,4,5:32⟩ + ⟨2,4,8:51⟩ | braucht 1/2 | 84 (70+14) | 80/81 | Lücke 3 bzw. 4 |
| 14 | 90 | ⟨2,4,7:45⟩ ⊗ ⟨1,1,2⟩ | 0, ±1 | 90 | 86/87 | Lücke 4 |

Die Spalte „jeder Körper“ habe ich aus den Katalogwerten zusammengesetzt, mit den Rängen 26 = HK für ⟨2,4,4⟩, 14 für ⟨2,4,2⟩ und 33 = HK für ⟨2,4,5⟩. Für diese Spalte habe ich keine eigene Quelle gesucht.

Die Zerlegungen für m = 5, 6, 7, 8, 11 habe ich selbst nachgerechnet (`obergrenzen.py`). Das Programm liest die Lille-Tensordateien und prüft die trilineare Identität exakt mit Brüchen:

```
<2,4,5>: 32 products, identity exact: True, coefficients ['-2','-1','-1/2','0','1/2','1','2']
<2,4,6>: 39 products, identity exact: True, coefficients ['-2','-1','0','1','2'] specialised a11=1, a21=1, a32=1, a42=1
<2,4,7>: 45 products, identity exact: True, coefficients ['-1','0','1']
<2,4,8>: 51 products, identity exact: True, coefficients ['-1','0','1']
<2,4,11>: 70 products, identity exact: True, coefficients ['-1','0','1']
```

Die Datei für ⟨2,4,6⟩ enthält freie Parameter a_ij. Ich habe sie so belegt, dass jeder Nenner 1 wird. Dann sind alle Koeffizienten ganz, und die Zerlegung gilt in jedem Körper. Die Werte für m = 9, 10, 12, 13, 14 sind Summen oder Kronecker-Produkte nachgerechneter Bausteine. Die Lille-Dateien liegen nicht im Repo (Lizenzregel). Das Programm erwartet sie in einem Verzeichnis, das man ihm übergibt.

Ergebnis zu Frage 3:
- Kein m in 6..14 scheidet aus, weil keine Obergrenze gleich 6m+2 ist.
- Für m = 6, 7, 8 ist die Obergrenze in jedem Körper 6m+3. Dort wäre „Yang+2“, also R ≥ 6m+3, der exakte Rang.
- Für m = 5 ist bei 2 ≠ 0 die Obergrenze 32 = 6m+2. Dort ist Länge 6m+2 also erreichbar, und die Familie beginnt erst bei m = 6.

## 4. Frage 4: Einschätzung

### 4.1 Je m

- **m = 11, 12, 13.** Der Rest unter D₀=0 ist klein (5, 2, 1) und hat dieselbe Bauart wie bei m = 10: υ = 1, Δ = 1, ein Einzelfallargument im Stil von G18 §3.5 und G19. Das eigentliche Hindernis ist der D₀-Zweig. Die Brücke gilt nur bei dim Y = 10, also braucht es für m ≥ 11 einen neuen Grund für d = 0 oder eine direkte Behandlung der rohen Zusatzprofile. Bei m = 11 sind das zwei Zusatzprofile, bei m = 12 zwei, bei m = 13 drei. Aufwand je m: ein bis zwei Prosa-Aufträge im Umfang von Schlupf eins und rho7, plus der D₀-Ersatz. Das Ergebnis wäre jeweils nur R ≥ 6m+3, nicht exakt, weil die Lücke 2 bis 4 beträgt.
- **m = 14.** Unter D₀=0 schließt allein die m-Form der Werkzeuge. Offen bleibt nur der D₀-Zweig mit zwei Profilen (s = 7, υ = 2, γ = 0, d ≥ 4). Aufwand klein, sobald der D₀-Ersatz steht. Nicht exakt.
- **m = 8.** Yang+2 wäre exakt (51). υ ≤ 2 wie bei m = 10, d = 0 ist durch (QS) erzwungen, die Brücke wird also nicht gebraucht. Aber 29 Profile bleiben, davon 4 mit υ = 0, und die Einzelfallargumente von m = 10 passen nicht. Aufwand etwa wie die ganze Zustandsebene bei m = 10, also G17 bis G22. Unter den kleinen m ist m = 8 der lohnendste Kandidat.
- **m = 9.** 22 Profile, υ ≤ 2, Lücke 2 bzw. 3. Der KT-Gleichheitsschluss greift bei ρ = 4 nicht. Ähnlicher Aufwand wie bei m = 8, aber nicht exakt.
- **m = 6, 7.** Yang+2 wäre exakt. Es bleiben aber Profile mit υ = 3 (m = 7) und υ ≤ 4 (m = 6), und dafür kennt die Kette gar kein Werkzeug, denn (PZ+), (RH) und (KT) arbeiten alle nur bei Δ ≤ 2. Ohne ein neues Werkzeug für Δ ≥ 3 ist das nicht machbar.

### 4.2 Gibt es ein m₀ für eine einheitliche Fassung?

Nach den Rechnungen plausibel mit m₀ = 16 oder 17. Eine allgemeine Herleitung fehlt. Die Rechnungen dazu:

1. **Ohne (HK) und ohne D₀-Annahme** (Variante „none“, h ≤ 3k): Der Zahlenfilter lässt für 8 ≤ m ≤ 200 höchstens Schlupf 2 durch. Nach allen übertragbaren Tests bleiben bei m = 12 noch 7 Fünftupel, bei m = 14 noch 2, bei m = 15 eines, (8,17,21,0,7). Ab m = 16 bleibt nichts. Ab m = 17 genügt (PZ+) allein: Mit nur diesem Zustandstest ist der Rest für jedes m mit 17 ≤ m ≤ 200 leer (`familie.py trend 6 200`).
2. **Unter D₀=0:** Der Rest ist leer für 14 ≤ m ≤ 60 (Einzelrechnung). Ohne D₀-Annahme mit (QS) bleibt er leer ab m = 16 (m = 15: ein Profil).
3. **Teilweise Handrechnung für große m:** Für Δ ≤ 2 gibt (PZ+) mit ε ≤ 2 die Schranke l ≤ 5ρ−2m+8. Aus (S_t) und dem Budget folgt l ≥ 3ρ+2δ−12. Zusammen ergibt das ρ ≥ m−10 und l ≥ 3m−42, und das ist größer als dim Q = m+2, sobald m ≥ 23. Für m ≥ 23 genügt also (PZ+), **wenn υ ≤ 2 feststeht**. Den Schluss υ ≤ 2 habe ich nur für δ = 0 von Hand nachgezogen, über C+1 und C+2. Die Fälle δ ≥ 1 fehlen. Für m ≥ 17 ist s ≤ 1 unmöglich, weil dann l ≥ 3m−33 > m+2, also gilt dort p_* = 5.

Eine einheitliche Fassung für alle m ≥ m₀ bräuchte:

- (a) einen allgemeinen Beweis von υ ≤ 2 für m ≥ m₀ aus den Zahlbedingungen, einschließlich der Fälle δ ≥ 1;
- (b) die m-Form von G20, also (PZ+) mit BLOCK und Mirandola–Zémor, durchgesehen auf Konstanten, die von m abhängen;
- (c) die Feststellung, dass G15, G16 und G20 nirgends die Brücke oder D₀ = 0 benutzen. Sonst gilt die Fassung nur unter D₀=0;
- (d) für 17 ≤ m < 23 die endliche Rechnung von oben.

Damit stünde R(⟨4,2,m⟩) ≥ 6m+3 für alle m ≥ 17. Es wäre nicht exakt, denn die bekannten Obergrenzen liegen dort viel höher.

Die Zwischenwerte m = 11 bis 16 brauchen die Einzelfallarbeit aus 4.1. Bei m = 15, 16 braucht es auch die Tests KON und Δ1-PZ, dafür aber keine Einzelfallargumente.

## 5. Grenzen dieser Arbeit

- Die Einteilung W/P/Z in Abschnitt 1 ist meine Lesung. Ich habe für jedes Glied die Quelle gelesen, aber keinen Beweis für m ≠ 10 Zeile für Zeile neu geführt. Am unsichersten sind drei Stellen: die Bildgeradeninvarianz (G8), die Dualklassifikation (G16) und die Übertragung des K-Kriteriums auf längere Ketten (G22).
- In der Variante „roh“ nehme ich an, dass die Zustandswerkzeuge G15–G22 auch bei D₀ ≠ 0 gelten. Das habe ich nicht nachgelesen.
- Den KT-Gleichheitsschluss setze ich nur bei ρ ≤ m−6 als geschlossen an. Das ist der Teil von (E-BUD), der von m abhängt. Im KT-Fenster bleibt damit genau ρ = m−5 offen, bei m = 10 durch §2.5 erledigt, bei m = 8 und 9 also ρ = 3 bzw. 4. Solche Profile stehen dann im Rest.
- Die Zahlen für m > 14 sind Rechnungen mit endlichem Bereich, bis m = 200 bzw. 60. Eine allgemeine Aussage für alle m ist das nicht (4.2, Punkt 3).
- Keine Suche nach Verfahren, keine Lean-Arbeit, kein Fremdmodell.

## 6. Programme und Rechenaufwand

Alle Programme liegen unter `erkundung/n2n/opus-familie-4m-programme/`. Es ist reines Python 3 ohne Zusatzpakete. Aufruf jeweils im Programmverzeichnis:

- `python3 -I familie.py`: Kontrolle m = 10 und die Tabelle für m = 6..14, Laufzeit unter 1 s. Mit `python3 -I familie.py trend A B` läuft der Trend ohne (HK) für m = A..B (6..200: etwa 1¾ min). Vorlage war `erkundung/n2n/opus-laenge63-programme/filter63.py`. Das Skript aus Moonshot 4210 §5 ist unverändert als `original_m10` enthalten.
- `python3 details.py` im Programmverzeichnis: Restlisten, Verteilungen und Empfindlichkeit je Bedingung und Test, etwa 33 s. Das Programm prüft dabei für jedes m, dass der schnelle und der volle Filter dieselbe Menge liefern.
- `python3 -I obergrenzen.py DIR 5 6 7 8 11`: Prüfung der Lille-Zerlegungen. Die Dateien müssen in DIR liegen, sie sind nicht im Repo.

Ausgabe von `familie.py`:

```
m=10 control: original script 238 fast filter 238 universe filter 238 all equal True slack [139, 75, 24]
m= 6 D0=0  6m+2= 38 base  127 slack [58, 42, 20, 6, 1]  rest   54 slack [9, 22, 17, 5, 1]  states 177
m= 7 D0=0  6m+2= 44 base  169 slack [87, 58, 22, 2]  rest   43 slack [7, 20, 14, 2]  states 103
m= 8 D0=0  6m+2= 50 base  200 slack [112, 66, 22]  rest   29 slack [4, 16, 9]  states 63
m= 9 D0=0  6m+2= 56 base  226 slack [128, 73, 25]  rest   22 slack [3, 11, 8]  states 42
m=10 D0=0  6m+2= 62 base  238 slack [139, 75, 24]  rest    7 slack [1, 6]  states 13
m=11 D0=0  6m+2= 68 base  237 slack [140, 73, 24]  rest    5 slack [0, 5]  states 10
m=11 raw   6m+2= 68 base  295 slack [171, 93, 31]  rest    7 slack [0, 6, 1]  states 14
m=12 D0=0  6m+2= 74 base  236 slack [142, 71, 23]  rest    2 slack [0, 2]  states 4
m=12 raw   6m+2= 74 base  329 slack [188, 105, 36]  rest    4 slack [0, 2, 2]  states 7
m=13 D0=0  6m+2= 80 base  228 slack [137, 68, 23]  rest    1 slack [0, 1]  states 2
m=13 raw   6m+2= 80 base  362 slack [207, 115, 40]  rest    4 slack [0, 1, 3]  states 5
m=14 D0=0  6m+2= 86 base  217 slack [134, 63, 20]  rest    0 slack []  states 0
m=14 raw   6m+2= 86 base  394 slack [226, 125, 43]  rest    2 slack [0, 0, 2]  states 2
```

Ausgabe von `familie.py trend 6 200`, Anfang und Schluss:

```
  m=6 without HK: base 127, max slack 4, rest (all tests) 54, rest (PZ+ only) 110
  m=7 without HK: base 174, max slack 3, rest (all tests) 44, rest (PZ+ only) 124
  m=8 without HK: base 213, max slack 2, rest (all tests) 32, rest (PZ+ only) 120
  m=9 without HK: base 260, max slack 2, rest (all tests) 27, rest (PZ+ only) 109
  m=10 without HK: base 298, max slack 2, rest (all tests) 12, rest (PZ+ only) 81
  m=11 without HK: base 332, max slack 2, rest (all tests) 10, rest (PZ+ only) 61
  m=12 without HK: base 369, max slack 2, rest (all tests) 7, rest (PZ+ only) 39
  m=13 without HK: base 404, max slack 2, rest (all tests) 5, rest (PZ+ only) 21
  m=14 without HK: base 436, max slack 2, rest (all tests) 2, rest (PZ+ only) 12
  m=15 without HK: base 472, max slack 2, rest (all tests) 1, rest (PZ+ only) 4
  m=16 without HK: base 507, max slack 2, rest (all tests) 0, rest (PZ+ only) 2
  m=17 without HK: base 539, max slack 2, rest (all tests) 0, rest (PZ+ only) 0
  ...
  m=6..200 without HK: max slack <= 2 throughout: True; rest (PZ+ only) empty for all m >= 17: True
```

Verbrauch:
- zwei Rechenblöcke, jeder unter 30 Minuten. Block 1: Filter, Details, Obergrenzen, Einzelrechnungen bis m = 60. Block 2: Trendlauf. Ein erster Trendlauf mit langsamer Schleife wurde abgebrochen und durch die schnellere Schleife ersetzt, die dieselben Mengen liefert;
- keine Subagenten, keine Fremdmodell-Anfragen, kein Lean.

Gelesen habe ich:
- `CLAUDE.md`, den Auftrag;
- `erkundung/n2n/opus-kette-4210-63.md`, `chatgpt-laenge-6m2-m10.md`, `chatgpt-moonshot-4210.md`;
- `opus-laenge63-filter.md` mit `opus-laenge63-programme/filter63.py`;
- `chatgpt-n4-beweisfassung.md` §§1–3.6, `chatgpt-4210-gesaettigt.md` §§0–4, `chatgpt-4210-schlupf-zwei.md` §§2–3.2, `chatgpt-4210-schlupf-eins.md` §§3.1–3.3, `chatgpt-4210-rest14.md` §§2.1–2.5, `chatgpt-4210-laenge63.md` §§2–4;
- `erkundung/stand.yml`, `versuche/` (dort nichts zu diesem Strang);
- die Lille-Seiten 2x4x5 bis 2x4x14.

Im Projektgedächtnis war nichts zu diesem Strang eingeblendet.

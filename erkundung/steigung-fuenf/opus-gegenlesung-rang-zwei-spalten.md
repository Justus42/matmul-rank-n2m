Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung von `chatgpt-rang-zwei-spalten.md` (B2)

Gegenleser: Claude Opus in Claude Code, einzelne Sitzung außerhalb der Stufen. Keine Subagenten, keine Fremdmodelle, ein Rechenblock (Laufzeit unter einer Minute).

## Übersicht

| Kontrollpunkt | Urteil | Korrektur oder fehlender Satz |
|---|---|---|
| 1. §1.1: Direktheit der Y_{ik}, Rang-eins-Spalten in H ⊗ L, 2h ≤ b₂ (1) | trägt | Keine. Schärfere Form: Gruppe i enthält mindestens e_i Rang-zwei-Spalten (§1.1 unten). |
| 2. §1.2: X_i ∩ L = L_{¬i} (2), res(Γ_i), e_i = f_i − a_i, Σ e_i = 2h (3) | trägt | Für (2) wird X = X_i ⊕ G_i gebraucht. Das steht in (KR) und folgt aus Lemma A der früheren Gegenlesung §1; keine Lücke. |
| 3. Hebungsstörung (4), Schranke (5) | trägt | Keine. Der Schritt „Kern von δ_{ik} = res(Γ_i ∩ Γ_k)“ braucht res(Γ_i) ∩ res(Γ_k) = Y_{ik}^*; das gilt, weil beide Bilder Teilsummen derselben Zerlegung L^* = ⊕_e Y_e^* sind. |
| 4. (6): globale Direktheit der Γ_i ∩ Γ_k | trägt | Keine. |
| 5. (7), Koeffizient binom(p−2, 2), Annullator, Schnitt; (B2-P1), (B2) | trägt | Keine. Ergänzungen: Bei p = 3 ist h = 0 schon aus (F1). Die Konstante binom(p−2, 2) vor h ist für reine (F1)-Daten nicht zu verbessern (Rechnung, §2.3). |
| 6. §2: b₂ ≥ 6 am Kern 24 über F₄, Δ_B = b₂, Länge 119 | trägt | Schnitt 8 nachgerechnet. Genauer: p ≤ 3 ist unmöglich, p = 4 verlangt b₂ ≥ 16, p = 5 verlangt b₂ ≥ 6. Die „Verträglichkeit mit 119“ ist eine Umformung der Definition von Δ_B und hat keinen eigenen Inhalt. Die Definition von Δ_B ist übernommen, nicht nachgelesen. |
| Rechenblock | — | Die HK-Rahmen über F₄ aus beiden Dateien haben b₂ = 0 und p = 3. Ein vorhandener Rahmen mit b₂ > 0 existiert nicht. Ein Basiswechsel in einer Gruppe gibt einen HK5-Rahmen mit b₂ = 1 und h = 0; (B2-P1) gilt dort. Rahmen mit h > 0 an einem Blockkern habe ich nicht. Synthetische (F1)-Daten über F₂, F₃, F₄, F₅ erfüllen (1)–(7) in allen Fällen. |

Nicht nachgelesen, weil nicht in meiner Leseliste: der Bezug auf Fable §3 (Kandidat 2, Definition von Δ_B), Gemini §2 und `claudecode-paartest-f4.md`. Die Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md` und die Übergaben habe ich nicht geöffnet. Prüfurteile wurden mir nicht eingeblendet.

## 0. Lesebasis und Notation

**übernommen (Quelle)** — Gelesen: `CLAUDE.md`, der Auftrag, `chatgpt-rang-zwei-spalten.md` ganz, `chatgpt-gegenlesung-fable-paarzerlegung.md` §1, §3, §4, `claude/fable-biorthogonalitaet.md` §1, §4, `begleitdatei-konik-rahmen.md`; für den Rechenblock `claudecode-paartest-f4.py`, `claudecode-kern-24-f4_rahmen.py`, die Funktionsliste von `claudecode-kern-24-f4_gf4.py` und die beiden Rahmendateien `claudecode-kern-24-f4_rahmen-hk{4,5}-F2.txt`. Stand: `main` bei Commit `a3521b9`.

**übernommen (Quelle)** — Notation wie im gelesenen Text: H = K², V = H ⊗ X, d = dim X, κ_i die y_i-Kontraktion, w_i ≠ 0 mit y_i w_i = 0, p benutzte Punkte, U_i, Γ_i, X_i = Γ_i^⊥, G_i = κ_i(U_i), f_i = dim U_i, Y_{ik} = ∩_{j∉{i,k}} X_j, a_{ik} = dim Y_{ik}, L = Σ Y_{ik}, D = Σ a_{ik}, h = d − D, R = L^⊥ ⊂ X^*, E_i = Γ_i ∩ R, e_i = dim E_i. Grundlage ist Lemma A der früheren Gegenlesung §1: (F1) V^* = ⊕_i y_i ⊗ Γ_i, dim Γ_i = f_i, (F2) U_i = ∩_{j≠i} κ_j^{−1}(X_j), κ_i ist auf U_i injektiv, X_i = κ_i(⊕_{j≠i} U_j) und ∩_{j≠i} X_j = 0. Diese Aussagen habe ich dort nachgelesen; sie benutzen keine Rang-eins-Annahme.

## 1. Die Kontrollpunkte

### 1.1. Kontrollpunkt 1: Direktheit, Rang-eins-Spalten, (1)

**hergeleitet (Prosa)** — w_k ⊗ Y_{ik} ⊂ U_i: Für g ∈ Y_{ik} ist κ_j(w_k ⊗ g) = (y_j w_k) g. Für j = k ist das null, für j ∉ {i, k} liegt g in X_j. Nach (F2) folgt die Enthaltung. Keine Annahme an die B_s.

**hergeleitet (Prosa)** — Direktheit bei festem i: Aus Σ_{k≠i} g_k = 0 mit g_k ∈ Y_{ik} folgt für jedes k₀ ≠ i, dass alle g_k mit k ≠ k₀ in X_{k₀} liegen (denn k₀ ∉ {i, k}), also auch g_{k₀}. Mit g_{k₀} ∈ Y_{ik₀} liegt g_{k₀} in ∩_{j≠i} X_j = 0. Das ist der Text, und er stimmt.

**hergeleitet (Prosa)** — Globale Direktheit: Die Familie der Räume w_k ⊗ Y_{ik} über geordnete Paare (i, k) ist unabhängig. Die Räume mit erstem Index i liegen in U_i und stehen dort direkt, weil κ_i sie bis auf Skalare y_i w_k ≠ 0 auf die direkt stehenden Y_{ik} abbildet; die U_i stehen direkt. Da w_i, w_k eine Basis von H sind, ist H ⊗ Y_{ik} = w_k ⊗ Y_{ik} ⊕ w_i ⊗ Y_{ik}, also stehen die H ⊗ Y_{ik} über alle ungeordneten Paare direkt. Eine Relation Σ g_e = 0 in X wird mit einem festen h₀ ∈ H ∖ 0 tensoriert; Direktheit gibt h₀ ⊗ g_e = 0, also g_e = 0. Damit L = ⊕ Y_{ik} und D ≤ d. Der Text stimmt.

**hergeleitet (Prosa)** — Rang-eins-Spalten: Ist c = u ⊗ g in U_i mit u, g ≠ 0, so gilt (y_j u) g ∈ X_j für alle j ≠ i. Wäre y_j u ≠ 0 für alle j ≠ i, läge g in ∩_{j≠i} X_j = 0. Also gibt es k ≠ i mit y_k u = 0, und k ist eindeutig, weil verschiedene projektive Punkte verschiedene Kerngeraden haben. Dann u ∝ w_k und g ∈ X_j für j ∉ {i, k}, also c ∈ w_k ⊗ Y_{ik}. (Der Hinweis y_i u ≠ 0 im Text wird für den Schluss nicht gebraucht; er schadet nicht.) Die 2d − b₂ Rang-eins-Spalten sind unabhängig und liegen in H ⊗ L der Dimension 2D, also 2d − b₂ ≤ 2D, das ist 2h ≤ b₂. Richtig.

**hergeleitet (Prosa)** — Schärfere Form, die der Text nicht nennt: Die Rang-eins-Spalten der Gruppe i liegen sogar in ⊕_{k≠i} w_k ⊗ Y_{ik} ⊂ U_i, einem Raum der Dimension a_i = Σ_{k≠i} a_{ik}. Also hat Gruppe i mindestens f_i − a_i = e_i Rang-zwei-Spalten (mit (3) unten). Summiert ergibt das (1). Umgekehrt: Fordert man nur Tensorrang eins und nicht c_s ∈ P_{x_s}, so erreicht eine Basis von U_i aus einer Rang-eins-Basis von ⊕_k w_k ⊗ Y_{ik} und e_i weiteren Vektoren genau b₂ = 2h. Für echte Rahmen verlangt (i) zusätzlich reine Spalten; ob dann b₂ = 2h erreichbar ist, habe ich nicht untersucht. b₂ hängt von der Basiswahl in den U_i ab, h nicht (Rechnung §2.2).

### 1.2. Kontrollpunkt 2: Identität (2), res(Γ_i), (3)

**hergeleitet (Prosa)** — L_{¬i} ⊂ X_i gilt nach Definition der Y_{jk} mit i ∉ {j, k}. L_i = ⊕_{k≠i} Y_{ik} ⊂ G_i, weil κ_i(w_k ⊗ Y_{ik}) = Y_{ik} und w_k ⊗ Y_{ik} ⊂ U_i. X = X_i ⊕ G_i: Summe, weil V = ⊕ U_j und κ_i surjektiv mit κ_i(⊕_{j≠i} U_j) = X_i; direkt, weil dim X_i = d − f_i und dim G_i = f_i (Injektivität). Ist v ∈ X_i ∩ L, v = a + b mit a ∈ L_{¬i}, b ∈ L_i, so liegt b = v − a in X_i ∩ G_i = 0. Also X_i ∩ L = L_{¬i}. Richtig.

**hergeleitet (Prosa)** — res(X_i^⊥) = Annullator von X_i ∩ L in L^*: Die Enthaltung „⊂“ ist klar. Für „⊃“ setzt man ein Funktional auf L, das auf X_i ∩ L verschwindet, durch null auf X_i zu L + X_i fort (wohldefiniert) und dann beliebig zu X. Mit (2) und L = L_{¬i} ⊕ L_i ist das ⊕_{k≠i} Y_{ik}^*. Richtig.

**hergeleitet (Prosa)** — Der Kern von res auf Γ_i ist Γ_i ∩ R = E_i, also e_i = f_i − a_i. Jedes Paar wird an zwei Enden gezählt: Σ_i a_i = 2D, und Σ f_i = 2d aus (F1). Also Σ e_i = 2h. Richtig. Die Gleichheit, nicht nur e_i ≤ h, geht in (7) ein; das sagt der Text zu Recht.

### 1.3. Kontrollpunkt 3: Hebungsstörung (4) und Schranke (5)

**hergeleitet (Prosa)** — Wohldefiniertheit: α ∈ Y_{ik}^* liegt in res(Γ_i) und in res(Γ_k). Die Urbilder in Γ_i bilden eine Nebenklasse von E_i, die in Γ_k eine von E_k. Also ist [γ_i − γ_k] ∈ R/(E_i + E_k) unabhängig von der Wahl, und linear in α. Charakteristik 2: Das Vorzeichen spielt keine Rolle.

**hergeleitet (Prosa)** — Kern: δ_{ik}(α) = 0 heißt γ_i − γ_k = ε_i + ε_k mit ε ∈ E, also ist γ_i − ε_i = γ_k + ε_k ein gemeinsames Element von Γ_i ∩ Γ_k mit Einschränkung α. Umgekehrt gibt ein gemeinsames Urbild die Differenz null. Damit ker δ_{ik} = res(Γ_i ∩ Γ_k) ∩ Y_{ik}^*. Weiter res(Γ_i ∩ Γ_k) ⊂ res(Γ_i) ∩ res(Γ_k) = (⊕_{k′≠i} Y_{ik′}^*) ∩ (⊕_{j≠k} Y_{kj}^*) = Y_{ik}^*, denn beide sind Teilsummen der direkten Zerlegung L^* = ⊕_e Y_e^* mit dem einzigen gemeinsamen Index {i, k}. Also ker δ_{ik} = res(Γ_i ∩ Γ_k). Richtig; der Text sagt das in einem Satz.

**hergeleitet (Prosa)** — Dimension: Der Kern von res auf Γ_i ∩ Γ_k ist E_i ∩ E_k, also dim(Γ_i ∩ Γ_k) = a_{ik} − rang δ_{ik} + z_{ik}. Der Zielraum hat Dimension h − dim(E_i + E_k) = h − e_i − e_k + z_{ik} ≥ 0, denn E_i + E_k ⊂ R. Daraus (5): dim(Γ_i ∩ Γ_k) ≥ a_{ik} − h + e_i + e_k. Richtig, auch für a_{ik} = 0; dort kann die rechte Seite positiv sein.

### 1.4. Kontrollpunkt 4: globale Direktheit (6)

**hergeleitet (Prosa)** — Fester Punkt i: Sei Σ_{k≠i} ζ_k = 0 mit ζ_k ∈ Γ_i ∩ Γ_k. Für q ∈ H^* ∖ K y_i ist q = α_k y_i + β_k y_k mit β_k ≠ 0, weil y_i, y_k eine Basis von H^* sind. Dann 0 = y_i ⊗ (Σ α_k ζ_k) + Σ_k β_k y_k ⊗ ζ_k. Der erste Term liegt in y_i ⊗ Γ_i, der Term zu k in y_k ⊗ Γ_k. Nach (F1) verschwindet jeder Term, also ζ_k = 0. Richtig.

**hergeleitet (Prosa)** — Alle Paare: Die Räume y_i ⊗ (Γ_i ∩ Γ_k) über geordnete Paare liegen in y_i ⊗ Γ_i und sind dort nach dem vorigen Absatz unabhängig; mit (F1) ist die ganze Familie unabhängig. Da H^* ⊗ (Γ_i ∩ Γ_k) = y_i ⊗ (·) ⊕ y_k ⊗ (·), stehen die H^* ⊗ (Γ_i ∩ Γ_k) direkt, und Tensorieren einer Relation mit einem festen q ≠ 0 gibt (6). Richtig. Bemerkung: (6) benutzt die volle Direktheit (F1), nicht nur ∩_{j≠i} X_j = 0. Beispiel für den Unterschied: drei paarweise verschiedene Geraden in einer Ebene von K³ haben paarweise Schnitt null, verletzen aber (F1), denn alle Γ_i enthalten dasselbe Funktional.

### 1.5. Kontrollpunkt 5: (7), Koeffizient, Übergang zum Schnitt

**hergeleitet (Prosa)** — Summation mit P = binom(p, 2): Σ_{i<k}(a_{ik} − h + e_i + e_k) = D − P h + (p − 1) Σ_i e_i = D − P h + 2(p − 1) h. Mit D = d − h ist das d − [1 + P − 2(p − 1)] h. Koeffizient: 1 + p(p − 1)/2 − 2p + 2 = (p² − 5p + 6)/2 = (p − 2)(p − 3)/2 = binom(p − 2, 2). Richtig. Wegen (6) ist die Summe der Dimensionen gleich der Dimension der Summe.

**hergeleitet (Prosa)** — Γ_i ∩ Γ_k = X_i^⊥ ∩ X_k^⊥ = (X_i + X_k)^⊥ ⊂ (W_{y_i} + W_{y_k})^⊥ wegen W_{y_i} ⊂ X_i (Rahmenbedingung (ii)). Die Summe der Annullatoren endlich vieler Unterräume ist der Annullator ihres Schnitts. Also dim J_Y^⊥ ≥ d − binom(p−2, 2) h, das ist dim J_Y ≤ binom(p−2, 2) h; mit (1) folgt (B2-P1). (B2) folgt aus dim Σ (W_{y_i} + W_{y_k})^⊥ ≤ Σ c_{ik}. Beides richtig. Die Schnittform gilt sogar für ∩(X_i + X_k), wie der Text sagt.

**hergeleitet (Prosa)** — Ergänzung p = 3: Dann ist Y_{12} = X_3, Y_{13} = X_2, Y_{23} = X_1 und nach (F1) Σ dim X_i = (p − 2) d = d. Also D = d und h = 0 für jeden Dreipunktrahmen, gleich wie viele Rang-zwei-Spalten er hat. Das passt zum Koeffizienten null und zu Fable §2 (drei Punkte: keine Information jenseits der Summenräume). Bei p = 2 ist X_1 = X_2 = 0 und h = 0. Ein Defekt h > 0 ist also erst ab vier Punkten möglich.

**hergeleitet (Prosa)** — Unbenutzte Punkte: Nimmt man einen Punkt mit f_i = 0 dazu, so ist X_i = X, die Y_{jk} der benutzten Paare ändern sich nicht und die neuen Y_{ik} sind null. h bleibt, p wächst; die Schranke wird nur schwächer. Das deckt den Satz in §2, der Schluss gelte auch ohne die Aussage, dass alle fünf Punkte benutzt werden.

**hergeleitet (Prosa)** — **Charakteristik 2:** Keiner der Schritte dividiert in K durch 2 oder benutzt ein Vorzeichen; ⌊b₂/2⌋ ist eine Rechnung in ℤ. **|K|:** Über F_q ist p ≤ q + 1, also κ = binom(p−2, 2)/2 ≤ (q − 1)(q − 2)/4; über F₂ ist p ≤ 3 und J_Y = 0 für jeden Rahmen; über F₄ ist κ ≤ 3/2. Die Zahlen im Text stimmen. Für Fables Wunsch κ ≤ 1 (Fable §4, fehlender Satz 3) reicht die Konstante ab p = 5 nicht.

**übernommen (Quelle: eigene Rechnung, §2.3)** — Die h-Form dim ∩(X_i + X_k) ≤ binom(p−2, 2) h wird an synthetischen (F1)-Daten für p = 4, 5, 6 mit Gleichheit erreicht. Ohne weitere Struktur (Reinheit der Spalten, Herkunft der W_y aus einem Blockkern) lässt sich die Konstante vor h also nicht senken. Zusammen mit b₂ = 2h im Tensorrang-Sinn (§1.1) heißt das: Eine bessere Konstante in (B2-P1) muss (i) oder die Blockgleichungen benutzen.

### 1.6. Kontrollpunkt 6: Anwendung auf den Kern 24 über F₄

**übernommen (Quelle: eigene Rechnung)** — Die Paartestrechnung `claudecode-paartest-f4.py k24` gibt erneut: Schnitt der zehn Paarsummen in K^{3m} hat Dimension 8, Σ c_{ik} = 74, d = 47, dim Σ (W_{y_i} + W_{y_k})^⊥ = 39. Rohausgabe im Anhang B.3. **Charakteristik 2, |K| = 4.**

**hergeleitet (Prosa)** — Da alle Paarsummen in X liegen, ist der Schnitt in K^{3m} der Schnitt in X. Der Schnitt über alle zehn Paare ist in J_Y enthalten, also 8 ≤ binom(p−2, 2) h. Fallweise: p ≤ 3 ist unmöglich (Koeffizient null). p = 4 verlangt h ≥ 8, also b₂ ≥ 16. p = 5 verlangt 3h ≥ 8, also h ≥ 3 und b₂ ≥ 6. Insgesamt h ≥ 3 und b₂ ≥ 6, wie im Text. Die Begleitdatei (§5) sagt zusätzlich, dass alle fünf Punkte benutzt werden müssen (übernommen); dann gilt genau der Fall p = 5. Die bessere Lesart ist h ≥ 3: h ist eine Größe der Unterräume, b₂ hängt von der Basiswahl ab.

**hergeleitet (Prosa)** — Δ_B = b₂: Bei Δ_A = 0 ist r = 6m − ℓ und die Rang-eins-α-Terme sind genau die 2d = r − ℓ Rahmenspalten (Begleitdatei §3). Die Kernterme haben B_t vom Rang zwei wegen B_t C_t A_t = I₂. Also ℓ_B = ℓ + b₂. Mit der übernommenen Definition r + ℓ_B = 6m + Δ_B folgt Δ_B = b₂. Die Definition von Δ_B steht in Fable §3; diesen Abschnitt habe ich nicht gelesen.

**hergeleitet (Prosa)** — Länge 119: Die Gleichung r + ℓ_B = 6m + b₂ ist bei r = 6m − ℓ nur die Definition von Δ_B, umgestellt. Sie enthält keine Einschränkung und kann nichts ausschließen. Der Satz im Text ist richtig, aber kein eigener Befund. Dass Δ_B > 0 die Länge nicht ändert, zeigt der Rechenblock auch konkret: Der umgebaute HK5-Rahmen gibt ein Verfahren der Länge 25 = 5m mit b₂ = 1 (§2.2).

## 2. Rechenblock

### 2.1. Vorhandene Rahmen

**übernommen (Quelle: eigene Rechnung)** — Beide Dateien enthalten Verfahren über F₄, die die Brent-Gleichungen erfüllen. Die Rahmenspalten von HK4 (m = 4, ℓ = 4, d = 8, 16 Spalten) und HK5 (m = 5, ℓ = 5, d = 10, 20 Spalten) haben alle B_s vom Rang eins: **b₂ = 0**. Beide benutzen nur die drei F₂-rationalen Punkte, p = 3. Aus den Spalten habe ich die duale Basis durch Inversion zurückgewonnen und mit `check_frame` die Rahmenbedingungen bestätigt. Danach: h = 0, e_i = 0, L = X direkt, (2), (5), (6) gelten, dim Σ(Γ_i ∩ Γ_k) = d, dim ∩(X_i + X_k) = 0, dim J_Y = 0, auch über alle zehn Paare von P¹(F₄). (B2-P1) gilt mit 0 ≤ 0. Einen vorhandenen Rahmen mit b₂ > 0 gibt es unter `erkundung/steigung-fuenf/` nicht.

### 2.2. Rahmen mit b₂ > 0 durch Basiswechsel

**übernommen (Quelle: eigene Rechnung)** — Im HK5-Rahmen liegen zwei Spalten derselben Gruppe y = (1,0) mit demselben x = (1,1,0), deren B-Zeilen zusammen Rang zwei haben. Ersetzt man c_s durch c_s + c_t, bleibt c_s rein (gleiches x), die U_i und Γ_i bleiben gleich, und die duale Basis bleibt gruppenweise in y_i ⊗ Γ_i. Die Rechnung bestätigt die Rahmenbedingungen, und das daraus gebaute Verfahren der Länge 25 erfüllt die Brent-Gleichungen über F₄. Hier ist **b₂ = 1**, aber h = 0, p = 3, dim J_Y = 0. (B2-P1) gilt mit 0 ≤ 0. HK4 hat kein solches Spaltenpaar: Es gibt dort zwei Paare von Spalten mit gleichem (x, y), aber in beiden Paaren ist dieselbe B-Zeile besetzt (gleiches u, also gleiches zweites Etikett), und die Summe hat wieder Rang eins.

**hergeleitet (Prosa)** — Das Beispiel zeigt: b₂ und damit Δ_B sind keine Größen des Unterraumrahmens (X_i), h ist eine. Ein nichttrivialer Test von (B2-P1) braucht einen Rahmen mit h > 0, also nach §1.5 mit p ≥ 4. Einen solchen Rahmen an einem Blockkern habe ich nicht; nach der Begleitdatei §5 findet auch die SAT-Suche kleine Rahmen mit fünf Punkten nicht.

### 2.3. Synthetische (F1)-Daten

**übernommen (Quelle: eigene Rechnung)** — Weil Rahmen mit h > 0 fehlen, habe ich die Linearalgebra von §1 an synthetischen Daten nachgerechnet. Bau: X^* zerfällt in Stücke Y_e^* zufälliger Dimension 0 bis 2 und einen Rest R der Dimension 0 bis 3. Jedes Basisfunktional von Y_e^* wird an beiden Enden mit einer zufälligen R-Komponente gehoben (das erzeugt δ_{ik} ≠ 0), dazu kommen 2h zufällige Elemente von R auf zufällige Punkte. Behalten werden nur Daten mit voller Direktheit (F1) bei den Punkten (0,1), (1,c) von P¹(F_q); dann folgt ein zufälliger Koordinatenwechsel. Es gibt keinen Blockkern; W_y wird durch X_i ersetzt, also wird die stärkere Aussage über ∩(X_i + X_k) getestet. Getestet werden: L direkt, e_i = f_i − a_i, Σ e_i = 2h, (2), (5) für jedes Paar, (6), (7) und dim ∩(X_i + X_k) ≤ binom(p−2, 2) h.

| q | p | Fälle | alle Prüfungen erfüllt | größtes h | größtes dim ∩(X_i+X_k) | Gleichheit mit h > 0 |
|---|---|---|---|---|---|---|
| 2 | 3 | 138 | 138 | 0 | 0 | 0 |
| 3 | 3 | 172 | 172 | 0 | 0 | 0 |
| 3 | 4 | 197 | 197 | 3 | 3 | 64 |
| 4 | 3 | 206 | 206 | 0 | 0 | 0 |
| 4 | 4 | 258 | 258 | 3 | 3 | 126 |
| 4 | 5 | 246 | 246 | 3 | 8 | 11 |
| 5 | 3 | 225 | 225 | 0 | 0 | 0 |
| 5 | 4 | 249 | 249 | 3 | 3 | 107 |
| 5 | 5 | 269 | 269 | 3 | 8 | 13 |
| 5 | 6 | 273 | 273 | 3 | 14 | 3 |

**hergeleitet (Prosa)** — Lesart: Keine Verletzung. Bei p = 3 ist h immer null, wie in §1.5 hergeleitet; das vorgegebene h überlebt dort nie. Ab p = 4 tritt Gleichheit in der h-Form auf, bei p = 5 und p = 6 seltener, aber vorhanden. Das berechnete h weicht oft vom vorgegebenen ab, weil zufällige Hebungen zusätzliche Paarstücke erzeugen können; das ist kein Fehler, getestet wird mit dem berechneten h. **Charakteristik 2** ist mit q = 2, 4 abgedeckt, ungerade Charakteristik mit q = 3, 5. Die Rechnung bestätigt nur die lineare Algebra, nicht die Anwendung auf Blockkerne.

## 3. Was offen bleibt

**offen** — Die Gegenlesung ändert nichts an §3 des Textes. Am Kern 24 über F₄ ist jeder Rahmen mit h ≤ 2 ausgeschlossen (bei Übernahme der Fünf-Punkte-Aussage); für h ≥ 3 fehlt jede Schranke. Der fehlende Satz ist eine obere Schranke für h (nicht für b₂), die die Reinheit (i) der Spalten oder die Herkunft der W_y aus dem Blockkern benutzt. Nach §2.3 kann die reine (F1)-Linearalgebra sie nicht liefern.

**offen** — Ob für echte Rahmen b₂ = 2h erreichbar ist (die Rang-zwei-Spalten also sparsam gewählt werden können), hängt an (i) und ist nicht untersucht. Für die Frage nach Δ_B ist das die richtige Minimierung: Ein Verfahren mit festem Unterraumrahmen hat Δ_B ≥ 2h, mit Gleichheit nur bei passender reiner Basis.

**offen** — Ein Test von (B2-P1) an einem Blockkern mit h > 0 fehlt, weil kein Rahmen mit vier oder fünf Punkten vorliegt.

## Anhang A. Code

Der Code liegt hier als Text, damit die Lieferung eine Datei bleibt. Gespeichert als `erkundung/steigung-fuenf/opus-gegenlesung-rang-zwei-spalten.py` läuft er mit den dort vorhandenen Modulen: `python3 opus-gegenlesung-rang-zwei-spalten.py all 20261208`.

```python
"""Check of (B2-P1) from chatgpt-rang-zwei-spalten.md at existing frames and at synthetic data.

Call:  python3 opus-gegenlesung-rang-zwei-spalten.py [frames|mixed|synth|all] [seed]
  frames  HK4 and HK5 frames over F_4 from claudecode-kern-24-f4_rahmen-hk{4,5}-F2.txt:
          b2, the subspace data X_i, Y_ik, D, h, e_i, dim(G_i cap G_k), dim cap(X_i + X_k),
          dim J_Y = dim cap(W_i + W_k) and the bound binom(p-2,2) floor(b2/2)
  mixed   same frames after a basis change inside one group U_i that produces rank-two B_s
          (frame and Brent equations re-checked), then the same quantities
  synth   synthetic (F1)-data over F_2, F_3, F_4, F_5 with prescribed pair pieces and random
          lifting disturbance: checks (1)-(7) of the text numerically (no block core, W_y := X_i)
Default seed 20261208.
Linear algebra over F_4 from claudecode-kern-24-f4_gf4.py; prime fields below.
"""

import importlib.util
import itertools
import random
import sys
from math import comb
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


FR = load("rahmen", HERE / "claudecode-kern-24-f4_rahmen.py")
G = FR.G


# ------------------------------------------------------------------ generic field (F_4 tables or prime)

class Field:
    def __init__(self, q):
        self.q = q
        if q == 4:
            self.add = np.array([[a ^ b for b in range(4)] for a in range(4)], dtype=np.int64)
            self.mul = G.MUL.astype(np.int64)
        else:
            self.add = np.array([[(a + b) % q for b in range(q)] for a in range(q)], dtype=np.int64)
            self.mul = np.array([[(a * b) % q for b in range(q)] for a in range(q)], dtype=np.int64)
        self.neg = np.array([int(np.nonzero(self.add[a] == 0)[0][0]) for a in range(q)])
        self.inv = np.zeros(q, dtype=np.int64)
        for a in range(1, q):
            self.inv[a] = int(np.nonzero(self.mul[a] == 1)[0][0])

    def rref(self, M):
        M = np.array(M, dtype=np.int64).copy()
        if M.size == 0:
            return M, []
        rows, cols = M.shape
        piv, r = [], 0
        for c in range(cols):
            nz = [i for i in range(r, rows) if M[i, c]]
            if not nz:
                continue
            i = nz[0]
            M[[r, i]] = M[[i, r]]
            M[r] = self.mul[self.inv[M[r, c]]][M[r]]
            for j in range(rows):
                if j != r and M[j, c]:
                    f = self.neg[M[j, c]]
                    M[j] = self.add[M[j], self.mul[f][M[r]]]
            piv.append(c)
            r += 1
            if r == rows:
                break
        return M[:r], piv

    def rank(self, M):
        return len(self.rref(M)[1]) if len(M) else 0

    def basis(self, M, n):
        if len(M) == 0:
            return np.zeros((0, n), dtype=np.int64)
        return self.rref(M)[0]

    def null(self, M, n):
        """Row basis of {v in K^n : M v = 0}."""
        if len(M) == 0:
            return np.eye(n, dtype=np.int64)
        R, piv = self.rref(M)
        free = [c for c in range(n) if c not in piv]
        out = []
        for f in free:
            v = np.zeros(n, dtype=np.int64)
            v[f] = 1
            for i, pc in enumerate(piv):
                v[pc] = self.neg[R[i, f]]
            out.append(v)
        return np.array(out, dtype=np.int64).reshape(-1, n)

    def ssum(self, n, *Ms):
        Ms = [M for M in Ms if len(M)]
        return self.basis(np.vstack(Ms), n) if Ms else np.zeros((0, n), dtype=np.int64)

    def cap(self, n, *Ms):
        return self.null(self.ssum(n, *[self.null(M, n) for M in Ms]), n)

    def matmul(self, A, B):
        out = np.zeros((A.shape[0], B.shape[1]), dtype=np.int64)
        for i in range(A.shape[0]):
            for j in range(B.shape[1]):
                acc = 0
                for k in range(A.shape[1]):
                    acc = self.add[acc, self.mul[A[i, k], B[k, j]]]
                out[i, j] = acc
        return out

    def rand(self, rows, n, rng):
        return np.array([[rng.randrange(self.q) for _ in range(n)] for _ in range(rows)], dtype=np.int64).reshape(rows, n)


F4 = Field(4)


# ------------------------------------------------------------------ the quantities of the text

def analyse(K, d, Gam, Wy=None, b2=None, label=""):
    """Gam: dict point -> row basis of Gamma_i in X^* = K^d (coordinates dual to X = K^d).
    Wy: dict point -> row basis of W_{y_i} in X (optional). Returns a dict of results."""
    pts = list(Gam)
    p = len(pts)
    Xi = {i: K.null(Gam[i], d) for i in pts}               # X_i = Gamma_i^perp
    f = {i: len(Gam[i]) for i in pts}
    Y = {}
    for i, k in itertools.combinations(pts, 2):
        others = [Xi[j] for j in pts if j not in (i, k)]
        Y[(i, k)] = K.cap(d, *others) if others else np.eye(d, dtype=np.int64)
    a = {e: len(Y[e]) for e in Y}
    D = sum(a.values())
    Lsp = K.ssum(d, *Y.values())
    direct = (len(Lsp) == D)
    h = d - D
    Rsp = K.null(Lsp, d)                                   # R = L^perp in X^*
    E = {i: K.cap(d, Gam[i], Rsp) for i in pts}
    e = {i: len(E[i]) for i in pts}
    ai = {i: sum(a[x] for x in a if i in x) for i in pts}
    # (2): X_i cap L = L_{not i}
    two = True
    for i in pts:
        Lnot = K.ssum(d, *[Y[x] for x in Y if i not in x])
        XL = K.cap(d, Xi[i], Lsp)
        same_dim = len(XL) == len(Lnot)
        contained = len(Lnot) == 0 or K.rank(np.vstack([XL, Lnot])) == len(XL)
        two &= same_dim and contained
    # (5) per pair, (6) directness, (7)
    GG = {x: K.cap(d, Gam[x[0]], Gam[x[1]]) for x in Y}
    five = all(len(GG[x]) >= a[x] - h + e[x[0]] + e[x[1]] for x in Y)
    six = (K.rank(np.vstack([GG[x] for x in Y if len(GG[x])])) if any(len(GG[x]) for x in Y) else 0) == sum(len(GG[x]) for x in Y)
    sumGG = sum(len(GG[x]) for x in Y)
    coef = comb(p - 2, 2)
    capXX = K.cap(d, *[K.ssum(d, Xi[x[0]], Xi[x[1]]) for x in Y])
    res = dict(label=label, p=p, d=d, f=[f[i] for i in pts], a=a, D=D, direct_L=direct, h=h,
               e=[e[i] for i in pts], e_eq=all(e[i] == f[i] - ai[i] for i in pts), sum_e=sum(e.values()),
               two=two, five=five, six=six, dim_sum_GG=sumGG, bound7=d - coef * h,
               dim_cap_XX=len(capXX), coef=coef)
    if Wy is not None:
        J = K.cap(d, *[K.ssum(d, Wy[x[0]], Wy[x[1]]) for x in Y])
        res["dim_J"] = len(J)
        res["W_in_Xi"] = all(K.rank(np.vstack([Xi[i], Wy[i]])) == len(Xi[i]) for i in pts)
    if b2 is not None:
        res["b2"] = b2
        res["B2P1_rhs"] = coef * (b2 // 2)
    return res


def show(res):
    for k, v in res.items():
        if k == "a":
            v = {"".join(map(str, x[0])) + "|" + "".join(map(str, x[1])) if isinstance(x[0], tuple) else x: n
                 for x, n in v.items()}
        print(f"  {k}: {v}")


# ------------------------------------------------------------------ frames from the files

def parse(path):
    terms = []
    for line in Path(path).read_text().splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        al, be, ga = [part.split() for part in line.split("|")]
        A = np.array([[int(c) for c in r] for r in al], dtype=np.uint8)    # 3 x 2
        B = np.array([[int(c) for c in r] for r in be], dtype=np.uint8)    # 2 x m
        C = np.array([[int(c) for c in r] for r in ga], dtype=np.uint8)    # 3 x m
        terms.append((A, B, C))
    return terms


def frame_from_file(path):
    terms = parse(path)
    m = terms[0][1].shape[1]
    ker = [t for t in terms if G.rank(t[0]) == 2]
    rest = [t for t in terms if G.rank(t[0]) == 1]
    F = FR.Frame([t[0] for t in ker], [t[1] for t in ker], [t[2].T.copy() for t in ker], m, Path(path).name)
    cols = []
    for al, be, _ in rest:
        i0 = int(np.nonzero(al.any(axis=1))[0][0])
        j0 = int(np.nonzero(al[i0])[0][0])
        y = G.normalize(al[i0].copy())
        # alpha = x y with y normalised: x = alpha[:, j0] / y[j0]
        x = G.MUL[G.INV[y[j0]]][al[:, j0]]
        assert np.array_equal(G.MUL[x[:, None], y[None, :]], al)
        cols.append((tuple(int(t) for t in x), tuple(int(t) for t in y), be.copy()))
    return F, m, ker, cols, terms


def frame_quantities(F, cols, label):
    d = F.d
    Cm = np.array([F.col(np.array(x, np.uint8), Bm) for x, _, Bm in cols], dtype=np.uint8)
    assert G.rank(Cm) == 2 * d, "columns are not a basis of V"
    Dm = G.inverse(Cm).T                                      # rows d_s with d_s(c_t) = delta
    assert np.array_equal(G.matmul(Dm, Cm.T), np.eye(2 * d, dtype=np.uint8))
    rows = [(np.array(y, np.uint8), Dm[s]) for s, (_, y, _) in enumerate(cols)]
    ok = FR.check_frame(F, [(np.array(x, np.uint8), Cm[s]) for s, (x, _, _) in enumerate(cols)], rows)
    b2 = sum(1 for _, _, Bm in cols if G.rank(Bm) == 2)
    pts = sorted({y for _, y, _ in cols})
    Gam = {}
    for y in pts:
        cb = []
        for s, (_, ys, _) in enumerate(cols):
            if ys != y:
                continue
            r = Dm[s]
            yy = np.array(y, np.uint8)
            cbar = G.MUL[G.INV[yy[0]]][r[:d]] if yy[0] else G.MUL[G.INV[yy[1]]][r[d:]]
            assert np.array_equal(r, np.concatenate([G.MUL[yy[0]][cbar], G.MUL[yy[1]][cbar]]))
            cb.append(cbar)
        Gam[y] = np.array(cb, dtype=np.int64)
    Wy = {y: F.W[y].astype(np.int64) for y in pts}
    res = analyse(F4, d, Gam, Wy=Wy, b2=b2, label=label)
    res["frame_check(cols in P_x, rows in R_y, dual)"] = ok
    # J over all five points of P^1(F_4), as in the pair test
    allp = [tuple(int(t) for t in y) for y in F.ypts]
    Jall = F4.cap(d, *[F4.ssum(d, F.W[u].astype(np.int64), F.W[v].astype(np.int64))
                       for u, v in itertools.combinations(allp, 2)])
    res["dim J over all pairs of P1(F4)"] = len(Jall)
    res["points used"] = ["".join(map(str, y)) for y in pts]
    return res


def step_frames():
    out = {}
    for mm in (4, 5):
        path = HERE / f"claudecode-kern-24-f4_rahmen-hk{mm}-F2.txt"
        F, m, ker, cols, terms = frame_from_file(path)
        print(f"=== {path.name}: m = {m}, l = {len(ker)}, d = {F.d}, frame terms = {len(cols)}")
        print("  rank of B_s over the frame terms:", [int(G.rank(Bm)) for _, _, Bm in cols])
        print("  Brent over F_4 for the file:", FR.brent_f4(m, [(a, b, c) for a, b, c in terms]))
        res = frame_quantities(F, cols, f"hk{mm}")
        show(res)
        out[mm] = (F, m, ker, cols, terms)
    return out


# ------------------------------------------------------------------ basis change inside a group: b2 > 0, h unchanged

def step_mixed(data):
    for mm, (F, m, ker, cols, terms) in data.items():
        # find two columns of the same group (same y) with the same x and non-proportional B rows
        found = None
        for s, t in itertools.combinations(range(len(cols)), 2):
            (xs, ys, Bs), (xt, yt, Bt) = cols[s], cols[t]
            if ys == yt and xs == xt and G.rank(np.vstack([Bs, Bt])) >= 2 and G.rank(Bs ^ Bt) == 2:
                found = (s, t)
                break
        if found is None:
            print(f"=== hk{mm}: no pair of columns with equal (x, y) whose sum has rank-two B")
            continue
        s, t = found
        new = list(cols)
        x, y, Bs = cols[s]
        new[s] = (x, y, Bs ^ cols[t][2])          # c_s := c_s + c_t (characteristic 2: XOR is addition)
        print(f"=== hk{mm} mixed: c_{s} := c_{s} + c_{t}, x = {x}, y = {y}")
        print("  rank of B_s:", [int(G.rank(Bm)) for _, _, Bm in new])
        res = frame_quantities(F, new, f"hk{mm}-mixed")
        # rebuild the algorithm from the new frame and check Brent over F_4
        d = F.d
        Cm = np.array([F.col(np.array(xx, np.uint8), Bm) for xx, _, Bm in new], dtype=np.uint8)
        Dm = G.inverse(Cm).T
        tr = FR.frame_to_terms(F, list(Cm), list(Dm), [c[0] for c in new], [c[1] for c in new])
        res["Brent of rebuilt algorithm"] = FR.brent_f4(m, tr)
        res["length"] = len(tr)
        show(res)


# ------------------------------------------------------------------ synthetic (F1)-data with disturbed lifts

def synth_one(K, p, rng, maxpiece=2, hdim=None):
    """Build Gamma_i in X^* with prescribed pair pieces and a rest R of dimension h, then a random
    change of coordinates of X. Returns (d, Gam) if (F1) holds, else None."""
    P = list(itertools.combinations(range(p), 2))
    a = {e: rng.randrange(0, maxpiece + 1) for e in P}
    D = sum(a.values())
    h = rng.randrange(0, 4) if hdim is None else hdim
    d = D + h
    if d == 0:
        return None
    # coordinates of X^*: first the pair pieces (duals of Y_e), then R (dim h)
    off, o = {}, 0
    for e in P:
        off[e] = o
        o += a[e]
    Gam = {i: [] for i in range(p)}
    for e in P:
        for j in range(a[e]):
            for i in e:
                v = np.zeros(d, dtype=np.int64)
                v[off[e] + j] = 1
                if h:
                    v[D:] = K.rand(1, h, rng)[0]     # random lift disturbance in R
                Gam[i].append(v)
    # distribute 2h further functionals of R (the spaces E_i) over the points
    for _ in range(2 * h):
        i = rng.randrange(p)
        v = np.zeros(d, dtype=np.int64)
        if h:
            v[D:] = K.rand(1, h, rng)[0]
        Gam[i].append(v)
    Gam = {i: np.array(Gam[i], dtype=np.int64).reshape(-1, d) for i in range(p)}
    if any(K.rank(Gam[i]) != len(Gam[i]) for i in Gam):
        return None
    # (F1): y_i (x) Gamma_i direct in H^* (x) X^*, points y_i of P^1(K)
    ys = [(0, 1)] + [(1, c) for c in range(K.q)]
    if p > len(ys):
        return None
    ys = ys[:p]
    rows = []
    for i in range(p):
        for g in Gam[i]:
            rows.append(np.concatenate([K.mul[ys[i][0]][g], K.mul[ys[i][1]][g]]))
    if K.rank(np.array(rows)) != 2 * d:
        return None
    # random change of coordinates (acts on X^* by an invertible matrix)
    while True:
        T = K.rand(d, d, rng)
        if K.rank(T) == d:
            break
    Gam = {i: K.matmul(Gam[i], T) for i in Gam}
    return d, Gam, a, h


def step_synth(rng):
    stats = {}
    for q in (2, 3, 4, 5):
        K = Field(q) if q != 4 else F4
        for p in (3, 4, 5, 6):
            if p > q + 1:
                continue
            n_ok = n = 0
            worst = []
            tight = 0
            for _ in range(400):
                r = synth_one(K, p, rng)
                if r is None:
                    continue
                d, Gam, a_design, h_design = r
                res = analyse(K, d, Gam, label=f"q={q},p={p}")
                n += 1
                good = (res["direct_L"] and res["e_eq"] and res["sum_e"] == 2 * res["h"] and res["two"]
                        and res["five"] and res["six"] and res["dim_sum_GG"] >= res["bound7"]
                        and res["dim_cap_XX"] <= res["coef"] * res["h"])
                n_ok += good
                if res["h"] > 0 and res["dim_cap_XX"] == res["coef"] * res["h"]:
                    tight += 1
                if not good:
                    worst.append(res)
                stats.setdefault((q, p), []).append((res["h"], res["dim_cap_XX"], h_design))
            hs = [x[0] for x in stats.get((q, p), [])]
            caps = [x[1] for x in stats.get((q, p), [])]
            hdiff = sum(1 for x in stats.get((q, p), []) if x[0] != x[2])
            print(f"q = {q}, p = {p}: admissible instances {n}, all checks hold in {n_ok}, "
                  f"max h = {max(hs) if hs else '-'}, max dim cap(X_i+X_k) = {max(caps) if caps else '-'}, "
                  f"instances with h > 0 and equality in (B2-P1 with h) = {tight}, "
                  f"computed h differs from designed h in {hdiff}")
            for res in worst[:3]:
                print("  FAILED:")
                show(res)


def main():
    what = sys.argv[1] if len(sys.argv) > 1 else "all"
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 20261208
    rng = random.Random(seed)
    data = None
    if what in ("frames", "mixed", "all"):
        data = step_frames()
    if what in ("mixed", "all"):
        step_mixed(data)
    if what in ("synth", "all"):
        step_synth(rng)


if __name__ == "__main__":
    main()
```

## Anhang B. Rohausgabe

### B.1 und B.2: `python3 opus-gegenlesung-rang-zwei-spalten.py all` (Seed 20261208)

```
=== claudecode-kern-24-f4_rahmen-hk4-F2.txt: m = 4, l = 4, d = 8, frame terms = 16
  rank of B_s over the frame terms: [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
  Brent over F_4 for the file: (True, 0)
  label: hk4
  p: 3
  d: 8
  f: [6, 6, 4]
  a: {'01|10': 4, '01|11': 2, '10|11': 2}
  D: 8
  direct_L: True
  h: 0
  e: [0, 0, 0]
  e_eq: True
  sum_e: 0
  two: True
  five: True
  six: True
  dim_sum_GG: 8
  bound7: 8
  dim_cap_XX: 0
  coef: 0
  dim_J: 0
  W_in_Xi: True
  b2: 0
  B2P1_rhs: 0
  frame_check(cols in P_x, rows in R_y, dual): (True, True, True)
  dim J over all pairs of P1(F4): 0
  points used: ['01', '10', '11']
=== claudecode-kern-24-f4_rahmen-hk5-F2.txt: m = 5, l = 5, d = 10, frame terms = 20
  rank of B_s over the frame terms: [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
  Brent over F_4 for the file: (True, 0)
  label: hk5
  p: 3
  d: 10
  f: [7, 7, 6]
  a: {'01|10': 4, '01|11': 3, '10|11': 3}
  D: 10
  direct_L: True
  h: 0
  e: [0, 0, 0]
  e_eq: True
  sum_e: 0
  two: True
  five: True
  six: True
  dim_sum_GG: 10
  bound7: 10
  dim_cap_XX: 0
  coef: 0
  dim_J: 0
  W_in_Xi: True
  b2: 0
  B2P1_rhs: 0
  frame_check(cols in P_x, rows in R_y, dual): (True, True, True)
  dim J over all pairs of P1(F4): 0
  points used: ['01', '10', '11']
=== hk4: no pair of columns with equal (x, y) whose sum has rank-two B
=== hk5 mixed: c_10 := c_10 + c_11, x = (1, 1, 0), y = (1, 0)
  rank of B_s: [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1]
  label: hk5-mixed
  p: 3
  d: 10
  f: [7, 7, 6]
  a: {'01|10': 4, '01|11': 3, '10|11': 3}
  D: 10
  direct_L: True
  h: 0
  e: [0, 0, 0]
  e_eq: True
  sum_e: 0
  two: True
  five: True
  six: True
  dim_sum_GG: 10
  bound7: 10
  dim_cap_XX: 0
  coef: 0
  dim_J: 0
  W_in_Xi: True
  b2: 1
  B2P1_rhs: 0
  frame_check(cols in P_x, rows in R_y, dual): (True, True, True)
  dim J over all pairs of P1(F4): 0
  points used: ['01', '10', '11']
  Brent of rebuilt algorithm: (True, 0)
  length: 25
q = 2, p = 3: admissible instances 138, all checks hold in 138, max h = 0, max dim cap(X_i+X_k) = 0, instances with h > 0 and equality in (B2-P1 with h) = 0, computed h differs from designed h in 33
q = 3, p = 3: admissible instances 172, all checks hold in 172, max h = 0, max dim cap(X_i+X_k) = 0, instances with h > 0 and equality in (B2-P1 with h) = 0, computed h differs from designed h in 75
q = 3, p = 4: admissible instances 197, all checks hold in 197, max h = 3, max dim cap(X_i+X_k) = 3, instances with h > 0 and equality in (B2-P1 with h) = 64, computed h differs from designed h in 70
q = 4, p = 3: admissible instances 206, all checks hold in 206, max h = 0, max dim cap(X_i+X_k) = 0, instances with h > 0 and equality in (B2-P1 with h) = 0, computed h differs from designed h in 109
q = 4, p = 4: admissible instances 258, all checks hold in 258, max h = 3, max dim cap(X_i+X_k) = 3, instances with h > 0 and equality in (B2-P1 with h) = 126, computed h differs from designed h in 83
q = 4, p = 5: admissible instances 246, all checks hold in 246, max h = 3, max dim cap(X_i+X_k) = 8, instances with h > 0 and equality in (B2-P1 with h) = 11, computed h differs from designed h in 30
q = 5, p = 3: admissible instances 225, all checks hold in 225, max h = 0, max dim cap(X_i+X_k) = 0, instances with h > 0 and equality in (B2-P1 with h) = 0, computed h differs from designed h in 111
q = 5, p = 4: admissible instances 249, all checks hold in 249, max h = 3, max dim cap(X_i+X_k) = 3, instances with h > 0 and equality in (B2-P1 with h) = 107, computed h differs from designed h in 83
q = 5, p = 5: admissible instances 269, all checks hold in 269, max h = 3, max dim cap(X_i+X_k) = 8, instances with h > 0 and equality in (B2-P1 with h) = 13, computed h differs from designed h in 19
q = 5, p = 6: admissible instances 273, all checks hold in 273, max h = 3, max dim cap(X_i+X_k) = 14, instances with h > 0 and equality in (B2-P1 with h) = 3, computed h differs from designed h in 0
```

### B.3: `python3 claudecode-paartest-f4.py k24` (Auszug, letzte Zeilen)

```
[k24] pair 01,10: dim(W+W') = 34, c = 13, s(24) = 16, 4 s(6) = 16, equal: True, c = 4 s(6) - 3: True
[k24] pair 01,11: dim(W+W') = 38, c = 9, s(24) = 12, 4 s(6) = 12, equal: True, c = 4 s(6) - 3: True
[k24] pair 01,12: dim(W+W') = 42, c = 5, s(24) = 8, 4 s(6) = 8, equal: True, c = 4 s(6) - 3: True
[k24] pair 01,13: dim(W+W') = 42, c = 5, s(24) = 8, 4 s(6) = 8, equal: True, c = 4 s(6) - 3: True
[k24] pair 10,11: dim(W+W') = 34, c = 13, s(24) = 16, 4 s(6) = 16, equal: True, c = 4 s(6) - 3: True
[k24] pair 10,12: dim(W+W') = 42, c = 5, s(24) = 8, 4 s(6) = 8, equal: True, c = 4 s(6) - 3: True
[k24] pair 10,13: dim(W+W') = 42, c = 5, s(24) = 8, 4 s(6) = 8, equal: True, c = 4 s(6) - 3: True
[k24] pair 11,12: dim(W+W') = 42, c = 5, s(24) = 8, 4 s(6) = 8, equal: True, c = 4 s(6) - 3: True
[k24] pair 11,13: dim(W+W') = 42, c = 5, s(24) = 8, 4 s(6) = 8, equal: True, c = 4 s(6) - 3: True
[k24] pair 12,13: dim(W+W') = 38, c = 9, s(24) = 12, 4 s(6) = 12, equal: True, c = 4 s(6) - 3: True
[k24] sum c_ik over ten pairs = 74 (d = 47); d <= sum c: True
[k24] (P1) in K^(3m): dim cap of the ten pair sums = 8
[k24] (P1) in X: dim sum (W_i + W_k)^perp = 39 (d = 47)
runtime 0.2s
```

Außerhalb der Stufen, ungeprüft, kein Status.

# Abgleich des abgeschnittenen Polynommodells gegen die Eingänge von vier Texten

Bericht von Claude Code zum Auftrag `erkundung/n2n/auftrag-opus-polynommodell-abgleich.md`. Gegenstand ist Behauptung (B8) aus `erkundung/fable-grundfragen.md` §6. Alles hier ist ungeprüft.

## Ergebnis

1. **Die Abbruchregel greift nicht.** Ich habe keinen Eingang gefunden, den das Modell verletzt. Das gilt für alle vier Texte, von Hand für jedes D und gerechnet für n = 4 mit D = 1, 2, 3, 4 sowie für n = 5 mit D = 1, 2. Zwei Zufallsstartwerte für alle Fälle und drei weitere für n = 4 mit D = 2, 3 sowie n = 5 mit D = 1 liefern gleiche Ergebnisse, der Exitcode ist 0.
2. **(B8) stimmt, aber nur in einer genaueren Fassung.** Fable nimmt nur die Lage der α_t über F_q aus. Das ist zu knapp. Fünf Eingänge lassen sich am Modell nicht prüfen, weil es die Objekte nicht hat, von denen sie handeln:
   - (i) die Lage der α_t über F_q (wie bei Fable),
   - (ii) die Ausgabeabbildung W mit der Brent-Identität (Br),
   - (iii) die Ableitungsfamilie, also (8) und (R),
   - (iv) die starke Normalisierung für beliebige rechte Eingaben B ∈ k^{2×m} und die Gleichsetzung mit Yangs Normalform,
   - (v) die z-Gestalt der Koordinatenformen, a_j(x) = α_j(xp) mit p = (1, z).

   Die Texte benutzen (ii) bis (v) nur über vier Folgerungen:
   - (SN) für reine Tensoren, auch nach Skalarerweiterung,
   - Ψ(X, Y) ⊆ ker W mit dim ker W = 2m + e,
   - Yangs Gleichung (1),
   - (QS).

   Diese vier gelten im Modell für jedes D (§2). Alle anderen Eingänge sind lineare Algebra über der Familie F_x und den Rückkehrabbildungen. Sie gelten im Modell, von Hand für jedes D und für die genannten Fälle auch gerechnet. Zum Vergleich: Fables Liste in §3.6 nennt (SN), dim Q, (1) und (QS) als die Eingänge aus der Zerlegung. Bei (ii) bis (v) unterscheidet sie nicht zwischen „erfüllt“ und „nicht formulierbar“.
3. **Was das für die fehlende Bedingung heißt.** Sie kann nur aus (i) bis (v) kommen, und zwar über die vier Folgerungen hinaus. Bei (i) ist das sichtbar: Die F_q-Ungleichungen der Produktvariante verletzt das Modell für große D, nämlich (10) ab D = 16 und (16) ab D = 30, jeweils bei q = 2 (§3, PV-10, PV-16). Das passt zu Fables §3.7.
4. **Moonshot 525, den Fable nicht abgeglichen hat.** Das Modell mit n = 5 und D = 1 hat genau m = 5. Es erfüllt alle Eingänge des Berichts, aber erst bei e_min = 5, also bei Länge 40. Das ist die Obergrenze von Hopcroft–Kerr (laut `erkundung/LANDKARTE.md` §7). Bestimmt wird e_min dort durch l ≤ m + e, nicht durch Yangs (1). Das Modell liegt in der Gruppe Q (s = 1), nicht in T. Für die Frage, ob Länge 38 ausgeschlossen werden kann, sagt das Modell deshalb nichts. Für den 525-Bericht ist (B8) wahr, aber ohne Aussagekraft.
5. **Lesart.** Die Texte formulieren ihre Eingänge bei fester Länge: dim Q = m + 1 bei n = 4, Länge 38 bei 525. Das Modell braucht e ≥ e_min, für n = 4 und D = 2 also e = 2. Ich prüfe deshalb jeden Eingang in seiner Form für allgemeines e (§3.1). Die Sonderfassungen bei e = 1, etwa (Var) „rk G_x ≤ 1“, verletzt das Modell. Das sagt nur noch einmal, dass seine Länge 6m + 2 ist und nicht 6m + 1. Das ist dieselbe Lesart wie in Fables §3.6.

## 1. Lesestand, Gelesenes, Rahmen

**Lesestand.** `main` bei `c82731a` (Merge von PR #1189). Die Auftragsdatei liegt dort.

**Gelesen.**
- `CLAUDE.md`, `PROTOKOLL.md` (Gliederung, §4),
- `erkundung/n2n/auftrag-opus-polynommodell-abgleich.md`,
- `erkundung/fable-grundfragen.md` (ganz),
- `erkundung/grundfragen-programme/LIESMICH.md`, `rm_model.py`, `kernel_ledger.py` (ganz),
- die vier Texte des Auftrags (jeweils ganz),
- `versuche/V-K1-koszul-kette-untere-schranke.md` (Kopf; kein Versuch zu dieser Frage),
- `erkundung/LANDKARTE.md` (nur die Zeilen zu ⟨5,2,5⟩),
- in `erkundung/n2n/chatgpt-n4-mehrkern.md` und `chatgpt-n4-gleichheitsfamilie.md` nur die Trefferzeilen zu „Polynommodell“.

Nicht gelesen habe ich `STATUS.md`, `LOG.md` und die Einzelberichte, aus denen die Beweisfassung zusammengesetzt ist. Auch Yangs Arbeit habe ich nicht gelesen. Ihre Lemmata 11 und 14 nehme ich so, wie die Texte sie zitieren.

**Rahmen.**
- Ein Rechenblock von zweien, Rechenzeit unter zwei Sekunden.
- Kein Lean, keine Fremdmodelle, keine Subagenten.
- Ein neues Programm: `erkundung/grundfragen-programme/rm_abgleich.py`. `rm_model.py` und `kernel_ledger.py` bleiben unverändert.

## 2. Das Modell in homogener Form und die vier Folgerungen

**Modell.** Es ist das Modell aus `rm_model.py`. Gerechnet wird an N zufälligen Punkten von F_p^{n−1} mit p = 2³¹ − 1. Dabei gilt:
- a(X) sind die Polynome vom Grad ≤ 1, b(Y) die vom Grad ≤ D,
- x_0 ist zufällig, und u = a(x_0) hat keine Nullstelle unter den Punkten,
- die Punkte sind unisolvent bis Grad D + 2. Das wird gerechnet (MOD-1). Damit werden alle vorkommenden Produkte treu ausgewertet.

**Homogene Form.** Nach Homogenisieren ist alles Multiplikation im Polynomring R = F[X_0, …, X_{n−1}]:
- X = R_1, Y = R_D und Ψ(x, y) = x·y ∈ R_{D+1}.
- u ist eine Linearform, und R̄ = R/(u) ist ein Polynomring in n − 1 Variablen.
- J = u·R_D, F_x(y) = x̄·ȳ ∈ R̄_{D+1}, D = u·R_{D−1}, U = Y/D = R̄_D.
- f_x ist die Multiplikation mit x̄, die Rückkehr ist E_{ug}(x) = x·g, und G_x(ug) = x̄·ḡ.
- Die Kette ist D_j = u^{j+1}·R_{D−1−j}.

Weil R̄ nullteilerfrei ist, gilt ker f_x = 0 für x̄ ≠ 0. Daraus folgen δ = 0, N_U = 0, κ = 0 und ρ = k = dim R̄_D. Wegen R̄_1·R̄_D = R̄_{D+1} ist l = dim R̄_{D+1}. Weiter ist U_* = R̄_1·R̄_{D−1} = U.

**Die vier Folgerungen, für jedes D:**
- **(SN)** R ist nullteilerfrei, und die Auswertung ist treu. Das gilt auch nach Skalarerweiterung.
- **Ψ ⊆ ker W, dim ker W = 2m + e.** Ψ(X, Y) = R_{D+1} hat Dimension m + l, denn R_{D+1} = u·R_D ⊕ (Komplement ≅ R̄_{D+1}). Ein Raum 𝒦 der Dimension 2m + e, der R_{D+1} enthält, existiert genau dann, wenn l ≤ m + e (MOD-4).
- **Yangs (1)**, h ≤ l + (n−1)e, gilt durch die Wahl von e_min.
- **(QS)** Für y = ug ist μ_y = b(y) ⊘ u = g und μ_y ⊙ a(x) ⊙ a(x′) = g·x·x′. Die Abbildung Sym²R_1 → R_2 ist in jeder Charakteristik ein Isomorphismus, und die Multiplikation mit g ≠ 0 ist injektiv. Der Grad ist D + 1, die Auswertung also treu.

**Geschlossene Werte bei n = 4 und D ≥ 2**, gerechnet bestätigt für D = 2, 3, 4:

| Größe | Wert |
|---|---|
| ρ = k = p_* | C(D+2, 2) |
| l | C(D+3, 2) |
| q = l − ρ | D + 2 |
| t | D + 1, mit M = x̄_1·R̄_{D−1} |
| h | 2ρ + t, also Gleichheit in (S_t) für jedes D |
| s | C(D+2, 3) |
| d = dim D_1 | C(D+1, 3) |
| rk G_x = dim M_x | C(D+1, 2) |
| τ = 3ρ − l | D(D+2) |
| κ | 0 |

Daraus folgen von Hand für jedes D ≥ 2:
- (HK) gilt mit Gleichheit: s − d = C(D+1, 2) = 3k − h.
- (P_s) gilt, denn C(D+2, 2) ≥ 5.
- (Var) gilt in der Fassung für allgemeines e: 6e − p_* ≥ (D² + 3D − 2)/2 ≥ C(D+1, 2), wegen 6e ≥ D(D+3).
- (14) gilt: C(D+1, 2) ≤ τ + κ = D(D+2).
- (15) gilt: dim(I_u ∩ I_w) = dim ūw̄·R̄_{D−1} = C(D+1, 2) ≤ τ.
- (17) ist gleichwertig zu l ≤ m + e.

## 3. Tabelle der Eingänge

### 3.1 Lesart und Status

Die Texte schreiben ihre Eingänge für eine feste Länge: e = 1 bei n = 4, e = 3 bei 525. Jede Abhängigkeit von e kommt aus drei Stellen: dim ker W = 2m + e, dim Q = m + e und Yangs (1). Ich prüfe jeden Eingang in der Form, die eine Zerlegung der Länge (n+2)m + e erfüllen müsste, und setze e = e_min des Modells ein. Die Form für allgemeines e steht jeweils in der Spalte „Aussage“.

Eine Besonderheit der Beweisfassung: Ihr „e“ in §4.2 ist nicht r − 6m, sondern die Kodimension von U_* in U.

In der Spalte „Ergebnis“ bedeutet:
- **erfüllt**: die Aussage gilt am Modell;
- **leer**: eine Voraussetzung ist im Modell falsch, die Aussage sagt dort nichts;
- **nicht formulierbar**: das Modell hat das Objekt nicht, von dem die Aussage handelt.

„H“ heißt von Hand (§2), „R“ heißt gerechnet. Die Kennungen stimmen mit der Ausgabe von `rm_abgleich.py` überein. Wo eine Kennung im Programm fehlt, wurde nur von Hand geprüft.

Die Werte bei D = 2 (m = 10, e = 2, r = 62) sind (ρ, l, h, δ, s, k, q, t, p_*, τ) = (6, 10, 15, 0, 4, 6, 4, 3, 6, 8). Bei D = 3 (m = 20, e = 3, r = 123) sind es (10, 15, 24, 0, 10, 10, 5, 4, 10, 15).

### 3.2 `chatgpt-n4-beweisfassung.md`

| Nr | Stelle | Aussage (allgemeines e) | Ergebnis am Modell | Weg |
|---|---|---|---|---|
| BF-1 | §1 | Yangs Satz 2: e ≥ n − 3 | erfüllt (e = 2 bzw. 3) | H, R |
| BF-2 | §1, §2.1 | kein Nullterm; alle a_j, b_j ≠ 0; u = a(x_0) ohne Nullkoordinate | erfüllt | R |
| BF-3 | §2.1 | (Br); Ψ ⊆ ker W; W surjektiv; dim ker W = 2m + e | W nicht formulierbar; Ersatz 𝒦 ⊇ R_{D+1} mit dim 2m + e existiert (20 ≤ 22; 35 ≤ 43) | H, R (MOD-4) |
| BF-4a | §2.1 | (SN) in starker Form für beliebiges B ∈ k^{2×m} | nicht formulierbar (das Modell hat nur die Scheibe) | H |
| BF-4 | §2.1 | (SN): Ψ(x,y) = 0 ⇒ x = 0 oder y = 0, auch nach Skalarerweiterung | erfüllt | H, R |
| BF-5 | §2.1 | dim Q = m + e, F_{x_0} = 0 | erfüllt (Konstruktion) | H |
| BF-6 | §2.1 | x_1 generisch maximalrangig, δ generisch konstant | erfüllt; δ = 0 für jede maximalrangige Richtung | H, R (MN-12) |
| BF-7 | §2.2 | Gleichsetzung mit Yangs Normalform (S_X, S_2), Ausgabekern | nicht formulierbar; wird nur zum Übertragen von (1) gebraucht | H |
| BF-8 | §2.2 | Yang (1): h ≤ l + 3e | erfüllt (15 ≤ 16; 24 ≤ 24) | R |
| BF-9 | §2.2 | 3 ≤ ρ ≤ l ≤ m + e; ρ = max rk F_x (Lemma 14 über (SN)) | erfüllt | R |
| BF-10 | §2.2 | F_i = f_i π; H̃ auf U³ hat Rang h | erfüllt | R (in BF-24) |
| BF-11 | §2.2 | (S_t): h ≥ 2ρ + δ + t | erfüllt mit Gleichheit (15 = 15; 24 = 24) | H, R |
| BF-12 | §2.2 | (S): 2h ≥ 3ρ + l + 2δ | erfüllt | R |
| BF-13 | §2.2 | (Zahl): 3ρ + 2δ ≤ l + 6e ≤ m + 7e; m − ρ − 2δ ≤ s ≤ m − ρ | erfüllt | R |
| BF-14 | §3.1 | (S_y): E_y existiert, b(E_y x) = μ_y ⊙ a(x), E_y x_0 = y, E_y injektiv; 𝒜 ⊙ b(D) ⊆ ℬ | erfüllt | H, R (auch BF-14b) |
| BF-15 | §3.1 | (8) und (R) | nicht formulierbar (keine Ableitungsfamilie, kein W); werden nur für (QS) benutzt | H |
| BF-16 | §3.2 | (QS): Sym²X → F^r injektiv, Rang 10; auch in Charakteristik 2 | erfüllt | H, R |
| BF-17 | §3.3 | (C): f_i G_j = f_j G_i | erfüllt | H, R |
| BF-18 | §3.3 | (Gdim): dim U_* = dim(𝒜 ⊙ b(D)) − s | erfüllt (6 = 10 − 4; 10 = 20 − 10) | R |
| BF-19a | §3.3 | G_1(D) ⊆ M | erfüllt | R |
| BF-19b | §3.3 | disjunkte Bilder und gleiche Kerne von f̄_2, f̄_3 ⇒ G_2(D), G_3(D) ⊆ M | leer (Bilder nicht disjunkt: x̄_2 x̄_3 R̄_{D−1} ≠ 0) | H, R |
| BF-20 | §3.4 | (I1): dim(E_{y′}(X) ∩ E_{y″}(X)) ≤ 1 | erfüllt (gesehen 1 bzw. 0 bis 1) | H, R |
| BF-21 | §3.4 | (P7): ≥ 7 | erfüllt, Gleichheit für geeignete Paare | R |
| BF-22 | §3.4 | (P_s): dim(𝒜 ⊙ b(D)) ≥ s + 5 | erfüllt (10 ≥ 9; 20 ≥ 15) | H, R |
| BF-23 | §3.4 | (K5): s ≤ m − 5; (Gspan) bei s = m − 5; (G6) bei s = m − 6 | erfüllt; bei D = 2 ist s = m − 6, und (G6) gilt (dim U = 6, p_* = 6) | R |
| BF-24 | §3.5 | (HK): Γ(D) ⊆ ker H̃, Kern D_0, s − d ≤ 3 dim U − h | erfüllt mit Gleichheit (3 = 3; 6 = 6) | H, R |
| BF-25 | §3.5 | (Qshort): d > 0 ⇒ dim V_0 ≥ d + 9, V_0 ⊆ 𝒜 ⊙ b(D) ⊆ ℬ, d + 9 ≤ m | erfüllt (D = 2: 10 ≤ 10; D = 3: 13 ≤ 20) | R |
| BF-26 | §3.6 | (Qmin), nur bei s = 1 | leer bei D ≥ 2; bei D = 1 (s = 1) erfüllt mit Gleichheit: 6 = 10 − 4 | R |
| BF-27 | §4.1 | (MP), (MPmix) aus der Rangschranke über F(λ) | leer (N_U = 0, die Blöcke B_i, Z_i sind leer) | H, R |
| BF-28 | §4.1 | (Def) exakt; (BS): q ≤ 2ρ − δ, l ≤ 3ρ − δ; δ ≤ 2 | erfüllt (8 = 6 + 0 + 2; 15 = 12 + 0 + 3) | R |
| BF-29 | §4.2 | (SS/SS6): 2q ≤ 3t + codim U_*; q ≥ ρ + δ + t − 3e | erfüllt (8 ≤ 9, 4 ≥ 3; 10 ≤ 12, 5 ≥ 5) | R |
| BF-30 | §4.3 | (Tline), (Inv), Basiswechsel | leer (setzen δ = 1 voraus) | H |
| BF-33 | §4.4 | (SI) | leer: ker C_2 = ker C_3 und Gleichheit in (S_t) gelten, aber R_2 ∩ R_3 ≠ 0 | H, R |
| BF-34 | §5.4 | (D1): δ ≤ 1 | erfüllt (δ = 0) | H, R |
| BF-35 | §§5.1–6.2 | Fallbaum und Fallbilanz, nur für m = 6, …, 9 | nicht anwendbar: im Modell ist m = C(D+3, 3) ∈ {4, 10, 20, 35, …} | H |
| BF-36 | §7 | Charakteristik 2, endliche Grundkörper; Ableitung existiert in jeder Charakteristik | Ableitung nicht formulierbar; die übrigen Aussagen gelten im Modell in jeder Charakteristik (Polynomring) | H |

### 3.3 `chatgpt-moonshot-n4-alle-m.md`

Die Eingänge, die der Bericht aus der Beweisfassung übernimmt (Normalform, (C), (S_t), (MP), (MPmix), (D1)), stehen in §3.2. Hier stehen nur die eigenen.

| Nr | Stelle | Aussage (allgemeines e) | Ergebnis am Modell | Weg |
|---|---|---|---|---|
| MN-2 | §1 | D und U_* hängen nicht von der Ergänzungsbasis ab | erfüllt | H, R (MN-12, MN-15) |
| MN-3 | §1 | (Z): h ≤ l + 3e, 3 ≤ ρ ≤ l ≤ m + e, 3ρ + 2δ ≤ m + 7e, 0 ≤ j ≤ 2δ | erfüllt | R |
| MN-5 | §1 | s ≥ 2; 3s ≥ 2m − 7e − 4δ (bei e = 1: s ≥ (2m − 11)/3) | erfüllt (s = 4; 10) | R |
| MN-7 | §2 | (P5): dim U_* ≥ 5 | erfüllt (6; 10) | R |
| MN-8 | §2 | t ≤ ρ | erfüllt | R |
| MN-9 | §2 | (Qlo): q ≥ ρ + δ + t − 3e | erfüllt | R |
| MN-10 | §2 | Lemma 1: 2q ≤ 3t + k − p_*, t ≥ 2ρ + 2δ − k + p_* − 6e; (SSk) 2q ≤ 3t + k − 5; (SSj) | erfüllt | R |
| MN-12 | §3 | bei δ = 0 ist ker F_x = D für jede maximalrangige Richtung x | erfüllt (5 Richtungen) | H, R |
| MN-13 | §3 | l und h unabhängig von der Ergänzung (x, w_2, w_3) | erfüllt | R |
| MN-14 | §3 | (Var): G_x(D) ⊆ M_x, rk G_x ≤ dim M_x ≤ 6e − p_* (bei e = 1: ≤ 1) | erfüllt: rk G_x = dim M_x = 3 ≤ 6; 6 ≤ 8. Die Fassung bei e = 1 gilt nicht, weil das Modell e = 2 hat | H, R |
| MN-15 | §3 | U_* ist die Summe der G_x(D) über drei maximalrangige Richtungen, die mit x_0 eine Basis bilden | erfüllt | R |
| MN-16 | §4 | Lemma 2 (Line), (Sat), Basiswechsel, A_i(T) ⊆ T | leer (setzen δ = 1 voraus) | H |
| MN-0 | §0 | Geltungsbereich m ≥ 10 | D = 1 (m = 4) liegt außerhalb; D ≥ 2 innerhalb | H |

### 3.4 `chatgpt-produktvariante.md`

| Nr | Stelle | Aussage (allgemeines e) | Ergebnis am Modell | Weg |
|---|---|---|---|---|
| PV-1 | §1.1 | minimale Zerlegung, starke Normalisierung; (1): f_x(y) ≠ 0 | wie BF-4a und BF-4: die starke Form ist nicht formulierbar, (1) ist erfüllt | H, R |
| PV-2 | §1.1 | a_t ≠ 0, x_0 voll getragen, Gleichsetzung mit Yangs Normalform | erfüllt bzw. nicht formulierbar (wie BF-2, BF-7) | H |
| PV-3 | §1.1 | dim 𝒬 = m + e, ρ ≤ l ≤ m + e, ρ ≤ m; (3) = Yang (1) | erfüllt | R |
| PV-4 | §1.1 | (4) Sternabschätzung: h − l ≥ (n−3)ρ + δ + (n−5)(l−ρ)/2 (mit Yangs Lemma 11) | erfüllt (5 ≥ 4; 9 ≥ 7,5) | R |
| PV-5 | §1.1 | (5) und Bilanz (5), nur n ≥ 5 | erfüllt bei n = 5 (D = 1: 20 ≥ 8, u = 10, w = 2) | R |
| PV-6/7/8 | §1.2 | (6) bis (8): U_0 über K = F_q, a_t(u) = A_t(u) + z·C′_t(u), ∏ T_u = 0 | nicht formulierbar (F_q und z-Gestalt, Ausnahme (i) und (v)) | H |
| PV-8b | §1.2 | (7): T_x f_{x_0}(y) = f_x(y), T_x injektiv auf J | erfüllt (Folge von (SN)) | H |
| PV-9 | §1.3 | (9): codim_J {j : T_x j ∈ J} = rk F_x ≤ ρ | erfüllt | R |
| PV-10 | §1.3 | (10): m ≤ (q² + q)ρ | braucht F_q. Zahlen bei q = 2: 10 ≤ 36 und 20 ≤ 60; verletzt ab D = 16, denn m/ρ = (D+3)/3 | H |
| PV-11 | §2.1 | (11): τ = 3ρ − l ≥ 0, 3e ≥ h − l ≥ τ/2 + δ, τ + 2δ ≤ 6e | erfüllt (τ = 8; 15) | R |
| PV-11b | §2.1 | x_0 ∉ F·U_0 | nicht formulierbar (F_q) | H |
| PV-12 | §2.1 | (12): d = m − ρ − κ, κ ≤ 2δ, τ + κ ≤ 6e | erfüllt (κ = 0) | R |
| PV-13 | §2.1 | (13): F_w(E_x y) = F_x(E_w y) | erfüllt | H, R |
| PV-14 | §2.2 | (14): codim_D {y ∈ D : E_u y ∈ D} ≤ τ + κ für jedes u ∉ F·x_0; (15): dim(I_u ∩ I_w) ≤ τ | erfüllt (3 ≤ 8; 6 ≤ 15) | H, R |
| PV-16 | §2.3 | (16): d ≤ (q² + q − 1)(τ + κ) | braucht F_q. Zahlen bei q = 2: 4 ≤ 40 und 10 ≤ 75; verletzt ab D = 30, denn s/τ = (D+1)/6 | H |
| PV-17 | §2.4 | (17): 2m ≤ e + τ + 3d + 3κ | erfüllt (20 ≤ 22; 40 ≤ 48) | R |
| PV-18 | §2.5 | κ ≤ τ | erfüllt | R |
| PV-19 | §§2.4–2.5 | (18), (19), (E) | Folgerungen aus (16) und damit aus F_q; nicht formulierbar | H |

### 3.5 `chatgpt-moonshot-525.md` (n = 5, m = 5)

Hier ist das Modell n = 5, D = 1: m = 5, e = 5, r = 40, (ρ, l, h, δ, s) = (4, 10, 20, 0, 1). Zur Kontrolle ist auch n = 5, D = 2 gerechnet (m = 15, e = 7).

| Nr | Stelle | Aussage (allgemeines e) | Ergebnis am Modell | Weg |
|---|---|---|---|---|
| M5-0 | §1 | Normalform; dim ker W = 2m + e (13 bei e = 3), dim J = m, dim Q = m + e (8) | W nicht formulierbar; Ersatz existiert: 15 ≤ 15 | H, R (MOD-4) |
| M5-1 | §1 | Budget h − l ≤ 4e (12 bei e = 3); Stern h − l ≥ 2ρ + δ (8 + δ) | erfüllt: 8 ≤ 10 ≤ 20 | R |
| M5-2 | §1 | Gruppe Q: s ≥ 1 ⇒ 15 unabhängige gewichtete Quadriken in ker W (über (R) und (QS)), also 15 ≤ 2m + e | erfüllt mit Gleichheit (15 ≤ 15). Bei e = 3 wäre es verletzt; das Modell hat aber e = 5 | H, R |
| M5-6 | §2 | (MP3), (MPmix3), (Def3) | (MP3) und (MPmix3) leer (N = 0 in U); (Def3) erfüllt: 6 = 3 + 0 + 3 | R |
| M5-3 | §3 | dim S_H = 3ρ + δ (12 + δ) | erfüllt (12) | R |
| M5-4 | §3 | (S3): h ≥ 3ρ + δ + t, 0 ≤ e′ ≤ 4e − 2ρ − δ, t ≤ q + e′ | erfüllt (t = 8, e′ = 2, q = 6) | R |
| M5-5 | §3 | (HC): t ≥ ⌈(3κ + q)/2⌉; (Kappa): ⌈q/3⌉ ≤ κ ≤ ⌊(q + 2e′)/3⌋ | erfüllt mit Gleichheit (κ = 3: 8 ≥ 8, 3 ≤ 3) | R |
| M5-6b | §4 | (Omega), (Omega1), (Tann) | leer (δ = 0, also T = 0) | H |
| M5-7 | §§2–6 | Annahmen der T-Gruppen: ρ = 4, dim N = 1, D = 0 | leer: im Modell ist D = N, s = 1. Das Modell liegt in Gruppe Q | H, R |
| M5-8 | §6 | Modell (Ex) | kein Eingang, ein abstraktes Büschel | – |

## 4. Rechnung

Programm: `erkundung/grundfragen-programme/rm_abgleich.py` (neu). Es nutzt `kernel_ledger.py` (Rangrechnung modulo p) und `rm_model.py` (Auswertung, Formeln). Das Programm baut das Modell und setzt e = e_min = max(⌈(h − l)/(n − 1)⌉, l − m, n − 3). Dann rechnet es:
- die Familie F_x im Quotienten nach J,
- U = Y/D mit einem Schnitt, die Rückkehrabbildungen über eine Linksinverse von Ψ(x_0, ·),
- die Reduktion modulo I,
- jede Zeile der Tabelle mit einer R-Kennung.

Die Ausgabe hat eine Zeile je Prüfung mit Kennung und Status: ok, FAIL, vacuous (leer) oder na (braucht F_q). Mehrere Startwerte müssen identische Zeilen liefern. Der Exitcode ist 1 bei FAIL oder bei Abweichung zwischen den Startwerten.

Aufruf aus `erkundung/grundfragen-programme/`, wie für den Bericht gelaufen:

```
python3 rm_abgleich.py 4:2 4:3 4:1 4:4 5:1 5:2
python3 rm_abgleich.py --seeds 3,4,5 4:2 4:3 5:1
```

Ergebnis:
- Beide Läufe zusammen unter zwei Sekunden, Exitcode 0.
- 229 Zeilen „ok“, keine Zeile „FAIL“, keine Abweichung zwischen den Startwerten.
- `rm_model.py 4:2 4:3` liefert unverändert „formulas: match“ und Ps, HK, Qshort, St ok.

Kopfzeilen des ersten Laufs:

```
n=4 D=2: m=10 e=2 r=62 | rho=6 l=10 h=15 delta=0 s=4 k=6 j=0 kappa=0 q=4 t=3 p*=6 tau=8
n=4 D=3: m=20 e=3 r=123 | rho=10 l=15 h=24 delta=0 s=10 k=10 j=0 kappa=0 q=5 t=4 p*=10 tau=15
n=4 D=1: m=4 e=2 r=26 | rho=3 l=6 h=8 delta=0 s=1 k=3 j=0 kappa=0 q=3 t=2 p*=3 tau=3
n=4 D=4: m=35 e=5 r=215 | rho=15 l=21 h=35 delta=0 s=20 k=15 j=0 kappa=0 q=6 t=5 p*=15 tau=24
n=5 D=1: m=5 e=5 r=40 | rho=4 l=10 h=20 delta=0 s=1 k=4 j=0 kappa=0 q=6 t=3 p*=4
n=5 D=2: m=15 e=7 r=112 | rho=10 l=20 h=45 delta=0 s=5 k=10 j=0 kappa=0 q=10 t=6 p*=10
```

Bei n = 5 ist t in der Kopfzeile der gestapelte Rang aus der Beweisfassung. Das t des 525-Berichts (Rang von H_C) steht in Zeile M5-4.

Was die Rechnung nicht zeigt:
- (SN) ist nur an zufälligen reinen Tensoren getestet. Gültig ist es durch das Argument in §2.
- (I1) ist an 8 zufälligen Paaren und an Paaren von Basisvektoren getestet, nicht an allen Paaren.
- Die Charakteristik 2 ist nicht gerechnet, nur von Hand behandelt.

## 5. Grenzen und Offenlegung

- Eine Sitzung, ein Modell. Keine unabhängige Gegenlesung. Ich habe die Programme der Fable-Sitzung benutzt und erweitert. Sie sind dieselbe Werkzeugkette, kein unabhängiger Nachbau.
- Die Liste der Eingänge ist meine Lesung der vier Texte. Übernommene Lemmata Yangs (Satz 2, Gleichung (1), Lemmata 11 und 14) habe ich nicht an der Quelle gelesen, sondern so geprüft, wie die Texte sie formulieren.
- Die Lesart „allgemeines e“ (§3.1) ist eine Entscheidung. In der wörtlichen Form bei e = 1 bzw. e = 3 verletzt das Modell Yangs (1) oder l ≤ m + e, weil seine Länge größer ist. Das ist keine fehlende Bedingung.
- Dass (ii) bis (v) nur über die vier Folgerungen in die Texte eingehen, habe ich durch Lesen und durch eine Suche nach W, (R), ∂ und Ableitung in den vier Dateien geprüft. Andere Treffer gibt es nicht.
- Im Projektgedächtnis steht aus dieser Sitzung nichts. Mir war dort nichts zu diesem Gegenstand eingeblendet.

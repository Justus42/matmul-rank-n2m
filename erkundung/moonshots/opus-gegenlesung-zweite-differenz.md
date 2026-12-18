Außerhalb der Stufen, kein Status.

# Gegenlesung: Astras Ungleichung der zweiten Differenz bei ⟨3,2,m⟩

Autor: Claude Code (Opus)
Auftrag: `erkundung/moonshots/auftrag-opus-gegenlesung-zweite-differenz.md`
Lesestand: `main` bei 0c579affcd04c01af625259f8a1c1e2bf4cef92f
Gegenstände: `erkundung/moonshots/openrouter/astra-32m-obere-steigung.md` (Astra), §§1–3, §4 nur am Rand; `erkundung/moonshots/chatgpt-486er-produktraum.md` (Dot), §2 (Zahlen zum Astra-Schnitt) und §3 (Faser-Folgerung).
Keine Subagenten, keine Fremdmodell-Anfragen.

| Punkt | Gegenstand | Urteil | Belegart |
|---|---|---|---|
| 1 | §2.1 Normalisierung, Identitäten (5), dim U = m, dim ker W = 2m − k | trägt (Randbemerkung zu Nulltermen) | hergeleitet; gerechnet an 9 Zerlegungen |
| 2 | §2.2: dim E ≥ s + k, dim P ≥ s + 2k, Zielraum ker W / J der Dimension m − k − s | trägt | hergeleitet; gerechnet |
| 3 | §2.3: Φ wohldefiniert und injektiv, Ungleichung (10) in jeder Charakteristik | trägt | hergeleitet; gerechnet (auch Charakteristik 2) |
| 4 | §3: (11)–(13), U_Q ⊆ N, Ungleichung (2) mit generischen a, b | trägt (Randbemerkung: τ hängt von der Normalisierung ab) | hergeleitet; (11), (12), (15) gerechnet |
| 5a | 486er: (99, 189, 297), zweite Differenz 18 = 2 · 9 ist Gleichheit in (10) | trägt | gerechnet (drei Körper, eigene Implementierung) |
| 5b | Dots Faser-Folgerung „im alten Produktspann ≥ 486“ | trägt, mit der von Dot genannten Reichweite (nur 𝔽₃, nur diese Realisierung, nur Produkte in P) | hergeleitet; gerechnet (364 Fasern, 63 Blöcke, Brent-Gleichungen) |
| 6 | Untergrenze der Steigung aus (10) und einer oberen Schranke der zweiten Differenz? | Einschätzung: auf diesem Weg nicht ohne neue Geometrie | hergeleitet (Identität (★)); sonst Einschätzung |

**Gerechnet, Kurzfassung.** An allen neun nachgerechneten Zerlegungen gilt (10) mit **Gleichheit**: Hopcroft–Kerr m = 3, 4, 5 (k = 0, zweite Differenz 0), die Zertifikate m = 13, 14, 15, 16 (k = 1, zweite Differenz 2, dazu das binäre Zertifikat m = 16 über GF(2¹⁶)) und der 486er (k = 9, zweite Differenz 18). In allen Fällen ist zusätzlich H₁ = ker W, dim H₂ = 3m, dim E = m, dim P = m + k, Φ injektiv, dim N = 2 dim J − m und dim (U ∩ N) = m − 2k. Einzelwerte in Abschnitt 6.

---

## 1. Punkt 1: Normalisierung (§2.1)

**hergeleitet.** Mit dem Spurpaarungsbild α_j(A) = tr(A_jᵀA) ist α_j(E_00) = (A_j)_{00}. Eine Basiswechselgruppe (A, B, C) ↦ (P A Q⁻¹, Q B, P C) mit P ∈ GL₃, Q ∈ GL₂ führt Zerlegungen von ⟨3,2,m⟩ in Zerlegungen mit derselben Termzahl über. Für einen von null verschiedenen Faktor α_j ist (v, w) ↦ α_j(v wᵀ) ein nicht identisch verschwindendes Polynom, weil Rang-eins-Matrizen den Raum aufspannen. Endlich viele solche Bedingungen sind über einem unendlichen Körper gleichzeitig erfüllbar. Danach Skalierung α_j ↦ α_j / α_j(E_00), β_j ↦ α_j(E_00) β_j: D(E_00) = I. Das trägt.

**hergeleitet.** Die neun Identitäten (5) folgen Zeile für Zeile aus (4): Für B = (0; uᵀ) ist E_{c0} B = 0, also WU = WXU = WYU = 0. Für B = (uᵀ; 0) ist E_{c0} B = e_c uᵀ, also WV = ι₀, WXV = ι₁, WYV = ι₂. Für B = (0; uᵀ) ist E_{c1} B = e_c uᵀ, also WZU = ι₀, WX′U = ι₁, WY′U = ι₂. Aus WZU = ι₀ folgt U injektiv, also dim U = m. Aus WV, WXV, WYV folgt W surjektiv auf F^{3×m}, also dim ker W = r − 3m = 2m − k. Das trägt.

**hergeleitet (Randbemerkung, keine Lücke).** „Entferne zunächst Nullterme“ ist nötig, denn mit α_j = 0 ist D(E_00) nicht invertierbar zu machen. Das Entfernen verkleinert r und vergrößert k. Die Ungleichung für die bereinigte Zerlegung ist also die stärkere Aussage. Für eine Zerlegung mit Nulltermen sind H₀, H₁, H₂ erst nach der Bereinigung definiert. Terme mit C_j = 0, aber α_j, β_j ≠ 0 stören den Beweis nicht.

**hergeleitet (Randbemerkung).** Die Raumfolge hängt von der Wahl der Normalisierung ab, vor allem von der ersten inneren Richtung x. Der linke Punkt ist p_j = [A_j x], und die rechte Auswertung ist b_j = yᵀB_j mit x · y = 0 im Spurpaarungsbild. Astras §6 setzt genau x = (1, t), y = (−t, 1), Dot setzt (1, z), (−z, 1). Beides ist konsistent. Die Zeilenbasis P ändert die Ränge nicht.

## 2. Punkt 2: Der Raum der zusätzlichen Relationen (§2.2)

**hergeleitet.** J = H₁ ⊆ ker W folgt aus der ersten Zeile von (5). G = V − ZU erfüllt WG = ι₀ − ι₀ = 0. Also ist u ↦ G(u) mod J eine lineare Abbildung F^m → ker W / J. Ihr Zielraum hat die Dimension (2m − k) − (m + s) = m − k − s ≥ 0. Daraus folgt dim E ≥ m − (m − k − s) = s + k, also (7). Das trägt.

**hergeleitet.** Für u, v ∈ E liegt XU(u) + YU(v) in J. Die Bedingung „liegt in U“ ist das Verschwinden in J/U, einem Raum der Dimension s. Also gilt dim P ≥ 2 dim E − s ≥ s + 2k, das ist (8). Das trägt.

**gerechnet.** dim E und dim P wurden an allen neun Zerlegungen direkt bestimmt (Tabelle in Abschnitt 6). Es gilt stets dim E = m = s + k und dim P = m + k = s + 2k. (7) und (8) sind dort also Gleichheiten.

## 3. Punkt 3: Die Injektion Φ (§2.3)

**hergeleitet, Wohldefiniertheit.** Für u ∈ E ist G(u) ∈ J, also XG(u) ∈ XJ = XU + X²U + XYU ⊆ H₂ und YG(v) ∈ YJ ⊆ H₂. Φ ist linear von P nach H₂/J. (Astras Begründung „weil G(u), G(v) ∈ J“ betrifft genau das Liegen in H₂. Eine Wahl gibt es nicht zu treffen.)

**hergeleitet, Injektivität.** Sei (u, v) ∈ P mit XG(u) + YG(v) ∈ J. Wegen (u, v) ∈ P gibt es w mit XU(u) + YU(v) = U(w). Weil die Diagonalmatrizen kommutieren, gilt XZU(u) = ZXU(u). Damit ist
XG(u) + YG(v) = XV(u) + YV(v) − Z(XU(u) + YU(v)) = XV(u) + YV(v) − ZU(w).
W annulliert die linke Seite (J ⊆ ker W). Rechts liefert (5) ι₁(u) + ι₂(v) − ι₀(w). Die drei Summanden haben ihre Einträge in den Ausgabezeilen 1, 2 und 0 der 3×m-Matrix, also in disjunkten Koordinaten. Aus der Summe null folgt u = v = w = 0. Das trägt.

**hergeleitet, Folgerung.** dim H₂ − dim J ≥ dim P ≥ s + 2k mit dim J = m + s, s = dim H₁ − dim H₀. Das ist (10). Benutzt werden nur Dimensionszählungen und die Identitäten (5). Es gibt keine Division durch 2 und keine Charakteristikannahme. Den unendlichen Körper braucht man nur für die Existenz der Normalisierung. Wenn die Normalisierung schon über dem Grundkörper existiert, läuft das Argument auch dort. Die Einträge X′, Y′ werden nicht gebraucht.

**gerechnet.** An allen neun Zerlegungen wurden (5), Rang Φ = dim P und Φ(P) ⊆ H₂ direkt nachgerechnet, über 𝔽_p mit p = 2³¹ − 1 bzw. 1009 und 65521. Charakteristik 2: Für das binäre 79er-Zertifikat (`lean/YangBounds/PappusBinary16.lean`) liefert Astras Rangtest (25) über GF(2¹⁶) die Ränge (16, 31, 48), also die zweite Differenz 2 = 2k. Dafür wurde nur (25) gerechnet, die Zwischenräume E, P nicht.

## 4. Punkt 4: Kegelschnitt-Lokalisierung (§3)

**hergeleitet, (11).** Mit L = X − aI, M = Y − bI und generischen a, b (a ≠ x_i, b ≠ y_i) sind L, M invertierbar. Es gilt LU = XU − aU ⊆ J und MU ⊆ J, also LMU = L(MU) ⊆ LJ und LMU = M(LU) ⊆ MJ. Weiter ist dim LMU = m, und N = LJ + MJ ⊆ H₂ (LJ ⊆ J + XJ). Mit dim N = 2 dim J − dim(LJ ∩ MJ) folgt (11). Das trägt.

**hergeleitet, (13) und (12).** Für u ∈ U: Xu = Lu + au mit Lu ∈ LU ⊆ LJ ⊆ N. X²u = L(Lu) + aLu + aXu, und dabei ist L(Lu) ∈ LJ wegen Lu ∈ J. XYu = L(Mu) + aMu + bXu, und dabei ist L(Mu) ∈ LJ und aMu ∈ MU ⊆ MJ. Analog für Y, Y². Also gilt q(X, Y)u ≡ q(a, b)u mod N für deg q ≤ 2, das ist (13). Daraus folgt H₂ ⊆ N + U, also (12). Das trägt.

**hergeleitet, U_Q ⊆ N.** Nach der Normalisierung ist p_i = (1 : x_i : y_i). Alle Punkte liegen also in der affinen Karte. Ein projektiver Kegelschnitt Q(z₀, z₁, z₂) ≠ 0 entspricht dem Polynom q(x, y) = Q(1, x, y) ≠ 0 vom Grad ≤ 2. Für u ∈ U_Q ist q(x_i, y_i) u_i = 0 für alle i, also q(X, Y)u = 0. Mit (13) folgt q(a, b)u ∈ N. U_lok ist endlichdimensional, also von endlich vielen U_Q erzeugt. Man wählt (a, b) außerhalb der endlich vielen Kurven q = 0 und außerhalb der Bedingungen a = x_i, b = y_i. Dann ist U_lok ⊆ U ∩ N, das ist (14). Der Sonderfall Q = z₀² mit q = 1 gibt U_Q = 0 und stört nicht.

**hergeleitet, (15) und (2).** dim H₂ = dim N + m − dim(U ∩ N) ≤ 2 dim J − m + m − dim U_lok. Also gilt dim H₂ − 2 dim H₁ + m ≤ m − dim U_lok = τ. Mit (10) folgt (16), also r ≥ 5m − τ/2. Das trägt.

**hergeleitet (Randbemerkungen).** (i) τ ist relativ zu einer Normalisierung definiert, also zu der Richtung x, die die Punkte p_i = [A_i x] festlegt, und zum Körper, über dem man Kegelschnitte zulässt. (16) gilt für jede Wahl. Das sagt Astras Kasten („für jede zulässige Normalisierung“). Wer τ an einer konkreten Zerlegung abschätzt, muss die Wahl mitnennen. Kegelschnitte über einem größeren Körper verkleinern τ höchstens. Das Argument läuft über jedem unendlichen Erweiterungskörper gleich. (ii) Die Tabelle in §3.3 übersetzt richtig: τ ≤ 2m/11 ergibt r ≥ 5m − m/11 = 54m/11.

**gerechnet.** (11), (12) und (15) wurden an allen neun Zerlegungen mit Zufallswerten a, b nachgerechnet. Stets gilt dim N = 2 dim J − m, also Gleichheit in (11), und dim(U ∩ N) = m − 2k. Daraus folgt nur τ ≥ 2k. U_lok selbst habe ich nicht berechnet. Ob τ an diesen Beispielen gleich 2k ist, bleibt **offen**.

## 5. Punkt 5: Abgleich mit dem 486er

**gerechnet, 5a.** Dots Skript lief bei mir unverändert gegen `lean/YangBounds/KernsatzEnd.lean` auf dem Lesestand, in 8 s und mit allen `assert` bestanden. Unabhängig davon habe ich mit Dots eigener Funktion `assemble` nur die 486 Produktformen ausgegeben, unverändert über `eval` eingelesen. Dann habe ich selbst die Ausgabekoeffizienten C_j aus den 297 Ausgabescheiben berechnet. Das Gleichungssystem ist lösbar über 𝔽₁₀₀₉ (b, t) = (2, 3), über 𝔽₆₅₅₂₁ (b, t) = (27, 46) und über 𝔽₃ (b, t) = (2, 1). Die Produkte bilden in allen drei Fällen eine exakte Zerlegung von ⟨3,2,99⟩. Dots Skript prüft die Brent-Gleichungen selbst nicht ausdrücklich, nur Ränge. Diese Rechnung trägt der Anhang nach. Meine Implementierung von §2/§3 (zufällige Normalisierung, nicht Dots Schnitt) ergibt über 𝔽₁₀₀₉ und 𝔽₆₅₅₂₁:
(dim H₀, dim H₁, dim H₂) = (99, 189, 297), dim ker W = 189, s = 90, dim E = 99, dim P = 108 = Rang Φ, dim N = 279, dim(U ∩ N) = 81.
Die zweite Differenz ist 297 − 378 + 99 = 18 = 2 · 9 = 2k. Das ist **genau Gleichheit in (10)**. Zusätzlich gilt Gleichheit in (7), (8) und (11), und es gilt H₁ = ker W.

**übernommen (Quelle: Dot §2), nicht separat nachgerechnet.** Die Übertragung „generisch in Charakteristik null“ über nichtverschwindende Pivots. Die Ober-/Untergrenzen-Klammer (dim H₂ ≤ 297 strukturell, dim H₁ ≥ 189 modular, dann pinnt (10) beide) ist als Schluss richtig. Ich habe aber nur Primkörper gerechnet.

**hergeleitet, 5b.** Die Faser-Folgerung ist schlüssig. P = ⊕_a P_a ist direkt, weil die 486 Formen unabhängig sind. Über 𝔽₃ hat jedes Rang-eins-Element von P eine Richtung [a] ∈ ℙ⁵(𝔽₃). Liegt es in der Faser P ∩ (a ⊗ K¹⁹⁸), so liegt es nach der Vollerhebung in P_a. Eine Zerlegung mit Produkten aus P erzeugt den Ausgaberaum M (die 297 Scheiben). Die Projektion π_a(M) besteht aus den Spalten Σ_{j∈a} C_j[c] p_j. Sie ist genau dann ganz P_a, wenn die Ausgabevektoren C_j der Produkte des Blocks a linear unabhängig sind. Ist das für alle a erfüllt, muss jedes P_a von den neuen Produkten seines Blocks ganz erzeugt werden, also sind mindestens Σ dim P_a = 486 Produkte nötig. Der Zusatz „nicht genau ein Produkt außerhalb von P“ trägt ebenfalls. Modulo P ist jede Scheibe null, also trüge ein einzelnes äußeres Produkt mit allen Koeffizienten null und könnte gestrichen werden.

**gerechnet, 5b.** Unabhängig von Dots Faserprogramm habe ich in Python über 𝔽₃ alle 364 Richtungen von ℙ⁵(𝔽₃) nachgerechnet. Die Faserdimension, 486 minus Rang des Systems a_p R_i − a_i R_p = 0, ist für jede Richtung gleich der Zahl alter Produkte dieser Richtung. Es gibt 63 Richtungen mit Blockgrößen 27 × 2, 18 × 6, 18 × 18, sonst null. Die blockweise Unabhängigkeit der Ausgabevektoren habe ich direkt an den berechneten C_j nachgerechnet, statt Dots Dreiecksargument zu folgen: Der Ausgaberang ist in allen 63 Blöcken voll.

**hergeleitet, Reichweite von 5b** (deckt sich mit Dots „Offen“). Die Aussage gilt nur über 𝔽₃, nur für die Realisierung (b, t) = (2, 1) und nur für Zerlegungen, deren Produkte sämtlich im alten Spann P liegen. Über 𝔽₉ oder größer gibt es mehr Richtungen. Die Vollerhebung über ℙ⁵(𝔽₃) deckt diese nicht ab. Sie schließt einen 485er mit mindestens zwei Produkten außerhalb von P nicht aus. Sie ist unabhängig von Astras Ungleichung.

## 6. Nachrechnung an bekannten Zerlegungen

**gerechnet.** Quellen: `lean/YangBounds/PappusHopcroftKerr.lean` (`hk3`, `hk4`, `hk5`, ganzzahlig, Basis 5), `lean/YangBounds/PappusData13.lean` (`q13`, Skala 16), `PappusData14.lean` (`q14`, Skala 8), `PappusDyadic.lean` (`q15`, `q16`, Skala 8), `PappusBinary16.lean` (`binaryTerms16`, über 𝔽₂), dazu der 486er aus Dots Konstruktion. Die Lean-Zertifikate habe ich nach der Kodierung in `PappusCheck.lean` und `PappusDyadic.lean` dekodiert und die Brent-Gleichungen jeweils vollständig nachgerechnet, mit Ergebnis erfüllt. Zur Kontrolle der Dekodierung erkennt ein absichtlich verfälschter Koeffizient den Fehler. Je drei zufällige Normalisierungen ergaben identische Werte.

| Zerlegung | Körper | m | r | k | (h₀, h₁, h₂) | zweite Differenz | 2k | dim ker W | dim E | dim P = Rang Φ | dim N | dim(U∩N) |
|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|
| hk3 | 𝔽_{2³¹−1} | 3 | 15 | 0 | (3, 6, 9) | 0 | 0 | 6 | 3 | 3 | 9 | 3 |
| hk4 | 𝔽_{2³¹−1} | 4 | 20 | 0 | (4, 8, 12) | 0 | 0 | 8 | 4 | 4 | 12 | 4 |
| hk5 | 𝔽_{2³¹−1} | 5 | 25 | 0 | (5, 10, 15) | 0 | 0 | 10 | 5 | 5 | 15 | 5 |
| q13 | 𝔽_{2³¹−1} | 13 | 64 | 1 | (13, 25, 39) | 2 | 2 | 25 | 13 | 14 | 37 | 11 |
| q14 | 𝔽_{2³¹−1} | 14 | 69 | 1 | (14, 27, 42) | 2 | 2 | 27 | 14 | 15 | 40 | 12 |
| q15 | 𝔽_{2³¹−1} | 15 | 74 | 1 | (15, 29, 45) | 2 | 2 | 29 | 15 | 16 | 43 | 13 |
| q16 | 𝔽_{2³¹−1} | 16 | 79 | 1 | (16, 31, 48) | 2 | 2 | 31 | 16 | 17 | 46 | 14 |
| binär 16 | GF(2¹⁶), nur Test (25) | 16 | 79 | 1 | (16, 31, 48) | 2 | 2 | – | – | – | – | – |
| 486er | 𝔽₁₀₀₉, 𝔽₆₅₅₂₁ | 99 | 486 | 9 | (99, 189, 297) | 18 | 18 | 189 | 99 | 108 | 279 | 81 |

**gerechnet.** In jeder Zeile gilt Gleichheit in (10), (7), (8) und (11). Außerdem ist H₁ = ker W und dim H₂ = 3m.

## 7. Punkt 6: Einschätzung zur Steigung

**hergeleitet (Identität ★).** Setze e₁ = dim(ker W / H₁) ≥ 0 und e₂ = dim H₂ − 3m. Wegen dim ker W = 2m − k gilt identisch
  dim H₂ − 2 dim H₁ + m = 2k + e₂ + 2e₁.  (★)
(10) ist also gleichwertig mit dim H₂ + 2 · codim_{ker W} H₁ ≥ 3m. Die zweite Differenz ist keine von k unabhängige Größe, sondern 2k plus ein Schlupf. An allen Beispielen ist der Schlupf null (e₁ = e₂ = 0).

**Einschätzung.** Eine obere Schranke für die zweite Differenz „aus Brent allein“ ist deshalb gleichwertig mit einer oberen Schranke für k, also mit einer Ranguntergrenze in neuer Verpackung. Brent kontrolliert nur lineare Ausdrücke in D(A). Die quadratischen Monome X², XY, Y² in H₂ erreicht es nicht. Billig ist nur dim H₂ ≤ r. Damit folgt 2(5m − r) ≤ r − m − 2s, also r ≥ (11m + 2s)/3 ≥ 11m/3. Das liegt weit unter der in `lean/MatMulRank/ChallengePappus.lean` formulierten Untergrenze 165/34. (Übernommen als Aussage der Challenge-Datei. Deren Beweisstand habe ich nicht nachgesehen.) Um 165/34 zu übertreffen, bräuchte man zweite Differenz ≤ (5/17 − ε)m für **jede** Zerlegung. Der 486er hat 18/99 ≈ 0,18 m.

**Einschätzung, Ansatzpunkte** (keine Ausarbeitung):
1. Die zweite Spalte: X′ und Y′ (WX′U = ι₁, WY′U = ι₂) bleiben ungenutzt. Spiegelbildlich, mit V statt U und den Punkten der Spalte E_{·1}, entsteht eine zweite Kette. Zwei Ketten auf demselben F^r könnten dim H₂ + dim H₂′ ≤ r + (Schnitt) liefern. Das wäre eine echte, nicht tautologische obere Schranke für e₂.
2. Über τ statt über die zweite Differenz: Man braucht τ ≤ c·m mit c < 5/17 für jede Zerlegung, also Kontrolle der Punktkonfiguration. Bei linken Faktoren vom Rang 2 wandern die Punkte mit x auf Geraden (Astra §3.4, §7). Eine universelle Schranke müsste über alle x minimieren. Das halte ich für den schwierigsten Teil.
3. Realistischer Nutzen: (10) und (16) als notwendiger Filter für Konstruktionen (Astra §§5–6). Der Befund „Gleichheit an allen bekannten Beispielen“ sagt, dass eine zehnte Einsparung bei m = 99 mindestens zwei neue nicht lokalisierbare Richtungen braucht. So steht es auch in Astras §5.3.

## 8. Anhang: Programme

**gerechnet.** Arbeitsverzeichnis mit Dots Skript `check486.js`, aus dem Codeblock seines Anhangs unverändert ausgeschnitten. Aufrufe:
- `python3 zweite_differenz.py <repo>`: neun Zeilen der Tabelle außer binär und 486er, je drei Normalisierungen, etwa 1 s.
- `python3 char2_check.py <repo>`: binäres 79er-Zertifikat, Test (25) über GF(2¹⁶).
- `node dump486.js check486.js <repo>/lean/YangBounds/KernsatzEnd.lean P b t z out.json` für (1009, 2, 3, 7) → `p1009.json`, (3, 2, 1, 1) → `p3.json`, (65521, 27, 46, 23) → `p65521.json`.
- `python3 check486_py.py <arbeitsverzeichnis>`: Brent-Lösbarkeit, §2/§3 über 𝔽₁₀₀₉, Fasern und Blockränge über 𝔽₃, etwa 60 s. Für 𝔽₆₅₅₂₁ dieselben Funktionen (`load`, `solve_outputs`, `analyse`) auf `p65521.json`.

Ausgaben (gekürzt):
```
q13 brent True {"m": 13, "r": 64, "k": 1, "ident5": true, "h0": 13, "h1": 25, "h2": 39, "delta2": 2, "dimkerW": 25, "s": 12, "dimE": 13, "dimP": 14, "rankPhi": 14, "PhiInH2": true, "ok7": true, "ok8": true, "inj": true, "ok10": true, "dimN": 37, "ok11": true, "ok12": true, "dimUcapN": 11, "ok15": true}
binary16: r = 79 k = 1 Brent over F_2: True
t = 8807 ranks (16, 31, 48) delta2 = 2 2k = 2
F_1009: products 486 outputs solvable (Brent): True
F_1009 analyse: {"m": 99, "r": 486, "k": 9, "ident5": true, "h0": 99, "h1": 189, "h2": 297, "delta2": 18, "dimkerW": 189, "s": 90, "dimE": 99, "dimP": 108, "rankPhi": 108, "PhiInH2": true, "ok7": true, "ok8": true, "inj": true, "ok10": true, "dimN": 279, "ok11": true, "ok12": true, "dimUcapN": 81, "ok15": true}
F_3: outputs solvable (Brent): True
F_3: old directions 63
F_3: directions tested 364 fibre == #old products for all: True []
F_3: blockwise output rank full for all 63 blocks: True []
F_65521 (b,t)=(27,46): Brent: True
```

### zweite_differenz.py
```python
"""Check Astra's second-difference inequality (10) and the conic step (11)-(15) on concrete
decompositions of <3,2,m> over a prime field F_P. Pure Python, exact modular arithmetic."""
import json, random, re, sys

P = 2147483647  # prime 2^31-1

def rank_basis(vecs, p):
    """Row-echelon basis (dict pivot->row) of the span of vecs mod p."""
    piv = {}
    for v in vecs:
        v = [x % p for x in v]
        for c, row in piv.items():
            if v[c]:
                f = v[c]
                v = [(a - f * b) % p for a, b in zip(v, row)]
        nz = next((i for i, x in enumerate(v) if x), None)
        if nz is None:
            continue
        inv = pow(v[nz], p - 2, p)
        v = [x * inv % p for x in v]
        for c in list(piv):
            row = piv[c]
            if row[nz]:
                f = row[nz]
                piv[c] = [(a - f * b) % p for a, b in zip(row, v)]
        piv[nz] = v
    return piv

def rank(vecs, p):
    return len(rank_basis(vecs, p))

def kernel(mat, ncols, p):
    """Basis of {x : mat x = 0}, mat given as list of rows."""
    piv = rank_basis(mat, p)
    free = [c for c in range(ncols) if c not in piv]
    out = []
    for f in free:
        x = [0] * ncols
        x[f] = 1
        for c, row in piv.items():
            x[c] = (-row[f]) % p
        out.append(x)
    return out

def cols(mat):  # list of rows -> list of columns
    return [list(c) for c in zip(*mat)] if mat else []

def matvec(M, v, p):
    return [sum(a * b for a, b in zip(row, v)) % p for row in M]

def diag_apply(d, colvecs, p):
    return [[a * x % p for a, x in zip(d, c)] for c in colvecs]

def matmul(A, B, p):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B))) % p for j in range(len(B[0]))]
            for i in range(len(A))]

def inv2(Q, p):
    a, b, c, d = Q[0][0], Q[0][1], Q[1][0], Q[1][1]
    det = (a * d - b * c) % p
    i = pow(det, p - 2, p)
    return [[d * i % p, -b * i % p], [-c * i % p, a * i % p]]

def inv3(M, p):
    aug = [list(M[i]) + [int(i == j) for j in range(3)] for i in range(3)]
    for c in range(3):
        r = next(r for r in range(c, 3) if aug[r][c] % p)
        aug[c], aug[r] = aug[r], aug[c]
        iv = pow(aug[c][c], p - 2, p)
        aug[c] = [x * iv % p for x in aug[c]]
        for r in range(3):
            if r != c and aug[r][c]:
                f = aug[r][c]
                aug[r] = [(x - f * y) % p for x, y in zip(aug[r], aug[c])]
    return [row[3:] for row in aug]

def transpose(M):
    return [list(r) for r in zip(*M)]

def brent_ok(dec, m, p):
    """Check sum_j A_j[a,b] B_j[b',c] C_j[a',c'] = delta(a,a')delta(b,b')delta(c,c')."""
    for a in range(3):
        for b in range(2):
            for b2 in range(2):
                for c in range(m):
                    for a2 in range(3):
                        for c2 in range(m):
                            s = sum(A[a][b] * B[b2][c] * C[a2][c2] for A, B, C in dec) % p
                            if s != int(a == a2 and b == b2 and c == c2):
                                return False
    return True

def analyse(dec, m, p, rng):
    r = len(dec)
    k = 5 * m - r
    while True:
        Q = [[rng.randrange(p) for _ in range(2)] for _ in range(2)]
        P3 = [[rng.randrange(p) for _ in range(3)] for _ in range(3)]
        if (Q[0][0] * Q[1][1] - Q[0][1] * Q[1][0]) % p == 0:
            continue
        try:
            P3i = inv3(P3, p)
        except StopIteration:
            continue
        Qi = inv2(Q, p)
        # transformed algorithm: A'_j = P3^T A_j Q^{-T}, B'_j = Q^T B_j, C'_j = P3^{-1} C_j
        new = []
        for A, B, C in dec:
            A2 = matmul(matmul(transpose(P3), A, p), transpose(Qi), p)
            B2 = matmul(transpose(Q), B, p)
            C2 = matmul(P3i, C, p)
            new.append((A2, B2, C2))
        if all(A2[0][0] for A2, _, _ in new):
            break
    # normalisation D(E00) = I
    norm = []
    for A2, B2, C2 in new:
        d = A2[0][0]; di = pow(d, p - 2, p)
        norm.append(([[x * di % p for x in row] for row in A2], [[x * d % p for x in row] for row in B2], C2))
    X = [A[1][0] for A, _, _ in norm]; Y = [A[2][0] for A, _, _ in norm]; Z = [A[0][1] for A, _, _ in norm]
    Xp = [A[1][1] for A, _, _ in norm]; Yp = [A[2][1] for A, _, _ in norm]
    Ucols = [[B[1][l] for _, B, _ in norm] for l in range(m)]   # U(e_l)
    Vcols = [[B[0][l] for _, B, _ in norm] for l in range(m)]   # V(e_l)
    W = [[C[a][c] for _, _, C in norm] for a in range(3) for c in range(m)]  # 3m x r
    res = {"m": m, "r": r, "k": k}
    # identities (5)
    def Wc(colvecs):
        return [matvec(W, c, p) for c in colvecs]
    def iota(i):
        return [[int(a == i and c == l) for a in range(3) for c in range(m)] for l in range(m)]
    zero = [[0] * (3 * m) for _ in range(m)]
    res["ident5"] = (Wc(Ucols) == zero and Wc(diag_apply(X, Ucols, p)) == zero and Wc(diag_apply(Y, Ucols, p)) == zero
                     and Wc(Vcols) == iota(0) and Wc(diag_apply(X, Vcols, p)) == iota(1) and Wc(diag_apply(Y, Vcols, p)) == iota(2)
                     and Wc(diag_apply(Z, Ucols, p)) == iota(0) and Wc(diag_apply(Xp, Ucols, p)) == iota(1)
                     and Wc(diag_apply(Yp, Ucols, p)) == iota(2))
    XU = diag_apply(X, Ucols, p); YU = diag_apply(Y, Ucols, p)
    H0 = Ucols; H1 = Ucols + XU + YU
    H2 = H1 + diag_apply(X, XU, p) + diag_apply(Y, XU, p) + diag_apply(Y, YU, p)
    h0, h1, h2 = rank(H0, p), rank(H1, p), rank(H2, p)
    res.update(h0=h0, h1=h1, h2=h2, delta2=h2 - 2 * h1 + h0)
    res["dimkerW"] = r - rank(W, p)
    s = h1 - h0
    # E = {u : G(u) in J}, G = V - Z U
    Gcols = [[(v - z * u) % p for v, z, u in zip(Vc, Z, Uc)] for Vc, Uc in zip(Vcols, Ucols)]
    Jb = list(rank_basis(H1, p).values())
    # u in E  <=>  sum u_l G_l = sum c_i J_i  ; kernel of [G | -J] projected to u
    big = cols(Gcols + [[(-x) % p for x in j] for j in Jb])  # rows = coordinates in F^r
    ker = kernel(big, m + len(Jb), p)
    Eb = list(rank_basis([v[:m] for v in ker], p).values())
    dimE = len(Eb)
    # P = {(u,v) in E^2 : X U u + Y U v in U}
    def Ucomb(u):
        return [sum(Ucols[l][j] * u[l] for l in range(m)) % p for j in range(r)]
    UE = [Ucomb(e) for e in Eb]
    gens = [diag_apply(X, [x], p)[0] for x in UE] + [diag_apply(Y, [x], p)[0] for x in UE]
    big2 = cols(gens + [[(-x) % p for x in c] for c in Ucols])
    ker2 = kernel(big2, 2 * dimE + m, p)
    Pcoef = list(rank_basis([v[:2 * dimE] for v in ker2], p).values())
    dimP = len(Pcoef)
    # Phi(u,v) = X G(u) + Y G(v) mod J
    def Gcomb(u):
        return [sum(Gcols[l][j] * u[l] for l in range(m)) % p for j in range(r)]
    phis = []
    for c in Pcoef:
        u = [sum(c[i] * Eb[i][l] for i in range(dimE)) % p for l in range(m)]
        v = [sum(c[dimE + i] * Eb[i][l] for i in range(dimE)) % p for l in range(m)]
        gu = diag_apply(X, [Gcomb(u)], p)[0]; gv = diag_apply(Y, [Gcomb(v)], p)[0]
        phis.append([(a + b) % p for a, b in zip(gu, gv)])
    rankPhi = rank(Jb + phis, p) - len(Jb)
    inH2 = rank(H2 + phis, p) == h2
    res.update(s=s, dimE=dimE, dimP=dimP, rankPhi=rankPhi, PhiInH2=inH2,
               ok7=dimE >= s + k, ok8=dimP >= s + 2 * k, inj=rankPhi == dimP, ok10=2 * k <= h2 - 2 * h1 + h0)
    # section 3: N = LJ + MJ
    a = rng.randrange(p); b = rng.randrange(p)
    Ld = [(x - a) % p for x in X]; Md = [(y - b) % p for y in Y]
    N = diag_apply(Ld, Jb, p) + diag_apply(Md, Jb, p)
    dimN = rank(N, p)
    NU = rank(N + Ucols, p)
    UcapN = dimN + m - NU
    res.update(dimN=dimN, ok11=dimN <= 2 * h1 - m, ok12=(NU == h2 and rank(N + Ucols + H2, p) == h2),
               dimUcapN=UcapN, ok15=(h2 - 2 * h1 + m) <= m - UcapN)
    return res

def digits(x, base, n):
    return [(x // base ** i) % base for i in range(n)]

def parse_lean_list(path, name):
    txt = open(path).read()
    i = txt.index("def " + name + " : List Term := [")
    body = txt[i:txt.index("]", i + len(name) + 25)]
    return [tuple(map(int, t)) for t in re.findall(r"\((\d+), (\d+), (\d+)\)", body)]

def decode(terms, m, base, read, p):
    dec = []
    for t1, t2, t3 in terms:
        a = [read(d) for d in digits(t1, base, 6)]
        b = [read(d) for d in digits(t2, base, 2 * m)]
        c = [read(d) for d in digits(t3, base, 3 * m)]
        A = [[a[i * 2 + j] % p for j in range(2)] for i in range(3)]
        B = [[b[kk * m + l] % p for l in range(m)] for kk in range(2)]
        C = [[c[i * m + q] % p for q in range(m)] for i in range(3)]
        dec.append((A, B, C))
    return dec

def scale(dec, s, p):
    si = pow(s, p - 2, p)
    return [(A, B, [[x * si % p for x in row] for row in C]) for A, B, C in dec]

if __name__ == "__main__":
    root = sys.argv[1]
    rng = random.Random(20261218)
    readq = lambda x: x // 2 if x % 2 == 0 else -(x // 2) - 1
    read5 = lambda x: x if x <= 2 else x - 5
    cases = []
    for nm, m in [("hk3", 3), ("hk4", 4), ("hk5", 5)]:
        cases.append((nm, m, decode(parse_lean_list(root + "/lean/YangBounds/PappusHopcroftKerr.lean", nm), m, 5, read5, P)))
    cases.append(("q13", 13, scale(decode(parse_lean_list(root + "/lean/YangBounds/PappusData13.lean", "q13"), 13, 256, readq, P), 16, P)))
    cases.append(("q14", 14, scale(decode(parse_lean_list(root + "/lean/YangBounds/PappusData14.lean", "q14"), 14, 256, readq, P), 8, P)))
    cases.append(("q15", 15, scale(decode(parse_lean_list(root + "/lean/YangBounds/PappusDyadic.lean", "q15"), 15, 256, readq, P), 8, P)))
    cases.append(("q16", 16, scale(decode(parse_lean_list(root + "/lean/YangBounds/PappusDyadic.lean", "q16"), 16, 256, readq, P), 8, P)))
    for nm, m, dec in cases:
        ok = brent_ok(dec, m, P)
        for trial in range(3):
            res = analyse(dec, m, P, rng)
            print(nm, "brent", ok, json.dumps(res))
```

### char2_check.py
```python
"""Characteristic-two check of (10) via Astra's rank test (25) on the binary 79-product
certificate binaryTerms16 (lean/YangBounds/PappusBinary16.lean), over GF(2^16)."""
import re, random, sys
POLY = 0x1100B  # x^16 + x^12 + x^3 + x + 1 (primitive)
EXP = [0] * (2 * 65535); LOG = [0] * 65536
v = 1
for i in range(65535):
    EXP[i] = v; LOG[v] = i
    v <<= 1
    if v & 0x10000: v ^= POLY
for i in range(65535, 2 * 65535): EXP[i] = EXP[i - 65535]
assert len(set(EXP[:65535])) == 65535
def mul(a, b): return 0 if a == 0 or b == 0 else EXP[LOG[a] + LOG[b]]
def inv(a): return EXP[65535 - LOG[a]]

def rank(rows):
    piv = {}
    for v in rows:
        v = list(v)
        for c, row in piv.items():
            if v[c]:
                f = v[c]; v = [a ^ mul(f, b) for a, b in zip(v, row)]
        nz = next((i for i, x in enumerate(v) if x), None)
        if nz is None: continue
        iv = inv(v[nz]); v = [mul(x, iv) for x in v]
        piv[nz] = v
    return len(piv)

root = sys.argv[1]; m = 16
txt = open(root + "/lean/YangBounds/PappusBinary16.lean").read()
body = txt[txt.index("def binaryTerms16"):txt.index("theorem binary16_check")]
terms = [tuple(map(int, t)) for t in re.findall(r"\((\d+), (\d+), (\d+)\)", body)]
dig = lambda x, n: [(x // 256 ** i) % 256 for i in range(n)]
dec = []
for t1, t2, t3 in terms:
    a, b, c = dig(t1, 6), dig(t2, 2 * m), dig(t3, 3 * m)
    assert set(a + b + c) <= {0, 1}
    dec.append(([[a[i * 2 + j] for j in range(2)] for i in range(3)],
                [[b[k * m + l] for l in range(m)] for k in range(2)],
                [[c[i * m + q] for q in range(m)] for i in range(3)]))
r = len(dec); k = 5 * m - r
ok = all((sum(A[a][b] * B[b2][c] * C[a2][c2] for A, B, C in dec) % 2) == int(a == a2 and b == b2 and c == c2)
         for a in range(3) for b in range(2) for b2 in range(2) for c in range(m) for a2 in range(3) for c2 in range(m))
print("binary16: r =", r, "k =", k, "Brent over F_2:", ok)
rng = random.Random(1)
for _ in range(3):
    t = rng.randrange(2, 65536)
    x = (1, t); y = (t, 1)  # x . y = 2t = 0 in characteristic two
    R0, R1, R2 = [], [], []
    for A, B, C in dec:
        av = [A[i][0] ^ mul(A[i][1], t) for i in range(3)]
        bv = [mul(y[0], B[0][l]) ^ mul(y[1], B[1][l]) for l in range(m)]
        q = [mul(av[0], av[0]), mul(av[0], av[1]), mul(av[0], av[2]), mul(av[1], av[1]), mul(av[1], av[2]), mul(av[2], av[2])]
        R0.append(bv); R1.append([mul(s, w) for s in av for w in bv]); R2.append([mul(s, w) for s in q for w in bv])
    h0, h1, h2 = rank(R0), rank(R1), rank(R2)
    print("t =", t, "ranks", (h0, h1, h2), "delta2 =", h2 - 2 * h1 + h0, "2k =", 2 * k)
```

### dump486.js
```js
'use strict';
// Loads the `assemble` function from Dot's check486.js unchanged and dumps the 486 products.
const fs=require('node:fs');
const src=fs.readFileSync(process.argv[2],'utf8');
const lean=fs.readFileSync(process.argv[3],'utf8');
const body=src.split("const audit =")[0].split("const assemble =")[1];
const assemble=eval("("+body.trim().replace(/;\s*$/,"")+")");
const [P,b,t,z]=process.argv.slice(4).map(Number);
const A=assemble(P,b,t,z);
fs.writeFileSync(process.argv[8],JSON.stringify({P,b,t,L:A.L,B:A.B}));
console.log(P,b,t,A.L.length,A.a1,A.R);
```

### check486_py.py
```python
"""Independent re-check of Dot's 486-product construction (products dumped by Dot's own
`assemble`): solve for the output coefficients, check the Brent equations, run Astra's
section-2/3 quantities, and over F_3 recount all 364 fibres and the blockwise output rank."""
import json, random, sys, itertools
import numpy as np
sys.path.insert(0, sys.argv[1])
from zweite_differenz import analyse

def gf_rank_and_solve(M, p, rhs=None):
    """Row-reduce M (rows x n) mod p with numpy; return rank, and if rhs (rows x k) given,
    solve M^T-style? -- here: generic elimination on augmented matrix."""
    A = M.copy() % p
    if rhs is not None:
        A = np.concatenate([A, rhs % p], axis=1)
    rows, n = A.shape[0], M.shape[1]
    r = 0; pivs = []
    for c in range(n):
        nz = np.nonzero(A[r:, c])[0]
        if len(nz) == 0:
            continue
        i = r + nz[0]
        A[[r, i]] = A[[i, r]]
        inv = pow(int(A[r, c]), p - 2, p)
        A[r] = (A[r] * inv) % p
        col = A[:, c].copy(); col[r] = 0
        nzr = np.nonzero(col)[0]
        if len(nzr):
            A[nzr] = (A[nzr] - np.outer(col[nzr], A[r])) % p
        pivs.append(c); r += 1
        if r == rows:
            break
    return r, A, pivs

def load(path):
    d = json.load(open(path)); p = d["P"]
    m = 99
    Ls = [np.array([[g[a], h[a]] for a in range(3)], dtype=np.int64) for g, h in (x for x in d["L"])]
    Bs = [np.array(x, dtype=np.int64) for x in d["B"]]
    return p, m, Ls, Bs

def solve_outputs(p, m, Ls, Bs):
    # product j as 6 x 2m tensor flattened; slice (a,c) = sum_b E_ab (x) E_bc
    prods = np.array([np.outer(A.reshape(-1), B.reshape(-1)).reshape(-1) for A, B in zip(Ls, Bs)], dtype=np.int64) % p
    r = len(prods)
    slices = np.zeros((3 * m, 6 * 2 * m), dtype=np.int64)
    for a in range(3):
        for c in range(m):
            for b in range(2):
                slices[a * m + c, (a * 2 + b) * (2 * m) + (b * m + c)] = 1
    # solve prods^T C = slices^T : unknown C (r x 3m)
    rk, Aug, pivs = gf_rank_and_solve(prods.T.copy(), p, slices.T.copy())
    assert rk == r, ("products dependent", rk)
    # consistency: rows below rank must have zero rhs
    consistent = not np.any(Aug[rk:, r:] % p)
    C = Aug[:r, r:] % p  # pivots are 0..r-1 since rank = r and columns ordered
    assert pivs == list(range(r))
    return prods, C, consistent

def main():
    wd = sys.argv[1]
    # ---- mod 1009
    p, m, Ls, Bs = load(wd + "/p1009.json")
    prods, C, cons = solve_outputs(p, m, Ls, Bs)
    print("F_1009: products", len(Ls), "outputs solvable (Brent):", cons)
    dec = [([[int(x) for x in row] for row in A], [[int(x) for x in row] for row in B],
            [[int(C[j, a * m + c]) for c in range(m)] for a in range(3)]) for j, (A, B) in enumerate(zip(Ls, Bs))]
    rng = random.Random(7)
    for _ in range(2):
        print("F_1009 analyse:", json.dumps(analyse(dec, m, p, rng)))
    # ---- F_3
    p, m, Ls, Bs = load(wd + "/p3.json")
    prods, C, cons = solve_outputs(p, m, Ls, Bs)
    print("F_3: outputs solvable (Brent):", cons)
    left = np.array([A.reshape(-1) for A in Ls], dtype=np.int64) % 3   # r x 6
    Bf = np.array([B.reshape(-1) for B in Bs], dtype=np.int64) % 3     # r x 198
    def normdir(v):
        v = [int(x) % 3 for x in v]; i = next(k for k, x in enumerate(v) if x)
        inv = v[i]  # 1 or 2, self-inverse mod 3
        return tuple(x * inv % 3 for x in v)
    olddir = {}
    for j in range(len(Ls)):
        olddir.setdefault(normdir(left[j]), []).append(j)
    print("F_3: old directions", len(olddir))
    dirs = [normdir(v) for v in itertools.product(range(3), repeat=6) if any(v)]
    dirs = sorted(set(dirs))
    bad = []
    for a in dirs:
        pc = next(k for k, x in enumerate(a) if x)
        blocks = []
        for i in range(6):
            if i == pc: continue
            coef = (a[pc] * left[:, i] - a[i] * left[:, pc]) % 3        # r
            blocks.append((Bf * coef[:, None]).T)                       # 198 x r
        M = np.concatenate(blocks, axis=0) % 3
        rk, _, _ = gf_rank_and_solve(M, 3)
        fib = len(Ls) - rk
        exp = len(olddir.get(a, []))
        if fib != exp:
            bad.append((a, fib, exp))
    print("F_3: directions tested", len(dirs), "fibre == #old products for all:", not bad, bad[:5])
    # blockwise output rank
    worst = []
    for a, js in olddir.items():
        rk, _, _ = gf_rank_and_solve(C[js].copy(), 3)
        if rk != len(js): worst.append((a, len(js), rk))
    print("F_3: blockwise output rank full for all", len(olddir), "blocks:", not worst, worst[:5])
    print("F_3: block sizes", sorted(len(v) for v in olddir.values()))

main()
```

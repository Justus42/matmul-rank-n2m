Außerhalb der Stufen, ungeprüft, kein Status.

# Träger-Rang-Diagnose an vorhandenen Verfahren für ⟨3,2,m⟩ über GF(2) und GF(3)

Auftrag außerhalb der Stufen: Test (9) aus §4 von `erkundung/n2n/chatgpt-spektralprinzip-n3.md`
an vorhandenen Zerlegungen messen. Gesucht wurde nichts, kein neues Verfahren, kein Einzelrang.
Alle Zahlen unten sind Rechenergebnisse an den genannten Dateien. Sie sind keine Aussagen über
Schranken, und dieser Bericht zieht keine Schlüsse auf Schranken.

## 1. Lesestand und Offenlegung

- Gelesen: `CLAUDE.md`, aus `erkundung/n2n/chatgpt-spektralprinzip-n3.md` die Abschnitte §1, §2.2 und §4
  (die ganze Datei lag beim Lesen offen vor, verwendet habe ich diese drei Abschnitte),
  `erkundung/katalog-export/bericht.md`, `erkundung/katalog-export/bausteine/*.json` und
  `erkundung/katalog-export/pruefe.py`. `pruefe.py` wird von `verfahren.py` importiert.
- Die Datei `chatgpt-spektralprinzip-n3.md` liegt auf `main` (Stand `b6c5034`) nicht vor. Gelesen habe ich
  sie vom Zweig `begleitchat-spektralprinzip-n3` (Commit `d06d487`, Blob `27c61ec`).
- `erkundung/flipgraph/` gibt es auf `main` (`b6c5034`) nicht. Unter den Zweignamen des Repos fand
  ich keinen, der dazu passt. Deshalb gibt es keine zusätzlichen Verfahren aus dieser Quelle.
- Nur gesehen, nicht gelesen und nicht verwendet:
  - die Ausgaben von `git log`/`git status`, darunter Betreffzeilen von Merges auf `main`;
  - die Dateiliste von `git diff --stat` zwischen `main` und dem Zweig oben. Darin stehen `LOG.md`,
    `erkundung/begleitchat-uebergabe.md` und eine Lesenotiz zum Spektralprinzip;
  - die Dateinamen in `erkundung/n2n/`, `erkundung/katalog-export/` und unter
    `erkundung/steigung-fuenf/pappus/f2-flipgraph/`. Diese Namen erschienen beim Suchen nach
    „flipgraph“.
- Nicht gelesen: `PROTOKOLL.md`, `STATUS.md`, `LOG.md`, `pruefvermerke/`, `archiv/`, `versuche/`,
  `dekodiere.py` und `baue.py`.
- Ins Projektgedächtnis habe ich nichts geschrieben. Eingeblendet wurde mir nur `CLAUDE.md` und der
  übliche Sitzungsrahmen.

## 2. Verfahren

| Name | K | m | r | Herkunft | Prüfung über K |
|---|---|---:|---:|---|---|
| binaryTerms16 | GF(2) | 16 | 79 | `bausteine/3x2x16-r79-gf2-binaryTerms16.json` | `pruefe.py`: OK |
| terms17 | GF(2) | 17 | 84 | `bausteine/3x2x17-r84-gf2-terms17.json` | OK |
| binaryTerms18 | GF(2) | 18 | 89 | `bausteine/3x2x18-r89-gf2-binaryTerms18.json` | OK |
| gf3_25 | GF(3) | 25 | 123 | `bausteine/3x2x25-r123-gf3-gf3_25.json` | OK |
| q13 mod 3 | GF(3) | 13 | 64 | ℤ[1/2]-Baustein `q13` modulo 3 → `mod3/3x2x13-r64-gf3mod3-q13.json` | OK |
| q14 mod 3 | GF(3) | 14 | 69 | `q14` modulo 3 → `mod3/…-q14.json` | OK |
| q15 mod 3 | GF(3) | 15 | 74 | `q15` modulo 3 → `mod3/…-q15.json` | OK |
| q16 mod 3 | GF(3) | 16 | 79 | `q16` modulo 3 → `mod3/…-q16.json` | OK |

Bei der Reduktion modulo 3 wird jeder Eintrag a/b zu a·b⁻¹ mod 3 (1/2 = 2). Die vier reduzierten
Zerlegungen liegen als JSON im Format des Katalog-Exports unter `mod3/`. `python3
../katalog-export/pruefe.py mod3/` meldet für alle vier „Brent-Gleichungen … verletzt 0 → OK“
(`ausgabe/verfahren.txt`). Kein Summand bekommt modulo 3 einen Nullfaktor. Die
ℤ[1/2]-Bausteine sind keine eigens über GF(3) gefundenen Verfahren, sondern Reduktionen von
Verfahren der Charakteristik 0. `binaryTerms16` und `q16 mod 3` haben dasselbe Format und denselben
Rang (m = 16, r = 79).

## 3. Methode

Konvention wie im Export: A·B = Σ_t ⟨α_t, A⟩⟨β_t, B⟩ w_t mit α_t 3×2 (`u`), β_t 2×m (`v`) und
w_t 3×m. Es ist K = GF(p) und F = K(z).

1. **Linke Pencils.** a_t(x) = Σ_i x_i (α_t(i,0) + z α_t(i,1)), also A_t = α_t(·,0) und
   C_t = α_t(·,1) in K³. Bestimmt werden der Rang der 3×2-Matrix (A_t, C_t) über K und die Menge der
   projektiven Richtungen u ∈ P²(K) mit A_t·u = C_t·u = 0, das heißt a_t(u) = 0 in F. Die
   Richtungen werden durch ihren normierten Vertreter bezeichnet (erste Koordinate ≠ 0 gleich 1,
   geschrieben als Ziffernfolge, etwa `012` = (0,1,2)). Über GF(2) sind es 7 Richtungen, über GF(3)
   13.
2. **Rechte Auswertung.** B ist die r×m-Matrix über K[z] mit Zeile t = β_t(1,·) − z β_t(0,·). Für
   jede Menge U von Richtungen ist R_U = {t : kein u ∈ U annulliert a_t} und λ_U = Rang über F der
   Zeilen R_U von B.
   - **Exakter Rang über K(z):** `gfpoly.rank_bareiss`. Das ist fraktionsfreie Elimination nach
     Bareiss über K[z] mit voller Pivotsuche. Polynome über GF(2) sind als Bitmuster dargestellt,
     über GF(3) bitweise zerlegt. Jede Division durch den vorigen Pivot wird als exakt geprüft
     (Assertion).
   - **Kontrolle:** derselbe Rang an zwei zufälligen Stellen z aus GF(2²⁰) bzw. GF(3¹³), mit
     Zech-Logarithmen. Moduln stehen in `ausgabe/lauf-diagnose.txt`, Saat 20261214.
   - **Mengen:** alle Zweier- und Dreiermengen (21 + 35 über GF(2), 78 + 286 über GF(3)). Zum
     Vergleich zusätzlich Einer- und Vierermengen. Die Vierermengen sind über GF(3) wichtig, weil
     eine projektive Gerade dort 4 Punkte hat, über GF(2) aber 3.
3. **Ausgabe je Verfahren** (`ausgabe/<name>.txt`): Häufigkeitstabelle der linken Klassen,
   außerdem für jede Mengengröße min λ_U, λ/m, alle minimierenden Mengen, |R_U| dort und die
   Verteilungen von λ_U und |R_U|. Am Ende steht die vollständige Liste aller Mengen mit |R_U|,
   λ_U, den Kontrollrängen und der Markierung „kollinear“. Zusammenfassung maschinenlesbar in
   `ausgabe/diagnose.json`, Tabellen in `ausgabe/tabellen.md`.
4. **Optional, Normalform nach §1** (`normalform.py`). Gerechnet für alle acht Verfahren, weil es
   je Verfahren nur Sekunden dauert. Es gilt f_x(y) = a(x) ⊙ B(y) und J = f_{x₀}(Y). Berechnet wird:
   - rank f_{x₀} = m, also dim J = m;
   - l = rank[f_{e₁} f_{e₂} f_{e₃}] − m. Die Summe aller f_x(Y) ist J + F₁(Y) + F₂(Y) und hängt nicht
     von x₀ ab;
   - G = [[f_{x₁}, −f_{x₀}, 0], [f_{x₂}, 0, −f_{x₀}]] (2r × 3m). Da f_{x₀} injektiv ist, gilt
     ker G ≅ N = ker F₁ ∩ ker F₂, also d = 3m − rank G und h = m − d;
   - Δ = 2h − l und M = r − 4m.

   Für x₀ wurden vier explizite Vektoren aus K[z]³ gewählt: (1, z², z⁴), (z⁴, 1, z²), (z², z⁴, 1) und
   (1, z³, z⁷). Ergänzt wird jeweils durch zwei Einheitsvektoren. Weil die Exponenten Abstand ≥ 2
   haben, gilt a_t(x₀) ≠ 0 für jedes t mit α_t ≠ 0. Für diese x₀ sind alle Ränge exakt über K(z).
   Ein generisches x₀ (unabhängig von z) ist nur **geschätzt**: z und x₀ zufällig aus GF(p^k),
   je drei Stellen. ρ = max_x rk(f_x mod J) ist nur an einem zufälligen x geschätzt.
   Danach wird für alle Zweier- und Dreiermengen der Schlupf (k−2)Δ + λ_U − d in (9) ausgegeben.
   Dazu kommen als reine Ja/Nein-Werte die Ungleichungen (1), (4), (6), l ≤ M und h ≤ m.

## 4. Kontrollen

- `selbsttest.py` (`ausgabe/selbsttest.txt`): Polynomarithmetik über GF(2) und GF(3) gegen
  naive Listenarithmetik, je 3000 Proben. Dazu `rank_bareiss` gegen den Rang an einer
  Zufallsstelle für je 200 zufällige Pencils niedrigen Rangs. Alles gleich.
- Konvention: Σ_t a_t(e_i) B_t(e_k) w_t = 0 in K[z]³ˣᵐ für alle i, k. Das folgt aus (xp)(vyᵀ) = 0
  mit pv = 0. In allen acht Verfahren gibt es 0 verletzte Einträge.
- Rang der vollen Matrix B über K(z) ist jeweils m, in der Kontrolle ebenso.
- Rang von W (3m × r über K) ist jeweils 3m, also ist W surjektiv.
- Exakter Rang gegen Kontrollrang an zwei Zufallsstellen: **0 Abweichungen** in allen 8 × (alle
  Mengengrößen) Rechnungen (`control_deviations` in `ausgabe/diagnose.json`).
- Normalform: Für alle vier expliziten x₀ ergeben sich dieselben l, h, d, Δ, und es ist jeweils
  Träger r/r. Die drei Zufallsstellen mit generischem x₀ liefern dieselben l, h, d.
- Summe der annullierten Koordinaten über alle Richtungen = (q+1)·#Rang 1 + #Rang 2. Das stimmt
  in allen acht Verfahren (203, 216, 229, 411, 214, 231, 248, 265). Kein linker Faktor hat Rang 0.

## 5. Ergebnisse

Zu „Dreier-Minimierer kollinear“: „ja“ heißt, das Minimum wird nur an kollinearen Mengen angenommen.
„nein“ heißt, nur an nicht kollinearen. „teils“ heißt, an beiden. Über GF(2) sind kollineare
Dreiermengen ganze Geraden. Über GF(3) sind es drei der vier Punkte einer Geraden.

Tabelle 1: linke Pencils

| Verfahren | K | m | r | Rang 1 | Rang 2 | Rang 2 − m | Richtungen | annihilierte Koordinaten je Richtung (min … max) | Richtung(en) mit den wenigsten |
|---|---|---:|---:|---:|---:|---:|---:|---|---|
| binaryTerms16 | GF(2) | 16 | 79 | 62 | 17 | 1 | 7 | 22 … 34 | 001 |
| terms17 | GF(2) | 17 | 84 | 66 | 18 | 1 | 7 | 24 … 36 | 001 |
| binaryTerms18 | GF(2) | 18 | 89 | 70 | 19 | 1 | 7 | 26 … 38 | 001 |
| gf3_25 | GF(3) | 25 | 123 | 96 | 27 | 2 | 13 | 6 … 42 | 112 |
| q13 mod 3 | GF(3) | 13 | 64 | 50 | 14 | 1 | 13 | 2 … 22 | 112 |
| q14 mod 3 | GF(3) | 14 | 69 | 54 | 15 | 1 | 13 | 6 … 24 | 111 |
| q15 mod 3 | GF(3) | 15 | 74 | 58 | 16 | 1 | 13 | 0 … 26 | 112 |
| q16 mod 3 | GF(3) | 16 | 79 | 62 | 17 | 1 | 13 | 2 … 26 | 112 |

Tabelle 2: Restträgerränge λ_U (exakt über K(z))

| Verfahren | K | m | min λ, Zweiermengen | λ/m | minimierende Zweiermengen | min λ, Dreiermengen | λ/m | minimierende Dreiermengen | \|R_U\| dort | Dreier-Minimierer kollinear | Anteil λ_U = m (Zweier / Dreier) |
|---|---|---:|---:|---:|---|---:|---:|---|---|---|---|
| binaryTerms16 | GF(2) | 16 | 15 | 15/16 = 0.938 | {010,100}; {010,111}; {100,111}; {101,111} | 7 | 7/16 = 0.438 | {010,101,111} | 7 | ja | 17/21 / 9/35 |
| terms17 | GF(2) | 17 | 15 | 15/17 = 0.882 | {011,101}; {011,111} | 8 | 8/17 = 0.471 | {010,101,111}; {011,100,111}; {011,101,110} | 8 | ja | 18/21 / 9/35 |
| binaryTerms18 | GF(2) | 18 | 16 | 8/9 = 0.889 | {011,101} | 9 | 1/2 = 0.500 | {010,101,111}; {011,100,111}; {011,101,110} | 9 | ja | 16/21 / 7/35 |
| gf3_25 | GF(3) | 25 | 25 | 1 = 1.000 | alle 78 | 18 | 18/25 = 0.720 | {011,111,121} | 39 | nein | 78/78 / 213/286 |
| q13 mod 3 | GF(3) | 13 | 13 | 1 = 1.000 | alle 78 | 8 | 8/13 = 0.615 | {012,100,121} | 8 | ja | 78/78 / 231/286 |
| q14 mod 3 | GF(3) | 14 | 14 | 1 = 1.000 | alle 78 | 12 | 6/7 = 0.857 | {011,101,120}; {012,100,121}; {012,102,120}; {101,110,120} | 14, 16, 19, 23 | teils | 78/78 / 234/286 |
| q15 mod 3 | GF(3) | 15 | 15 | 1 = 1.000 | alle 78 | 10 | 2/3 = 0.667 | {011,101,120}; {012,100,121} | 10 | ja | 78/78 / 240/286 |
| q16 mod 3 | GF(3) | 16 | 16 | 1 = 1.000 | alle 78 | 10 | 5/8 = 0.625 | {012,100,121} | 10 | ja | 78/78 / 241/286 |

Tabelle 3: Verteilung von λ_U

| Verfahren | K | m | Zweiermengen λ:Anzahl | Dreiermengen λ:Anzahl |
|---|---|---:|---|---|
| binaryTerms16 | GF(2) | 16 | 15:4, 16:17 | 7:1, 8:1, 9:1, 10:2, 11:6, 12:4, 13:5, 14:5, 15:1, 16:9 |
| terms17 | GF(2) | 17 | 15:2, 16:1, 17:18 | 8:3, 10:1, 12:10, 13:2, 14:7, 15:1, 16:2, 17:9 |
| binaryTerms18 | GF(2) | 18 | 16:1, 17:4, 18:16 | 9:3, 11:3, 12:4, 13:2, 14:3, 15:6, 16:5, 17:2, 18:7 |
| gf3_25 | GF(3) | 25 | 25:78 | 18:1, 20:3, 21:6, 22:14, 23:9, 24:40, 25:213 |
| q13 mod 3 | GF(3) | 13 | 13:78 | 8:1, 10:4, 11:7, 12:43, 13:231 |
| q14 mod 3 | GF(3) | 14 | 14:78 | 12:4, 13:48, 14:234 |
| q15 mod 3 | GF(3) | 15 | 15:78 | 10:2, 12:2, 13:17, 14:25, 15:240 |
| q16 mod 3 | GF(3) | 16 | 16:78 | 10:1, 12:1, 14:22, 15:21, 16:241 |

Tabelle 4 (Zusatz): Einer- und Vierermengen, kollineare Mengen

| Verfahren | K | min λ Einer | min λ Vierer | λ/m | min λ Dreier kollinear / nicht kollinear | min λ Vierer kollinear (= ganze Gerade über GF(3)) / nicht kollinear |
|---|---|---:|---:|---:|---|---|
| binaryTerms16 | GF(2) | 16 | 4 | 1/4 = 0.250 | 7 / 10 | – / 4 |
| terms17 | GF(2) | 17 | 4 | 4/17 = 0.235 | 8 / 10 | – / 4 |
| binaryTerms18 | GF(2) | 18 | 5 | 5/18 = 0.278 | 9 / 11 | – / 5 |
| gf3_25 | GF(3) | 25 | 15 | 3/5 = 0.600 | 20 / 18 | 16 / 15 |
| q13 mod 3 | GF(3) | 13 | 6 | 6/13 = 0.462 | 8 / 10 | 8 / 6 |
| q14 mod 3 | GF(3) | 14 | 9 | 9/14 = 0.643 | 12 / 12 | 9 / 9 |
| q15 mod 3 | GF(3) | 15 | 8 | 8/15 = 0.533 | 10 / 13 | 10 / 8 |
| q16 mod 3 | GF(3) | 16 | 8 | 1/2 = 0.500 | 10 / 14 | 10 / 8 |

Tabelle 5 (optional): Normalform und Schlupf in (9)

| Verfahren | K | m | r | M = r − 4m | l | h | d = m − h | Δ = 2h − l | ρ (Schätzung) | min Schlupf (9), k = 2 | min Schlupf (9), k = 3 | gleich bei allen x0 | Zufallsstellen gleich |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| binaryTerms16 | GF(2) | 16 | 79 | 15 | 15 | 11 | 5 | 7 | 11 | 10 | 9 | ja | ja |
| terms17 | GF(2) | 17 | 84 | 16 | 16 | 12 | 5 | 8 | 12 | 10 | 11 | ja | ja |
| binaryTerms18 | GF(2) | 18 | 89 | 17 | 17 | 13 | 5 | 9 | 13 | 11 | 13 | ja | ja |
| gf3_25 | GF(3) | 25 | 123 | 23 | 23 | 19 | 6 | 15 | 19 | 19 | 27 | ja | ja |
| q13 mod 3 | GF(3) | 13 | 64 | 12 | 12 | 10 | 3 | 8 | 10 | 10 | 13 | ja | ja |
| q14 mod 3 | GF(3) | 14 | 69 | 13 | 13 | 11 | 3 | 9 | 11 | 11 | 18 | ja | ja |
| q15 mod 3 | GF(3) | 15 | 74 | 14 | 14 | 12 | 3 | 10 | 12 | 12 | 17 | ja | ja |
| q16 mod 3 | GF(3) | 16 | 79 | 15 | 15 | 13 | 3 | 11 | 13 | 13 | 18 | ja | ja |

## 6. Vergleich GF(2) gegen GF(3), beschreibend

| Merkmal | GF(2): binaryTerms16, terms17, binaryTerms18 | GF(3): gf3_25, q13 … q16 mod 3 |
|---|---|---|
| r | 5m − 1 | 5m − 1 (q13 … q16 mod 3), 5m − 2 (gf3_25) |
| Rang-2-Koordinaten | m + 1 | m + 1 (q-Reihe), m + 2 (gf3_25) |
| Rang-1-Koordinaten | r − m − 1 (je drei annullierende Richtungen) | r − m − 1 bzw. r − m − 2 (je vier) |
| Richtung mit den wenigsten annullierten Koordinaten | 001 (22, 24, 26); 001 ist bei keiner Rang-2-Koordinate die annullierende Richtung | meist 112 (6, 2, 0, 2), bei q14 mod 3 die 111 (6); in q15 mod 3 annulliert 112 keine Koordinate |
| min λ_U, Zweiermengen | m − 1, m − 2, m − 2 (λ/m 0,94; 0,88; 0,89) | m bei allen 78 Paaren in allen fünf Verfahren |
| Anteil der Zweiermengen mit λ_U = m | 17/21, 18/21, 16/21 | 78/78 |
| min λ_U, Dreiermengen | 7, 8, 9 (jeweils m − 9; λ/m 0,44; 0,47; 0,50) | 18, 8, 12, 10, 10 (λ/m 0,72; 0,62; 0,86; 0,67; 0,63) |
| Anteil der Dreiermengen mit λ_U = m | 9/35, 9/35, 7/35 | 213 … 241 von 286 |
| Lage der Dreier-Minimierer | stets ganze Geraden; dort \|R_U\| = λ_U | meist drei Punkte einer Geraden (q13, q15, q16); bei gf3_25 nicht kollinear; bei q14 beides |
| min λ_U, Vierermengen (Zusatz) | 4, 4, 5 | 15, 6, 9, 8, 8 |
| d (Normalform, optional) | 5, 5, 5 | 6, 3, 3, 3, 3 |
| Δ | 7, 8, 9 | 15, 8, 9, 10, 11 |
| l | = M = m − 1 | = M (23; 12 … 15) |
| min Schlupf in (9), k = 2 / k = 3 | 10/9, 10/11, 11/13 | 19/27, 10/13, 11/18, 12/17, 13/18 |

Beschreibende Anmerkungen, ohne Folgerung:

- Über jedem F_q wird eine Koordinate mit linkem Rang 1 von allen Punkten einer projektiven
  Geraden annulliert. Zwei Geraden in P² schneiden sich. Ist U eine ganze Gerade, so enthält R_U
  deshalb nur Koordinaten mit Rang 2, deren Richtung nicht auf U liegt. Über GF(2) hat eine Gerade
  drei Punkte und liegt damit im Dreiertest. Über GF(3) hat sie vier Punkte und liegt erst im
  Vierertest (Zusatz). In den drei GF(2)-Verfahren werden die Dreier-Minima genau an solchen Geraden
  angenommen, und B hat dort vollen Zeilenrang (|R_U| = λ_U).
- Über GF(3) ist die Rang-2-Anzahl ebenfalls m + 1 bzw. m + 2. Bei den ganzen Geraden (Vierermengen,
  kollinear) liegt min λ_U bei 16, 8, 9, 10, 10. Bei q13, q15 und q16 mod 3 ist das dasselbe wie das
  Dreier-Minimum.
- Die drei GF(2)-Verfahren haben dasselbe d = 5. In der q-Reihe mod 3 ist d = 3. ρ ist nur geschätzt
  und fällt in allen acht Fällen mit h zusammen.
- In keinem der acht Verfahren und bei keiner Zweier- oder Dreiermenge ist der Schlupf in (9) bei
  den expliziten x₀ negativ. Auch (1), (4), (6), l ≤ M und h ≤ m gelten dort zahlenmäßig.
- Die Minima über alle Mengen einer Größe bleiben gleich, wenn man GL₃(K) auf den linken Faktor
  wirken lässt (Basiswechsel in x). Die Bezeichnungen der einzelnen Richtungen hängen dagegen von der
  Koordinatenwahl der Dateien ab.

## 7. Offene Punkte

1. **Generisches x₀.** l, h, d und Δ sind exakt über K(z) nur für die vier expliziten x₀ aus K[z]³.
   Für x₀ mit über K(z) unabhängigen Koordinaten liegen nur Zufallsstellen vor (je drei, alle
   gleich). Eine exakte Rechnung bräuchte weitere Unbestimmte.
2. **ρ und δ** sind nur an einem zufälligen x geschätzt, nicht exakt bestimmt.
3. **Auswahl der Verfahren.** Es sind nur die vom Auftrag genannten Dateien. Die
   F₂(t)-Bausteine (`terms13` … `terms16`, `poly25`), die Hopcroft-Kerr-Bausteine,
   `gf3_15`/`gf3_16` und GF(4)-Verfahren sind nicht dabei. Die q-Reihe mod 3 ist eine Reduktion von
   Verfahren der Charakteristik 0. Woher die GF(2)-Bausteine stammen (Flip-Graph oder nicht), habe
   ich nicht nachgelesen. `erkundung/flipgraph/` gibt es nicht.
4. **Unterschiedliche Breiten.** GF(2) hat m = 16 … 18, GF(3) hat m = 13 … 16 und 25. Ein direkter
   Paarvergleich bei gleichem (m, r) gibt es nur für binaryTerms16 gegen q16 mod 3.
5. **Keine Gegenüberstellung mit den bedingten Schwellen aus §4.** Der Auftrag verlangt nur
   Beschreibung. Ob die Ableitungen in §1, §2.2 und §4 stimmen, wurde hier nicht geprüft. Dass in den
   acht Fällen kein Schlupf negativ ist, ist kein Beleg dafür.
6. **Kontrollrang.** Die Zufallsstellen schätzen den Rang nur nach unten ab. Sie dienen nur der
   Kontrolle. Maßgeblich ist der Bareiss-Rang.

## 8. Dateien und Aufruf

| Datei | Inhalt |
|---|---|
| `gfpoly.py` | Polynome über GF(2), GF(3); Bareiss-Rang über K(z); GF(p^k) mit Zech-Logarithmen |
| `verfahren.py` | lädt die Verfahren, reduziert die ℤ[1/2]-Bausteine modulo 3, schreibt `mod3/`, prüft mit `pruefe.py` |
| `diagnose.py` | Schritte 1–3 und Kontrollen; schreibt `ausgabe/<name>.txt`, `ausgabe/diagnose.json` |
| `normalform.py` | optionaler Teil; schreibt `ausgabe/normalform.json` (Bildschirmausgabe in `ausgabe/normalform.txt`) |
| `tabelle.py` | erzeugt `ausgabe/tabellen.md` aus den beiden JSON-Dateien |
| `selbsttest.py` | Selbsttest der Arithmetik und des Rangverfahrens |
| `mod3/*.json` | q13 … q16 modulo 3 im Format des Katalog-Exports |
| `ausgabe/` | alle Ausgaben, darunter `lauf-diagnose.txt` und `verfahren.txt` |

Aufruf im Verzeichnis `erkundung/diagnose/`. Nur die Standardbibliothek von Python 3.8 oder neuer
wird gebraucht.

```bash
python3 verfahren.py > ausgabe/verfahren.txt
```

```bash
python3 diagnose.py > ausgabe/lauf-diagnose.txt
```

```bash
python3 normalform.py > ausgabe/normalform.txt
```

```bash
python3 tabelle.py
```

```bash
python3 selbsttest.py > ausgabe/selbsttest.txt
```

```bash
python3 ../katalog-export/pruefe.py mod3/
```

Laufzeiten hier: `diagnose.py` etwa 32 s (davon rund 15 s für den Aufbau von GF(2²⁰) und GF(3¹³)),
`normalform.py` etwa 64 s, die übrigen Skripte unter 10 s. Jeder Rechenblock dauerte unter
30 Minuten. Es gab keine Fremdmodell-Anfragen, keine Subagenten und keine Einreichung.

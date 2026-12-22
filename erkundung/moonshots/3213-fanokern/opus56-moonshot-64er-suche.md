Außerhalb der Stufen, ungeprüft, kein Status.

# opus56-moonshot-64er-suche: Suche nach einem binären 64er für ⟨3,2,13⟩ von der Konstruktionsseite

- **Auftrag:** `erkundung/moonshots/3213-fanokern/auftrag-opus56-moonshot-64er-suche.md`.
- **Lesestand:** `7eefb7f` (7eefb7ff05d39eaed2a17c0de43ad54c927c6327, Merge von PR #1890). Das ist der erste Commit auf `main`, der den Auftrag enthält. Während der Arbeit kam auf `main` noch `1465857` hinzu, mit `chatgpt-13-3-pi-zwei-schluss`. Ich habe diesen Stand nicht eingearbeitet.
- **Gelesen:** `CLAUDE.md`, `PROTOKOLL.md` (11.3), `versuche/` (besonders `V-FB-flip-bewertung.md` und `V-M13-beweisarchitektur.md`), der Auftrag, `chatgpt-13-3-pi-zwei.md`, `chatgpt-13-3-pi-zwei-rest.md`, `fable-beweisarchitektur-m13.md` mit `spann.py`, `kern.py` und `gf2.py`, `chatgpt-3213-binaer-struktur.md`, `chatgpt-moonshot-b64.md`, `antigravity-fano-sat-f2-l14.md`, `fable-pappus-mechanismus.md` und `claudecode-f2-flipgraph.md`. Alles davon ist ungeprüft. Ich übernehme daraus nur die Fragestellung und die Bezeichnungen.
- **Programme und Ausgaben:** `erkundung/moonshots/3213-fanokern/opus56-moonshot-64er-suche/`. Dort reproduziert `run.sh` alle Läufe.

## Ergebnis in einem Satz

Ich habe keinen binären 64er gefunden. Abgesucht sind vollständig alle verdrehten Spaltenblocksummen der Breite 13 aus einer Bibliothek optimaler Blöcke (Kodimension 1), alle Koordinatenschnitte des binären 79ers, 84ers und 89ers auf Breite 13, deren Produktspann höchstens 66 Dimensionen hat, sowie eine Stichprobe zu θ = 2. Keine Restzeile von 13.3 wird dadurch geleert, denn die Suche ist nach Familien geordnet, nicht nach Zeilen (§6).

## 1. Rahmen und Kriterium

Bezeichnungen: Ein Term ist (A, B, C) mit A ∈ F₂^{3×2}, B ∈ F₂^{2×m} und C ∈ F₂^{3×m}. Die Pfadabbildung Π schickt das Produkt A ⊗ B auf den Pfadraum mit z₀ = Spalte₀ ⊗ Zeile₁, z₁ = Spalte₁ ⊗ Zeile₀ und z₂ = (Spalte₀ + Spalte₁) ⊗ (Zeile₀ + Zeile₁). Es gilt ker Π = τ(E) mit dim 3m. Eine Produktliste ist genau dann ein Verfahren, wenn rank X − rank Z = 3m ist. Zu jedem Verfahren der Länge r gehört der Produktspann R = Π⁻¹(V) mit dim V = r − 3m. Ein 64er liegt genau dann in einem Spann R der Dimension 65, wenn es eine Hyperebene H = Π⁻¹(ker φ) mit φ ∈ V* gibt, die von den Rang-eins-Tensoren in ihr aufgespannt wird.

**Prüfkriterium (eigene Herleitung, gegen direkte Rechnung abgeglichen):** Man gruppiert die Rang-eins-Tensoren von R nach dem Faktor A, also G_A = A ⊗ 𝒴_A. K sei der Raum der Relationen zwischen den Erzeugern, mit dim K = NK = N − r. Für φ ∈ V* sei Act die Menge der Gruppen, auf denen φ nicht verschwindet, und ψ: K → F₂^Act die Einschränkung. Dann ist H genau dann aufgespannt, wenn rank ψ = |Act| − 1. Insbesondere können nur φ mit |Act| ≤ NK + 1 treffen. Das Programm `hyp.c` prüft alle φ ≠ 0 mit diesem Kriterium. `crosscheck.sh` vergleicht es auf HK3 plus sechs Zufallstermen (sechs Saaten, NK von 3 bis 8) mit der direkten Spannrechnung `brute.py`. Die Treffermengen stimmen sechsmal überein (`crosscheck.log`), auch bei Treffern mit |Act| = 2 und 3.

**Kodimension 2:** H = Π⁻¹(ker φ₁ ∩ ker φ₂) ist genau dann aufgespannt, wenn Σ c_A − 2 = rank ψ′ gilt und die Bilder I_A zusammen F₂² ergeben. Dabei ist c_A = dim I_A und I_A das Bild von G_A unter (φ₁, φ₂). Ein 64er in einem 66er liegt immer in einem 65er dazwischen. Das Programm `hyp m datei codim2 φ` prüft zu festem φ alle ψ.

**Positivkontrollen** (`brent.log`, voller Brent-Test über alle 6·2m·3m Koeffizienten): HK3, HK4, HK5 sowie die Summen 4+4+5, 3+5+5 und 3+3+3+4 haben 0 Fehler. Die Summe `pcsum.txt` (m = 6, 32 Terme, HK3 plus ein Term, verdreht summiert) enthält nach `hyp` einen 31er. `extract.py` zieht ihn heraus (`pcsum31.txt`, Brent 0). Die Summe `pc2sum.txt` (m = 6, 33 Terme) enthält einen 31er erst in Kodimension 2. `hyp … codim2 128` findet ihn, `extract.py` zieht ihn heraus (`pc2sum31.txt`, Brent 0). Die Suchwerkzeuge finden also kürzere Verfahren, wenn es sie gibt, in Kodimension 1 wie in Kodimension 2.

## 2. Verdrehte Blocksummen (Kodimension 1, vollständig)

Ein Spann der Länge 5m entsteht als Spaltensumme R = ⊕ g_i R_i optimaler Blöcke der Breiten k_i ≥ 3 mit Σ k_i = 13. Breiten 1 und 2 kommen nicht vor, denn dort ist der Rang 5k + 1. Die Verdrehungen g_i = (P, Q) ∈ GL(3,2) × GL(2,2) (1008 Stück) wirken durch A ↦ P A Q⁻¹, B ↦ Q B und C ↦ P^{−T} C. Relationen liegen nur innerhalb der Blöcke, aber durch die Verdrehung verschmelzen Gruppen G_A über Blockgrenzen. `twistc.c` sucht über alle Tupel (g_i) und alle φ = (φ_i) mit Beschränkung auf |Act_i| ≤ 1 + Σ NK_j. Der erste Block bleibt unverdreht, das ist ohne Verlust möglich.

**Bibliothek:**

- Flip-Graph-Läufe mit dem `fg.c` des Repos vom Standardalgorithmus bis Länge 5k, für k = 3, …, 8 (`lib.sh`, Zeitgrenzen je Lauf 5 s bis 120 s). Daraus ergeben sich Klassen nach der Invariante (N, NK, Histogramm von (|Act|, rank)) in `lib/classes.json`: k = 3: 1, k = 4: 2, k = 5: 4, k = 6: 5, k = 7: 3. Bei k = 8 kam kein Lauf unter 48. Eine Breite 8 gibt es deshalb nur aus Schnitten.
- Die HK-Blöcke HK3, HK4 und HK5 aus `erkundung/katalog-export/bausteine/`.
- Optimale Blöcke aus Koordinatenschnitten des 79ers, 84ers und 89ers für die Breiten 3 bis 10 (`cutblocks.py`, `cb/classes.json`): 15 Klassen, w3: 1, w7: 2, w8: 2, w9: 4, w10: 6, NK zwischen 1 und 2.

**Abdeckung:**

- `tw/all.tsv`: 126 Kombinationen aus Bibliothek und HK, Breiten 3 bis 8. Das Muster [5, 8] fehlt hier, weil die Bibliothek keine Breite 8 hat. 2 149 298 Knoten.
- `tw/all_cb.tsv`: 245 Kombinationen mit den Schnittblöcken, Breiten bis 10. Damit sind alle neun Zerlegungen von 13 in Teile ≥ 3 mit mindestens zwei Teilen besetzt: [3,10] 18, [4,9] 12, [5,8] 10, [6,7] 25, [3,3,7] 30, [3,4,6] 45, [3,5,5] 45, [4,4,5] 30 und [3,3,3,4] 30. 5 370 043 Knoten.
- Zusätzlich mit der Python-Fassung `twist.py` die HK-Summen 4+4+5 und 3+5+5 (`tw/*.json`).
- **Treffer: keiner.** Abgedeckt sind je Klasse ein Vertreter, alle 1008-Tupel von Verdrehungen und alle Funktionale. Nicht abgedeckt sind Blöcke außerhalb der Bibliothek, weitere Klassen derselben Breite, die die Läufe nicht erreicht haben, und Spanne, die keine Blocksummen sind.

## 3. Koordinatenschnitte des 79ers, 84ers und 89ers

`cut.py` streicht aus `erkundung/steigung-fuenf/pappus/3x2x{16,17,18}-r{79,84,89}-gf2.json` jede Spaltenmenge, die auf Breite 13 führt, und bildet den Produktspann der übrigen Terme.

- Hat der Spann die Dimension 65, prüft `hyp` alle Hyperebenen.
- Hat er die Dimension 66, listet `hyp` alle 65er darin auf. Jeder wird herausgezogen und noch einmal vollständig getestet.

| Quelle | Spanndimensionen über alle Schnitte | getestet | 65er in den 66ern | 64er |
|---|---|---|---|---|
| 79er | 65: 2, 66: 72, 67: 486 | 65 und 66 | 69 | 0 |
| 84er | 66: 48, 67: 605, 68: 1727 | 66 | 99 | 0 |
| 89er | 66: 36, 67: 578, 68: 3096, 69: 4858 | 66 | 73 | 0 |

Spanne der Dimension 67 und mehr habe ich nicht getestet, denn dafür wäre ein Test in Kodimension 3 und mehr nötig.

## 4. Flip-Graph auf Länge 65 und Farbhüllen

- **Flip-Graph:** Ein Lauf des `fg.c` (über `fgdump.c`) von HK 4+4+5 aus auf Länge 65, 15 s, ergab 43 Ankünfte. Alle liegen im selben Spann: N = 69, NK = 4, 0 Treffer (`spantest.tsv`). Der Flip-Graph wechselt also den Spann nicht. Neue Spanne muss man direkt bauen.
- **Farbhüllen** (`hull.py`, `hull.log`): θ = Σ dim D_c − dim V ist 0 bei HK 4+4+5 (D_c = 7, 7, 12), bei HK 3+3+3+4 (8, 8, 10), beim 79er (11, 11, 9), beim 84er (12, 11, 10) und beim 89er (13, 11, 11). Alle bekannten binären Verfahren, die ich untersucht habe, haben also θ = 0. Ein binärer 64er braucht nach dem Profil 13.3 θ ≥ 1. Er liegt dann als Hyperebene (θ = 1) oder in Kodimension 2 (θ = 2) in einem reinen 65er oder 66er.

## 5. θ = 2: reine 66er aus einem (5k+1)-Block (Stichprobe)

- **Ansatz:** Ein reiner 66er entsteht als verdrehte Summe, in der ein Block um ein reines Produkt außerhalb seines Pfadraums verlängert ist. Ein solches reines Produkt P ⊗ y in Farbe c hat für c = 0 die Spalte₀ = P und die Zeilen (y, y), für c = 1 die Spalte₁ = P und die Zeilen (y, y), für c = 2 die Spalte₀ = P und die Zeilen (y, 0). Die (5k+1)-Blöcke für k = 3, 4, 5 werden nach Invariante gruppiert (`tw2/plus.json`, mit `PLUSONLY=1 python3 twist2all.py`). Ein 64er im 66er liegt in einem 65er dazwischen. Deshalb zählt man zuerst die 65er (Stufe 1, `twistc` mit Nullfunktionalen) und prüft dann jeden in Kodimension 2.
- **Was nicht ging:** Die direkte Kodimension-2-Suche `twist2c.c` über alle Verdrehungen braucht schon für drei Blöcke mehr als 120 s je Kombination. Ich habe sie abgebrochen. Ihre Positivkontrolle gelang trotzdem: pc3 ⊕ pc4 gibt 15 036 Treffer, einer davon herausgezogen ist ein gültiger 31er. Auch Stufe 1 explodiert: Für [3,3,3,4] mit einem (3·5+1)-Block hat eine einzige Kombination 1 631 233 bzw. 8 316 753 verdrehte 65er (`tw2/count5.tsv`). Man kann sie nicht alle in Kodimension 2 prüfen.
- **Stichprobe** (`theta2sample.py`, `tw2/sample1.tsv`): Zur Kombination `tw2/k3_s1_p0_1_3.txt` + k3 + k3 + k4 ziehe ich zufällig verdrehte 66er-Summen aus den verklebten Treffern von Stufe 1 (Saat 1). Jede Summe wird vollständig getestet: zuerst alle 65er darin mit `hyp`, dann jeder davon in Kodimension 2 mit `hyp … codim2`. Ein Beispiel habe ich dem vollen Brent-Test unterzogen, es hat 0 Fehler. Ergebnis: Bis zur Zeitgrenze von 25 Minuten wurden 45 Summen fertig, aus 1 631 232 verklebten Treffern gezogen. Sie enthalten zusammen 178 65er, je 3 bis 7, und **keinen 64er**. Das ist eine Stichprobe, keine Abdeckung.
- **Unverdreht:** Die unverdrehte Summe derselben Blöcke enthält nur den trivialen 65er und darin keinen 64er.
- **Reine-Spann-Wanderung** (`purewalk.py`): Die frühen Proben an HK 4+4+5 liefen mit einem fehlerhaften reinen Produkt für die Farben 0 und 1. Ich zähle sie nicht. Nach der Korrektur habe ich die Wanderung nicht wiederholt, die Stichprobe oben ersetzt sie.

## 6. Bezug zu den Restzeilen von 13.3

Die Suche ist nicht nach Zeilen von 13.3 (π′, κ₀, …) geordnet, sondern nach Familien von Spannen. Ein Treffer in einer der Familien hätte irgendein Profil. Dass es keinen gab, schließt keine einzelne Zeile aus. Eine zeilenweise SAT- oder ILP-Suche über F₂ habe ich nicht begonnen. Sie bleibt offen.

Vermutet (ohne Beweis): Binäre 65er aus Blocksummen und Schnitten sind starr. Ihre Spanne haben N nahe r und nur wenige Relationen. Ein binärer 64er, wenn es ihn gibt, liegt eher in einem reinen 66er (θ = 2) als in einem der Spanne, die man aus bekannten Verfahren bekommt.

## 7. Werkzeuge, Verbrauch, Abbruchregel

- **Werkzeuge:** gcc (Systemversion des Containers) und Python 3 mit Standardbibliothek. Der Flip-Graph ist `erkundung/steigung-fuenf/pappus/f2-flipgraph/fg.c`, Projektcode. `fgdump.c` ist eine Kopie davon mit Herkunftsvermerk im Kopf und einer zusätzlichen Ausgabe der Ankünfte. Alle anderen Programme sind neu geschrieben. Es gibt keinen fremden Code, keine Fremdmodelle und keine Subagenten.
- **Rechenblöcke** (je höchstens 30 Minuten, UTC, 21.12.2026), vier von zehn erlaubten:
  - Block 1, etwa 20:39 bis 21:01: Bibliothek, HK-Verdrehungen, Schnitte des 79ers;
  - Block 2, 21:01 bis 21:11: verdrehte Summen mit und ohne Schnittblöcke, Schnitte des 84ers und 89ers, Schnittblöcke;
  - Block 3, 21:12 bis 21:32: (5k+1)-Blöcke, `twist2c` (abgebrochen), Zählung von Stufe 1 (abgebrochen);
  - Block 4, 21:32 bis 21:58: θ = 2-Stichprobe, Kreuzprobe, Hüllen, Brent-Kontrollen, Flip-Graph-Lauf.
- **Ein 64er als Faktorliste:** entfällt, weil es keinen Treffer gab.

## 8. Für Folgeaufträge

- **Engpass:** Bei θ = 2 ist die Zahl der verklebten 65er in verdrehten 66er-Summen der Engpass. Eine Reduktion durch die Stabilisatoren der Blöcke würde die Millionen Treffer von Stufe 1 auf Bahnen zurückführen. Das ist der nächste sinnvolle Schritt.
- **Schnitte:** Die Spanne der Dimension 67 und 68 aus Schnitten brauchen einen Test in Kodimension 3 und 4. Das Kriterium aus §1 lässt sich mit c_A = dim I_A ⊂ F₂^j entsprechend erweitern.

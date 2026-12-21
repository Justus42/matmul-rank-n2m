Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz (Begleitchat): Opus-Bestandsaufnahme A₁₀, A₁₁, m = 12

**übernommen (Quelle).** `opus-bestandsaufnahme-a10-a12.md` (Claude Code, Opus, Pull Request 1677).

**Kern.**
- **Alle drei Werte:** Das Material spricht bei allen drei für die Untergrenze (50, 55, 60). Die Flip-Graph-Negativbefunde sind dafür kein Beleg: Opus' eigene Positivkontrolle fand den bekannten 64er bei m = 13 über GF(3) in 12 Mrd. Flips nicht.
- **m = 10:** Bei 2 ≠ 0 bleibt nur A₁₀; der Kartenbaum hat 8–10 offene Blätter, der harte Kern ist die Nichtinzidenz (f). In Charakteristik 2 bleiben A₁₀ mit L = 17 und 18 sowie B₁₀ (Prosa).
- **m = 11 und m = 12** sind mit den vorhandenen Mitteln derzeit nicht abschließbar.
- **Neuer Hebel:** der binäre Frobenius-Schritt aus der ⟨3,2,13⟩-Kette (s = 0 über F₂). Er wurde bei m = 10–12 nie benutzt. Über F₂ würden die Restlisten auf 1/2/3 Profile schrumpfen, und B₁₀ fiele.
- **Empfehlung von Opus:**
  1. kurze Prüfung, ob der binäre Schritt bei m = 10–12 wörtlich gilt;
  2. Lean für Profilbilanz und binären Schritt bei r = 49;
  3. A₁₀ über F₂ mit binären α_t (Algebra Dot, Aufzählung Claude Code);
  4. für 2 ≠ 0 die Nichtinzidenz (f).
- **Nicht empfohlen:** SAT über den ganzen Tensor, Grenzrangargumente, neue Flip-Graph-Suchen.

**Einordnung (Begleitchat).** Dots Brent-Außenquotient (`erkundung/moonshots/3213-fanokern/chatgpt-3213-brent-aussenquotient.md`) zielt auf dasselbe: Ein binärer 64er für m = 13 erzwingt in einem Zweig einen binären 49er für m = 10. R_F₂(⟨3,2,10⟩) = 50 wäre damit ein Ziel, das zwei offene Fragen zugleich voranbringt.

## Nachtrag 20.12.: binärer Schritt bei m = 10–12 (Opus) und Nichtinzidenz (Fable)

### Opus, Pull Request 1682: `opus-binaerer-schritt-m10-12.md`

**Kern (übernommen).**
- **Gilt wörtlich.** Der binäre Frobenius-Schritt gilt bei m = 10, 11, 12 ohne Änderung. Von m hängt nur 2n ≤ m ab.
- **Mehr als s = 0.** Über F₂ verschwindet auch der Diagonalkern D_H, und damit der Verlust δ_T in Charakteristik 2.
- **Rahmenbedingung.** Sie ist im bewegten Rahmen von Lean automatisch erfüllt.
- **Was über F₂ fällt:** B₁₀, B₁₁, C₁₁, D₁₂–J₁₂ (über s ≠ 0) und B₁₂ (über L = 24 > 23).
- **L = 17.** In allen A-Profilen fällt dieser Zweig über F₂, und damit die ganze L = 17-Kette (#1452–#1494). Das gilt nur für F₂, nicht für andere Körper der Charakteristik 2.
- **Was über F₂ bleibt:** A₁₀ (L = 18); A₁₁ (L = 18) und E₁₁; A₁₂ (L = 18) und C₁₂.
- **Wo der Schritt bricht:** über F_{2^k} mit k ≥ 2 und bei 2 ≠ 0. Reparaturen über höhere Frobenius-Potenzen bringen in den Restprofilen nichts.
- **Lean.** Opus hält Lemma F für ein kleines Paket. Mit DIM2 würden dann über F₂ alle Profile mit s ≥ 1 in Lean wegfallen.

**Vorbehalte (Begleitchat).**
- **Nicht gegengelesen.** Opus nennt zwei Stellen für die Gegenlesung: die Rückübersetzung des bewegten Rahmens und κ ≠ 0 in k(z).
- **Übernommene Diagonalreduktion.** Der Wegfall von L = 17 stützt sich auf eine Diagonalreduktion, die nicht neu geprüft wurde (`chatgpt-m12-defektreduktion.md` §4.1).
- **Kontrollrechnung (Anhang A1).** Sie unterscheidet binäre und nicht binäre Zerlegungen nicht. Das sagt Opus selbst.
- **Nicht nachgerechnet.** Die Profilzählungen A2/A3 habe ich nicht selbst laufen lassen. Ihre Skripte stehen nur im Bericht, nicht als Datei.

**Folge.** Die Aufträge an Astra und Dot betreffen über F₂ nur noch L = 18. Dots Punkt 2 (L = 17) entfällt für F₂.

### Fable, Pull Request 1683: `fable-a10-nichtinzidenz.md`

**Ergebnis (übernommen).** Fable hat keinen Weg durch (f) gefunden und auch keinen Beweis, dass es keinen gibt. Er liefert fünf Teilergebnisse und zwei Negativbefunde.
- **Werkzeug aus dem Bestand.** `chatgpt-a10-defekttraeger.md` mit der Opus-Gegenlesung fehlte in der Landkarte und in der Bestandsaufnahme. Es schließt nichtinzidente Vierpunktträger aus.
- **Neue Ordnung.** (f) zerfällt nach der Geometrie des Defektträgers K: kollinear oder nicht, Eigenlinie oder nicht. Im kollinearen Fall wird die Unterscheidung inzident/nichtinzident überflüssig, weil es virtuelle Punkte auf der Defektgeraden gibt.
- **Dritte Relation.** In U8 gelten die Z7-Gleichungen außerhalb von K für den ganzen dreidimensionalen Ω-Paarkern.
- **Pappus-Familie.** In allen acht Verfahren ist D = 0. Der Haushalt mit Defekt ist in keinem bekannten A-Profil realisiert.
- **Negativbefunde.**
  - Der Hopcroft–Kerr-Algorithmus für ⟨3,2,8⟩ (40 Produkte, minimal) hat auf einer allgemeinen Geraden einen eindimensionalen Defekt. „D = 0“ ist also kein allgemeines Prinzip.
  - Der Quotientenabstieg ist bei drei eindimensionalen Defektblöcken genau scharf. Abgelegt in `versuche/V-A10-F-defektfreiheit.md`.
- **Vorgeschlagener nächster Schritt:** der kollineare Eigenlinienfall.

**Nachgerechnet (Begleitchat).** Alle drei Programme laufen mit Exit 0, in einer Kopie und auf denselben Eingaben. Die Ausgaben stimmen zeichengleich mit den abgelegten überein:
- `identitaeten.py`: 574 Instanzen;
- `defekt_allgemein.py`: Hopcroft–Kerr bei m = 5–8;
- `labor.py`: zehn Läufe auf der Pappus-Familie.

**Einordnung.** Für einen teuren Fable-Lauf ist das ein mageres Ergebnis. Der Fallbaum ist aber jetzt klarer geordnet, und der Nebenfund zum Defektträger-Werkzeug ist nützlich. Den kollinearen Eigenlinienfall würde ich nicht wieder an Fable geben, sondern als engen Auftrag an Dot. Vorher sollten Fables Sätze 3, 4 und 6 gegengelesen werden, gebündelt mit Opus' Lemma F.

## Nachtrag 20.12. (zweiter): Dot, binäre Kartenblätter

**übernommen (Quelle).** `chatgpt-a10-binaere-kartenblaetter.md` (Dot, Lesestand `914e6d74`). Den Prüfer aus dem Anhang habe ich unverändert als `chatgpt-a10-binaere-kartenblaetter/fano-filter.py` abgelegt.

**Kern.**
- **Fano-Bild.** Über F₂ liegen die a-Punkte der Y-Stellen im Bild der Fano-Ebene, also auf höchstens sieben Punkten. Die Rohgeraden der Ω-Stellen sind Fano-Geraden.
- **Reguläre Blätter leer.** 19 Dimensionen passen nicht auf höchstens sieben reguläre Zweierblöcke. Damit fallen (a), (b), R3-* und der reguläre Teil von (e) und (g), dazu der Transfer auf (8,1) für die regulären Blätter.
- **Singulärer Punkt.** Jeder binäre A₁₀ hat einen singulären Nichtbasispunkt.
- **Geradenlage.** Sie erzwingt reine Dreipunktträger. Damit ist (h) leer.
- **Viergeradenfall.** Hier wird (i) notwendig: κ ist das Produkt dreier Fano-Geraden, und es gilt ρ = 0.
- **Nichtinzidenz (f).** Für |K| ≥ 5 und für drei kollineare Punkte von K ist sie unmöglich. Sonst bleibt höchstens eine kleine Zahl nichtinzidenter Rohgeraden, der Rest ist echt.
- **Was offen bleibt:** der singuläre Dreipunktzweig und die echte Nichtinzidenz. Rang 50 folgt nicht.
- **Für Codex:** Filter auf die Belegungsvektoren. Die Zahlen sind gelabelte Obermengen: 497/490, 700/661, 496/478 und 174/150.

**Nachgerechnet (Begleitchat).** Der Prüfer läuft mit Exit 0. Alle Zahlen der Tabelle in §4 und die Disjunktheitszählung stimmen mit dem Bericht überein. Ausgabe in `begleitchat-lauf.txt`. Das prüft nur die kombinatorischen Filter, nicht die Herleitungen in §§1–3.

**Einordnung.**
- Das ist der stärkste Schritt bei A₁₀ seit langem. Die Binarität macht aus allgemeinen Charts eine Fano-Kombinatorik.
- Nicht gegengelesen.
- **Kritische Stellen für die Gegenlesung:**
  - §1: Die a-Punkte und Rohgeraden bleiben unter dem gemeinsamen Rahmen Bilder der Fano-Ebene, b₀ dagegen nicht.
  - §2: Die Dreipunktauswertung des Pfades.
  - §3.1: Die Schranke m_L ≤ 3 und die Punktbudgets.
  - §3.2: Die Koszul-Relation gegen sieben Nullwerte.
- **Folge.** Die Filter aus §3 und §4 gehören in Astras laufende Aufzählung.

## Nachtrag 20.12. (dritter): Astra, A₁₀ über F₂ ohne Rest

**übernommen (Quelle).** `codex-astra-a10-f2-aufzaehlung.md` mit Programm (Codex, GPT 6.3 Astra, Pull Request 1686).

**Behauptung (Astra).** Unter den genannten Prosa-Eingängen bleibt für A₁₀ über F₂ kein Zweig.
- **L = 17** fällt neu und unabhängig von Opus: Der Rang von HP₂ auf den sieben Fano-Punkten ist höchstens 14, verlangt sind 17.
- **Kern bei L = 18 (§3).** Die drei binären inneren Richtungen („Farben“) zerlegen jeden Block. Daraus folgt Geradenlage für jeden Pfadwert. Echte Nichtinzidenz ist damit ohne Defektmodell ausgeschlossen.
- **Zwei binäre Relationen (§4)** erzwingen drei einfache und vier doppelte Fano-Geraden (35 Rangvektoren, nach Punktbudget 28 Dreiecke). Ein lokaler Farbtest lässt keinen Fall übrig.
- **Positivkontrolle.** Am binären HK-25er und an einem daraus gebauten 50er bestanden.
- **Reichweite nach Astra selbst.** Aus der Behauptung folgt R_F₂(⟨3,2,10⟩) = 50 erst zusammen mit der Reduktion jedes binären 49ers auf A₁₀. Diese Reduktion besteht aus Restprofilen, DIM1/DIM2 in Lean und Opus' binärem Schritt und wurde nicht unabhängig geprüft.

**Nachgerechnet (Begleitchat).**
- `run.sh` läuft in einer Kopie mit Exit 0. Die Ausgabe ist zeichengleich mit `run.log`, abgelegt als `begleitchat-lauf.txt`.
- Die Punktbudget-Zahlen stimmen mit Dots Tabelle überein: 497/490, 700/661, 496/478, 174/150.
- Den letzten Schritt (§6, zweite Zeile) habe ich mit einem eigenen kurzen Programm unabhängig nachgezählt (`begleitchat-farbpaare.py`). Von 279.936 Farbpaar-Belegungen erfüllen 27 die Bedingung an den Doppelgeraden, keine die an den einfachen Geraden.
- Das prüft die Kombinatorik unter Astras Bedingungen, nicht deren Herleitung.

**Einordnung (Begleitchat).**
- Hält die Kette, ist das der erste exakte Rang von ⟨3,2,10⟩, wenn auch nur über F₂. Dazu fiele der d = 3-Zweig von Dots Außenquotient für den binären Dreizehner.
- Tragende neue Schritte, die vor allem gegengelesen werden müssen:
  - §3: Zerlegung nach Farben, Kern der Summenabbildung höchstens eins, Schluss auf Geradenlage;
  - §4: Verkleben bei vier ausgelassenen Geraden, lokaler Kern genau zweidimensional, Farbtest;
  - §2: das neue L = 17-Argument und die Rückführung der Pfadargumente auf binäre Werte (BJBᵀ = det(B)J).
- Dots Kartenblätter und Fables Hilfssätze braucht diese Kette nicht. Sie können warten.

## Nachtrag 20.12. (vierter): Helium-Gegenlesung von Astras Farbzerlegung

**übernommen (Quelle).** `antigravity-gegenlesung-farben.md` (Antigravity, Gemini 4 Helium, Pull Request 1688). Gegenstand sind Astras §§2–4 und 6, die Eingänge aus §2 setzt der Bericht voraus.

**Urteil (übernommen).**
- Alle Schritte tragen, zwei Lücken sind schließbar. Helium schließt beide selbst.
  - **§3, Sonderfall β = ∞.** Er widerspricht sofort der Ungleichung 11 ≤ 3w_c − d_c.
  - **§3, Geradenlage-Lemma.** Für nicht binäre P ist es falsch, Helium gibt ein Gegenbeispiel über F₄. Es wird aber nur an Fano-Punkten angewandt, und dort trägt es.
- Das Programm läuft bei Helium zeichengleich, die Codierung von §4 ist bestätigt.
- Die drei Muster, die bis zuletzt überleben, scheitern alle an der letzten einfachen Geraden.

**Teil 2 (vermutet).**
1. Der lokale Farbtest lässt sich schärfen. Für A₁₀ ist das unnötig, für A₁₁ vielleicht nützlich.
2. Der Schlussschritt lässt sich wohl durch eine kurze Fallunterscheidung ersetzen. Das wäre günstig für Lean.
3. Das Hauptrisiko liegt jetzt bei den Eingängen aus §2 (AF (26), Skalarrückführung, Reduktion auf A₁₀).

**Einordnung (Begleitchat).**
- Die neue Maschine hat eine erste, anbieterunabhängige Gegenlesung bestanden.
- Die zweite Hälfte der Kette, also die Eingänge und die Profilreduktion, liegt bei Opus (`opus-gegenlesung-f2-kette`).
- Heliums Schließung der Fano-Lücke sollte Opus mitprüfen.

## Nachtrag 20.12. (fünfter): bewertete Flip-Suche (Opus)

**übernommen (Quelle).** `opus-flip-bewertung.md` mit Programmen, Logs und Treffern (Claude Code, Opus, Pull Request 1690), dazu `versuche/V-FB-flip-bewertung.md`.

**Ergebnis (übernommen, gerechnet).** Keines der billigen Maße trifft bei gleicher Zeit öfter oder schneller als der Zufall. Gemessen wurde an fünf bekannten Zielen, von m = 4 bis zum schweren Ziel HK-65 → 64 über GF(3). Die Bewertung kostet das Zweieinhalb- bis Dreieinhalbfache an Durchsatz. Das Tor ist nicht bestanden, deshalb fand kein Lauf auf 49 statt.

**Nebenbefund.** Auch über F₂ findet die Zufallssuche vom Hopcroft–Kerr-Start aus keinen Algorithmus eine Stufe tiefer (m = 16, HK-80 → 79). Aus einem aufgeblähten 81er findet sie ihn. Flip-Negativbefunde bleiben damit ohne Aussagekraft.

**Nicht nachgerechnet (Begleitchat).** Die Läufe dauern zusammen etwa eine Stunde. Ich habe nur den Bericht gelesen, die Logs und Treffer liegen bei.

**Einordnung.** Ein sauberer Negativbefund. Für den 49er ist er inzwischen ohnehin überholt: Astras Ausschluss von A₁₀ über F₂ macht eine Suche dort überflüssig, falls er die Gegenlesung besteht. Tabu-Varianten oder gelernte Bewertungen wären ein eigenes Werkzeugthema, nichts für jetzt.

## Nachtrag 20.12. (sechster): Opus-Gegenlesung der ganzen Kette

**übernommen (Quelle).** `opus-gegenlesung-f2-kette.md` mit Programmen (Claude Code, Opus, Pull Request 1691). Lesestand `f12045a7`. Heliums Gegenlesung hat Opus bewusst nicht gelesen.

**Urteil (übernommen).**
- Opus findet keinen falschen Schritt. Die Reduktion eines binären 49ers auf A₁₀ mit L = 18 trägt, ebenso alle übernommenen AF-Eingänge und Astras Ausschluss.
- **Eine schließbare Lücke:** Das Ende von C₁₀ (1.7) ist inhaltlich vollständig, nur ein Lean-Satz, der die vorhandenen Teile zusammensetzt, fehlt.
- **Was Opus nicht prüfen konnte:** die Dreieckskopplung (8) aus C16, an der L = 18 hängt (1.8, 1.9, 2.3). Er hält sie für das schwächste Glied.
- **Eigene Nachzählung.** Opus hat den Schluss mit einem anders gebauten Programm neu gezählt. Ergebnis: 0 Belegungen für alle 35 Rangvektoren, auch ohne Punktbudget. Eine Kontrolle mit abgeschwächtem Test findet Belegungen.

**Teil 2 (vermutet).**
1. Der Schluss wird kürzer, wenn man nur den lokalen Farbtest benutzt. Die endliche Fano-Aussage ließe sich in Lean mit `decide` belegen.
2. Eine Übertragung auf A₁₁ und A₁₂ über F₂ ist denkbar. Offen sind dort (9) und h_ω = 0.
3. Das schwächste Glied ist die Kopplung (8).

**Nachgerechnet (Begleitchat).** `relationen_farben.py` und `profile_m10.py` laufen in einer Kopie mit Exit 0. Die Ausgabe ist zeichengleich mit `lauf.txt`.

**Hinweis (Begleitchat).** Die Dreieckskopplung (8) aus `chatgpt-restprofile-9-11.md` zitiert C16 (20). Genau diese steht als Lean-Satz `triangle_coupling` in `lean/YangBounds/SlopeSixteen.lean`, Zeile 566 ff. Der Docstring sagt „on Ω and in every characteristic“. Die Datei liegt im Hauptbaum und wird von `SlopeSixteenCharTwo.lean` benutzt (Kette zu B-043). Das schwächste Glied wäre damit vermutlich in Lean abgedeckt. Zu prüfen bleibt der genaue Abgleich: Stimmen T, j, j_∇ und die Fehlerterme aus dem Lean-Satz bei d = 0 mit (8) überein? Folgt der anschließende Schritt G(x) = 0 ⇒ rein diagonal (1.8) daraus? Diesen Abgleich habe ich nicht gemacht.

**Einordnung.** Zwei unabhängige Gegenlesungen von zwei Anbietern bestätigen die Kette ohne falschen Schritt, bedingt auf übernommene Eingänge. Geprüft im Sinn des Protokolls ist nichts. Der nächste sinnvolle Schritt ist eine Lean-Fassung. Ihre Bausteine wären:
- Lemma F;
- der Abschluss von C₁₀;
- der Diagonalschritt mit `triangle_coupling`;
- die endliche Fano-Aussage.

Die Prosa-Teile aus Astras §§2–4 wären der größte Brocken.

## Nachtrag 20.12. (siebter): A₁₁/A₁₂ (Astra), E₁₁ (Dot), Lean-Machbarkeit (Opus)

### Astra, Pull Request 1696: `codex-astra-a11-a12-f2.md`

**Behauptung (übernommen).** Über F₂ fallen A₁₁ und A₁₂.
- **Weg:** Ein Abstieg über 8 ≤ m ≤ 12 mit Hilfsfällen für Kodimension k > m + 1. Der Farbtest erlaubt höchstens elf Stellen nach Zusammenfassung gleicher Rahmen, verlangt sind zwölf oder dreizehn.
- **Weniger Eingänge.** Nach Astra braucht der Weg weder L noch AF (9), (26), rationale Unabhängigkeit oder h_ω ≠ 0. Das wäre schlanker als bei A₁₀.
- **Gescheiterter Zwischenansatz.** Lokale Ränge und Auslassungen allein reichen nicht, 24 Treffer bleiben. Abgelegt in `versuche/V-A11-A12-farbrang.md`.
- **Reichweite.** E₁₁ und C₁₂ bleiben außerhalb.

**Nachgerechnet (Begleitchat).** `test.py` läuft in einer Kopie mit Exit 0. Die Ausgabe ist zeichengleich mit `run.log`, abgelegt als `begleitchat-lauf.txt`. Das prüft die Zählung, nicht den Abstieg.

**Einordnung.** Nicht gegengelesen. Der Abstieg ist neu und umfasst m = 8 bis 12. Er sollte in einer gebündelten Gegenlesung geprüft werden, wenn E₁₁ und C₁₂ geklärt sind.

### Dot: `chatgpt-e11-f2-fano-gram-filtern.md`

**Ergebnis (übernommen).** E₁₁ bleibt über F₂ offen.
- **14 Ausschlüsse.** Eine generische Normierung entfernt 14 Hilfstupel, von 298 bleiben 284.
- **Neue Filter.** Über die Fano-Kubik sitzt der Ω-Annullator auf höchstens zwei ursprünglichen Linksfaktoren (bei Δ = 2). Dazu kommen Y-Farbverteilungen und ein Kreuzverhältnistest.
- **Grenze.** Astras Endspiel mit zwei binären Relationen überträgt sich nicht, denn U kostet zusätzliche Ω-Richtungen.
- **C₁₂.** Nach der Abbruchregel nicht begonnen.

**Nachgerechnet (Begleitchat).** Der Prüfer aus dem Anhang läuft mit Exit 0, beide Asserts (306, 284) bestehen. Die Ausgabe ist abgelegt.

### Opus, Pull Request 1695: `erkundung/lean-machbarkeit/opus-machbarkeit-f2-kette.md`

**Ergebnis (übernommen).**
- **Kopplung (8).** `triangle_coupling` ist genau die Kopplung (8). Auch der Diagonalschritt 1.8 steht in Lean, als `witness_kernel_diag` und `triangle_witness` in `SlopeSixteenCharTwoClose.lean`. Es fehlt nur ein Verbindungssatz von 50 bis 150 Zeilen.
- **Kosten der F₂-Kette.** Etwa 5 400 bis 11 200 Zeilen in 10 bis 18 Sitzungen. Teuer sind der A-Rahmen und Astras §§2–4.
- **Gemeinsamer Unterbau.** A₁₁ und A₁₂ teilen den größten Teil mit A₁₀.
- **Empfehlung:** A9 allein einreichen. Die F₂-Kette in Etappen formalisieren, mit einem Tor nach den billigen Bausteinen.

## Nachtrag 20.12. (achter): Helium-Gegenlesung A₁₁/A₁₂

**übernommen (Quelle).** `antigravity-gegenlesung-a11-a12.md` (Antigravity, Gemini 4 Helium, Pull Request 1699).

**Urteil (übernommen).**
- Die Kette in §§2–6, `test.py` und `run.log` tragen, bedingt auf Astras §1. Helium findet keine offene Lücke und keinen falschen Schritt, nur einige stillschweigende Einzeiler.
- Die behaupteten Verzichte sind echt: Die Kette braucht weder L noch AF (9), AF (26), rationale Unabhängigkeit, h_ω ≠ 0 oder kleinere Rangsätze.
- **β = ∞** ist ausdrücklich behandelt.
- **Fano-Lage:** Die Präzisierung aus der A₁₀-Gegenlesung ist gegenstandslos, weil es hier keine Blockzerlegung gibt.
- **Abstieg und Ausnahmefall.** Die Abstiegszahlen hat Helium für alle (m, k) einzeln nachgerechnet, den Ausnahmefall m = 11, k = 12 geprüft.
- **Programm.** `test.py` hat Helium unabhängig geprüft, einschließlich der Äquivarianz und eines Laufs ohne Symmetriereduktion.

**Teil 2 (vermutet).**
1. Alle 232 Restbelegungen haben M = 11. Die Endaufzählung ließe sich wohl durch ein kurzes Fano-Argument ersetzen.
2. Für m = 13 wäre S = 17, also N ≥ 14 nötig. Gilt M ≤ 11 allgemein, reicht derselbe Test auch für A₁₃.
3. Das Restrisiko liegt in den Eingängen aus §1, vor allem in den Rahmenidentitäten bei m = 12.

**Einordnung (Begleitchat).**
- A₁₁/A₁₂ sind jetzt einmal gegengelesen, A₁₀ zweimal. Für die Einreichung fehlt bei A₁₁/A₁₂ eine zweite Lesung, idealerweise zusammen mit E₁₁ und C₁₂.
- Heliums Punkt 2 stützt den vorgemerkten A₁₃-Auftrag. Über F₄ gibt es dieses Profil, das ist die eingebaute Negativkontrolle: Ein Test, der allgemein M ≤ 11 zeigt, müsste über F₄ scheitern.

## Nachtrag 20.12. (neunter): E₁₁ und C₁₂ (Astra)

**übernommen (Quelle).** `codex-astra-e11-c12-f2.md` mit Programm (Codex, GPT 6.3 Astra, Pull Request 1703), dazu `versuche/V-E11-C12-pfadraeume.md`.

**Ergebnis (übernommen).** E₁₁ und C₁₂ bleiben über F₂ offen, aber stark eingeengt.
- **Gemeinsam:** Über ein Kubikbudget fällt k = 10 in beiden Profilen.
- **E₁₁:** Es bleibt genau ein Datensatz, (k_H, L, u, d_Ω, q_Ω) = (11, 21, 1, 1, 1). Dazu kommen 15 Ω- und 39 Y-Stellen. Der Annullator braucht vier bis sechs verschiedene linke Faktoren auf derselben Fano-Geraden. Der erste Fehler sitzt auf Y an genau einem Punkt.
- **C₁₂:** Es bleiben (k_H, L) ∈ {(11, 20), (11, 21), (12, 23)}. Hier fehlt die Kopplung der dreizehnten Syzygie mit den Normalenspalten.
- **Fehlender Schritt.** Astra formuliert einen exakten Resttest ohne Ausgabevariablen. Gesucht sind gemeinsame binäre Eingabezeilen mit Produktrang 5m − 1 und Pfadrang 2m − 1. Gerechnet hat er ihn nicht.
- **Gescheiterter Ansatz.** Aus Spaltenräumen folgt kein Zeilenraum.

**Nachgerechnet (Begleitchat).** `test.py` läuft in einer Kopie mit Exit 0. Die Ausgabe ist zeichengleich mit `run.log`, abgelegt als `begleitchat-lauf.txt`.

**Einordnung.** Über F₂ gibt es noch keinen klaren Weg zu m = 11 und 12. Bei E₁₁ bleibt aber nur ein einziger Datensatz mit benannter Geometrie, das ist ein guter Ansatzpunkt für einen engen Folgeauftrag. Bei C₁₂ ist der Rest breiter.

## Nachtrag 20.12. (zehnter): Fable, Farbmaschine jenseits F₂

**übernommen (Quelle).** `fable-farben-jenseits-f2.md` mit Programmen (Claude Code, Fable, Pull Request 1704), dazu `versuche/V-A10-FQ-farben-jenseits-f2.md`.

**Ergebnis (übernommen).** Fable hat A₁₀ über keinem weiteren ganzen Körper ausgeschlossen. Er liefert eine neue Ordnung und einen bedingten Ausschluss.
1. **Farben sind Wurzeln.** Die Farbzerlegung ist die Zerlegung in gemeinsame Eigenräume von T und N. Über F_q gibt es höchstens q + 1 Wurzeln.
2. **Spektralbudget.** Für jede Wurzel gilt m_β ≤ 13. Drei Wurzeln sind das Minimum und erzwingen die Vielfachheiten (13, 13, 12).
3. **Dreiwurzelsatz.** Hat A₁₀ mit L = 18 über irgendeinem Körper genau drei Wurzeln, so gilt Astras §3 fast wörtlich. Einzige Ausnahme ist ein Ast in der Siebenerfarbe bei D ≠ 0.
4. **Alle bekannten Verfahren haben drei Wurzeln.** Geprüft an 55 Dateien, m = 5 bis 99, über verschiedenen Körpern.
5. **Bedingter Ausschluss (Satz 3).** Über jedem Körper der Charakteristik 2 gibt es keinen 49er für ⟨3,2,10⟩, dessen linke Faktoren binär sind. Die rechten Faktoren und die Ausgaben dürfen beliebig sein.
6. **Vier Stellen hängen wesentlich an F₂:** drei Wurzeln, einheitliche Punktvertreter, die Zählung 14 = 2 · 7, Lemma F mit L = 17.

**Empfehlung von Fable.** Der nächste Schritt ist der Dreiwurzelfall über beliebigem Körper. Dort fehlen zwei Ersatzschritte für die Fano-Ebene: „eine Relation lässt höchstens eine Gerade aus“ und „lokaler Kern = Λ|_P“. Ein Ausschluss würde jeden 49er vom Bau der bekannten Familie verbieten, über jedem Körper.

**Nachrechnung (Begleitchat).** `run.sh` läuft gerade in einer Kopie. Das Ergebnis trage ich nach.

**Einordnung.** Kein Durchbruch über allen Körpern, aber die bisher klarste Landkarte dafür. Satz 3 ist neu und erweitert das F₂-Ergebnis auf alle Körper der Charakteristik 2, solange die linken Faktoren binär sind. Nicht gegengelesen.

**Nachtrag zur Nachrechnung von Fables Programmen (Begleitchat).** `run.sh` läuft in einer Kopie mit Exit 0, etwa sechs Minuten. Neun der elf Ausgabedateien sind zeichengleich. In `lauf-allgemein.txt` und `lauf-ohne-x.txt` fehlen in meiner Fassung nur die angehängten Laufzeitzeilen von `time`, inhaltlich sind auch sie gleich.

## Nachtrag 20.12. (elfter): E₁₁ über F₂, der letzte Datensatz (Dot)

**übernommen (Quelle).** `chatgpt-e11-f2-letzter-datensatz.md` und `chatgpt-e11-f2-letzter-datensatz/e11-letzter-datensatz-pruefer.py` (Dot, Auftrag `auftrag-chatgpt-e11-resttupel.md`). Der Prüfer ist zeichengleich mit dem Anhang.

**Behauptung (übernommen).** Astras letzter E₁₁-Datensatz (11, 21, 1, 1, 1) ist leer. Mit dem Ausschluss von A₁₁ und der Obergrenze aus B-043 folgt R_F₂(⟨3,2,11⟩) = 55, bedingt auf die übernommenen Eingänge.

**Weg (übernommen).**
1. Die einzige lineare H-Relation R hat Rang zwei oder drei. Quadriert man die Außenkoordinaten, erzeugt R(X^[2]) genau die Ω-Gerade U.
2. Die erste Fehlersyzygie schließt Rang drei aus und erzwingt bei Rang zwei einen binären Faktor X.
3. Drei Rechtsformen j, k, i werden einzeln binär, auf disjunkten Y-Punktpaaren.
4. Projektion auf ⟨2,2,3⟩: Höchstens zwei aktive Richtungen stehen gegen drei Ziele.

Der Schluss braucht weder die Anzahl der Stellen auf der Annullatorgeraden noch Einfachbelegung.

**Nachgerechnet (Begleitchat).** Der Prüfer läuft mit Exit 0. Die Rangbilanz über alle 216 Tripel ist 87/96/33, und kein Tripel überlebt. Die Fano-Ränge 6 und 7 stimmen. Ausgabe in `begleitchat-lauf.txt`. Das prüft den endlichen Schlussschritt, nicht die Übergänge 1–4.

**Einordnung.**
- Hält das, ist m = 11 über F₂ vollständig: A₁₁ ist gegengelesen (Helium), E₁₁ nicht.
- Damit wäre R_F₂(⟨3,2,m⟩) = 5m für m = 10, 11. Bei m = 12 bleibt C₁₂.
- Die kritischen Übergänge für die Gegenlesung nennt Dot selbst in §6.

## Nachtrag 20.12. (zwölfter): Helium zu Fables Dreiwurzelsatz; Fables Nachtrag

**übernommen (Quelle).** `antigravity-gegenlesung-dreiwurzel.md` (Antigravity, Gemini 4 Helium, Pull Request 1709) und Fables Nachtrag (Pull Request 1710).

**Helium, Urteil (übernommen).** §§2–4, §6 und die Programme tragen, bedingt auf Fables Eingänge E1–E13. Helium findet keinen falschen Schritt und keine offene Lücke, nur kleine Präzisierungen:
- β = ∞ über F_q mit ρ = q + 1;
- das Nichtverschwinden der Normierungsform an allen Y-Punkten;
- ein zu starker Allsatz zu ρ ≥ 4 in der Tabelle in §2;
- in Satz 2 (f) braucht die Summe 14 globale Geradenlage;
- eine Symbolkollision in Folgerung 3b.

Helium hat alle Läufe außer `--no-tensor` reproduziert.

**Helium, Teil 2 (vermutet).**
1. Im binären α-Gerüst folgt dim D = 0 und u_Ω = 9 schon vor der Aufzählung. Der Haushalt (8,1) fällt dann sofort.
2. Eine Kopplung der Klassen über Λ würde die Aufzählung kürzen.
3. Eine homogene Formulierung mit (s, t) ∈ ℙ¹ würde die meisten Präzisierungslücken auf einmal beheben.

**Fables Nachtrag (übernommen).**
- **Abhängigkeit präzisiert.** Fable nimmt eine zu starke Aussage zurück: Der Ausschluss braucht eine der beiden Bedingungen (G) und (X), nicht keine von beiden.
- **Neue Kontrolle der Symmetriebrechung.** Die rohe Zählung mit drei Klassen findet 8064 Muster, das sind 140 Normalformen, genauso viele wie mit Symmetriebrechung. Mit vier Klassen ist die rohe Zählung nach 25 Minuten nicht fertig geworden.
- **Laufzeitzeilen entfernt** in `lauf-allgemein.txt` und `lauf-ohne-x.txt`. Damit sind die Ausgaben jetzt auch zeichengleich mit meiner Nachrechnung.

**Einordnung.** Fables Dreiwurzelsatz und Satz 3 sind einmal gegengelesen (Helium). Astra baut gerade auf Satz 2 auf.

## Nachtrag 20.12. (dreizehnter): C₁₂-Resttest (Opus)

**übernommen (Quelle).** `opus-c12-resttest.md` mit Programmen (Claude Code, Opus, Pull Request 1712), dazu `versuche/V-C12-resttest-direkt.md`.

**Ergebnis (übernommen).**
1. **Astras Test stimmt.** Er ist notwendig und hinreichend, für m = 1 bis 12 nachgerechnet. Die Zahlen für C₁₂ stimmen.
2. **Der Test ist aber das volle Problem.** Er entscheidet, ob es überhaupt eine binäre Zerlegung von ⟨3,2,12⟩ der Länge 59 gibt. Vom Profil enthält er nur |Ω|. Getrennt nach (k_H, L) zu rechnen bringt nichts.
3. **Nicht machbar.** Die linken Multimengen allein bilden etwa 2^91 Bahnen. Der SAT-Löser widerlegt schon m = 2, r = 10 nicht in 1500 s.
4. **Nebenergebnis:** S = ker Γ ist der Spaltenraum der Pfadmatrix. Damit ist u binär prüfbar.
5. **Vorschlag.** Zuerst ein Strukturlemma, das die rechten Y-Zeilen an jedem Fano-Punkt in feste binäre Räume legt. Muster sind Astras §4 für E₁₁ und Dots Ausschluss des letzten E₁₁-Datensatzes. Danach eine kleine Projektion. Am nächsten liegt der Zweig u = 2 (|Ω| = 17).

**Nachgerechnet (Begleitchat).** `kriterium.py` und `groesse.py` laufen in einer Kopie mit Exit 0, beide Ausgaben sind zeichengleich mit den Logs. Die SAT-Läufe (bis 25 Minuten, Negativbefunde) habe ich nicht wiederholt.

**Einordnung.** Ein sauberer Negativbefund zur Methode, kein Befund zu C₁₂ selbst. Der Weg führt über Struktur, nicht über Rechnung. Dots Hebel für E₁₁ ist die naheliegende Vorlage.

## Nachtrag 20.12. (vierzehnter): C₁₂ mit dem E₁₁-Hebel (Dot)

**übernommen (Quelle).** `chatgpt-c12-f2-e11-hebel.md` und `chatgpt-c12-f2-e11-hebel/c12-e11-hebel-pruefer.py` (Dot, Auftrag `auftrag-chatgpt-c12-f2.md`). Der Prüfer ist zeichengleich mit dem Anhang.

**Ergebnis (übernommen).** Kein vollständiger Ausschluss von C₁₂.
- **Der binäre Pfadzerfall trägt.** Bei u = 2 sogar punktweise, mit binären Räumen W_{P,i}. Damit ist Opus' erster Schritt erfüllt.
- **Was fällt:**
  - (11, 21) mit u = 0;
  - beide k_H = 11 mit u = 1 und d_Ω + q_Ω = 1;
  - (11, 21) mit u = 1, (1,1), falls 𝓛 ⊂ HP₂;
  - (12, 23) mit u = 0, (0,0) und mit u = 1, d_Ω + q_Ω = 1.
- **Bei u = 2** gibt es auf Y höchstens eine isolierte binäre Rechtsform. Zwei Formen fallen nach dem Prüfer.
- **Was bleibt:**
  - (11, 20), u = 1, (1,1): Die Zusatzquadrik nimmt die Fehlersyzygie auf.
  - (11, 21), u = 1, (1,1), mit f ∉ HP₂: Es bleibt die Gleichung D′Q_F + D𝓕_H + ℓQ_D = BR.
  - (11, 20), u = 2.
  - (11, 21), u = 2: dim 𝒟 = 5. Der Symmetrieschritt steht 15 gegen 15 statt 15 gegen 14.
  - (12, 23): u = 0 mit d_Ω + q_Ω ∈ {1, 2}, u = 1 mit (1,1), dazu u = 2.
- **Dots Befund:** Die feste Y-Geometrie allein liefert nicht die drei binären Rechtsformen von E₁₁.

**Nachgerechnet (Begleitchat).** Der Prüfer läuft mit Exit 0, alle Asserts bestehen:
- Fano-Ränge 6 und 7;
- ein Punkt: 651 Ebenen, 21 Treffer in zwei Bahnen (3 und 18);
- zwei Formen: 17.259 bzw. 79.052 Ebenen ohne Treffer.

Ausgabe in `begleitchat-lauf.txt`.

**Einordnung.** C₁₂ ist deutlich weiter eingeengt, aber es bleiben mehrere echte Reste mit verschiedenen Hindernissen. Das ist kein kurzer Weg mehr wie bei E₁₁. Für m = 12 über F₂ gibt es derzeit keinen klaren Abschluss.

## Nachtrag 20.12. (fünfzehnter): Lean-Schätzung m = 9–11 (Opus)

**übernommen (Quelle).** `erkundung/lean-machbarkeit/opus-schaetzung-m9-11.md` (Claude Code, Opus, Pull Request 1717).

**Kern (übernommen).**
- **Astras Abstieg ersetzt die A₁₀-Kette.** Er deckt A₁₀, A₁₁ und A₁₂ ab, nach Opus' eigenem Lauf und nach der Helium-Gegenlesung. Bei m = 10 sinkt vor allem das Risiko: Der A-Rahmen mit AF (9), (26) und h_ω ≠ 0 sowie der Diagonalschritt entfallen. A₁₁ kostet danach nur noch ½–1 Sitzung.
- **E₁₁ kostet 7–14 Sitzungen**, wenn die A-Kette steht. Teuerster Teil ist Astras Stufe (5,5–10). Dots Fano-Gram-Filter werden in Lean nicht gebraucht.
- **Gesamtschätzung:**
  - (a) A9 allein: 4–6 Sitzungen;
  - (b) A9 mit m = 10: 14–25;
  - (c) A9 mit m = 10 und 11: 23–42, Mitte um 30.
- **Reihenfolge:** Opus empfiehlt drei Etappen mit Toren. Das erste Tor ist die Reduktion auf A₁₀ in Lean, das zweite `tensorRank (ZMod 2) 3 2 10 = 50`, das dritte E₁₁.

**Einordnung.** Der teuerste Einzelposten ist Astras E₁₁-Stufe. Eine kürzere Fassung von E₁₁ würde die Rechnung für (c) am stärksten verbessern. Gleiches gilt für kurze Ersatzargumente der Endaufzählungen, die Helium in Teil 2 zweimal vermutet hat.

## Nachtrag 20.12. (sechzehnter): Dreiwurzelfall (Astra), Gegenlesung m = 11 (Opus), C₁₂-Reste (Helium)

### Astra, Pull Request 1721: `codex-astra-dreiwurzel.md`

**Ergebnis (übernommen).** Bei L = 18 über beliebigem Körper fällt Fables Zwischenfall: A₁₀ mit drei Wurzeln braucht mindestens acht Y-Punkte. Dazu kommen Trägeraussagen:
- Bei kollinearem Defektträger liegen mindestens fünf Y-Punkte außerhalb seiner Geraden.
- Jede bilanzierte Relation trifft mindestens sieben Punkte und acht Knoten.

Der allgemeine Ausschluss ab acht Punkten bleibt offen. Ein Zahlenbeispiel zeigt, dass Dimensionszählung allein nicht reicht (`versuche/V-A10-dreiwurzel-knotenbudget.md`).

**Nachgerechnet (Begleitchat).** `check.py` läuft im eigenen Baum mit Exit 0, die Ausgabe ist zeichengleich mit `run.log`.

### Opus, Pull Request 1720: `opus-gegenlesung-m11.md`

**Urteil (übernommen).**
- **Kein falscher Schritt.** Die Reduktion auf A₁₁ und E₁₁ trägt. Der Ausschluss von A₁₁ trägt auch. Eine knappe Begründung in Astras §2 (A.4) ist durch Lean geschlossen (`zero_d_brentU`, `zero_d_brentQ`). Astras A-Beweis braucht weder L = 18 noch die Kopplung (8).
- **E₁₁-Schlussschritt.** Dots Schluss trägt in allen vier Übergängen.
- **Offen: Lücke E.6.** Sie sitzt in Astras E₁₁-Bericht §4, Absatz 8 (Zweig u = 2, Rang drei, binärer Nullpunkt d). Die benutzte Parallelität heißt u(h_x) = w(h_x) = 0 an den Ω-Stellen, und das ist nicht begründet.
- **Nicht abschließend geprüft:** E.7 (d nicht binär) und Astras §5.
- **Folge.** Die Aussage „kein binärer 54er“ hängt damit am Zweig u = 2 von E₁₁.

**Teil 2 (vermutet).**
1. Der Abstieg deckt A₁₀ auch ohne die Kopplung (8).
2. Am billigsten wäre eine gezielte Nachfrage an Astra zu E.6.
3. Die Schritte nach den Rahmenaussagen sind für Lean klein.

**Nachgerechnet (Begleitchat).** Die vier Programme laufen mit Exit 0, die Ausgaben stimmen mit `lauf.txt` überein. Dort sind nur Hinweise auf Nachläufe fremder Programme zusätzlich vermerkt.

### Helium, Pull Request 1719: `antigravity-c12-reste.md`

**Ergebnis (übernommen).** C₁₂ fällt nicht vollständig.
- **Was fällt:**
  - (12, 23), u = 0, mit (d_Ω, q_Ω) = (0,1) oder (1,0);
  - (11, 21), u = 2, mit binärem d und j ∈ HP₁, sowohl bei U ⊆ HP₂ als auch bei U ⊄ HP₂;
  - der Teil u(h) = 0 aller (12, 23)-Fälle mit u ≤ 1.
- **Eingeengt bleiben** die übrigen Reste, unter anderem mit dim 𝒟 = 5 exakt bei (12, 23), u = 2 und bei (11, 20), u = 2.
- **Präzisierung zu Astras §6:** Bei C₁₂ ist dim Z = 13 = dim Z₄ + 1.

**Nachgerechnet (Begleitchat).** `c12_reste_check.py` läuft mit Exit 0, die Ausgabe ist zeichengleich mit `run.log`.

### Einordnung

- **m = 11 über F₂** steht bis auf eine benannte Lücke, E.6 im Zweig u = 2 von E₁₁. Eine enge Nachfrage an Astra ist vorbereitet (`auftrag-codex-astra-e11-u2-luecke.md`).
- **m = 12:** C₁₂ wird schrittweise kleiner, ist aber nicht geschlossen.
- **Alle Körper:** Der Dreiwurzelfall ist eingeengt, der allgemeine Fall bleibt offen.

## Nachtrag 20.12. (siebzehnter): Lücke E.6 (Astra), Beweisarchitektur (Fable), Moonshot A₁₃ (Opus)

### Astra, Pull Request 1724: `codex-astra-e11-u2-luecke.md`

**Ergebnis (übernommen).**
- **E.6 geschlossen.** Astra wählt die symmetrische Matrix M schon vor der Rangunterscheidung binär. Dann sind die beiden Abbildungen Mx und My binär, die quadratische Spalte A × T(Q) verschwindet bei transzendentem ζ also als Polynom. Daraus folgt ⟨h_x, h_y⟩ ⊆ ker u ∩ ker w, genau die Inklusion, die Opus vermisst hat. Den Schluss mit dem Faktor c ersetzt ein direkter Widerspruch zur Injektivität von Θ.
- **E.7 (d nicht binär)** fällt ohne jede Parallelität, über einen Rangtest an Fano-Kubiken.
- **E.8 (Sonderfall aus §5)** läuft über einen größeren Produktraumtest: 139 Paare, jedem fehlen mindestens zwei Zieldimensionen. Normalen-, Pfadebenentest und Spezialisierung von ζ entfallen.
- Bedingt auf die Eingänge aus Astra-E §§1–4 und Opus E.0–E.5.

**Nachgerechnet (Begleitchat).** `check.py` läuft mit Exit 0 in unter einer Sekunde, die Ausgabe ist zeichengleich mit `run.log`.

**Einordnung.** Damit hat die Kette für R_F₂(⟨3,2,11⟩) = 55 keine benannte Lücke mehr. Der Nachtrag selbst ist nicht gegengelesen.

### Fable, Pull Request 1725: `fable-beweisarchitektur.md`

**Ergebnis (übernommen).**
- **Straffe Verfahren.** Eine Zählidentität r = 6m − |Ω| + (σ₁ + σ₂ + σ₃)/2 zeigt: Bei r = 5m − 1 und |Ω| = m + 1 ist das Verfahren straff, und das ist genau Astras Datensatz, rein binär hergeleitet. Jedes Profil mit g = d = 0 ist straff (A₁₀, A₁₁, A₁₂, D₁₁, B₁₂).
- **Satz 2, 3.** Jede Relation unter den Rang-zwei-Stellen hat mindestens neun Stellen. Es gibt mindestens zwei unabhängige. Also |Ω| ≥ 14, m ≥ 13. Das ersetzt Astras b ≤ 2, die 42 Rahmen, N ≥ S − 3 und den Maskentest durch eine Aufzählung von 12 s.
- **Neue Voraussetzung:** R_F₂(⟨3,2,k⟩) = 5k für k < m (Lemma S, Einsetzen). A₉ wird damit logische Voraussetzung von m = 10, m = 10 von m = 11.
- **Lemma D (Frobenius-Dreh):** u ≥ 3n − k_H. Bei E₁₁ fällt u = 0 damit ohne den Momenttest. Einen kürzeren Gesamtweg für E₁₁ gibt es nicht; C₁₂ bleibt offen.
- **Kosten (Schätzung):** m = 10 etwa 6–11 statt 9–17 Sitzungen; Bündel A₉ + m = 10 + m = 11 etwa 20–36 statt 23–42.
- **Gegenkontrolle:** Die binären 79er, 84er und 89er sind straff, ihre kleinsten Relationen haben genau neun Stellen.

**Nachgerechnet (Begleitchat).** Die drei Programme laufen mit Exit 0, die Ausgabe ist zeichengleich mit `lauf.txt`. Hinweis: Sie importieren `gf2.py` aus ihrem Ordner. In einer Umgebung mit `PYTHONSAFEPATH` braucht man dafür `PYTHONPATH` auf den Ordner.

### Opus, Pull Request 1726: `opus-moonshot-a13-f2.md`

**Ergebnis (übernommen).**
- Astras Abstieg verlängert sich auf m ≤ 13, k ≤ 14. Den weggefallenen Schluss b ≤ 2 ersetzt die Zählung 7b ≤ S ≤ 3k − D. Bis m = 13 gibt es keinen Hilfsfall k > m + 1.
- **Hauptfall b = 2:** S ≤ 17, der Rahmentest gibt höchstens M = 12, nötig wären 14. Heliums Vermutung M ≤ 11 stimmt bei S = 17 nicht (M = 12), reicht aber.
- **Ein Restfall bleibt:** b = 1, Farbränge (10, 7, 8), lokaler Überschuss eins in der Zehnerfarbe. Der übertragene Rahmentest schließt ihn nicht aus (`versuche/V-A13-b1-rahmentest.md`).
- **Negativkontrolle bestanden:** Der binäre 79er steht im Hauptfall mit Gleichheit überall und besteht den Rahmentest (S = 20, M = 18 ≥ 17). Das Argument versagt bei m = 16 nur am Budget.
- **Für ⟨3,2,13⟩:** Dots 14er-Kerntest ist eine Instanz der Daten bei (13, 14), ohne Astras Rahmeneingänge. Fällt der Restfall, fallen beide gesättigten Profile k = 39; die fünf ungesättigten bleiben.

**Nachgerechnet (Begleitchat).** `ungleichungen.py`, `rahmen.py 17` (reduziert, 42 s), `kontrolle.py` und `rest_b1.py` laufen mit Exit 0. Die Zahlen stimmen mit dem Bericht: Bei S = 17 ist die größte Kapazität 12, nötig 14; die Kontrolle gibt für den 79er b = 2, S = 20, M = 18 und für den 89er M = 21; der Restfall hat 208 Treffer (125 kollinear, 83 nicht kollinear). Den vollen Lauf `rahmen.py 17 --full` (etwa eine Viertelstunde) habe ich nicht zu Ende abgewartet.

**Offen:** Im Pull Request fehlen die Logdateien, auf die der Bericht verweist. Ich lege meine Nachläufe unter den genannten Namen in den Ordner (`ungleichungen.log`, `rahmen.log`, `kontrolle.log`, `rest_b1.log`). `rahmen_full.log` und `astra_neu.log` fehlen weiter.

### Einordnung

- **m = 11 über F₂:** keine benannte Lücke mehr. Vor dem Bündel fehlt eine Gegenlesung von Astras Nachtrag.
- **m = 10–12, A-Profile:** Es gibt jetzt zwei Wege, Astras Abstieg (zweimal gegengelesen) und Fables kürzeren (ungegengelesen). Für die Einreichung trägt Astras Weg; Fables Weg ist der Kandidat für Lean.
- **m = 12:** C₁₂ bleibt offen.
- **m = 13:** A₁₃ bis auf einen Restfall, nicht gegengelesen.

## Nachtrag 20.12. (achtzehnter): Gegenlesung der Beweisarchitektur (Helium)

### Helium, Pull Request 1730: `antigravity-gegenlesung-beweisarchitektur.md`

**Teil 1, Urteil (übernommen).** Fables Weg trägt für m = 10, 11, 12, ohne strukturelle Lücke in Fables eigenen Herleitungen. Fünf Punkte tragen mit Präzisierung, Satz 3 trägt ohne.
- **Präzisierungen:**
  - Lemma S: Die Richtung ⊇ beim Kern der Projektion gehört ausgeschrieben; Helium liefert die Zerlegung T = T′ + τ_{N″}.
  - Lemma P: Begründung fehlt, warum die Endpunkttensoren keine zweite Relation haben; Helium ergänzt sie.
  - Aufzählung: Für den Ausschluss zählt γ − κ (Gruppen minus Komponenten), nicht γ allein. Nachgerechnet über alle 504 Fälle: ρ(T) = γ − κ; 444 fallen dadurch, die übrigen 60 am Dreiecksverbot.
  - Der Satz „kein Verfahren mit genau m + 1 Rang-zwei-Faktoren“ gilt nur für 8 ≤ m ≤ 12.
  - Lemma D: ein Umformungsschritt gehört sichtbar gemacht; die Injektivität folgt direkt aus Lemma F in der Originalform.
- **Unabhängig nachgeprüft:** die sieben Geradenmuster als genau sieben Bahnen unter GL₃(F₂), die Defektmaxima 1, 2, 1, Brent für die drei Katalogverfahren.
- **Bedingungen bleiben:** R_F₂(⟨3,2,k⟩) = 5k für k < m, die Rahmenbrücke K3 und bei m = 11 Astras e_c ≤ 1.

**Teil 2 (vermutet).**
1. Für Lean reicht bei K8 vermutlich γ − κ und das Dreiecksverbot, ohne Schleife über alle Teilmengen.
2. Der Ausnahmefall bei m = 11 (r = (9, 6, 6)) könnte sich ohne Astra §3 erledigen lassen.
3. Fables Nebenergebnis in §7 (k_H = 3n im straffen Fall) könnte ein kurzes Werkzeug für A₉ geben.

**Nachgerechnet (Begleitchat).** Fables `run.sh` hatte ich schon mit gleicher Ausgabe ausgeführt (siebzehnter Nachtrag). Helium hat seine eigenen Prüfskripte nicht ins Repo gelegt; seine Zusatzzahlen (504 Fälle, 444 und 60, sieben Bahnen) sind deshalb nicht nachlaufbar.

**Einordnung.** Fables Weg für die A-Profile ist jetzt einmal gegengelesen und trägt. Er ist der Kandidat für die Lean-Fassung von m = 10–12.

## Nachtrag 20.12. (neunzehnter): A₁₃-Restfall (Dot), Gegenlesung E.6 (Opus)

### Dot, Upload: `chatgpt-a13-restfall.md`

Abgelegt mit dem Programm aus dem Anhang als `chatgpt-a13-restfall/a13verify.py`. Attribution: OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert).

**Ergebnis (übernommen).** Der Restfall aus Opus' A₁₃-Bericht (b = 1, Farbränge (10, 7, 8), e = (1, 0, 0)) ist leer.
- **Ansatz 1:** Mit Fables Lemma H trägt die einzige Relation höchstens elf markierte Stellen. Ein endlicher Test über universelle rechte Räume lässt von Opus' 208 Rahmenmengen nur N = 9, 10, 11 zu. Die rechte Bilanz 13 ≤ w_T + (8 − w₀) + (7 − w₁) lässt fünf Rahmen übrig, alle mit N = 9.
- **Ansatz 2 (von Hand):** Im Neunerfall liegen die rechten Werte der fünf unmarkierten Stellen im vierdimensionalen Quotienten auf drei Zweierflächen und hängen nur von einem Parameter in F₂² ab. Sie geben höchstens drei verschiedene Nichtnullklassen, gebraucht würden vier.
- **Folge:** Mit Opus' Eingängen fällt A₁₃ über F₂, und die beiden gesättigten Profile k = 39 des binären ⟨3,2,13⟩ fallen. Die fünf ungesättigten Profile bleiben.

**Nachgerechnet (Begleitchat).** `a13verify.py` läuft mit Exit 0 in 8 s. Die Ausgabe ist zeichengleich mit dem Bericht (`ausgabe-begleitchat.txt`): 125 + 83 Rahmenmengen, fünf Quotientenfälle.

### Opus, Pull Request 1733: `opus-gegenlesung-e6.md`

**Teil 1, Urteil (übernommen).** Astras Nachtrag trägt. E.6 und E.7 tragen, E.8 trägt mit Präzisierungen. Für R_F₂(⟨3,2,11⟩) = 55 bleibt im Zweig u = 2 keine Stelle offen. Die Kette aus der m = 11-Gegenlesung trägt vollständig, bedingt auf:
- übernommene Rahmenaussagen (Θ injektiv, W_P fest und binär, Konventionen des bewegten Rahmens);
- zwei Lücken, für die Lean-Bausteine vorliegen (1.4 und A.4; es fehlt jeweils nur der zusammensetzende Satz);
- die obere Schranke 55 (Hopcroft–Kerr).
- **Präzisierungen:** Ob d binär ist, entscheidet man in den ursprünglichen Außenkoordinaten. Der Produktraumtest hat Biss: Ohne gemeinsames (f, g) ist der Defekt null.
- Eigene Neuprogrammierung mit anderer Kodierung, gleiche Zahlen (139 Paare, Defekte 2 bis 6).

**Teil 2 (vermutet).**
1. Der E.6-Hebel ist allgemein und könnte C₁₂-Zweige ohne Momenttest schließen.
2. Der Endtest in E.8 lässt sich mit kurzen Zeugenvektoren führen, gut für Lean.
3. Die schwächste Stelle liegt jetzt in den übernommenen Rahmenaussagen (W_P binär, Rückzug über J₂).

**Nachgerechnet (Begleitchat).** Die beiden Programme aus Opus' Anhang laufen mit Exit 0, die Ausgaben stimmen mit dem Bericht überein.

### Einordnung

- **m = 11 über F₂:** Die Kette ist gegengelesen und trägt vollständig, bedingt auf die übernommenen Rahmenaussagen.
- **m = 13:** A₁₃ fällt mit Dots Restfall; beides ist nicht gegengelesen. Damit fallen auch die gesättigten Profile des binären Dreizehners.
- **m = 12:** C₁₂ bleibt offen (Opus-Moonshot läuft).

## Nachtrag 20.12. (zwanzigster): Moonshot C₁₂ (Opus)

### Opus, Pull Request 1737: `opus-moonshot-c12.md`

**Ergebnis (übernommen).** Kein Rest von C₁₂ fällt vollständig. Nach zwei Ansätzen greift die Abbruchregel.
- **Ansatz 1 (Fables Modell, Lemma D):** kein eigener Hebel. Fables Modell ist genau der Fall „H binär“; Lemma D gibt für C₁₂ nichts Neues.
- **Ansatz 2 (Astras binäre Wahl), Lemma B:** In den drei Resten mit u = 2 und dim 𝒟 = 5 zerfällt der rohe Fehleroperator binär, G_T = c(T)·V₀. Der Kern K_uw ist über F₂ definiert. Der Fall „H binär“ (r = 1) fällt in allen drei Resten.
- **Offen:** „H nicht binär“ (r = 2, 3) in diesen drei Resten; dazu die vier Reste mit ℓ₀ > 0, für die kein binärer Raum 𝒟 existiert und keiner der beiden Ansätze greift.
- **Kontrolle:** Lemma B selbst ist nicht F₂-spezifisch, seine Eingänge sind es (binäre W_P, Lemma F).
- Heliums Tabelle hat acht offene Zeilen, nicht sieben; Opus führt alle acht.

**Nachgerechnet (Begleitchat).** `lokal.py` läuft mit Exit 0 in 70 s, die Ausgabe ist zeichengleich mit `lokal.log`.

**Einordnung.** C₁₂ wird kleiner, schließt sich aber nicht bald. Das bestätigt, A₉ allein einzureichen. Vergeben: Dot zu den Fällen „H nicht binär“ (`auftrag-chatgpt-c12-lemma-b.md`).

## Nachtrag 20.12. (einundzwanzigster): Lemma B, Fälle „H nicht binär“ (Dot)

### Dot, Upload: `chatgpt-c12-lemma-b.md`

Abgelegt mit dem Programm als `chatgpt-c12-lemma-b/c12lemmab.py`. Attribution: OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert).

**Ergebnis (übernommen).**
- **Lemma B** trägt in dem Teil, den Dot benutzt. Er leitet die Rang-eins-Faktorisierung und die Aussage über K_uw aus E1–E4 neu her.
- **e = 1 (r = 2):** Ein Relationstest über die Koordinatenrelationen ergibt fünf Bahnen von Signaturpaaren. Zwei davon fallen in allen drei Resten, drei bleiben. Was der Test nicht prüft: ob ein Relationsraum mit den echten Y-Punkträumen und 17 Ω-Stellen realisierbar ist.
- **e = 0 (r = 2, 3):** Der Test schließt nichts aus. Es gibt mindestens vier inaktive Stellen, ohne isolierte Rechtsform bei d mindestens fünf.
- **Präzisierung zu Opus §3.4:** Nur die drei binären Richtungen von U werden von einem Produkt zweier Geraden durch d annulliert, nicht jedes Element.

**Nachgerechnet (Begleitchat).** `c12lemmab.py` läuft mit Exit 0 in unter einer Sekunde, die Ausgabe ist zeichengleich mit dem Bericht (`ausgabe-begleitchat.txt`).

**Einordnung.** C₁₂ wird wieder etwas kleiner, aber kein Rest fällt ganz. Der F₂-Strang ist bei C₁₂ an einem Punkt, an dem lokale Tests nicht mehr reichen.

## Nachtrag 20.12. (zweiundzwanzigster): C₁₂, ein Weg ohne H (Fable)

### Fable, Pull Request 1759: `fable-c12-neuer-ansatz.md`

**Ergebnis (übernommen).** C₁₂ ist nicht ausgeschlossen, aber es gibt einen neuen Zugang.
- **Wörterbuch für nichtstraffe Verfahren (Satz A):** u und ℓ₀ aus dem bewegten Rahmen sind binäre Größen des Verfahrens. Die Ω-Stellen außerhalb des Trägers von U (Ω₀) haben Klassen, die modulo E_Y unabhängig sind, sobald E_Y⁺ = E_Y.
- **Reste mit u = 2 (Nr. 3 bis 6):** binärer Datensatz ohne H, gleiche Gestalt wie der straffe Fall. „H binär“ und „H nicht binär“ zugleich erfasst.
- **Satz C:** |Ω₀| ≤ 12, mit Dots Punktzerfall |Ω₀| ≤ 11. Mindestens fünf bzw. sechs der 17 Ω-Stellen liegen im Träger von U.
- **Kein Ausschluss:** Für die Stellen im Träger von U versagen (G), (L) und (S) zugleich. Die Reste mit ℓ₀ > 0 erreicht der Weg nicht; dort fehlt die Unabhängigkeit der Klassen um δ_Y (vermutet δ_Y ≤ ℓ₀).
- **F₂ gebraucht:** beim Einsetzen (Ränge von ⟨3,2,10⟩, ⟨3,2,11⟩ über F₂), bei den 42 Rahmen der Fano-Ebene, bei drei Farben.
- Fünf weitere globale Ansätze tragen nicht (`versuche/V-C12-neuer-ansatz-global.md`).
- Kontrollgrenze: Unter den 549 Testverfahren ist keines mit u > 0.

**Nachgerechnet (Begleitchat).** `datensatz.py`, `zaehlung.py` und `relationen.py` laufen mit Exit 0, die Ausgaben sind zeichengleich mit den abgelegten Läufen (bei `konstanter_teil.py` bis auf die Laufzeitangaben; Laufzeit hier etwa viereinhalb Minuten).

**Einordnung.** Ein echter neuer Zugang, der Fables straffe Maschine auf C₁₂ überträgt. Er schließt C₁₂ nicht, macht aber aus „H nicht binär“ eine Frage über die Stellen im Träger von U. Fables offene Ansatzpunkte (§5): die Kerne ker ζ für ζ ∈ U und der Quotient nach d (Format ⟨2,2,12⟩, Rang 42).

## Fable, Pull Request 1763: `fable-c12-quotient-222.md` (20.12.2026)

**Ergebnis (übernommen).**
- Kein Ausschluss, für keinen Rest und keinen der Fälle e = 0, e = 1.
- ker ζ trägt nicht: Jede aktive Stelle hat in mindestens zwei Farbkanälen einen Endpunkt außerhalb des Farbraums, ker ζ hat dieselben reinen Teile wie V_Y.
- Der Quotient nach d trägt nicht: Länge 47 − δ gegen Shitovs Rang 42 (übernommen), keine Straffheit. Shitov verbietet in Nr. 3 nur eine Zahlenkombination.
- Neuer dritter Weg in den Koordinaten von 𝒟 (Rest Nr. 3): Satz E gibt mindestens sieben (ohne isolierte Rechtsform acht) der 17 Ω-Stellen im Träger von U, bisher fünf bzw. sechs. Satz F (nachgerechnet) findet einen binären dreidimensionalen Teilraum Z mit fester Bijektion.
- Hängestelle: Rest Nr. 3 ist gleichwertig zu einem endlichen Datensatz in F₂⁵ (21 Teilräume, 17 Stellen, rund 300 Bit). Nicht durchsucht.

**Nachgerechnet (Begleitchat).** `kontrolle_d.py` (Positivkontrolle an neun Verfahren) und `konstanter_teil.py` (Aufzählung zu Satz F) laufen mit Exit 0, die Ausgaben sind zeichengleich mit den abgelegten Läufen (bei `konstanter_teil.py` bis auf die Laufzeitangaben; Laufzeit hier etwa viereinhalb Minuten).

**Einordnung.** Der Zugang über ker ζ und ⟨2,2,12⟩ ist erledigt (`versuche/V-C12-quotient-222.md`). Neu ist, dass Rest Nr. 3 jetzt eine endliche Suchfrage ist. Ob sie in vertretbarer Zeit endet, ist offen. Die Reste Nr. 4 bis 6 sind dafür noch nicht vorbereitet.

## Astra, Pull Request 1796: `codex-astra-c12-rest3.md` (21.12.2026)

Auftrag `auftrag-codex-astra-c12-rest3.md`, Lesestand `e359a0a`.

**Ergebnis (übernommen).**
- Rest Nr. 3 von C₁₂ ist unter den übernommenen Profileingängen ausgeschlossen.
- Weg: Projektion des Fehlers längs des konstanten Teils auf die Relationsmatrizen M: Λ → Mat₃(F₂); Bahnsuche über die Bildräume (h = 1 bis 5). Bei e = 1 bleibt nichts, bei e = 0 bleiben sechs Belegungen, die sich nur in der Farbwahl unterscheiden, also eine Normalform.
- Die Normalform erzwingt sieben Stellen (je zwei pro Zeilentyp und eine inaktive). Hebt man sie in die Farbräume zurück und ergänzt auf Dimension 21, passen in jedem der 28 568 Blätter höchstens zehn Ω-Produkte zum Pfadraum; gebraucht werden 17.
- Zwei unabhängige Zählungen (Pfadklassen und volle 45-Bit-Tensoren) stimmen an jedem Blatt überein. Kein Solver, kein Zufall.
- Übernommen, nicht nachgeprüft: Unabhängigkeit der Produkte, 42/17 Stellen, Punkt- und Farbzerfall von B, binärer Raum 𝒟, Lemma B samt Ausschluss von Grad zwei, keine linearen Annullatoren von U.
- Auf Nr. 4 bis 6 nicht unmittelbar übertragbar (k_H = 12 geht in die Determinante ein).

**Nachgerechnet (Begleitchat).** `run.sh` (beide Programme, g++ -O3) läuft mit Exit 0 in etwa 13 Sekunden; `search.txt` und `lift.txt` zeichengleich.

**Einordnung.** Der erste der acht C₁₂-Reste ist zu. Die Rechnung ist schnell und doppelt gezählt, aber die Reduktion in §§1–3 (Projektion, Normalform, die sieben notwendigen Stellen) ist Prosa von Astra und braucht eine Gegenlesung, bevor man auf ihr baut. Offen bleiben Nr. 1, 2, 7, 8 (ℓ₀ > 0) und Nr. 4 bis 6.

## Helium, Pull Request 1799: `antigravity-gegenlesung-c12-rest3.md` (21.12.2026)

Auftrag `auftrag-antigravity-gegenlesung-c12-rest3.md`, Lesestand `cbc552a`.

**Ergebnis (übernommen).**
- Urteil zu Astras Rest Nr. 3: Punkte 1 bis 4 tragen mit Präzisierung, Punkt 5 (Hebung, `lift.cpp`) trägt. Keine Lücke, kein Fallverlust.
- Präzisierungen: Erzeugung von X durch die rechten Y-Werte folgt aus J → J_Y injektiv; H ist kein beliebiger generischer Hyperraum, sondern ker(c_F(·)(1, ζ)), Astra benutzt nur das; der Ausschluss von e = 2 folgt in Nr. 3 über r = 1 (anders als in Nr. 4); die Bezeichnung der Diagonal- und Nebendiagonalblöcke.
- Nachgerechnet von Helium: GL₃(F₂)-Erzeugung der Züge, Graßmann-Anzahlen, `path` in allen 9216 Kombinationen gegen die Rohtensoren.
- Teil 2 (vermutet): Übertragung auf Nr. 4 und 6 mit geschwächter Determinantenbedingung; ein kurzer Schrankenbeweis hinter 10 < 17; die Projektion als allgemeiner Vorfilter.

**Einordnung.** Rest Nr. 3 ist damit gegengelesen. Heliums erster Punkt aus Teil 2 ist inzwischen von Dot ausgeführt (nächster Abschnitt).

## Dot: `chatgpt-c12-singulaere-projektion.md` (21.12.2026)

Upload von Justus, ohne Auftragsdatei; Lesestand `cbc552a`.

**Ergebnis (übernommen).**
- Astras Projektionstest auf k_H = 11 übertragen, mit Rangbedingung statt Determinante (Rang 2 bei j = 0, 3 bei j = 1, a₀ = 3 + j Gleichungen). In allen vier Läufen (a₀ = 3, 4; Grad 0, 1) bleibt **keine** linear verträgliche Konfiguration.
- Damit fallen Nr. 4 und der Fünferteil von Nr. 6, in beiden Fällen des gemeinsamen rechten Kerns; bei Nr. 5 die Fälle, in denen S, aber nicht U einen Annullator hat.
- Mit annullierbarem U (Nr. 5, Nr. 6) bleibt die gemischte Syzygie; ein beweglicher Zeuge (`beweglich-exakt.py`) zeigt, dass die naive Rangzählung „höchstens fünf“ dort nicht trägt.
- Nr. 1, 2, 8: dim K_uw = 3; Nr. 7 ebenso außer im Rang-2-Fall von R. Kein Ausschluss; Astras Test passt dort nicht, weil die Y-Pfade kein direktes Produkt sind.
- 59 ≤ R_{F₂}(⟨3,2,12⟩) ≤ 60 bleibt.

**Nachgerechnet (Begleitchat).** `run.sh` (search, search4orb, beweglich-exakt) läuft mit Exit 0 in etwa 15 Sekunden; drei Ausgaben zeichengleich.

**Einordnung.** Die Restliste von C₁₂ schrumpft deutlich: Nr. 3 (gegengelesen) und Nr. 4 sind zu, Nr. 5 und 6 nur noch im annullierbaren Zweig offen. Die Reduktion in §§1–2 überträgt Astras Prosa und braucht ihre eigene Gegenlesung. Schwer bleiben Nr. 1, 2, 7, 8 (ℓ₀ > 0).

## Helium, Pull Request 1804: `antigravity-gegenlesung-c12-singulaer.md` (21.12.2026)

Auftrag `auftrag-antigravity-gegenlesung-c12-singulaer.md`, Lesestand `59fab92`.

**Ergebnis (übernommen).**
- §1 (Übernahme aus Astras Rahmen, Ersatz „U ohne Annullator“ bei Nr. 5) trägt mit Präzisierung; §4 (dim K_uw = 3, δ_Y ≤ 2ℓ₀) trägt mit Präzisierung; die Aufzählung in `search.cpp`/`search4orb.cpp` trägt innerhalb ihrer Schranke.
- **Lücke 1 (§2):** Bei j = 1 gibt Fables (B4) nur Σ_{P,c} ≥ 20, nicht Σ_P ≥ 20. Punktsummen 18 und 19 sind nicht ausgeschlossen; `search4orb.cpp` überspringt 1 110 Bahnen. Helium hat 19 davon (h = 5, Summe 18) nachgerechnet: nichts verträglich. 1 091 Bahnen bei h = 3, 4 bleiben ungeprüft.
- **Lücken 2 und 3 (§3):** Bei nichtbinärem E erzwingt D(a)h₁ + E(a)h₂ = 0 auf {D = 0} nicht h₂ = 0 (Gegenbeispiel), und G = D(D + E)h₁ gilt nur für binäres E.
- Teil 2 (vermutet): die Lücke 1 durch denselben Lauf mit Grenze 18 schließen; eine korrigierte Frobenius-Formel für nichtbinäres E; ein kompakterer Test für Nr. 1, 2, 7, 8.

**Einordnung.** Nr. 4 und der Fünferteil von Nr. 6 sind damit nur bis auf die Fälle j = 1 mit Punktsumme 18 oder 19 ausgeschlossen. Das ist ein endlicher Lauf, kein neues Argument. Die Lücken in §3 betreffen den annullierbaren Zweig, den Dots nächster Bericht (unten) auf anderem Weg angeht.

## Dot: `chatgpt-c12-restfaelle.md` (21.12.2026)

Upload von Justus. Der Bericht nennt keinen Auftrag und keinen Lesestand; nach Zeitpunkt und Inhalt wohl die Antwort auf `auftrag-chatgpt-c12-l0-reste.md`, aber über ihn hinaus (mehrere Reste, Nr. 5 und 6 entgegen der Abbruchregel).

**Ergebnis (übernommen).**
- Nr. 1, 2: Y-Punktblöcke zerfallen in Paarlinien, Dreier-Ebenen und freie Einzelstellen; die Defekte sind zwei bzw. ein Atom. Ein binäres Büschel für den vierten H-Generator vom Grad 1 bis 4 bzw. 1 bis 2. Kein Ausschluss.
- Nr. 5 und Nr. 6 (annullierbares U): fallen ohne Binaritätsannahme (§4.1, §4.2), auf einem neuen Weg über die Y-Budgets und K35a, nicht über Dots §3 aus dem Bericht davor.
- Nr. 7: Rang 2 fällt (Prüfer: 609 Normalensätze, Rang 6 kommt nicht vor; Fano-Kubikfilter); Rang-eins-Fehler fallen (§4.3). Rang 3 bleibt mit einer festen binären Rechtsform auf zwei Y-Punkten.
- Nr. 8: D ist binär, nach Shift Dg = U_F, f = D′g, g binär bis auf Skalar; ein zweifarbiger Träger bleibt.

**Nachgerechnet (Begleitchat).** `pruefer.py` läuft, Ausgabe gleich `ausgabe.txt`. Es prüft nur die Zählung zu Nr. 7, Rang 2.

**Einordnung.** Wenn das trägt, bleiben von C₁₂ nur noch Nr. 1, 2, 7 (Rang 3) und 8, dazu der endliche Lauf für Nr. 4 bei j = 1. Fast alles ist Prosa und braucht eine Gegenlesung.

## Opus, Pull Request 1809: `opus-c12-j1-lauf.md` (21.12.2026)

Auftrag `auftrag-opus-c12-j1-lauf.md`, Lesestand `5c52ce6`.

**Ergebnis (übernommen).**
- Bei j = 1 ist nur Σ_P(5 − h + dim D_P) ≥ 18 begründet (k ≤ 3 Punkte mit x₀ ∈ W_P); Fables (B4) gibt nicht mehr. Heliums Befund trifft zu. Dots drei Achtdimensionalräume decken auch Summe 18 und 19.
- Lauf mit Schranke 18 (eine Zeile in `search4orb.cpp` geändert): 1 110 zusätzliche Bahnen, nach (h, Summe) 201, 575, 315, 19, in beiden Gradfällen **linear 0**. Dots Originallauf byte-gleich wiederholt.
- Damit ist Heliums Lücke 1 geschlossen, im unveränderten Testrahmen.

**Nachgerechnet (Begleitchat).** `run.sh` läuft, alle Ausgaben gleich.

## Helium, Pull Request 1810: `antigravity-gegenlesung-c12-restfaelle.md` (21.12.2026)

Auftrag `auftrag-antigravity-gegenlesung-c12-restfaelle.md`, Lesestand `b7a0293`.

**Ergebnis (übernommen).**
- Alle zehn Punkte tragen mit Präzisierung, keine Lücke: §0 (Eingänge, K35a, Budgets), §4.1 (Nr. 5), §4.2 (Nr. 6), §4.3 (Rang-eins-Fehler), §2 (Nr. 7 Rang 2 samt Prüfer, absorbierbarer Fehler, Fano-Kubikfilter; Rang 3 als Struktur), §1 (Nr. 1, 2), §3 (Nr. 8).
- §4.1 und §4.2 umgehen die beiden §3-Lücken aus dem singulären Bericht vollständig.
- Teil 2 (vermutet): Nr. 7 Rang 3 über eine gemeinsame Projektion auf (E, E′, j, k); Nr. 8 über einen kleinen endlichen Test mit Z₄; Nr. 1 und 2 über das Büschel 𝒟_rel.

**Einordnung.** Damit sind von C₁₂ Nr. 3, 4, 5, 6 zu und von Nr. 7 der Rang 2. Offen bleiben Nr. 1, 2, 7 (Rang 3) und 8.

## Dot: `chatgpt-c12-gemeinsamer-lift.md` (21.12.2026)

Upload von Justus, ohne Auftragsverweis.

**Ergebnis (übernommen).**
- Nr. 2, Einzelatom, Grad eins: beide Fehler und alle drei Pfadkanäle auf denselben rohen rechten Koordinaten; ein abschließender Rangtest entscheidet für feste Y-Daten die Existenz einer Brent-Ausgabe.
- Projektion: 65 Raumvertreter, 951 reguläre Koeffizientenpaare; es überlebt nur der Matrixraum ⟨160, 1⟩ (h = 2).
- Lift: alle 27 Fünfer-Seeds fallen; 5 260 vollständig geprüfte Blätter, höchstens zehn passende Ω-Produkte, Ausgaberang höchstens acht.
- Offen in Nr. 2: Grad zwei und das Dreieratom.

**Nachgerechnet (Begleitchat).** `run.sh` (projection, lift) läuft in etwa 15 Sekunden, Ausgabe zeichengleich.

**Einordnung.** Ein Teil von Nr. 2 ist zu. Die Rechnung folgt Astras Rest-3-Muster und steht auf `chatgpt-c12-restfaelle.md` §1, das Helium gerade gegengelesen hat.

## Dot: `chatgpt-c12-atomreste.md` (21.12.2026)

Upload von Justus, ohne Auftragsverweis.

**Ergebnis (übernommen).**
- Nr. 1, zwei Einzelatome, Grad eins: fällt über Labelräume G_σ (direkt für die sechs Rahmentypen) und die Momentengerade (mindestens vier Rahmen) gegen dim ker M = 3. Prüfer `zwei.cpp`: 216 kompatible Treffer, alle in ⟨160, 1⟩, mit harten Assertions.
- Nr. 1, gleiche Nullfarbe: in allen Graden, weil Primitivität auf Grad eins senkt.
- Nr. 2, Dreieratom, Grad eins: fällt; `trio.cpp` und der Lift über alle 126 Seeds, höchster gemeinsam hebbarer Ausgaberang 10 statt 15.
- Nr. 2, Einzelatom, Grad zwei: lokaler Test, 12 von 125 Signaturen fallen, 113 bleiben.
- Restliste: Nr. 1 mit Dreieratom und verschiedene Nullfarben in höherem Grad; Nr. 2 Grad zwei; Nr. 7 Rang 3; Nr. 8.
- **Quellenverweis:** §1 nennt einen „Nr.-1-Bericht §3“ unter `chatgpt-c12-l0-reste.md`; diese Datei gibt es nicht. Gemeint ist vermutlich `chatgpt-c12-restfaelle.md` §1.

**Nachgerechnet (Begleitchat).** `trio`, `zwei`, `grad2.py` laufen, Ausgaben gleich; `check-coverage.py` bestätigt 126/126 Seeds aus den mitgelieferten Lift-Ausgaben. Den Lift `tl_fast i 6` (i = 0 bis 5) habe ich vollständig neu laufen lassen, zusammen etwa drei Minuten: 126/126 Seeds abgeschlossen, kein „FULL RANK“, höchster Ausgaberang 10, höchste Kandidatenzahl 19, wie im Bericht. **Abweichung:** Die mitgelieferten Dateien unter `shards/` passen nicht zum mitgelieferten `tl_fast.cpp`. Shard 0 bricht dort bei Seed 90 ab und zählt mehr vollständige Blätter (etwa 1 454 statt 616 bei Seed 6). Vermutlich stammen sie aus einer früheren Programmfassung. Das Endergebnis ist dasselbe.

**Einordnung.** Weitere Teilfälle von Nr. 1 und 2 sind zu. Fast alles bis auf die Rechnungen ist Prosa und nicht gegengelesen. Der Gesamtrang bleibt 59 oder 60.

## Helium, Pull Request 1816: `antigravity-gegenlesung-c12-lift-atome.md` (21.12.2026)

Auftrag `auftrag-antigravity-gegenlesung-c12-lift-atome.md`.

**Ergebnis (übernommen).**
- Lift-Bericht (Nr. 2, Einzelatom, Grad eins): trägt; Reduktion und Projektion mit Präzisierung.
- Atomreste: Nr. 1 gleiche Nullfarbe, Nr. 1 Fall L₀ = L, Nr. 2 Dreieratom Grad eins, Grad-zwei-Filter tragen mit Präzisierung.
- **Eine Lücke:** Nr. 1, zwei Einzelatome, Fall L₀ ≠ L. Der Momentenwiderspruch stützt sich auf eine „gemeinsame q/p-Relation ohne Nullgewichte“ aus einem nicht vorhandenen Bericht `chatgpt-c12-l0-reste.md`. Die Aussage steht nirgends im Repo; `zwei.cpp` prüft nur die F₂-Unabhängigkeit der Paare, die K-Unabhängigkeit von q + zp scheitert auf allen 216 Geraden mit drei aktiven Rahmen.
- **Korrektur meiner Lesenotiz:** `chatgpt-c12-restfaelle.md` §1 deckt die zitierte Aussage nicht ab.
- Teil 2 (vermutet): die Lücke über rk(Z₄|_I) = |I| − 3 auf den kompatiblen Rahmen schließen; schärfere Schranke j = 12 in `projection.cpp`; `tl_fast.cpp` und `shards/` bereinigen.

## Helium, Pull Request 1818: `antigravity-c12-nr7-nr8.md` (21.12.2026)

Auftrag `auftrag-antigravity-c12-nr7-nr8.md`, Lesestand `a8c97f5`.

**Ergebnis (übernommen).**
- **Nr. 8 fällt:** Reduktion über den binären Fehlerkern H₀ (dim 3), den Raum 𝒟_rel mit Basis (T₄, T₅) und Frobenius-Kürzung an r₄U_F; in `verify_nr8.py` bleibt keines der 9 (r₄, Ziel)-Paare.
- **Nr. 7 Rang 3:** Unterfall I fällt wie Nr. 8; Unterfall II eingeengt (κ = 1 + ζ; bei P₀ auf E′ = 0 ist k binär, 4 von 8 Paaren fallen); Unterfall III offen. Abbruchregel; Ansatz in `versuche/V-C12-nr7-rang3-h0-t5.md`.

**Nachgerechnet (Begleitchat).** `verify_nr8.py` und `verify_nr7_r3.py` laufen, Ausgaben zeichengleich.

**Einordnung.** Stand C₁₂: zu sind Nr. 3, 4, 5, 6, Nr. 7 Rang 2, Nr. 8 (ungegengelesen), Nr. 2 Einzelatom Grad eins und Dreieratom Grad eins, Nr. 1 gleiche Nullfarbe; offen bleiben Nr. 1 mit zwei Einzelatomen bei L₀ ≠ L (Lücke), Nr. 1 mit Dreieratom und verschiedene Nullfarben höheren Grades, Nr. 2 Grad zwei, Nr. 7 Rang 3 Unterfälle II und III.

## Dot: `chatgpt-c12-l0-reste.md` (21.12.2026, verspätet abgelegt)

Antwort auf `auftrag-chatgpt-c12-l0-reste.md`, erst jetzt von Justus weitergegeben. Das ist die Datei, auf die `chatgpt-c12-atomreste.md` §1 verweist und die Helium (`antigravity-gegenlesung-c12-lift-atome.md`, A1d) nicht finden konnte.

**Ergebnis (übernommen).**
- Gewählt: Nr. 1 (U = 0, J = HP₁, Momententräger auf einer binären Geraden L₀).
- Auf L₀ liegen alle rohen Zeilen der Ω-Stellen in W₀ (dim 9); der transversale Anteil des vierten Fehlers verlangt einen Rangabfall des q-Büschels Q_I gegenüber dem rohen Spann M.
- Bei Ranggleichheit und d ∉ L₀ verschwinden f₁, f₂ auf allen Ω-Stellen von L₀; bei d ∈ L₀ nicht notwendig.
- §3: aus a_iF ⊥ Z₄ dieselben Gewichte c_t = F_tλ_t⁻² für q und p: Σ c_t q_t = 0 und Σ c_t p_t = 0. Ausdrücklich keine Aussage über zwei unabhängige oder binäre Relationen.
- Kein Ausschluss von Nr. 1.

**Nachgerechnet (Begleitchat).** `pruefer.py` läuft, Ausgabe gleich.

**Einordnung.** Die gemeinsame Relation, auf die der Atomreste-Bericht sich beruft, steht hier (§3). Ob sie den Momentenwiderspruch bei L₀ ≠ L trägt, also mit „ohne Nullgewichte“ und „gemeinsamer Rohskalierung pro Rahmen“, ist damit nicht entschieden; das klärt der Auftrag `chatgpt-c12-nr1-luecke`.

## Dot: `chatgpt-c12-nr1-luecke.md` (21.12.2026)

Auftrag `auftrag-chatgpt-c12-nr1-luecke.md`.

**Ergebnis (übernommen).**
- Der Übergang von der q- zur p-Relation in `chatgpt-c12-l0-reste.md` §3 ist nicht hergeleitet; Dot zieht die gemeinsame gestapelte Relation zurück. Gültig bleibt Σ c_t q_t = 0 mit c_t = F_tλ_t⁻² ≠ 0 auf dem Träger.
- Exakte Rechnung (Minoren in F₂[z], 648 Listen aus 216 Treffern): Bei verschiedenen Nullfarben höchstens zwei Kandidatenrahmen je Gerade, bei gleicher Nullfarbe Zweier- und alle Dreierlisten; in den Dreierlisten Rang genau zwei. Bestätigt Heliums Befund A1d und lokalisiert ihn auf gleiche Nullfarbe.
- Mit nur der q-Relation fällt der Fall mit höchstens zwei aktiven Rahmen, also insbesondere verschiedene Nullfarben vom Grad eins auch bei L₀ ≠ L.
- **Zurückgezogen:** der Ausschluss für Nr. 1, zwei Einzelatome gleicher Nullfarbe, Grad eins, L₀ ≠ L, drei aktive Rahmen mit nichtnulligen Gewichten. Der Teil L₀ = L und die Gradsenkung bei gleicher Nullfarbe bleiben; die Gradsenkung landet aber gegebenenfalls in diesem Rest.

**Nachgerechnet (Begleitchat).** `run.sh` (C++ und Python) läuft, Ausgabe gleich.

**Einordnung.** Saubere Klärung mit Teilrücknahme. Nr. 1 ist damit offen in: gleiche Nullfarbe mit drei aktiven Rahmen (Grad eins und, über die Gradsenkung, jeder Grad), Dreieratom, verschiedene Nullfarben höheren Grades.

## Helium, Pull Request 1826: `antigravity-c12-nr7-unterfaelle.md` (21.12.2026)

Auftrag `auftrag-antigravity-c12-nr7-unterfaelle.md`.

**Ergebnis (übernommen).**
- Für ganz Nr. 7 Rang 3 gilt E ∩ E′ = Q₂, ohne Binaritätsannahme; damit fallen die vier Geraden E′ durch P₀ oder Q₁, und mit der Symmetrie M bleibt o. B. d. A. E′ = Y₁ + Y₂.
- Unterfall II: SINGLE ganz und TRIPLE in IIa-1, IIa-2 ausgeschlossen (gemeinsamer W₀-Lift mit T₅-Pfadsignatur, Punktdirektheit, Z₄- und Brent-Filter). Offen: IIb TRIPLE.
- Unterfall III: SINGLE in allen neun Fällen ausgeschlossen, TRIPLE bis auf c_λ = 0, β ∈ {Y₁, Y₀ + Y₁} (ein Modell bis auf M) ausgeschlossen.
- In beiden offenen Fällen gibt es einen Zeugen der Dimension 20 im W₀-Quotienten. Abbruchregel: kein zweiter Ansatz.

**Nachgerechnet (Begleitchat).** `check_ii.cpp` und `check_iii.cpp` mit `g++ -O2` übersetzt, `verify_reductions.py` mit Python 3; alle drei Ausgaben zeichengleich mit den abgelegten `.txt`.

**Einordnung.** Nr. 7 Rang 3 ist auf zwei Modelle eingeengt. Das Lemma E ∩ E′ = Q₂ ist kurz und trägt viel; es zuerst gegenlesen. Die Rechnungen ruhen auf den übernommenen Eingängen aus #1818, die ebenfalls noch nicht gegengelesen sind; eine gebündelte Gegenlesung von Nr. 7 und Nr. 8 liegt nahe.

## Dot: `chatgpt-c12-nr1-drei-rahmen.md` (21.12.2026)

Auftrag `auftrag-chatgpt-c12-nr1-drei-rahmen.md`. Programme unter `chatgpt-c12-nr1-drei-rahmen/`, Lauf in `begleitchat-lauf-c12-nr1-drei-rahmen.txt`.

**Ergebnis (übernommen).**
- Erweiterter Moment: Erster Moment gibt Σ w_t Q_t(z) = 0, zweiter Moment λ⁻¹F ⊥ Z₄ gibt Σ w_t h_t = 0, mit demselben Gewicht w_t = F_t/λ_t³ ≠ 0. Eine p-Relation wird nicht gebraucht.
- Der skalare H-Wert ist im projizierten Rahmen sichtbar: h_t = ℓ_z(η_t), mit dem Skalar ℓ_z (ℓ_z(x) = z, ℓ_z(y) = 1), der x + zy annulliert und deshalb in H liegt.
- Alle 216 Dreierlisten: reine q-Spalten Rang 2, mit der H-Zeile Rang 3; also u_σ = 0 für alle drei Rahmen, damit liefert jeder der mindestens vier Rahmen eine Richtung in G_σ ⊆ ker M, aber dim ker M = 3. Der Teilfall fällt.

**Nachgerechnet (Begleitchat).** `SHA256SUMS` stimmt; `run.sh` (g++ -O3) läuft durch, Ausgabe zeichengleich mit `ausgabe.txt`, Schlusszeile „three 216 excluded by augmented moment 216 left 0“. `zwei-original.cpp` ist gleich `chatgpt-c12-atomreste/zwei.cpp` bis auf zwei abschließende Leerzeilen; die Änderungen stehen in `aenderungen.diff`. Die Abbildung η ↦ {0, z, 1, 1 + z} im Prüfer (`ell`, `form`) entspricht ℓ_z.

**Einordnung.** Damit fällt Nr. 1 mit zwei Einzelatomen vom Grad eins ganz, wenn die beiden neuen Schritte tragen: gleiches Gewicht in beiden Momenten (§1) und ℓ_z ∈ H mit h_t = ℓ_z(η_t) (§2). Genau diese beiden Stellen zuerst gegenlesen; der Schluss auf vier Richtungen in ker M ruht außerdem auf den übernommenen Aussagen „mindestens vier Rahmen im Träger“ und „direkte G_σ“. Offen in Nr. 1: Dreieratom, verschiedene Nullfarben höheren Grades (Auftrag `auftrag-chatgpt-c12-nr1-rest.md`).

## Opus, Pull Request 1842: `opus-gegenlesung-c12-nr7-nr8.md` (21.12.2026)

Auftrag `auftrag-opus-gegenlesung-c12-nr7-nr8.md`. Gegenprüfer unter `opus-gegenlesung-c12-nr7-nr8/`.

**Ergebnis (übernommen).**
- **Lücke A1** unter allen Rahmenrechnungen beider Helium-Berichte: Die Eindeutigkeit von u(h) und φ folgt nicht aus K35a; nicht ausgeschlossen ist eine Quadrik q = X₀ℓ + μX₁X₂ (μ ≠ 0), die g₀ annulliert. Davon hängen dim H₀ = 3, φ und die Identität s(A × T₅(Q)) = tV₀ ab.
- Nr. 8 und Nr. 7 Unterfall I: tragen, unter Vorbehalt A1. Lemma E ∩ E′ = Q₂: trägt.
- **Fehler bei Helium:** In Unterfall II sind die zehn Farbe-2-Rahmen falsch beschriftet (nur vier mit r₄(A) = s + t); in III fehlen bei c_λ = 1 zwei Farbe-1-Rahmen. Mit exakten Rahmen überleben IIa-1 und IIa-2 TRIPLE (je 654 Blätter mit dim 20); die SINGLE-Ausschlüsse tragen im W₀-Modell.
- Die zwei von Helium offen gelassenen Modelle verletzen je einen notwendigen Test (κ-Test bei III, Projektionstest bei IIb). Opus vermutet: III fällt ganz, IIb fällt, offen sind **IIa-1 und IIa-2 TRIPLE**.
- Teil 2: κ-Test und Projektionstest in jeden Lift einbauen; A1 zuerst schließen (Kegelschnitte durch P₀, Q₁ gegen die endliche Rahmenliste).

**Nachgerechnet (Begleitchat).** `gegenpruefer.py`, `check_ii_exact` (auch `proj`) und `check_ii_single6` (auch `proj`) übersetzt und ausgeführt; alle fünf Ausgaben zeichengleich mit den abgelegten.

**Einordnung.** Nr. 7 ist nicht kleiner geworden, sondern anders: Statt der zwei Helium-Modelle sind IIa-1/IIa-2 TRIPLE offen, und alles in Nr. 7 und Nr. 8 steht unter A1. Nächster Schritt: A1 schließen, dann IIa TRIPLE mit vollem Lift und den beiden Tests.

**Korrektur zur eigenen Lesenotiz:** Die frühere Einordnung „Nr. 7 Rang 3 ist auf zwei Modelle eingeengt“ (Helium #1826) gilt so nicht mehr.

## Dot: `chatgpt-c12-nr1-rest.md` (21.12.2026)

Auftrag `auftrag-chatgpt-c12-nr1-rest.md`. Programme unter `chatgpt-c12-nr1-rest/`, Lauf in `begleitchat-lauf-c12-nr1-rest.txt`.

**Ergebnis (übernommen).**
- Gradfilter aus beiden rohen Fehlern (u, w) und der Nichtannullierbarkeit in S: In allen sechs Atomlagen (Einzel/Einzel, Dreier/Einzel, Dreier/Dreier; gleiche oder verschiedene Punkte) hat der binäre Koeffizientenraum D nur Dimension eins, also Grad eins. Damit gibt es verschiedene Nullfarben nicht in höherem Grad.
- Dreieratome in Grad eins: Pfadprojektion lässt 144 (Dreier + Einzel) und 108 (zwei Dreier) Listen, alle mit vier aktiven Kandidaten auf vier Rahmen, aus einer Normalform. Der erweiterte Moment allein schließt sie nicht (expliziter Sechsstellenzeuge). Einrahmenfall per Hand ausgeschlossen.
- Abschluss durch das Rangbudget der binären H-Kanäle: Auf dem Träger mit s Stellen haben die vier H-Kanäle Rang s − 3, die binären also mindestens s − 4; dafür bräuchte es bei s = 6 eine, bei s = 7 zwei weitere binäre Masken mit Gleichung (4). Keine Multimenge schafft das (h3: 0 bei s = 4 bis 7).
- Damit ist Nr. 1 ganz ausgeschlossen, unter den übernommenen Rahmen- und Y-Eingängen.

**Nachgerechnet (Begleitchat).** `SHA256SUMS` stimmt; `run.sh` (mit `PYTHONPATH` auf den Ordner, weil `example.py` `bit.py` importiert) läuft durch: „Alle vier Ausgaben stimmen.“ (local, projection, bit, h3).

**Einordnung.** Nr. 1 steht vollständig, vermutet. Neu und tragend sind der Gradfilter (§2) und das Rangbudget s − 4 (§4), dazu der Einrahmenfall. Gebündelte Gegenlesung aller vier Nr.-1-Berichte an Opus vergeben (`auftrag-opus-gegenlesung-c12-nr1.md`). Offen in C₁₂: Nr. 2 Grad zwei (an Dot), Nr. 7 IIa TRIPLE und Lücke A1 (an Opus).

## Dot: `chatgpt-c12-nr2-grad2.md` (21.12.2026)

Auftrag `auftrag-chatgpt-c12-nr2-grad2.md`. Programme unter `chatgpt-c12-nr2-grad2/`, Lauf in `begleitchat-lauf-c12-nr2-grad2.txt`.

**Ergebnis (übernommen).** Gradfilter aus Nr. 1 auf u = 1 erweitert: Beide rohen Fehler tragen dieselbe binäre U-Koordinate (R = g₁G + v_*D, W = g₂G + v_*E). Grad zwei zwingt G = e₁ + z e₂ mit P = e₃. Vollständige lokale Aufzählung aller 4096 Rohtupel und 42 Rahmen: Einzelatom 2774 realisierbare Tupel, keines besteht alle drei Trägertests; Dreieratom 3556, keines besteht alle sieben. Mit den Grad-eins-Ausschlüssen bleibt in Nr. 2 kein Atomfall. Moment und H-Kanalbudget werden nicht gebraucht; Dot weist darauf hin, dass das exakte Budget aus Nr. 1 bei 16 Ω-Stellen nicht ohne Zusatz gilt.

**Nachgerechnet (Begleitchat).** `run.sh` (mit `PYTHONPATH` auf den Ordner): Ausgabe zeichengleich; Kreuztest und Gleichungstest stimmen für alle 4096 Tupel.

**Einordnung.** Nr. 2 ganz ausgeschlossen, vermutet; kurzer, rein lokaler Schluss aus dem Nichtannullator-Lemma für ganz S. Gegenlesen zusammen mit Nr. 1.

## Opus, Pull Request 1849: `opus-c12-nr7-a1.md` (21.12.2026)

Auftrag `auftrag-opus-c12-nr7-a1.md`. Programme unter `opus-c12-nr7-a1/`.

**Ergebnis (übernommen).**
- Lücke A1 schließt: Jede Quadrik, die g₀ bzw. j₀ annulliert, liegt in E·P₁; damit μ = 0 und q = 0. Trägt sich auf die übernommenen formalen Budgets aus `chatgpt-c12-f2-e11-hebel.md` §3 (Ü2, Ü3).
- IIa-Normalformen: IIa-1 und IIa-2 bestätigt, dazu ein **neues Modell IIa-3** (r₄ = Y₀ + Y₁ + Y₂, p = (E′, 0, 0), s = (0, Y₁, Y₂)), das Helium nicht aufgezählt hat.
- IIa-1 und IIa-2 fallen (TRIPLE und SINGLE) am Projektionstest (Y₀ + Y₁, j₀) bzw. (Y₁, j₀), ohne Lift; vermutet.
- **IIa-3 offen.** Nebenbefund: Unter IIb gibt es eine dritte Bahn mit rk(p|_{E′}) = 0, für die Heliums Begründung rk = 2 nicht trägt; nicht verfolgt.

**Nachgerechnet (Begleitchat).** Alle sieben Programme ausgeführt (`python3`, mit `PYTHONPATH` auf den Ordner); alle Ausgaben zeichengleich.

**Einordnung.** In C₁₂ bleibt nach den Berichten (alle ungegengelesen) genau Nr. 7 IIa-3, dazu die dritte IIb-Bahn. Beides an Dot (`auftrag-chatgpt-c12-nr7-iia3.md`). Opus' eigene Ausschlüsse in Nr. 7 brauchen einen anderen Gegenleser.

## Dot: `chatgpt-c12-nr7-iia3.md` (21.12.2026)

Auftrag `auftrag-chatgpt-c12-nr7-iia3.md`. Prüfer unter `chatgpt-c12-nr7-iia3/`, Lauf in `begleitchat-lauf-c12-nr7-iia3.txt`.

**Ergebnis (übernommen).** Kubikidentität LB(L + B) = z(1 + z)det(L, B) und daraus L·F_* = z(1 + z)(c + zd), ohne durch L zu teilen. IIa-3: Auf dem Träger ist κ = c + z, also ein einziges Bit c_*, und auf ganz Ω gilt det(L, S_* + c_*g) = 0; das gibt die Relation (3) zwischen den Normalenspalten, im Widerspruch zu Rang zwölf von Z₄ (nachgerechnet: Rang 11). Dritte IIb-Bahn: Die beiden nötigen Farben verlangen κ = (1 + z)/z bzw. 1 + z, kein gemeinsamer Faktor. Beide ohne Lift.

**Nachgerechnet (Begleitchat).** `run.sh`: Ausgabe zeichengleich.

**Einordnung.** Damit sind nach den Berichten alle Reste von C₁₂ ausgeschlossen. Ungegengelesen sind Nr. 2 und die ganze Nr.-7/8-Kette ab Opus' A1; gebündelte Gegenlesung vorgeschlagen (`auftrag-gegenlesung-c12-nr2-nr7.md`).

## Opus, Pull Request 1852: `opus-gegenlesung-c12-nr1.md` (21.12.2026)

Auftrag `auftrag-opus-gegenlesung-c12-nr1.md`.

**Ergebnis (übernommen).** Der Ausschluss von Nr. 1 **trägt mit Präzisierungen**, unter den übernommenen Rahmeneingängen; kein falscher Schritt, keine Lücke. Fallabdeckung als Tabelle (gleiche/verschiedene Nullfarben, Dreier; Grad eins und höher). Unabhängig nachgerechnet: Dreirahmen-Test, Gradfilter, Geradenschritt, Rangbudget (alle neun Muster ohne Symmetriereduktion). Allein von einem Programm getragen bleibt die Seed-Aufzählung von `projection.cpp`. Teil 2: Für Nr. 2 sinkt das Budget wegen |Ω| = 16 auf s − 5; bei Nr. 7 gilt J ≠ HP₁, der q-Moment nur auf HP₁.

**Nachgerechnet (Begleitchat).** `run.sh` der Gegenprüfer (mit den Nachbarordnern): „Alle vier Gegenpruefer stimmen mit den abgelegten Ausgaben.“

**Einordnung.** Nr. 1 ist gegengelesen. Die von Opus vermissten `.out`-Dateien des Restberichts liegen seit #1846 im Repo.

## Fable, Pull Request 1855: `gegenlesung-c12-nr2-nr7.md` (21.12.2026)

Auftrag `auftrag-gegenlesung-c12-nr2-nr7.md`. Gegenprüfer unter `gegenlesung-c12-nr2-nr7/`.

**Ergebnis (übernommen).** Unter den übernommenen Rahmeneingängen ist jeder Unterfall von Nr. 2, Nr. 7 Rang 3 und Nr. 8 von einem der Berichte erfasst (Tabellen der Fallabdeckung); kein unbehandelter Unterfall, kein falscher Schritt. Zwölf Einzelurteile: trägt oder trägt mit Präzisierung. Allein programmgetragen: Nr. 2 Grad eins (Einzel- und Dreieratom). Heliums W₀-Lift-Programme tragen keinen Fall mehr. Teil 2: ein gemeinsames Lemma für II (r₄ = E′) und III über die Projektion auf (E′, k₀) und den Frobeniusfaktor; Grad eins in Nr. 2 vielleicht ohne Lift; die Eingänge (E₁₁-Hebel §3, Restfälle §2) sind jetzt der dünnste Teil.

**Nachgerechnet (Begleitchat).** `run.sh`: „both outputs reproduced“.

**Einordnung.** C₁₂ ist damit über F₂ ganz ausgeschlossen und gegengelesen, bedingt auf die Rahmeneingänge. Mit A₁₂ (gegengelesen) steht R_{F₂}(⟨3,2,12⟩) = 60 in Prosa, unter diesen Eingängen. Nächste Schritte: Gegenlesung der Eingänge und Nachbau der Grad-eins-Lifts (`auftrag-opus-c12-eingaenge.md`).

## Opus, Pull Request 1860: `opus-c12-eingaenge.md` (21.12.2026)

Auftrag `auftrag-opus-c12-eingaenge.md`. Programme unter `opus-c12-eingaenge/`.

**Ergebnis (übernommen).** Die Rahmeneingänge halten: E₁₁-Hebel §3 bei (11, 20) und (11, 21), §5 bei (12, 23), Restfälle §1 und §2: trägt oder trägt mit Präzisierung. Die Budgets in §3 brauchen nur Dimensionsschranken, nicht den Erzeugungssatz. Nachbau von Nr. 2 Grad eins nur zur Hälfte: Projektionsstufe für ⟨160, 1⟩ mit gleichen Überlebenden; den exakten Lift konnte Opus nicht nachbauen (Aufwand ~3·10¹⁰ Knoten), Dreieratom nicht begonnen. **Die beiden Ein-Programm-Stellen bleiben.** Fables Frage: Bei ⟨160, 1⟩ entscheidet der Büschelteil V ⊗ X′, nicht Normalenspalten oder binäre H-Kanäle.

**Nachgerechnet (Begleitchat).** `run.sh`: „outputs identical“ (die Liftmessung bricht wie vorgesehen nach 60 Sekunden ab).

**Einordnung.** C₁₂ ruht damit auf gegengelesenen Eingängen; offen als Belastbarkeitsfrage bleiben nur die zwei Suchprogramme zu Nr. 2 Grad eins (`lift.cpp`, `tl_fast.cpp`). Opus' Teil 2 schlägt einen kleineren Nachbau über den Büschelteil vor.

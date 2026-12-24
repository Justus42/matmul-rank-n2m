Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz (Begleitchat): Fano-Schnitte und Farbräume beim binären ⟨3,2,13⟩

**übernommen (Quelle).** `chatgpt-3213-fanokern-schnitte-farben.md` und `fanokern-check.js` (Dot), dazu `gemini-gegenlesung-fanokern-schnitte.md` (Gemini-App).

**Nachgerechnet (Begleitchat).** Ich habe `node fanokern-check.js 6` und `node fanokern-check.js 7` in einer Kopie ausgeführt; die Ausgaben liegen in `begleitchat-lauf-6.json` und `begleitchat-lauf-7.json`.
- **Lauf 6:** alle Asserts bestanden (Exit 0, etwa 11 Sekunden). Die Zählungen sind 9.891 / 161.448 / 1.394.442 und 19 / 178 / 1.461. Es gibt 66 offene Fälle (`pending`), kein Zertifikat und nichts Ungeklärtes.
- **Lauf 7:** Die Stichprobe umfasst 128 Bahnen, davon bleiben 8 offen. Das stimmt mit dem Bericht überein.

**Zu Geminis Einwand (r < 13).** Gemini befürchtet, dass zwei Prüfungen zu streng sind, sobald die Auswertung auf W Rang unter 13 hat: der Punktrang `=== 9` und die Farbdirektheit nach Projektion. Nach der Ausgabe von Lauf 6 berührt das den Befund für s ≤ 6 nicht:
- **Blätter mit Unbekannten:** Blätter mit einer freien Unbekannten und Quotientenrang 11 (`lo["1:11"] = 60`) kommen vor. Für keine ihrer Vervollständigungen hat die volle Auswertung Rang höchstens 13 (`actual-rank: 0`). Sie fallen also schon an der stets gültigen Schranke rk ≤ dim Y = 13. Die beanstandeten Prüfungen wurden nie erreicht (`actual-seven: 0`).
- **Blätter ohne Unbekannte:** Sie haben alle Quotientenrang 14 (`0:14`) und fallen ebenfalls an dieser Schranke.
- **Die 66 offenen Fälle:** Bei allen ist `passGeom` = 0 (`stats`, vierter Wert). Die Farbprüfung in `solvePlane` wurde also nie erreicht.
- **Lauf 7:** In `screen` haben alle Blätter ohne Unbekannte Quotientenrang 14. Die Punktrangprüfung kommt dort ebenfalls nicht zum Tragen.

Geminis Einwand ist für künftige Läufe berechtigt (s ≥ 7, andere Profile). Der Prüfer sollte dort die abgeschwächten Bedingungen verwenden oder `actual-rank` = 0 und `passGeom` = 0 per assert festhalten.

**Einordnung.** Das ist ein vollständiger Ausschluss für s ≤ 6 im reinen Gleichlastfall mit sieben Rang-9-Punkten, unter der Voraussetzung, dass das Programm sonst korrekt ist. Gemini hat es ohne weiteren Befund gelesen. Ein Ausschluss des 64ers ist das nicht. Offen bleiben s ≥ 7 (bei s = 7 schon 8 von 128 Stichprobenbahnen), die übrigen Rangprofile, die übrigen Lastprofile und die fünf ungesättigten Yang-Profile.

## Nachtrag 19.12.: Ausnahmegerade und Hankel-Schnitt

**übernommen (Quelle).** `chatgpt-3213-ausnahmegerade-hankel.md` und `fanokern-koszul.js` (Dot).

**Behauptungen.**
- Drei weitere Profile haben eine Paarform mit Einzel- und Dreierblöcken. Danach bleiben mindestens 22 bzw. 19 Paare.
- In den zwei Profilen ohne Modulgleichheit sitzt der Defekt auf höchstens einer Ausnahmegeraden. Das folgt aus der Kommutativität der Yang-Multiplikatoren.
- Je nach Grad 0, 1, 2 der Normalen gibt es höchstens 38, 25 bzw. 12 Ausnahmeterme. Das stützt sich auf den Koszul-Schnitt der Hankel-Räume mit Rang 2, 6, 12 und Beitrag höchstens d+1 je Produkt, also 2m, 3m, 4m.
- Im Gleichheitsfall bei Grad 2 fallen drei der vier Komponenten im Kreuzkern-Graphen. Die Komponente der vollständig zerfallenden Kubiken bleibt.

**Nachgerechnet (Begleitchat).**
- `node fanokern-koszul.js` läuft mit Exit 0, alle Asserts bestehen. Die Ausgabe steht in `begleitchat-lauf-koszul.txt`. Die Ränge sind voll: (2,2,2), (6,6,6), (12,12,12). Die Kreuzkerne verteilen sich als 168/42/15, die Komponenten sind wie im Bericht.
- Die Dimensionsbilanz habe ich von Hand nachgesehen. Die Quelle ist ∧^d(F₂^{d+2}) ⊗ F₂², das Ziel ∧^{d+1}(F₂^{d+2}) ⊗ F₂^{d+1}. Der Keil mit einem festen Vektor hat Rang binom(d+1,d) = d+1. Das ergibt 12/3 = 4 bei d = 2.
- Das ist eine Reproduktion mit Dots Programm. Die Herleitungen in §§1–2, die Normierung der Ausnahmegeraden (§3) und die Gleichheitsidentität (§4) sind nicht gegengelesen.

**Einordnung.** Für alle sieben Profile gibt es jetzt eine Normalform: Paarstruktur oder eine lokalisierte Ausnahme. Ausgeschlossen ist noch keine der drei Gradklassen. Fürs Gegenlese-Bündel vorgemerkt: §1 und §2 (Defektzerlegung, Ausnahmegerade) sowie §4 (L_t F⁻¹ R_u).

## Nachtrag 19.12. (zweiter): Zwölferrand und fester Ausnahmeblock

**übernommen (Quelle).**
- `chatgpt-3213-hankel-rand-zwoelf.md` mit `fanokern-hankel-gleichheit.js` (Dot).
- `chatgpt-3213-fester-ausnahmeblock.md` mit `fanokern-fester-rest.js` (Dot).

**Behauptungen.**
- **Zwölferrand.** Im quadratischen Fall gibt es höchstens elf Ausnahmeterme. Bei zwölf Termen lägen alle Paare und Dreier in einer Ebene. Das gibt w ≤ 8, die Überdeckung verlangt aber w ≥ 10.
- **Dot hat die Lean-Signaturen geprüft.** Er hat FamFrame, Fam3K1–K3, Fam3J30, S8KppAnwendung und YangN3Teil3 im Quelltext gelesen. Danach sind sie parametrisch in der Länge, also nicht auf 63 fixiert. Das ist eine Prüfung durch den Autor selbst, keine unabhängige.
- **Fester Ausnahmeblock.**
  - Quadratisch und linear bewegliche Ausnahmegeraden spalten vollständig. Damit ist der Zwölferrand für den echten Nichtmodulzweig überholt, wie Dot selbst schreibt.
  - Reine Rang-eins-Dreier spalten auf.
  - Defekte über höchstens zwei Rang-zwei-Fasern und über gemischtparige Dreier fallen.
  - Ein isolierter gleichpariger Dreier erlaubt Nachbarprodukte nur in einer der drei äußeren Richtungen.

**Nachgerechnet (Begleitchat).** Beide Prüfer habe ich ausgeführt, die Ausgaben sind abgelegt.
- **`fanokern-hankel-gleichheit.js`:** Exit 0. Die Paare (1,2,3), (4,1,3), (5,1,2) und die Dreier u ∈ {1, 4, 5} stimmen mit dem Bericht.
- **`fanokern-fester-rest.js`:** Exit 0.
  - Das Kontrollmodell hat die Dimensionen 5, 6, 7.
  - Von den 20 Tripeln bleiben die zwei gleichparigen.
  - Von 67 Quotienten sind 54 zulässig, jeweils mit Dimension 5 und drei Produkten.
  - Die Nachbarzählungen summieren sich zu 15.282, davon 972 direkte Flips und 486 bedingte.
  - Die verbleibende Ausgabebelegung je äußerer Richtung ist 53, 30, 0.

Das sind Reproduktionen mit Dots Programmen. Die Herleitungen sind nicht gegengelesen.

**Einordnung.**
- Der bewegliche Zweig ist laut Dot erledigt; er fällt in den Modulzweig zurück.
- Offen bleiben der feste Ausnahmeblock mit gleichparigen Dreiern und genau einer besetzten Nachbarrichtung, gekoppelte Relationen und die gepaarten Modulprofile (siehe s ≥ 7 im Gleichlastfall).
- Weil die Kette sehr lang geworden ist, soll vor weiteren Schritten eine unabhängige Gegenlesung der Grundlage laufen.

## Nachtrag 19.12. (dritter): Fester Block auf 25 Innenterme

**übernommen (Quelle).** `chatgpt-3213-fester-rand-25.md` mit `fanokern-rand25-check.js` (Dot). Dot stützt sich auf Shitov (Theorem 2, Lemma 4) als externe Quelle; der Begleitchat hat sie nicht eingesehen.

**Behauptung.** Eine feste Ausnahmegerade trägt höchstens 25 Innenterme. Der Weg dorthin:
- Der Shitov-Schnitt im Ausgabequotienten liefert 2r ≥ 91 − 3g − t.
- Exakte Außenspaltung ist für δ ≤ 14 unmöglich.
- Am Rand 25/39 fallen invariante Außenräume und reine Zweigruppenkopplungen.

Offen sind die Dreierlinie und die Ebene über drei Gruppen.

**Nachgerechnet (Begleitchat).** Ausgabe in `begleitchat-lauf-rand25.txt`.
- Ganzzahliger Rand: Der erste zulässige Wert ist δ = 13 mit r = 25, g = 12 und t ∈ {5, 6}, jeweils e = 0.
- Zwei-Nachbar-Test (`--nachbarn`): 32 rechte Quotienten, 12.960 zusätzliche lokale Ausschlüsse.

Die Prosalemmata prüft das Programm nicht. Gegenlesen muss man nach Dots eigener Reihenfolge:
1. die Grundlage der Kette;
2. §2, den Kommutatorschritt im Quotienten;
3. §3, die Gruppen bei g = δ;
4. §4, das Hilfsargument.

**Stand.** Justus hat am 19.12. festgelegt, mit weiteren Schritten auf die Gegenlesung am 20.12. zu warten.

## Nachtrag 19.12. (vierter): Restgeraden-Pilot; Wang-Atlas

**übernommen (Quelle).** `chatgpt-3213-restgeraden-pilot.md` (Dot); der Prüfer aus dem Anhang ist als `restgeraden-pilot.js` abgelegt. Gegenstand ist das isolierte Modell des gleichparigen Dreiers aus `chatgpt-3213-fester-ausnahmeblock.md` §4.

**Befund.**
- In allen 54 Quotienten ergänzen sechs gemeinsame Restgeraden mit drei Rang-eins-Produkten den Zielraum.
- Ist genau ein Produkt je Außenrichtung vorgeschrieben (1+1+1), funktioniert keine Restgerade.
- Mit einer einzigen Außenrichtung geht es dagegen, ebenso mit dem Profil 2+1.
- Lokal fällt damit nur das Profil 1+1+1. Das ist kein Ausschluss eines 64er-Profils.

**Nachgerechnet (Begleitchat).** `node restgeraden-pilot.js` läuft mit Exit 0 durch, alle Assertions bestehen. Die Ausgabe liegt in `begleitchat-lauf-restgeraden.txt`.
- In jedem der 54 Quotienten ist die Zähltabelle [6,3,3,5,3,5,5,6].
- Kein Kandidat hat eine Außenrichtung außerhalb H, und die Belegung „eine je Richtung“ hat 0 Treffer.
- Die Restklassen verteilen sich auf 42, 294, 1302 und 5334.

**Wang-Atlas (Dots Vorschlag im Chat, 19.12., nicht als Datei).** Dot schlägt vor, die Schnittschranken wie bei Tomar, Rousseau und Rudich (arXiv:2612.19539, Rang 23 von ⟨3,3,3⟩ über F₂) nach Klassen linker Unterräume zu ordnen. Ich habe seine Zählung selbst nachgerechnet: Der Raum der binären 3×2-Matrizen hat 2825 Unterräume. Unter GL₃(F₂) × GL₂(F₂) zerfallen sie in 31 Klassen. Die Schranken für die Klassen sind noch nicht eingetragen. Das soll erst nach der Gegenlesung am 20.12. geschehen.

## Nachtrag 20.12.: Opus-Gegenlesung der Kette (Pull Request 1673)

**übernommen (Quelle).** `opus-gegenlesung-fanokette.md` (Claude Code, Opus).

**Befund:**
- **Lean-Signaturen:** Sie sind parametrisch in m und r, nirgends ist r = 63 oder eine Restfallliste eingebaut (trägt mit Reparatur). Die zusätzliche Generizität des Rahmens folgt nicht aus dem Wortlaut von `frame_gen`, wohl aber aus seinem Beweisweg über `lemmaA_with_factor`.
- **Fano-Kern §1:** Die sieben Profile und der Frobenius-Schritt tragen.
- **Fano-Kern §§2–3:** Paarzwang, Zerlegung U = ⊕U_ij, F₄-Gegenbeispiel und 14er-Kerntest tragen.
- **Hankel §§1–2:** Defektzerlegung und Ausnahmegerade tragen.
- **Fester Block §§1–3:** trägt mit Reparatur. Für die Spaltung der beweglichen Fälle gibt Opus ein direktes Argument. Die binäre Spezialisierung hat er nur grob nachvollzogen.
- **Rand 25:** Der Shitov-Schnitt trägt (von Opus selbst rekonstruiert), ebenso das Hilfsargument. Die e-Schranke ist repariert. Es bleibt eine Lücke in §3 Abs. 2: Beim Ausschluss der exakten Außenspaltung fehlen die Normalzeilen-Anteile der Gruppenprodukte. Gesichert ist deshalb nur δ ≥ 10, also höchstens 28 Innenterme. „Höchstens 25“, die Marken 28/36 bis 26/38 und §4 hängen offen.

**Einordnung (Begleitchat).** Die Grundlage der Kette ist damit gegengelesen: Profile, Paarzwang, Ausnahmegerade und fester Block. Offen ist der Rand des festen Blocks zwischen 25 und 28 Innentermen. Das ist eine klar benannte Stelle für Dot, keine Gefahr für den Rest. Der Fano-Gleichlastlauf (s ≥ 7) und der Restgeraden-Pilot bauen auf Profilen und Paarzwang auf. Für sie ist die Grundlage jetzt gesichert.

## Nachtrag 20.12. (zweiter): Brent-Außenquotient

**übernommen (Quelle).** `chatgpt-3213-brent-aussenquotient.md` und `aussenquotient-check.js` (Dot). Grundlage ist das Modell des isolierten gleichparigen Dreiers aus `chatgpt-3213-fester-ausnahmeblock.md` §4. Opus hat dessen §§1–3 gegengelesen (Pull Request 1673), §4 nicht.

**Kernidee.** Man projiziert den rechten Datenraum auf F₂¹³/D, mit d = dim D. Das liefert einen Algorithmus für ⟨3,2,13−d⟩ der Länge dim π(E). Also gilt R_F₂(⟨3,2,13−d⟩) ≤ 64 − dim(E ∩ ker π). Die Untergrenzen 59, 54, 49, 44 begrenzen damit den Kern. Im Kern liegen gesichert die lokalen Vektoren, die echten Scheiben aller drei Außenrichtungen und gegebenenfalls das Nachbarprodukt.

**Befund.**
- d = 1 und d = 2 fallen (38 Quotienten).
- Bei d = 3 mit Nachbar gilt Gleichheit. Dieser Zweig erzwingt einen binären 49er für ⟨3,2,10⟩.
- Bei d = 4 bleiben höchstens zwei freie Kerndimensionen, mit der 45er-Untergrenze für A₉ nur eine.

**Nachgerechnet (Begleitchat).** `node aussenquotient-check.js` läuft mit Exit 0, alle Asserts bestehen. Die Kernmaße sind {1: 6/8, 2: 11, 3: 14, 4: 17}, die Maxima [0, 5, 8, 11, 0]. Der Außenscan ergibt 4608 Einzelkandidaten, 3.535.104 Paare und 15.744 Ausschlüsse. Ausgabe in `begleitchat-lauf-aussenquotient.txt`. Das ist eine Reproduktion mit Dots Programm; die Projektionsargumentation ist nicht gegengelesen.

**Einordnung.** Der Befund verknüpft den binären Dreizehner mit A₁₀: Bewiese man R_F₂(⟨3,2,10⟩) = 50, fiele der d = 3-Zweig. Genau das empfiehlt Opus in der Bestandsaufnahme (Pull Request 1677) als ersten Schritt. Die 45er-Untergrenze für A₉ ist in der Erkundung in Lean bewiesen, aber noch nicht registriert.

## Nachtrag 20.12. (dritter): Rand-25-Lücke (Dot)

**übernommen (Quelle).** `chatgpt-3213-rand25-normalzeilen.md` und `rand25-normalzeilen-pruefer.py` (Dot, Auftrag `auftrag-chatgpt-rand25-luecke.md`). Der Prüfer ist zeichengleich mit dem Anhang.

**Ergebnis (übernommen).**
- **Die lokale Reparatur ist falsch.** N_j(A_H, u) = 0 folgt nicht. Dot zeigt das an einem vollständigen binären 15-Term-Verfahren für ⟨3,2,3⟩: Dort tilgen sich die Normalzeilen zweier Gruppen erst in der Summe. Das Verfahren trifft dabei den Quotientenrand genau.
- **„Höchstens 25“ ist nicht wiederhergestellt.** Gesichert sind höchstens 28 Innenterme.
- **Resttabelle bei δ = 10, 11, 12:** sieben Zeilen, alle mit g = δ, keine ausgeschlossen.
- **Teilmodelle bei m = 13.** Für (δ, g, t) = (11, 11, 4), (12, 12, 3) und (12, 12, 4) gibt es Außen-Teilmodelle. Jedes davon lässt sich mit dem verlangten Innenbudget nicht ergänzen. Das schließt die Modelle aus, nicht die Tabellenzeilen.
- **Neue notwendige Bedingung:** d_i ≥ 3k_i, mit Σk_i ≥ 3s − 13.
- **Vorschlag für den nächsten Test:** ein endliches lineares System mit anschließendem Rest-Rangtest für δ = 10 und δ = 11 mit t = 5.

**Nachgerechnet (Begleitchat).** Der Prüfer läuft in einer Kopie mit Exit 0, alle Asserts bestehen. Die Ausgabe stimmt mit der Tabelle in §1 überein. Gerechnet sind: das 15-Term-Verfahren, die Restflachung 26 in allen drei Teilmodellen, die Rang-eins-Spanne 14, 8 und 14 sowie „keine gemeinsame Nebenklasse für 12 Linksrichtungen“. Ausgabe in `begleitchat-lauf-rand25-normalzeilen.txt`.

**Einordnung.** Ein ehrlicher, sauber belegter Befund: Opus' Lücke ist echt und lässt sich lokal nicht schließen. Für die ungesättigten Profile des binären Dreizehners bleibt damit ein echter Rest mit 26 bis 28 Innentermen. Die gesättigten Profile (A₁₃) sind davon unabhängig. Für sie ist der Astra-Auftrag nach E₁₁/C₁₂ vorgemerkt.

## Nachtrag 20.12. (vierter): Ausgabequotient im festen Fano-Zweig (Dot)

**übernommen (Quelle).** `chatgpt-3213-ausgabequotient.md` mit Prüfer-ZIP, entpackt unter `ausgabequotient-pruefer/`. `source.py` ist der Prüfer `rand25-normalzeilen-pruefer.py` (bis auf eine Leerzeile am Ende).

**Ergebnis (übernommen).**
- Alle zulässigen Änderungen der Ausgaben liegen in einem gemeinsamen Raum D der Dimension δ − 2 dim U*. Bei 28/36 ist D = 0, die Außenausgaben sind eindeutig.
- Der innere Ergänzungstest modulo D gilt für alle Ausgabewahlen zugleich; ein negatives Ergebnis ist für feste Außenprodukte und festes U* endgültig. Er schließt alle Ausgabewahlen an den drei alten Außenmodellen (37/4, 38/3, 38/4) aus.
- Ein exakter Gruppenfilter mit 16 Kernberechnungen, sobald die gekoppelten Normalteilwerte feststehen.
- Der 64er ist damit nicht ausgeschlossen.

**Nachgerechnet (Begleitchat).** `source.py`, `intrinsic.py` (die exakten Negativtests), `profiles.py`, `partial.py` und `glue.py` laufen in einer Kopie mit Exit 0, die Ausgaben sind zeichengleich mit dem ZIP. Auch der begrenzte Bausteinpilot `regroup.py` (44 s) gibt dieselbe Ausgabe.

**Einordnung.** Der Werkzeugkasten für den festen Fano-Zweig ist jetzt exakt. Nächster Schritt nach Dot: den Zweig 28/36 aufzählen (`auftrag-chatgpt-3213-zweig-28-36.md`).

## Nachtrag 20.12. (fünfter): Zweig 28/36 (Dot)

**übernommen (Quelle).** `chatgpt-3213-zweig-28-36.md` mit Prüfer-ZIP, entpackt unter `zweig-28-36-pruefer/`. Die 24 SMT-Dateien `p*.smt2` (20 MB) sind nicht abgelegt; `models.py` erzeugt sie neu.

**Ergebnis (übernommen).**
- Die gekoppelten Normalteilwerte bilden einen affinen Raum mit 52(10 − K) freien Bits. Die linearen Normalgleichungen sind immer lösbar; der Zweig lässt sich also nicht über ihre Lösbarkeit leeren.
- Alle drei Gruppen lassen sich aus einem Normaldatensatz exakt testen und im Treffer anheben.
- In der Bausteinfamilie mit inaktiven Helfern (alle 24 Profile mit K = 5, 1 203 Belegungen) und in den vollständigen Motivlisten von fünf Profilen (77 442) gibt es kein Außenmodell.
- **Kein ganzes Breiten-/Kernprofil ausgeschieden, kein 64er gefunden.** Alle 48 Profile bleiben offen. Abbruchregel erreicht.

**Nachgerechnet (Begleitchat).** `normal.py` und `gadgets.py --spare` laufen in einer Kopie mit derselben Ausgabe. `source.py` ist der Repo-Prüfer bis auf Leerzeilen. Nicht nachgelaufen: `--full`, `--improve`, `--walk`, `models.py` (braucht libz3).

**Einordnung.** Der feste Fano-Zweig ist mit lokalen Bausteinen nicht zu leeren. Für die ungesättigten Profile des binären Dreizehners fehlt weiter ein Ausschluss. Weitere Arbeit hier bräuchte einen neuen Gedanken, keinen größeren Suchlauf.

## Nachtrag 20.12. (sechster): Scherungen vor dem Frobenius-Abstieg (Dot)

**übernommen (Quelle).** `chatgpt-3213-frobenius-scherungen.md` mit Prüfer-ZIP, entpackt unter `frobenius-pruefer/`. Ausgangspunkt ist der F₄-64er `erkundung/steigung-fuenf/pappus/3x2x13-r64-gf4-new.json` (`pappus64-gf4.json` im ZIP, inhaltlich gleich, anders formatiert).

**Ergebnis (übernommen).**
- 10 von 48 elementaren nichtbinären Scherungen an Spalte 9 schließen die fehlende binäre Richtung. Die frühere Abstiegssperre ist also nicht stabil.
- Beste binäre Zerlegung nach Scherung, zwei Diagonalskalierungen und Ausdünnung: **69 Produkte**. Kein 64er, kein neuer Rangwert (binär sind 65 bekannt).
- Engpass ist jetzt die Länge des binären Produktspanns. Weder Ausdünnung noch Mehrfachwechsel sind vollständig.

**Nachgerechnet (Begleitchat).** `brent.py` bestätigt den 69er an allen 6 084 binären Koeffizienten; `node search.js` reproduziert die 48 Scherungen und den besten Lauf (Ausgabe gleich `result.txt`).

**Einordnung.** Der Abstieg von F₄ nach F₂ kommt bis 69 und hängt dann an der Länge. Ein binärer 64er würde den F₂-Strang bei m = 13 umkehren; deshalb lohnt ein enger Folgeversuch (`auftrag-chatgpt-3213-69-gegen-65.md`).

## Neon (Antigravity), Pull Request 1762: `antigravity-ungesaettigte-profile.md` (20.12.2026)

**Ergebnis (übernommen).**
- Satz 1 (Halbschnitt-Bilanz): In jedem Außenmodell des Zweigs 28/36 gilt d_j ≥ 5 + 2k_j für jede Farbe. Das leert 27 der 48 Breiten- und Kernprofile und 66 der 220 Ausgabeprofile, darunter die fünf Profile ID 0–4 aus `chatgpt-3213-zweig-28-36.md`.
- Satz 1B (Starrheit bei Schlupf 0) schließt ein Spielzeugmodell aus, aber keines der fünf übrigen Profile mit K = 5 (bei ID 19 scharfe Gleichheit).
- Ansatz 2 (ganzer innerer Resttensor, dim S_H = 26, Dualcode-Schranken nach Shitov) gibt keinen Gesamtausschluss; passende Räume gibt es schon in vier Strassen-Blöcken.
- Offen: 21 der 48 Profile (154 der 220 Ausgabeprofile). F₂ wird beim Eintritt in den dreifarbigen Fano-Zweig gebraucht.

**Nachgerechnet (Begleitchat).** `verify_28_36.py` läuft mit Exit 0, die Ausgabe ist zeichengleich mit `verify_28_36.txt`.

**Einordnung.** Der erste echte Fortschritt im Zweig 28/36: Mehr als die Hälfte der Profile fällt mit einer einfachen Bilanz. Die Herleitung von Satz 1 ist kurz und sollte gegengelesen werden, bevor darauf gebaut wird. Neon nennt zwei Wege für den Rest: die Schlupf-0-Gleichungen in den fünf Profilen mit K = 5 oder eine Kopplung der Projektionen an ⟨2,2,8⟩.

## Dot, Upload: `chatgpt-3213-69-gegen-65.md` mit Prüfer-ZIP (20.12.2026)

Auftrag `auftrag-chatgpt-3213-69-gegen-65.md`. Das ZIP liegt entpackt unter `69-gegen-65-pruefer/`. Die Eingaben sind inhaltlich gleich den Repo-Dateien `frobenius-pruefer/bin69.json` und `../../flipgraph-m10/startpunkte-f2/m13-gf2-hk4+hk4+hk5.txt` (nur der Zeilenumbruch am Dateiende unterscheidet sich).

**Ergebnis (übernommen).**
- Kein binärer 64er, also auch kein Kandidat für die Profilfrage.
- Ganze Beiträge je linker Maske lassen sich nicht teilweise tauschen: In allen 1 008 Ausrichtungen hat der Kern der Umschaltung Dimension eins (nur alles oder nichts).
- Auch mit neu gelösten Ausgaben reicht die Wahl ganzer rechter Fasern aus dem 69er oder dem 65er nicht für 64; neun Ausrichtungen vollständig durchsucht.
- Erweiterung des 65er-Spanns um eine oder zwei Richtungen: Die Liste der möglichen Außencosets ist exakt (1 692), die Kürzungssuche begrenzt (932 292 bzw. 4 004 352 Tests, kein Treffer). Kein Ausschluss des ganzen gemeinsamen Produktraums.

**Nachgerechnet (Begleitchat).** In einer frischen Kopie laufen `mix.py`, `choose.py`, `whole-input`, `pool.py`, `makecases.py` mit `test`, `make2.py` mit `test2` und `recover.py` (C++ neu übersetzt); alle Ausgaben sind zeichengleich mit den mitgelieferten. Die neun exakten Suchen melden `complete`, keiner der Tests meldet `HIT`. Laufzeit zusammen unter einer Minute.

**Einordnung.** Die Gegenprobe findet keinen binären 64er. Damit bleibt die F₂-Erzählung für m = 13 (65 binär gegen 64 über größeren Körpern) unberührt, aber nicht bewiesen: Der binäre Rang bei m = 13 ist weiter 64 oder 65. Die Abbruchregel ist erreicht.

## Neon (Antigravity), Pull Request 1769: `antigravity-zweig-28-36-k5.md` (20.12.2026)

Auftrag `auftrag-antigravity-zweig-28-36-k5.md`.

**Ergebnis (übernommen).**
- Satz 1C: Bei Schlupf 0 und K = 5 verschwindet u_z, die Normalübertragung landet ganz in N ⊗ W_j^half. Damit muss die eine Farbe mit Schlupf 1 genau k = 2 haben. Das leert ID 5, 9 und 19.
- Satz 2: Für jede Farbe ist dim(y^(i)(H, K_i) ∩ W_i^half) ≤ σ_i. Zusammen mit Satz 1C folgt k ≤ 1 für die Schlupf-1-Farbe, ein Widerspruch zu k = 2. Das leert ID 12 und 23.
- Damit sind alle 24 Profile mit K = 5 im Zweig 28/36 leer, rein linear, ohne Suche. Offen bleiben die 16 Profile mit K ≤ 4 (ID 25, 28, 30, 32–35, 38–40, 42–47).
- F₂ wird zusätzlich in Satz 1C und Satz 2 gebraucht (genau drei Summanden V₀ ⊕ V₁ ⊕ V₂); ein Gegenbeispiel über F₃ ist mitgerechnet.

**Nachgerechnet (Begleitchat).** `verify_k5.py` läuft mit Exit 0, die Ausgabe ist zeichengleich mit `verify_k5.txt`. Das Programm prüft die Profilarithmetik und die Sätze an kleinen Modellen, nicht die Herleitung selbst.

**Einordnung.** Starkes Ergebnis, aber eine Kette aus vier ungegengelesenen Sätzen (1, 1B, 1C, 2), alle von Neon. Vor jeder Weiterarbeit an K ≤ 4 sollte die Kette als Ganzes gegengelesen werden.

## Opus, Pull Request 1772: `opus-gegenlesung-zweig-28-36.md` (20.12.2026)

Auftrag `auftrag-opus-gegenlesung-zweig-28-36.md`, Lesestand `305fb8f`.

**Urteil (übernommen).** Keine Lücke. Satz 1, 1B, 2 und die Anwendung (Schritt A, Schritt B) tragen mit Präzisierungen, Satz 1C trägt. Die Profilarithmetik stimmt, mit eigenem Programm nachgerechnet.
- P1: Die Normalzeilen-Identität e₂ ⊗ z = Σ β_t(z) c_t ist nicht begründet; sie folgt direkt (H1).
- P2: Die Dreifachzerlegung N_Z = N₀ ⊕ N₁ ⊕ N₂ in 1B ist nur behauptet; Opus ergänzt den Schritt.
- P3: Der zweite Spiegelstrich von 1B(6) ist lückenhaft, aber durch 1C überholt.
- P4, P6: Ungenaue Zitate (u. a. „kein Normalgraph“ bei K = 5); die Aussagen folgen direkt.
- P5: In Satz 2 ist „derselbe Kern“ bei Schlupf > 0 falsch, die benutzte Ungleichung bleibt richtig.
- F₂: Satz 1 gilt über jedem Körper; F₂ steckt in 1B(3), 1C und Satz 2, Schritt 2. Neons Satz „ein 64er nutzt mindestens vier Normalrichtungen“ ist zu stark (nur die Plausibilitätskontrolle betroffen).
- Grenze: Neons Programme prüfen die Sätze nur an ausgearteten Modellen (N_Z = 0, r_Θ = 0); das Urteil beruht auf dem Lesen.

**Was sich ergibt (vermutet, Opus).** Eine Fassung von 1C mit Schlupf und ohne K = t; Normalgraphen als eigentliche Hürde bei K ≤ 4 (Filter „Quotient ≤ Graphbudget + Schlupf“); nicht ausgeartete Gegenproben mit N_Z ≠ 0.

**Nachgerechnet (Begleitchat).** `profilarithmetik.py` läuft, Ausgabe gleich `profilarithmetik.txt`.

**Einordnung.** Damit ist der Fall K = 5 im Zweig 28/36 einmal gegengelesen (relativ zu den Eingängen von Dot). Offen im Zweig: 16 Profile mit K ≤ 4.

## Neon (Antigravity), Pull Request 1776: `antigravity-zweig-28-36-k4.md` (21.12.2026)

Auftrag `auftrag-antigravity-zweig-28-36-k4.md`.

**Ergebnis (übernommen).**
- Kein Profil mit K ≤ 4 fällt ganz; alle 16 bleiben offen.
- Ansatz 1 (Satz 1C mit Schlupf): Die Normalgraph-Hürde entfällt auf K_i-Eingaben, eine Nullprojektionsschranke kommt dazu, aber selbst optimistisch fällt kein Profil. Abgelegt in `versuche/V-2836-k4-halbschnitt-starrheit.md`.
- Ansatz 2: Satz 3 (Schlupf 0 ⇒ g_j ≤ 3k_j, über F₂; bei k_j = 1, t − K = 1 sogar g_j = 2) und Satz 4A (Links-Rang-Schranke, über jedem Körper) schließen 12 der 149 offenen Ausgabeprofile aus (bei ID 32, 34, 38, 39, 43, 44); 137 bleiben. Satz 4B (Rang-eins-Spann über F₂) ohne Ausschluss.
- Miniatur m = 5, t = 2 exakt ausgeschlossen.
- Kontrolle: vier nicht ausgeartete Außenmodelle M1–M4 (N_Z ≠ 0, r_Θ > 0, Normalgraph, K < t); alle Sätze halten. Damit ist Opus' Punkt 3 erstmals erfüllt, auch für die übernommenen Sätze.

**Nachgerechnet (Begleitchat).** `verify_k4.py` läuft (zwei Sekunden), Ausgabe gleich `verify_k4.txt`.

**Einordnung.** Kleiner Fortschritt: Die starren Fälle sind ausgeschöpft, die Profile mit K ≤ 4 halten. Satz 3 und 4A sind neu und nicht gegengelesen. Der Zweig 28/36 ist damit an einem natürlichen Halt.

## Dot: `chatgpt-3213-modulprofil-13-5.md` (21.12.2026)

Upload von Justus, ohne Auftragsverweis. Prüfer als JavaScript im Anhang des Berichts; ausgeschnitten nach `chatgpt-3213-modulprofil-13-5/pruefer.js`, Lauf in `begleitchat-lauf-modulprofil-13-5.txt`.

**Ergebnis (übernommen).**
- Profil 13.5 aus Dots Restliste ((v, g, d, e, h*, n, s) = (4, 1, 0, 0, 3, 4, 0)) hat genau drei Blockformen: 24 Paare; 24 Paare plus Einzelterm; 23 Paare plus Dreierblock.
- Im reinen Paarfall liegt ein hypothetischer 64er in B + T plus genau einer binären Klasse ω; jeder Rahmen trägt höchstens eine Dimension bei. Mit dem Ausschluss der abstrakten 14er-Daten bei Breite 13 (Opus' Abstieg, übernommen) sind mindestens drei unabhängige Rahmenbeiträge nötig.
- Bei genau 13 defektfreien Klassen: an jeder gepaarten rechten Richtung Rang höchstens eins (Kürzung auf Breite 12 gegen Astras abstrakte Daten).
- Ein Modell mit 24 Paaren und zwei Rahmen bleibt bei Rang 50 statt 64; das ist eine Kontrolle, kein Ausschluss.
- Kein Ausschluss von 13.5; die beiden nicht rein gepaarten Formen nicht behandelt. 64 ≤ R ≤ 65 bleibt.

**Nachgerechnet (Begleitchat).** `node pruefer.js` läuft (Exit 0), Werte wie im Anhang: Paarrang 48, defektfreier Rang 49, mit Klasse 50, 16 singuläre Räume, Dimension höchstens zwei.

**Einordnung.** Ein Baustein für m = 13, kein Ausschluss. Dot arbeitet damit an den m = 13-Resten. Die Lean-Restprofile (Auftrag `opus-lean-f2-restprofile`) werden zeigen, ob 13.5 auch dort in der Liste steht.

## Dot: `chatgpt-3213-modulprofil-13-5-ausschluss.md` (21.12.2026)

Upload von Justus, ohne Auftragsverweis. Prüfer aus dem Anhang unter `chatgpt-3213-modulprofil-13-5-ausschluss/pruefer.js`, Lauf in `begleitchat-lauf-modulprofil-13-5-ausschluss.txt`.

**Ergebnis (übernommen).**
- **Profil 13.5 ist leer**, in allen drei Blockformen, ohne Paar- oder Defektannahme im Ausschluss.
- Weg: Bei d = 0 mit fehlerfreien FE-Identitäten haben H und die Ergänzungsrichtung τ von J = HP₁ ⊕ Fτ eine binäre Basis (neuer „binärer Abstieg“, §2). Die sieben Fano-Punktkerne summieren direkt zu Dimension 4 oder 3 plus Komplement. Der augmentierte Rang der Θ-Auswertung (12 Koszul-Syzygien plus drei τ-Lifts) wird exakt über alle binären Quadriken in der Eichung aufgezählt: Maximum 12, gebraucht 15.
- Das ist derselbe Testtyp wie bei m = 19 (`chatgpt-m19-f2.md`), dort ohne Ausschluss; hier mit dem binären Abstieg, der die Aufzählung vollständig macht.
- Offen bei m = 13 bleiben 13.3 und 13.7 (beide mit d = 1).

**Nachgerechnet (Begleitchat).** `node pruefer.js` läuft (Exit 0, Assert erfüllt): 7 und 4 Dimensionsmuster, 10 752 und 672 Quadriktupel mit gemischtem Rang 3, Histogramme wie im Bericht, Maximum 12.

**Einordnung.** Ein echter Ausschluss eines m = 13-Profils, wenn der binäre Abstieg trägt. Gerade der Abstieg in §2 (Raum 𝓜, Identitäten (1), Isomorphie zu H und J) ist neu und muss vor allem anderen gegengelesen werden. Der Ansatz könnte bei m = 19 (straffes Tupel) dieselbe Lücke schließen.

## Opus, Pull Request 1822: `opus-gegenlesung-binaerer-abstieg.md` (21.12.2026)

Auftrag `auftrag-opus-gegenlesung-binaerer-abstieg.md`.

**Ergebnis (übernommen).**
- Eingänge (§1): trägt; die Fehlerfreiheiten stehen im Lean-Hauptbaum, Lemma F, 6n ≤ dim S und die Profilzeile in Opus' Paketen.
- Binäres H (§2): trägt mit Präzisierung – der Abstieg braucht auch binäre rechte Faktoren β; das Lean-Prädikat `BinaryFrame` hält nur α fest. Über F₂ ist das keine Einschränkung, wohl aber für die allgemeinere Lean-Fassung.
- Binäre Ergänzung (§2): trägt.
- Punktkerne (§3): trägt mit Präzisierung – „H_P⁰ binär“ ist nicht gezeigt, aber mit binären Teilkernen K_P ⊆ H_P⁰ ergeben sich dieselben Bedingungen, und der gemischte Rang drei erzwingt Σ dim K_P ≥ 3.
- Prüfer: trägt; eigener Gegenprüfer bestätigt Maximum 12, auch ohne GL₃-Reduktion; über alle binären Kernsummen 0 bis 4 höchstens 13 < 15.
- Gesamt: Der Ausschluss von 13.5 ist relativ zu den übernommenen Eingängen schlüssig; keine Lücke, die das Ergebnis berührt.
- Teil 2: Der Abstieg erreicht in dieser Form weder das straffe Tupel bei m = 19 noch 13.3, 13.7 (dort HP₂ ≠ S).

**Nachgerechnet (Begleitchat).** `zusatz.js` und `stichprobe-m19.js` zeichengleich; `gegenpruefer.js` gleich bis auf den Zähler `basisChecks` (2 628 234 statt 2 638 524), weil ein Stichprobenteil `Math.random` benutzt; die Ergebniswerte sind gleich.

**Einordnung.** 13.5 ist gegengelesen. Bei m = 13 bleiben 13.3 und 13.7 (d = 1).

## Dot: `chatgpt-3213-doppelraum.md` (21.12.2026)

Upload von Justus, ohne Auftragsverweis. Prüfer unter `chatgpt-3213-doppelraum/pruefer.cjs`, Lauf in `begleitchat-lauf-doppelraum.txt`.

**Ergebnis (übernommen).**
- Zweig 28/36, eine Außengruppe j: Der Raum der inneren Abbildungen ist genau M ⊕ M (zwei linke Slots), dim M ≤ b_j = t − K + k_j. Kürzung entlang tatsächlich aktiver Ausgaberichtungen erhält diese Kerngleichung; Kürzung nach beliebigen Richtungen nicht.
- Kleine einseitige Räume (dim M ≤ 3) versorgen nicht mehr Ausgaberichtungen als ihre Dimension: g = 2 von Hand, g = 3 exakt aufgezählt, g = 4 mit notwendigem Richtungstest (17 640 Vorfilter-Treffer brauchen zehn aktive Richtungen, haben höchstens neun). Daraus g_j ≤ b_j bei voller Eingabefaser und b_j ≤ 3.
- 26 Ausgabeprofile fallen, 137 → 111; keine der 16 Breiten- und Kernzeilen fällt ganz. Der binäre 64er ist nicht widerlegt.
- Offen: Restspalten (Y_j ≠ E_j), b_j ≥ 4. Nächster Test laut Dot: eine einzige Restspalte.

**Nachgerechnet (Begleitchat).** `node pruefer.cjs`: Exit 0, alle Asserts erfüllt, Ausgabe zeichengleich mit `ausgabe.txt` (g = 3-Tabelle; g = 4: 0, 3 360/0, 77 280/17 640; Summe 137 → 111).

**Einordnung.** Der Satz g_j ≤ b_j ist hergeleitet bis auf den g = 4-Schritt, der auf einem notwendigen Vorfilter plus der Handerklärung der Neun ruht. Vor einer Weiterentwicklung gegenlesen, zusammen mit den Eingängen aus `antigravity-zweig-28-36-k4.md`, die selbst noch nicht gegengelesen sind.

## Dot: `chatgpt-f2-defektpreis.md` (21.12.2026)

Upload von Justus, ohne Auftragsverweis; Fortsetzung von `chatgpt-3213-doppelraum.md`. Prüfer unter `chatgpt-f2-defektpreis/pruefer.cjs`, Lauf in `begleitchat-lauf-defektpreis.txt`.

**Ergebnis (übernommen).**
- Lokales Lemma bei zwei binären Ausgaberichtungen: realisierbar genau dann, wenn die drei gleichfarbigen Differenzräume den Kern um höchstens eine Dimension verfehlen (dim S − dim R ≤ 1).
- Defektpreis: s Kopien einer vollen Zweiermatrix brauchen mindestens s − 1 Defektdimensionen; bei Gleichheit zerfällt der Defekt entlang dreier Kantenrichtungen, und die Kanalräume summieren sich direkt zu einer Hyperebene. Bei r Einheiten Mehrdefekt hat der kantenweise Teil Kodimension höchstens 2r (Argument über F₄).
- Lokal: s = 2, δ = 1: 9 von 63 Defektgeraden zulässig; s = 3, δ = 2: 147 von 43 435 Räumen.
- Zweig 28/36: Die Restspalte wird in genau zwei der 111 Ausgabeprofile eingeschränkt (ID 33 mit g = (6,2,2), ID 35 mit g = (4,4,2), je dritte Farbe), kein neuer Ausschluss.
- Anschluss an ⟨n,2,m⟩ nur als Übertragungsbedingung formuliert, kein Nachweis.

**Nachgerechnet (Begleitchat).** `node pruefer.cjs`: Exit 0, alle Asserts erfüllt (Gleichung (1), Stabilitätsschranke, vollständiger Hebungstest bei s = 2, δ = 1), Ausgabe zeichengleich mit `ausgabe.txt`.

**Einordnung.** Ein sauberes lokales Werkzeug, aber bei m = 13 noch ohne Ertrag (111 bleiben). Der Wert liegt im allgemeinen Defektpreis; ob er Profile ausschließt, hängt davon ab, ob die Restprofile solche Zweierkerne haben. Zusammen mit dem Doppelraum-Bericht gegenlesen.

**Nachtrag (Hinweis von Dot an Justus, 21.12.2026, ohne Bericht, vermutet).** Der Defektpreis soll sich übertragen lassen: Statt identischer Kopien genüge ein fester Zweierkern, der keine der drei binären Ausgabefarben trifft. Haben seine beiden Projektionen Dimension s und überlappen in h Dimensionen, gelte für den Zusatzdefekt δ + min(δ, h) ≥ s − 1; bei h = 0 der volle Preis s − 1. Dot nennt einen nachgerechneten lokalen Kern mit s = 3, h = 1, der nur eine Zusatzdimension braucht; bei s ≥ 4 reiche eine nie. Vorgeschlagener Test für andere Breiten: an einem Zweierschnitt nur die drei Farbschnitte und die Überlappung per Rangrechnung prüfen. Kein neuer Rangausschluss. Ohne Bericht und Programm hier nicht nachgerechnet; als Bericht mit Prüfer anfordern, bevor er verwendet wird.

## Dot: `chatgpt-f2-defektpreis-ueberlappung.md` (21.12.2026)

Upload von Justus; Bericht zum Hinweis oben. Prüfer unter `chatgpt-f2-defektpreis-ueberlappung/pruefer.cjs`, Lauf in `begleitchat-lauf-defektpreis-ueberlappung.txt`.

**Ergebnis (übernommen).** Für einen festen Kern der Dimension s, der keine binäre Ausgabefarbe trifft (Graph eines fixpunktfreien Isomorphismus f : U → V, h = dim(U ∩ V)), gilt δ + dim(D₁ ∩ D₂ ∩ D₃) ≥ s − 1, also δ + min(δ, h) ≥ s − 1; bei h = 0 der volle Preis. Bei δ = 1 exakt: Die Defektgerade muss in mindestens s Farbbildern liegen (s ≥ 4: keine; s = 3: 2^h − 1; s = 2: 9 − 2(2^h − 1)). Expliziter lokaler Zeuge s = 3, h = 1 mit einer Defektdimension (keine Matrixmultiplikationszerlegung). Kein neuer Ausschluss bei m = 13.

**Nachgerechnet (Begleitchat).** `node pruefer.cjs`: Exit 0, Ausgabe zeichengleich (Tabelle der elf Fälle, W-Zeuge).

**Einordnung.** Dritter lokaler Bericht in Folge auf Zweig 28/36 ohne neuen Ausschluss nach 137 → 111. Werkzeuge sauber, Ertrag für m = 13 derzeit null; der Transfer setzt einen nachgewiesenen festen Kern im konkreten Restfall voraus.

## Dot: `chatgpt-3213-profil-13-3-13-7.md` (21.12.2026)

Auftrag `auftrag-chatgpt-3213-profil-13-3-13-7.md`. Prüfer unter `chatgpt-3213-profil-13-3-13-7/`, Lauf in `begleitchat-lauf-profil-13-3.txt`.

**Ergebnis (übernommen).** Dot wählt 13.3 und schließt es **nicht** aus. Gefunden: ein gemeinsames Budget Σ_a rk 𝒟(a) ≤ 42 über die drei binären Richtungen (aus einem Minor von G und der Nullstellenordnung an den binären Punkten); modulo der Summe B der drei binären Kreuzräume ein lineares Büschel vom generischen Rang höchstens eins, mit 23 ≤ dim B ≤ 25; ein Hilbertfilter mit 37 numerischen Hilfsfällen in sechs Formaten (k_H, L). Bei dim B = 25 wird der neue Test leer. Die C₁₂-Werkzeuge greifen nicht direkt (fehlende gemeinsame Rohskalierung, Diagonalrang 13 statt 11, IIa-3-Muster folgt nicht). Kontrollen an zwei echten Zertifikaten (65er, 69er) zeigen, dass der Rang-eins-Test auch ohne Zielprofil erfüllt sein kann.

**Nachgerechnet (Begleitchat).** `run.sh`: Ausgabe zeichengleich; die beiden mitgelieferten Zertifikate sind byte-gleich mit `69-gegen-65-pruefer/in65.txt` und `frobenius-pruefer/bin69.json` im Repo.

**Einordnung.** Kein Fortschritt am Profil selbst. Zusammen mit den drei Fano-Zweig-Berichten spricht das dafür, dass m = 13 eine neue Idee braucht, nicht mehr Fallarbeit; Vorschlag: Beweisarchitektur durch Fable (`auftrag-fable-beweisarchitektur-m13.md`, nicht vergeben).

**Nachtrag (21.12.2026, 15:30).** Dots Schranke 2g ≤ d + e (`erkundung/char2-allgemein/chatgpt-m15-frobenius-koszul.md`, nicht gegengelesen) schließt 13.7 aus und gibt für 13.5 einen kurzen Alternativweg. Bei m = 13 bliebe nur 13.3. Fables Architektur-Auftrag ist bis zu Dots Angriff auf den Typ (4,0,1,0) zurückgestellt.

## Fable, Pull Request 1867: `fable-beweisarchitektur-m13.md` (21.12.2026)

Auftrag `auftrag-fable-beweisarchitektur-m13.md` mit Nachtrag (2g ≤ d + e, Ausrichtung auf 13.3). Programme unter `fable-beweisarchitektur-m13/`, gescheiterte Ansätze in `versuche/V-M13-beweisarchitektur.md`.

**Ergebnis (übernommen).** 13.3 ist nicht ausgeschlossen; es bleibt 64 ≤ R_F₂(⟨3,2,13⟩) ≤ 65. Neu:
- **Satz I:** v, g, h*, n, s und d + e hängen nur vom Produktspann ab, d nicht. 13.2 und 13.3 sind dieselbe Klasse von Spannen in zwei Basen (am binären 65er kommen (d, e) = (0, 3), (1, 2), (2, 1) im selben Spann vor).
- **Farbhülle und θ** (Kodimension des Pfadraums in D₁ × D₂ × D₃). Bei g = 0: θ = 0 genau dann, wenn der Spann eine straffe Basis hat. θ = 0 fällt bei m = 13 mit der straffen Kette; offen ist genau g = 0, θ ≥ 1, dort d = 1 in jeder Basis.
- **Paarbasis und Kernterme:** 25 − π′ Paare, 14 + 2π′ Kernterme, 1 ≤ π′ ≤ 3 (π′ ≤ 3 aus Dots Paarzahl, Abgleich offen); höchstens 13 inaktive Kernterme (bedingt auf die straffe Kette); bei π′ = 1 drei Typen von Zusammenstößen aktiver Terme.
- Plan in Paketen P0 bis P7; P4 und P5 sind endliche Tests über der Fano-Ebene, ein Kandidat für V lässt sich mit `spann.py` sofort prüfen.
- Übertrag auf 14.3 und 15.3 als Gerüst; dort ist der Zweig θ = 0 der straffe Typ, und (K5) und Lemma S brauchen die kleineren Breiten.
- Dots Schranke 2g ≤ d + e nachvollzogen.

**Nachgerechnet (Begleitchat).** `run.sh` (knapp acht Minuten, Eingänge aus `erkundung/` und `verfahren/`): `lauf.txt` zeichengleich, auch der zeitbegrenzte `lauf7.py`.

**Einordnung.** Die straffe Kette (`opus-moonshot-a13-f2.md` §§1–2, 4) ist nicht gegengelesen; an ihr hängen 13.1, 13.2, der Zweig θ = 0 und (K5). Aufträge: Gegenlesung P0 durch Dot (`auftrag-chatgpt-gegenlesung-straffe-kette.md`), Gegenlesung P1 und P2 durch Opus (`auftrag-opus-gegenlesung-produktspann.md`). P3 bis P5 erst danach.

## Opus, Pull Request 1870: `opus-gegenlesung-produktspann.md` (21.12.2026)

Auftrag `auftrag-opus-gegenlesung-produktspann.md` (Fables Pakete P1, P2).

**Ergebnis (übernommen).** **P1 trägt** (Satz I; Präzisierung bei n: normierungsfreie Form über drei Minoren, sonst braucht es ℓ_{v,0}(t) ≠ 0 für alle t). **P2 trägt mit Präzisierungen**: (H4) braucht Paare über einer reinen Basis von V; (H5) folgt für jedes r aus Satz 1 mit σ = 0 (Zitat von Satz 1′ zu eng); (K6) gilt nur in einer Basis mit möglichst vielen inaktiven Termen und hängt an (K5); (K8) gilt in der Paarbasis über einer reinen Basis von B, und dort ist ρ_x = π′ − 1 in jeder Basis. „13.2 und 13.3 in zwei Basen gelesen“ gilt nur für θ = 0. **Lücke: π′ ≤ 3.** Dots Paarzahl 22 gilt nur für Modulprofile; 13.3 ist (ℓ, h, k) = (12, 9, 40), ein Nichtmodulprofil in jeder Basis. Bekannt ist nur π′ ≥ 1; P4 und P5 sind damit nicht endlich. Der Abgleich der Paarbegriffe selbst trägt (β ≥ Paarzahl jeder Basis).

**Teil 2 (vermutet).** Paarzahl für (12, 9, 40) aus Dots Fällen (a) bis (c); P5 und die Brücke sind eine Frage (untere Schranke für β); Tests über die Invariante κ₀ formulieren.

**Nachgerechnet (Begleitchat).** `run.sh` (eigener Code, ohne Fables Programme): Ausgaben gleich bis auf die Laufzeitangaben.

**Folge.** Nachtrag in Dots laufendem Auftrag `auftrag-chatgpt-straffe-kette-13-3.md`: zuerst π′ beschränken.

## Dot: `chatgpt-straffe-kette-13-3.md` (21.12.2026)

Auftrag `auftrag-chatgpt-straffe-kette-13-3.md` mit Nachtrag. Programme unter `chatgpt-straffe-kette-13-3/` (`a13_anchor.py` ist byte-gleich mit dem Programmblock in `erkundung/a10-a12/chatgpt-a13-restfall.md`; `LICENSE-Upstream.txt` ist die `LICENSE` dieses Repos).

**Teil 1 (Urteil, übernommen).** Opus' straffe Kette trägt mit Präzisierungen (Startannahmen des Abstiegs, Anker m = 8, eine Tabellenzeile (7,7,10), e = 0 ist ein Schreibfehler, Eintritt aus 13.1/13.2 direkt über die Rahmenbrücke ohne Astra §1 bei Breite 13). Der eigene Restfall ist richtig angeschlossen. **13.1, 13.2 und der Zweig θ = 0 fallen.** Gegenleser ist Dot, also nicht unabhängig vom Restfall, wohl aber von Opus' Kette.

**Teil 2 (übernommen).** Im Zweig g = 0, θ ≥ 1 von 13.3:
- neue Paarzahl **β ≥ 22 + u + d_Ω − 2q_Ω ≥ 20**, ohne Modulannahme, über die Projektionen von S_Y auf die sieben Punkte; also **1 ≤ π′ ≤ 5**, π′ ≤ 3 bei q_Ω = 0;
- **κ₀ ≤ 11** (κ₀ = 14 über Teil 1, 13 und 12 über Budgets, Rahmentest, einen neuen Auswertungsfilter über H und den markierten Test mit Produktspannrang; nicht abhängig von π′ ≤ 3);
- bei π′ = 1, κ₀ = 11 fällt b = 1.
- Offen: π′ = 1 mit κ₀ = 11, b = 0 (sechs Rangtripel, exakte universelle Rechtsform angegeben, nicht aufgezählt) und κ₀ ≤ 10; π′ = 2, 3 mit κ₀ ≤ 11; π′ = 4, 5 nur bei q_Ω = 1.

**Nachgerechnet (Begleitchat).** `run.sh` (gut zwei Minuten): alle Ausgaben unter `ausgabe/` und der Lauf zeichengleich, „Alle Abschlussbedingungen reproduziert“; Lauf in `begleitchat-lauf-straffe-kette-13-3.txt`.

**Einordnung.** Teil 2 ist neue Arbeit und nicht gegengelesen; Gegenlesung gebündelt, wenn 13.3 entschieden oder festgefahren ist. Nächster Dot-Auftrag: `auftrag-chatgpt-13-3-pi-eins.md` (π′ = 1 ganz).

**Hinweis Dots zur Nachbarliteratur (über Justus, 21.12.2026, übernommen, nicht nachgeprüft).** Lao et al. (arXiv 2606.14205v2, §4) lesen Koeffizienten von Rang-eins-Zerlegungen als Codewörter; daraus ein Griesmer-Prüfstein für die fünf aktiven Produkte bei π′ = 1, κ₀ = 11 (in den Folgeauftrag aufgenommen). Die Stabilisatorrang-Arbeit (arXiv 2612.22763) gibt mit ihrem komplexen Approximationsrang keine Schranke für den exakten Rang über F₂.

## Dot: `chatgpt-13-3-pi-eins.md` (21.12.2026)

Auftrag `auftrag-chatgpt-13-3-pi-eins.md`. Programme unter `chatgpt-13-3-pi-eins/`, Lauf in `begleitchat-lauf-13-3-pi-eins.txt`.

**Ergebnis (übernommen).** Bei π′ = 1 im Zweig g = 0, θ ≥ 1 von 13.3: **θ = 2 fällt** (Querkanal und binäre Punktkapazität), **κ₀ ≤ 8 fällt**; bei κ₀ = 11 fällt (6, 7, 11) über direkt zerlegte rechte Punktblöcke, vier weitere Tripel am Punktbudget. Offen bei θ = 1: κ₀ = 11 mit (β_c) = (7, 8, 9) (dazu eine exakte Reduktion auf eine dichte Dreierschnittstelle), κ₀ = 10 (52 Zeilen), κ₀ = 9 (35 Zeilen). Der Griesmer-Weg wurde nicht genommen; stattdessen ein Geradenquotient als rangtreue Einschränkung (h ≤ 1 je Fano-Gerade).

**Nachgerechnet (Begleitchat).** `run.sh --kontrolle` (gut 20 Sekunden): Ausgabe gleich der beigelegten bis auf die erste Beispielzeile des Farbzählers, die Dot laut Protokoll aus der Ablage weggelassen hat; der Kontrolllauf zu (6, 8, 10) mit Last 0001334 endet leer.

**Einordnung.** Nicht gegengelesen. Folgeauftrag `auftrag-chatgpt-13-3-pi-eins-rest.md` (die drei Blätter).

## Dot: `chatgpt-13-3-pi-eins-rest.md` (21.12.2026)

Auftrag `auftrag-chatgpt-13-3-pi-eins-rest.md`. Programme unter `chatgpt-13-3-pi-eins-rest/` (Originalausgaben in `belege/`), Lauf in `begleitchat-lauf-13-3-pi-eins-rest.txt`.

**Ergebnis (übernommen).** Bei π′ = 1, θ = 1: **κ₀ = 11 fällt** (markierte Einrelation, 56 Rahmenbahnen, Nebenklassentest an 283 Datensätzen); **κ₀ = 9 fällt** (gesättigte Schnitte, Viererquotient, blockweise Kopplung im transversen Typ, Überlappungsfall mit einer zusätzlichen Bedingung von der c-Seite). Bei **κ₀ = 10 bleiben zwei nichttransverse Zeilen**: j = 13, b = 0, β = (7, 8, 9), r = (7, 8, 8) bzw. (7, 8, 9), jeweils R₇ ∩ R₈ = 0.

**Nachgerechnet (Begleitchat).** `run.sh` (gut vier Minuten auf zwei Kernen): alle 130 Ausgabezeilen stehen wörtlich in den beigelegten `belege/`.

**Einordnung.** Nicht gegengelesen. Folgeauftrag `auftrag-chatgpt-13-3-kappa-zehn.md` (die zwei Zeilen, danach Beginn von π′ = 2).

## Dot: `chatgpt-13-3-kappa-zehn.md` (21.12.2026)

Auftrag `auftrag-chatgpt-13-3-kappa-zehn.md`. Programme unter `chatgpt-13-3-kappa-zehn/` (Referenzen in `referenz/`), Lauf in `begleitchat-lauf-13-3-kappa-zehn.txt`.

**Ergebnis (übernommen).** Die zwei Zeilen bei π′ = 1, κ₀ = 10 fallen (gemeinsamer Fünferquotient X/W₉, Rechtecktest, Geradenquotient mit n_L ≤ 4, Volltest der Ω-Positionen und Produktspannrang; je 156 636 711 Rahmen, keine passende Erweiterung). **Damit fällt π′ = 1 ganz**, unter den übernommenen Eingängen. Bei π′ = 2 fallen die vier Zeilen κ₀ = 11, j = 12 (Einerquotient, Kontrolle `pi2.py` über alle 10 795 Zweiebenen); offen die vier Zeilen κ₀ = 11, j = 13 und κ₀ ≤ 10.

**Nachgerechnet (Begleitchat), nur Stichproben.** `run.sh` mit `FIRST`/`LAST` für die Bahnen 22, 53, 54 und 55 in beiden Zeilen, dazu `decode.py` und `pi2.py`: alle Ausgaben gleich den Referenzen. Der volle Lauf (112 Bahnen, mehrere Stunden auf zwei Kernen) ist nicht wiederholt; er ist Teil der Gegenlesung.

**Einordnung.** Der Zweig π′ = 1 steht auf vier nicht gegengelesenen Berichten Dots. Gegenleseauftrag `auftrag-gegenlesung-13-3-pi-eins.md` (Modell offen). Folgeauftrag `auftrag-chatgpt-13-3-pi-zwei.md`.

## Dot: `chatgpt-13-3-pi-zwei.md` (21.12.2026)

Auftrag `auftrag-chatgpt-13-3-pi-zwei.md`. Programme unter `chatgpt-13-3-pi-zwei/`, Lauf in `begleitchat-lauf-13-3-pi-zwei.txt`.

**Ergebnis (übernommen).** Bei π′ = 2: **alle vier Elferzeilen mit j = 13 fallen** (drei über eine Fano-Rechtecksperre, die b = 1-Zeile über den Viererschnitt ohne Rang 20); saturierte reine Schnitte mit j = 10, 11, 12 fallen bei κ₀ ≤ 10; b ≤ 1, und b = 1 nur bei κ₀ = 9, 10. **Offen:** 123 numerische Zeilen für κ₀ = 0 bis 10 (`rest.jsonl`), am engsten κ₀ = 10, j = 13, e = 0, b = 0 mit sechs Rangtripeln, dazu die Neunerzeile mit b = 1. Keine Untergrenze für κ₀.

**Nachgerechnet (Begleitchat).** `run.sh` (zweieinhalb Minuten): alle Ausgaben gleich den Referenzen (`diff -r`).

**Einordnung.** π′ = 2 ist deutlich breiter als π′ = 1; ohne Untergrenze für κ₀ reicht Zeilenarbeit nicht. Folgeauftrag `auftrag-chatgpt-13-3-pi-zwei-rest.md` (zuerst eine Untergrenze für κ₀).

## Opus, Pull Request 1888: `gegenlesung-13-3-pi-eins.md` (21.12.2026)

Auftrag `auftrag-gegenlesung-13-3-pi-eins.md` (Opus, Effort high, Wahl von Justus).

**Ergebnis (übernommen).** Voller Lauf von `chatgpt-13-3-kappa-zehn/run.sh` (alle 56 Bahnen beider Zeilen in neunzehn Teilläufen), zeichengleich mit den Referenzen. **Kein Schritt falsch, keine Lücke mit Gegenbeispiel.** Präzisierungen P1 (Auswertungsfilter ausschreiben, braucht u ≤ 1), P2 (Übergabe an Teil 1 nur für eine Zeile, die am Rahmentest fällt), P3 bis P5. **Gesamturteil: π′ = 1 fällt** nach seiner Lesung. Nur nach Lesart, nicht im Einzelnen nachvollzogen: B1 §§2.3–2.4, B3 §2 ab den Ergänzungen, B3 §3, §5.1 ab den Dualblöcken, §5.2. Teil 2 (vermutet): Der Auswertungsfilter trägt bei π′ = 2 nur für u ≤ 1; Kapazitätsbilanz je Defektklasse für eine Untergrenze von κ₀; `kappa.cpp` auf eine Defektebene umstellen.

## Dot: `chatgpt-13-3-pi-zwei-rest.md` (21.12.2026)

Auftrag `auftrag-chatgpt-13-3-pi-zwei-rest.md`. Programme unter `chatgpt-13-3-pi-zwei-rest/` (Eingabe `input.jsonl` hat denselben SHA-256 wie `chatgpt-13-3-pi-zwei/referenz/rest.jsonl` auf `main`), Lauf in `begleitchat-lauf-13-3-pi-zwei-rest.txt`.

**Ergebnis (übernommen).** Bei π′ = 2: **κ₀ ≥ 8** (gemeinsame Kapazität der Defektebene, höchstens zehn Punkte über die drei Klassen, Auswertungs- und Schnittpreis). Bei κ₀ = 8 nur (β) = (6, 8, 9), (w) = (6, 8, 8), Klassen mit 2, 3, 5 aktiven Paaren, alle linken Faktoren auf einer Fano-Geraden. Am Zehnerrand fällt (6, 7, 10). **41 Zeilen** statt 123 (22 bei κ₀ = 8, 14 bei 9, fünf bei 10).

**Nachgerechnet (Begleitchat).** `run.sh` (gut fünf Sekunden): alle Ausgaben gleich den Referenzen.

**Einordnung.** Nicht gegengelesen. Folgeauftrag `auftrag-chatgpt-13-3-pi-zwei-schluss.md`. Moonshot von der Konstruktionsseite: `auftrag-opus56-moonshot-64er-suche.md`.

## Dot: `chatgpt-13-3-pi-zwei-schluss.md` (21.12.2026)

Auftrag `auftrag-chatgpt-13-3-pi-zwei-schluss.md`. Programme unter `chatgpt-13-3-pi-zwei-schluss/` (`input.jsonl` byte-gleich mit `chatgpt-13-3-pi-zwei-rest/referenz/rest.jsonl`), Lauf in `begleitchat-lauf-13-3-pi-zwei-schluss.txt`.

**Ergebnis (übernommen).** **Alle 41 Zeilen bei π′ = 2 fallen**: κ₀ = 8 an der Querdimension (vier nötig, höchstens drei auf der Fano-Geraden), κ₀ = 9 in zehn Signaturen, κ₀ = 10 in fünf Rangtripeln. Neues Werkzeug: **reiner Kernausschnitt** (§3): Kein binärer Rechtsraum K ⊂ ker 𝓔 mit dim K ≥ 2, nach dessen Herausquotientieren der Pfadraum rein ist (n̄ ≥ 4 erzwingt k̄_H = 3n̄ ≥ 12 > 11). Abgleich zu u (Opus' Hinweis aus der Gegenlesung von π′ = 1): u wird je Modell aus den Y bestimmt. **Damit fällt π′ = 2**, unter den übernommenen Eingängen; offen in 13.3 bleiben π′ = 3, 4, 5.

**Nachgerechnet (Begleitchat).** `run.sh` (43 Sekunden, mit `PYTHONPATH=.` für die Nachbarimporte): alle Ausgaben gleich den Referenzen.

**Einordnung.** Der Zweig π′ = 2 steht auf drei nicht gegengelesenen Berichten Dots. Aufträge: Gegenlesung `auftrag-gegenlesung-13-3-pi-zwei.md` (Opus 5.5, Effort high), Folgeauftrag `auftrag-chatgpt-13-3-pi-drei.md`.

## Opus, Pull Request 1894: `gegenlesung-13-3-pi-zwei.md` (21.12.2026)

Auftrag `auftrag-gegenlesung-13-3-pi-zwei.md` (Opus 5.5, Effort high).

**Ergebnis (übernommen).** **π′ = 2 fällt**, kein falscher Schritt, keine Lücke, die das Ergebnis ändert. Der Auswertungsfilter bei u = 2 trägt (er erzwingt bei e > 0 den Fall ohne aktives Y; tragend für zwei Zeilen). Der reine Kernausschnitt trägt mit Präzisierung (P4). Präzisierungen P1 bis P6, darunter: Streichung von (6,7,10)/(6,7,9) fest einprogrammiert (P3), Restregister in `prove.py` leer gesetzt statt gerechnet (P6). R1: `chatgpt-13-3-pi-zwei-schluss/run.sh` endete bei ihm mit Fehlercode 1 wegen einer überzähligen Logdatei; beim Begleitchat-Lauf endete es mit 0 und vollem Abgleich. Die großen Aufzählungsprogramme sind gelaufen und teilweise gelesen, nicht neu geschrieben. **Teil 2 (vermutet):** Bei π′ ≥ 3 entfällt u = 2, der Auswertungsfilter vom Typ π′ = 1 überträgt sich, aber die Paarzahl (straffe Kette §2.1, Schritte 1 bis 3) wird tragend und sollte vorher gegengelesen werden; erzwungene Y wachsen mit π′; π′ = 3 ist der eigentliche Aufwand.

**Nachgerechnet (Begleitchat).** Sein `run.sh` (Stichproben): Ausgabe gleich `stichproben.txt`.

**Folge.** Gegenleseauftrag `auftrag-gegenlesung-paarzahl.md`; Nachtrag in `auftrag-chatgpt-13-3-pi-drei.md`.

## Opus, Pull Request 1896: `gegenlesung-paarzahl.md` (21.12.2026)

Auftrag `auftrag-gegenlesung-paarzahl.md` (Opus 5.5, Effort high).

**Ergebnis (übernommen).** **Die Paarzahl β ≥ 22 + u + d_Ω − 2q_Ω ≥ 20 trägt** unter den übernommenen Eingängen; kein falscher Schritt, keine Lücke. Schritte 1 und 2 tragen, Schritt 3 mit Präzisierung (Zeilen GP ⊗ z(t)). Zweite, rahmenfreie Herleitung (§3.4): dim W − dim M = dim Δ und dim M − dim U ≥ 3 dim Δ, mit Δ dem Schnitt der sieben Z̃_P. Blockzählung als Darstellungen des Köchers D₄; genauer gilt **p = 24 − q_Ω − c** (c Dreierblöcke), der Kasten ist der Fall c = ε. Folgerungen: u ≤ 1 bei π′ = 3, q_Ω = 1 und u + d_Ω ≤ 1 bei π′ = 4, q_Ω = 1 und u = d_Ω = 0 bei π′ = 5. Stichproben an 88 binären Zerlegungen und 400 künstlichen Systemen ohne Widerspruch. **Teil 2 (vermutet):** Dreierblöcke als Hebel für π′ ≥ 3; π′ = 3 mit q_Ω = 0 als billigster Einstieg; die rahmenfreie Fassung als kleiner Lean-Baustein.

**Nachgerechnet (Begleitchat).** Sein `run.sh` (3 Sekunden, braucht `verfahren/` neben `erkundung/`): Ausgabe gleich `stichproben.txt`.

**Abgleich mit Dot.** Dots Bericht zu π′ = 3, 4, 5 (unten) schließt π′ = 3 mit q_Ω = 0 schon aus; Opus' zweiter Teil-2-Punkt ist damit überholt. Dots Dreierpakete und Opus' Dreierblöcke scheinen dasselbe zu sein; das prüft die Kerngegenlesung.

## Dot, Upload: `chatgpt-13-3-pi-drei.md` (21.12.2026)

Antwort auf `auftrag-chatgpt-13-3-pi-drei.md` (mit Nachtrag). Bericht und Prüfer unter `chatgpt-13-3-pi-drei/`, Lauf in `begleitchat-lauf-13-3-pi-drei.txt`.

**Ergebnis (übernommen).**
- **π′ = 5 fällt**: Dreierpakete (§2) erzwingen eine gekoppelte Dreiecksform mit θ = 1 und drei Kollisionen; die binäre Auswertung (§3.2) und der Normalenpreis (§3.3) verlangen mindestens 28 Farbdimensionen, verfügbar sind 26.
- **π′ = 4** nur noch bei (u, d_Ω, q_Ω) = (0, 1, 1), zwei Pakete, keine weitere aktive Y, κ₀ ≤ 8; 88 numerische Zeilen.
- **π′ = 3** nur noch bei (0, 0, 1), (0, 1, 1), (1, 1, 1), κ₀ ≤ 9; 111 numerische Zeilen. q_Ω = 0 und (1, 0, 1) fallen.
- Tragend für §§2–4 ist die Paarzahl (jetzt gegengelesen, #1896).

**Nachgerechnet (Begleitchat).** `PYTHONSAFEPATH=1 ./run.sh`: alle acht Referenzausgaben gleich, Rückgabecode 0.

**Folge.** Dot `auftrag-chatgpt-13-3-pi-vier.md` (π′ = 4 schließen; mit Opus' Zählung folgt dort c = 2, s = 0, p = β = 21). Gegenlesung des Kerns (§§2–4) `auftrag-gegenlesung-13-3-pi-drei-kern.md` (Opus 5.5, Effort high), weil π′ = 3 und 4 darauf weiterbauen.

## Opus, Pull Request 1899: `gegenlesung-13-3-pi-drei-kern.md` (22.12.2026)

Auftrag `auftrag-gegenlesung-13-3-pi-drei-kern.md` (Opus 5.5, Effort high).

**Ergebnis (übernommen).** **π′ = 5 fällt** unter den übernommenen Eingängen; die Einschränkungen für π′ = 4 und 3 tragen. Kein falscher Schritt, keine Lücke; Präzisierungen P1 bis P6. Dots Dreierpakete sind die Dreierblöcke aus der Paarzahl-Gegenlesung, c = t = π′ − 1 − q_Ω, s = a_Y − 3t. Ungenannter Eingang dim D_Y = π′ − u folgt aus dim S_Y = 25 − u (P1). Stichproben: 228 Modellbasen aus HK-Zerlegungen, 32 Läufe mit generischem H_v; der Zweig σ ≠ 0 und die Kollision mit α ≠ 0 kommen dort nicht vor. **Teil 2 (vermutet):** (1) §3.2 überträgt sich auf θ = 2 mit einer linearen Keilabbildung σ: T → Λ²A_F ⊗ H*; (2) Normalenpreis mit Punktlage für π′ = 4, θ = 1; (3) im Zweig π′ = 3, (0, 0, 1) macht der reine 60er-Quotient ℰ̄ zur Isomorphie.

**Nachgerechnet (Begleitchat).** Sein `run.sh`: Ausgaben gleich.

**Folge.** Punkt 1 geht an Dot (`auftrag-chatgpt-13-3-pi-vier-theta-zwei.md`), Punkt 3 an Opus (`auftrag-opus-13-3-pi-drei-quotient.md`). Punkt 2 ist durch Dots θ = 1-Ausschluss (unten) überholt.

## Opus, Pull Request 1898: `opus56-moonshot-64er-suche.md` (22.12.2026)

Auftrag `auftrag-opus56-moonshot-64er-suche.md` (lief mit Opus 5.5, Effort medium), vier von zehn Rechenblöcken.

**Ergebnis (übernommen).** **Kein binärer 64er.** Vollständig abgesucht: alle verdrehten Spaltenblocksummen der Breite 13 aus einer Bibliothek optimaler Blöcke (Kodimension 1, über 7,5 Millionen Knoten), alle Koordinatenschnitte des 79ers, 84ers und 89ers mit Spann ≤ 66. Stichprobe bei θ = 2 (45 verdrehte 66er, kein Treffer). Prüfkriterium für Hyperebenen mit Kreuzprobe und Positivkontrollen (findet eingepflanzte 31er in Kodimension 1 und 2). Alle bekannten binären Verfahren haben θ = 0; ein 64er bräuchte θ ≥ 1. Schließt keine Zeile von 13.3. Engpass für θ = 2: Reduktion nach Stabilisatoren der Blöcke.

**Nachgerechnet (Begleitchat).** Kreuzprobe, Brent-Kontrollen und Farbhüllen: Ausgaben gleich. Der volle Lauf (mehrere Stunden) nicht.

## Dot, Upload: `chatgpt-13-3-pi-vier.md` (22.12.2026)

Antwort auf `auftrag-chatgpt-13-3-pi-vier.md`. Bericht und Prüfer unter `chatgpt-13-3-pi-vier/`, Lauf in `begleitchat-lauf-13-3-pi-vier.txt`.

**Ergebnis (übernommen).**
- Opus' Dreierblöcke sind die beiden Dreierpakete; die 21 Graphpaare sind eine Basis von B.
- Jede Fano-Gerade durch beide Paketpunkte wird von einem aktiven Ω verlassen (§2; mit einem Widerspruch über ⟨2,2,9⟩ ≤ 30 gegen Hopcroft–Kerr 32).
- **θ = 1 fällt**: in allen vier Kollisionslagen sind 22 reine Pfaddimensionen nötig, 21 verfügbar (§3).
- Bei θ = 2 fallen 15 straffe Zeilen (j = 10, 11), auch mit einer verlorenen Defektdimension; dabei wird die Untergrenze 55 für Breite elf benutzt (A₁₁ und E₁₁ ausgeschlossen, übernommen).
- **73 numerische Zeilen bleiben** (θ = 2, κ₀ = 0 bis 8). Fehlend: eine gemeinsame Bedingung für die äußeren aktiven Ω bei zwei Keilrichtungen.

**Nachgerechnet (Begleitchat).** `PYTHONSAFEPATH=1 ./run.sh`: alle Vergleiche gleich, Rückgabecode 0.

**Einordnung.** Für §4 ist die binäre Untergrenze 55 bei Breite elf ein Eingang; E₁₁ über F₂ steht in Prosa, in Lean ist (11, 21) noch offen.

## Dot, Upload: `chatgpt-13-3-dambrosio-transfer.md` (22.12.2026)

Ohne Auftragsdatei: Anfrage von Justus direkt an Dot. Bericht und Prüfer unter `chatgpt-13-3-dambrosio-transfer/`, Lauf in `begleitchat-lauf-13-3-dambrosio-transfer.txt`.

**Ergebnis (übernommen).**
- Übertragen wird das algebraische Prinzip aus I. D’Ambrosio, „The Exact F₂-Rank of 2×3 by 3×4 Matrix Multiplication“, §§2–5 (Fundstelle laut Dot: hexagonmath.org/pdf/2612.04535, indexiert unter aixiv.online/abs/2612.07630; vom Begleitchat nicht geprüft). Kern ist eine Quotienten-Rangbilanz für Relationen.
- Im Profil 13.3 sind die drei unmittelbaren Schnittungleichungen schon scharf (Σ Überschüsse 27 = 25 + θ). Neu ist ein gemeinsamer Quotient X/W₀ mit acht Slots, in dem zwei Paketspalten und die Reste der acht aktiven Ω Rang acht haben müssen. Rang ≤ 3 dim F₀ + 2 erzwingt dim F₀ = 2.
- Vollständiger endlicher Test (174 bzw. 198 Schlüssel): **Die zwei Zeilen (κ₀, j, r) = (8, 12, (4,8,8)) und (8, 13, (5,8,8)) bei π′ = 4, θ = 2 fallen**, für gleiche und verschiedene Paketpunkte. **71 Zeilen bleiben.**
- Allgemein: Rang ≤ 3 dim F₀ + t bei t Dreierpaketen in derselben Slotarchitektur. Vermutet: nächster Transfer auf (6,7,8), j = 13, mit Ausnahmeachsen.
- Dot nennt einen „jüngsten Halbbinaritätsbericht“, den er nicht braucht. Der liegt dem Begleitchat nicht vor.

**Nachgerechnet (Begleitchat).** `PYTHONSAFEPATH=1 ./run.sh`: alle Referenzen gleich, Rückgabecode 0. `run-independent.sh` (zweite Kontrolle für verschiedene Punkte, 4 037 028 Zustände, kein Zeuge): gleich, Rückgabecode 0. Die beiden Eingangszeilen in `ref/rows.jsonl` stehen wörtlich in `chatgpt-13-3-pi-vier/ref/rest.jsonl`.

**Einordnung.** Der Auftrag `chatgpt-13-3-pi-vier-theta-zwei` (alle 73 Zeilen) bleibt vergeben. Dieser Bericht leert davon zwei.

## Dot, Upload: `chatgpt-13-3-pi-vier-theta-zwei.md` (22.12.2026)

Antwort auf `auftrag-chatgpt-13-3-pi-vier-theta-zwei.md`. Bericht und Prüfer unter `chatgpt-13-3-pi-vier-theta-zwei/`, Lauf in `begleitchat-lauf-13-3-pi-vier-theta-zwei.txt`. Das ist der „Halbbinaritätsbericht“, den der D'Ambrosio-Transfer nennt.

**Ergebnis (übernommen).**
- Opus' lineare Keilabbildung σ: T → Λ²A_F ⊗ M stimmt. Der Annullatorschluss trägt aber nur für einen **gemeinsamen** binären Normalenpunkt des ganzen Bildes, nicht für die Labels einzeln (§2).
- **Binärzweig σ = 0 fällt bei max β_c ≤ 8**: höchstens sechs aktive Ω-Schlüssel, nötig sind acht (§3; K-Paketpreis aus f₁ = 1).
- Bei σ ≠ 0 hat der binäre Koeffizientenspann der Keile höchstens Dimension zwei, also mindestens zwei binäre H-Abbildungen (§5, endlicher Test).
- Neuer Rangpreis aus den inaktiven Endpunkten: 2h + max(⌈(12−h)/2⌉, ⌈(j−1)/3⌉) ≤ 17 (§6).
- **Keine ganze Zeile fällt**: 73 Zeilen, 3 965 statt 5 402 Breitensignaturen; acht Zeilen haben keinen Binärzweig mehr.

**Nachgerechnet (Begleitchat).** `PYTHONSAFEPATH=1 ./run.sh` (27 s): alle sechs Vergleiche gleich, Rückgabecode 0. `input.jsonl` ist byte-gleich mit `chatgpt-13-3-pi-vier/ref/rest.jsonl`.

**Zusammen mit dem Transfer.** Die zwei Zeilen, die Dot hier als „nächsten Prüfstein“ nennt ((8,12,(4,8,8)) und (8,13,(5,8,8))), hat der D'Ambrosio-Transfer schon geleert. Bei π′ = 4 bleiben 71 Zeilen.

**Folge.** Dot `auftrag-chatgpt-13-3-pi-vier-rest.md` (die 71 Zeilen, beide Werkzeuge gemeinsam). Gegenlesung der Werkzeuge `auftrag-gegenlesung-13-3-pi-vier-werkzeuge.md` (Opus 5.5, Effort high), weil der Rest darauf aufbaut.

## Opus, Pull Request 1908: `gegenlesung-13-3-pi-vier-werkzeuge.md` (22.12.2026)

Auftrag `auftrag-gegenlesung-13-3-pi-vier-werkzeuge.md` (Opus 5.5, Effort high).

**Ergebnis (übernommen).** Kein falscher Schritt, keine Lücke, die ein Ergebnis ändert; Präzisierungen P1 bis P8.
- **θ = 1 bei π′ = 4 fällt** (Außengeradensatz und Falltabelle tragen). P1: Die reine Basis von B muss eine reine Basis von B_innen enthalten. Das ist erlaubt.
- **Der Binärzweig bei max β_c ≤ 8 fällt.** Opus zählt unabhängig und großzügiger und kommt ebenfalls auf höchstens sechs Schlüssel bei acht nötigen.
- **Die Acht-Slot-Bilanz trägt.** P7: Elemente von V mit verschwindender Projektion deckt Dots Begründung nicht ab. Opus zeigt, dass sie keinen Restwert tragen. Der Ausschluss der zwei Zeilen hängt damit nur am Volltest, den Opus reproduziert, aber nicht beurteilt hat.
- **Teil 2 (vermutet):** (1) Aus P7 folgt eine Gleichheit V ∩ (A⊗W₀)³ = B₀, möglicherweise ein neuer Filter. (2) Der Außengeradensatz gilt vielleicht ohne κ₀-Schranke außer bei h = 4. (3) Kürzerer Beweis von PV §2 über das Kreuzblock-Argument.

**Nachgerechnet (Begleitchat).** Sein `run.sh` (15 s): alle drei Vergleiche gleich.

## Dot, Upload: `chatgpt-13-3-pi-vier-rest.md` (22.12.2026)

Antwort auf `auftrag-chatgpt-13-3-pi-vier-rest.md`. Bericht und Prüfer unter `chatgpt-13-3-pi-vier-rest/`, Lauf in `begleitchat-lauf-13-3-pi-vier-rest.txt`.

**Ergebnis (übernommen).**
- Neue gemeinsame Ausgabeschnitte für zwei Farbquotienten (§2), ein Aggregationslemma g ≥ t + 1 für inaktive Ω (§3), ein kleiner Codeschnitt der Breite eins (§4.1) und ein Sieben-Slot-Modell mit einer Zusatzrichtung bei (6,7,8) (§5).
- Bei (8,13,(7,7,7)) muss W₀ ∩ W₁ ∩ W₂ = 0 gelten. Restformen: 1 229 Trägerzählungen, bei (6,7,8) höchstens 1 403.
- Eine konkrete Achter-Schlüsselmenge bei (6,7,8), die den gemeinsamen Slot-/Keiltest besteht, fällt im rohen linearen Lift (34 560 Datensätze, keine Ergänzung).
- **Keine ganze Zeile fällt.** 71 Zeilen, 3 955 statt 3 963 Breitensignaturen.

**Nachgerechnet (Begleitchat).** `run.sh` (alle 14 Vergleiche gleich) und `run-search.sh` (gleich), Rückgabecode 0. `input.jsonl` ist byte-gleich mit `chatgpt-13-3-pi-vier-theta-zwei/ref/rest.jsonl`.

**Einordnung.** Dots letzte drei Berichte zu π′ = 4 haben zusammen zwei Zeilen geleert. Die Werkzeuge greifen am Achterrand, nicht bei kleinem κ₀; die kleinste Zeile κ₀ = j = 0 ist unberührt. Darum ein Auftrag an Fable für einen einheitlichen Schluss (`auftrag-fable-13-3-rest.md`). Dot bekommt vorerst keinen weiteren Zeilenauftrag bei π′ = 4.

## Fable, Pull Request 1910: `fable-13-3-rest.md` (22.12.2026)

Auftrag `auftrag-fable-13-3-rest.md` (Claude Code, Fable, Effort high).

**Ergebnis (übernommen).** **Nicht entschieden, keine Zeile fällt.** Neu sind Werkzeuge, die nicht an κ₀ hängen:
- Klassenraum: Die Y berechnen E_Y = B^E ⊕ S (Dimension 23). Die 16 Ω sind eine Basis von Q = E/E_Y, mit geschlossener Klassenformel in jeder Farbe.
- Farbspannsatz mit Überschuss e_c = 3ŵ_c − β_c − 16 ≥ 0.
- Starre Farben bei β_c = 5.
- **Satz U**, die Farbquotienten-Ungleichung für jeden binären Produktspann, nachgerechnet an sieben bekannten Verfahren und 280 künstlichen Spannen. Bei β_a = 5 folgt 2ŵ_c + β_b ≥ 24.
- **β = (5, 5, 11) mit Breite 9 fällt** in jeder Zeile: 164 von 3 955 Breitensignaturen. Bis auf die Farbreihenfolge bleiben 14 Klassen.
- Gleichheitsfall mit Slot-Normalform bei jedem κ₀; Dots Acht-Slot-Bild ist der Fall κ₀ = 8.
- Plan S0 bis S6 in §7. S3 und S4 brauchen einen neuen Gedanken. Die Klasse (7,7,7) berührt keiner der Sätze.

**Nachgerechnet (Begleitchat).** `run.sh` (6 s): `lauf.txt` und `rest-nach-farbquotient.jsonl` gleich.

**Folge.** S0 an Opus (`auftrag-gegenlesung-fable-13-3-rest.md`), S1 an Dot (`auftrag-chatgpt-13-3-klassen-eins-zwei.md`), parallel.

## Fremde Weiterverwendung und Wierengas Stationarität (22.12.2026)

**Nachgesehen (Begleitchat, Repo von N. Wierenga bei `879ac7e4e413c470c8f92c40a545bbcba642b8a4`).** Wierengas Beweis für R_ℂ(⟨4,4,4⟩) ≥ 40 (PALOMAR-2026-12-21-000099) benutzt unsere Untergrenze R(⟨4,2,4⟩) ≥ 26 (PALOMAR-2026-11-26-000064) als Eingang:
- `YangBridge.lean` wendet `YangBounds.Transponiert444.rank_four_two_four_ge_26` an.
- `formalization.yaml` führt unseren Lean-Baum bei `53e96083…` als `builds-on`. Er nennt Justus Jeserigk als Autor des ⟨4,2,4⟩-Eintrags.
- 26 Module aus `YangBounds/` sind unverändert gebündelt, mit `YangBounds/LICENSE` (Apache 2.0).
- Laut Dot enthält der Beweis auch R(⟨3,4,4⟩) ≥ 33 in Charakteristik null. Vom Begleitchat nicht nachgesehen.

**Hinweis von Dot (übernommen, nicht geprüft).** Wierengas Stationarität beweglicher Räume (`proof/stability.md`, Kapitel 8) braucht einen Faktor 2. Dot schlägt einen Ersatz über Hasse-Koeffizienten vor und will ihn am Keilraum von 13.3 testen. Daraus der Auftrag `auftrag-chatgpt-13-3-stationaritaet.md`, Ziel: der Zweig σ ≠ 0 bei π′ = 4. Schritt S1 geht dafür an Claude Code (`auftrag-opus-13-3-klassen-eins-zwei.md`).

## Opus, Pull Request 1913: `gegenlesung-fable-13-3-rest.md` (22.12.2026)

Auftrag `auftrag-gegenlesung-fable-13-3-rest.md` (Opus 5.5, Effort high), Schritt S0.

**Ergebnis (übernommen).** **Kein falscher Schritt, keine Lücke, die ein Ergebnis von S0 ändert.** Präzisierungen P1 bis P5.
- **Satz U gilt für jeden binären Produktspann.** Gebraucht wird nur τ(E) ⊆ R und dass R von Rang-eins-Tensoren erzeugt wird. Ohne Verletzung nachgerechnet an 2 204 Spannen, die Fable nicht benutzt hat, und an 240 eigenen mit zwei Paketen. Scharf bei Hopcroft–Kerr m = 6.
- Alle vier Prüfstellen Fables tragen; t₂ = 0 in §5.1 mit P3.
- **(5,5,11) mit Breite 9 fällt in jeder Zeile.** Die Zählung (164 Signaturen, 14 Klassen) ist nachgerechnet, Fables Register stimmt zeilenweise.
- **Teil 2 (vermutet):**
  - V1: Eine starre und eine rechts direkte Farbe geben t = 0 in der dritten; zwei rechts direkte geben t ≤ 1. Das teilt die Klassen 6, 7, 10, 11, 13, 14 weiter auf. Bei (7,7,7) fällt das Muster (2,2,2).
  - V2: Filter für S1, d + k ≤ 2.
  - V3: S4 braucht die Kollisionen aus Hilfssatz K; ein endlicher Test über die t-Muster von (7,7,7) liegt nahe.

**Nachgerechnet (Begleitchat).** Sein `run.sh` (15 s): bis auf Zeitangaben gleich.

**Folge.** S2 an Opus (`auftrag-opus-13-3-gleichheitsfaelle.md`). Nachtrag mit V2 an S1. V1 und V3 sind für S3/S4 vorgemerkt.

## Dot, Upload: `chatgpt-13-3-stationaritaet.md` (22.12.2026)

Antwort auf `auftrag-chatgpt-13-3-stationaritaet.md`. Bericht und Prüfer unter `chatgpt-13-3-stationaritaet/`, Lauf in `begleitchat-lauf-13-3-stationaritaet.txt`.

**Ergebnis (übernommen).** **Der Zweig σ ≠ 0 bei π′ = 4 ist nicht ausgeschlossen; keine Maske und keine Zeile fällt.**
- **Satz H:** Der Hasse-Ersatz für Wierengas Stationarität trägt charakteristikfrei, mit dem kleinsten bewegten Index r und dem Koeffizienten s^{2r} statt s². Er braucht aber Wierengas Voraussetzungen H1 bis H4. H1 ist am H-Raum von 13.3 in der direkten Lesart nie erfüllt (§2).
- Eine Negativkontrolle zeigt, dass die bisherigen Stiftdaten allein keine Stationarität erzwingen. Sie erfüllt die Stiftdaten, ist aber kein Brent-Spann, weil sie nur zwei statt 16 Ausgabeklassen hat.
- **Neu:** Koeffizientenschranke dim G ≥ 4 + t und Satz N, ein Normalenlift für jeden polynomialen H-Generator.
- In den Zeilen (8, 13, (6,7,8)) und (8, 13, (7,7,7)) hat der Keil genau eine binäre Richtung (t = 1); 28 Modellnamen fallen.
- Einzel-Slot-Schluss und Trägerfilter: bei (7,7,7) 165 statt 1 229 Trägerzählungen, bei (6,7,8) höchstens 350 statt 1 403.

**Nachgerechnet (Begleitchat).** `run.sh`: alle 11 Vergleiche gleich, Rückgabecode 0. `input.jsonl` ist byte-gleich mit Fables Register.

**Einordnung.** Der Wierenga-Transfer schließt σ ≠ 0 nicht direkt. Dot hat dabei aber Werkzeuge für die Klasse (7,7,7) gebaut. Darum geht Fables Schritt S4 (Klasse (7,7,7) in allen Zeilen) an Dot: `auftrag-chatgpt-13-3-klasse-siebensiebensieben.md`.

## Dot, Upload: `chatgpt-13-3-klasse-siebensiebensieben.md` (22.12.2026)

Antwort auf `auftrag-chatgpt-13-3-klasse-siebensiebensieben.md` (Schritt S4). Bericht und Prüfer unter `chatgpt-13-3-klasse-siebensiebensieben/`, Lauf in `begleitchat-lauf-13-3-klasse-siebensiebensieben.txt`.

**Ergebnis (übernommen).** **Fables Klasse 14 (β = w = (7,7,7)) ist leer.**
- Opus' V1(b) ist hergeleitet (§1).
- Neuer Satz (§2): Bei β_c = w_c = 7 und t_c = 1 hat die Farbhülle genau eine Rechtsrelation. Fremde Labelvertreter liegen dann nur an einem Punkt R = U + V. Das ist mit einem zweiten, direkten Tensortest nachgerechnet.
- Muster mit einer Farbe t = 2 haben höchstens fünf aktive Schlüssel, nötig sind acht (§3).
- Bei (1,1,1) liegt nach dem Querquotienten aus Fables Satz 1 in jedem der 324 bzw. 1 296 Modelle die ganze Keilabbildung auf einer binären Normalengeraden. Dann folgt σ = 0 aus dem gegengelesenen Normalenpunkt-Satz. Weil max β_c ≤ 8, fällt auch σ = 0 (§§4–5).
- **68 Signaturen fallen, die Zeilen (8, 13, (7,7,7)) und (7, 13, (7,7,7)) ganz. 69 Zeilen bleiben.**

**Nachgerechnet (Begleitchat).** `run.sh` (1 s): alle fünf Dateien gleich. Eingang byte-gleich mit Fables Register.

**Einordnung.** Erster Zeilenausschluss über Fables Klassen. Die Stationaritätswerkzeuge brauchte Dot nicht; tragend sind Fables Satz 1 und die gegengelesenen Sätze zu π′ = 4. Folge: Klassen 11 bis 13 an Dot (`auftrag-chatgpt-13-3-klassen-elf-bis-dreizehn.md`). Eine gebündelte Gegenlesung der Klassenausschlüsse folgt, wenn S1, S2 und die Klassen 11 bis 13 zurück sind.

## Dot, Upload: `chatgpt-13-3-klassen-elf-bis-dreizehn.md` (22.12.2026)

Antwort auf `auftrag-chatgpt-13-3-klassen-elf-bis-dreizehn.md` (Schritt S4, Rest). Bericht und Prüfer liegen unter `chatgpt-13-3-klassen-elf-bis-dreizehn/`, der Lauf in `begleitchat-lauf-13-3-klassen-elf-bis-dreizehn.txt`.

**Ergebnis (übernommen).**
- Bei t = 2 ist eine Farbe schon dann *label-direkt*, wenn eine Rechtsrelation rein liegt. Das gilt auch für (7,6). V1(b) gilt damit in stärkerer Form.
- Für t = 0 beschreibt eine Normalform beide Rechtsrelationen exakt durch die Bedingungen (D1) und (D2). Ein DP zählt alle lokalen Labelmengen auf. Ein direkter Tensortest an jedem Zustand bestätigt sie (§1).
- **Die Klassen 11 und 12 sind leer.** Zwei label-direkte Farben lassen höchstens sechs aktive Schlüssel zu, nötig sind acht (§2).
- **Klasse 13:** Nur das Muster (t₆,t₇,t₈) = (2,1,0) mit verschiedenen Paketpunkten bleibt. Bei 20 Modellen ist dim N = 2. Die Achterfarbe hat dort einen gemeinsamen äußeren Träger U, und die Keilabbildung ist ein Vielfaches von (P₁∧U, P₂∧U) (§3).
- Neuer Test (§4.1): Bei fester Linksmatrix sind die Labels der aktiven Basis-Ω unabhängig. Mit diesem Test, den Querkanälen und dem gemeinsamen Zweifarbenquotienten fallen 288 von 362 Signaturen. **74 bleiben.**
- Die Zeilen κ₀ = 6, r = (6,6,6), j ∈ {11, 12} fallen ganz. **67 Zeilen bleiben.**
- **Strukturhebel (§5):** Jede Restkonfiguration hat einen gesättigten rechten Zweierschnitt S. Dort ist der Quotient X/S elf breit, mit Produktrang 55 und farbgetrennten Kanälen (8,7,7). Das unterschreitet R(⟨3,2,11⟩) ≥ 55 nicht. Diese Stelle ist die Hängestelle.

**Nachgerechnet (Begleitchat).** `run.sh` (1 s): alle sechs Dateien gleich. Der Eingang ist byte-gleich mit dem Register aus Klasse 14.

**Einordnung.** In meinem Auftrag stand irrtümlich „β_c < w_c“ statt „β_c > w_c“. Dot hat den Fehler erkannt und richtig gelesen. Die Wirkung hängt am neuen Test §4.1 und an der t = 0-Normalform. Bei der gebündelten Gegenlesung sind beide genau zu prüfen. Folgeauftrag an Dot: der Rest von Klasse 13 über den gesättigten Schnitt (`auftrag-chatgpt-13-3-klasse-dreizehn-schnitt.md`).

## Opus, Pull Request 1917: `opus-13-3-klassen-eins-zwei.md` (22.12.2026)

Antwort auf `auftrag-opus-13-3-klassen-eins-zwei.md` mit Nachtrag (Schritt S1). Programme unter `opus-13-3-klassen-eins-zwei/`, gescheiterte Vollsuche in `versuche/V-O133-klassen-eins-zwei-vollsuche.md`, Stichprobe in `begleitchat-lauf-13-3-klassen-eins-zwei.txt`.

**Ergebnis (übernommen).**
- Für die Schnittdimension der beiden Fünferhüllen gilt d = dim(Ŵ₀ ∩ Ŵ₁) ∈ {1, 2}. Genauer gilt d + k ≤ 2 (Lemma A, deckt sich mit V2).
- **Relationssatz R:** Relationen unter den Farbe-2-Komponenten der 16 Ω liefern injektiv Elemente von A ⊗ (Ŵ₀ ∩ Ŵ₁). Sie liegen in Λ₀, und es gibt mindestens drei.
- **d = 1 ist leer (Satz B).** Die Begründung ist eine Zählung: An einem Punkt im Träger des Schnittvektors müssen die ℓ₂ ganz A aufspannen. Dafür braucht es drei verschiedene ℓ₁ außerhalb starrer Punkte, der Überschuss gibt nur zwei.
- **d = 2 bleibt offen**, mit den notwendigen Bedingungen N1 bis N6. Kein Ω hat ρ₀ = 0 oder ρ₁ = 0. Es gilt dim 𝔎 ∈ {4, 5, 6}. Beide Seiten sehen denselben Relationsraum, und er liegt in Λ₀.
- In 26 Lagen (15 vollständig, 135 358 Ω-Mengen) gab es keinen Treffer. In der Stichprobe spannen „Quadrate“ den Relationsraum auf, und N4 scheitert an den Paketpunkten (vermutet).

**Nachgerechnet (Begleitchat, Stichprobe).** Die 19 325 Lagen stimmen. Die vollständig durchlaufenen Lagen der vier Teillisten stimmen mit `lauf3.txt` überein, ohne Treffer. In der allgemeinsten Lage gibt es keinen d = 1-Treffer. Die Vollsuche ist nicht nachgelaufen.

**Einordnung.** Opus' Vorschlag für d = 2, die Quadratstruktur herzuleiten und N4 an den Paketpunkten zu zählen, ist ein Weg ohne Rechnung wie bei Satz B. Damit sollte es weitergehen, nach der gebündelten Gegenlesung oder als eigener Auftrag. Bis dahin geht eine Bestandsaufnahme der Werkzeuge an Opus (`erkundung/auftrag-opus-bestandsaufnahme-werkzeuge-f2.md`). Sie soll für diese und die anderen offenen Stellen vorhandene Werkzeuge und Kombinationen finden.

## Dot, Upload: `chatgpt-13-3-klasse-dreizehn-schnitt.md` (22.12.2026)

Antwort auf `auftrag-chatgpt-13-3-klasse-dreizehn-schnitt.md`. Bericht und Prüfer liegen unter `chatgpt-13-3-klasse-dreizehn-schnitt/`, der Lauf in `begleitchat-lauf-13-3-klasse-dreizehn-schnitt.txt`.

**Ergebnis (übernommen).** **Der Rest von Fables Klasse 13 ist leer, damit sind die Klassen 11 bis 14 leer.**
- §1: Die drei Farbhüllen sind schon in E direkt (Rang 27). Das folgt aus dem gemeinsamen Keil mit den zwei unabhängigen Normalen P_i ∧ U. Im Quotienten X/S bleibt deshalb Rang ≥ 21.
- §2: Der Raum H_v hat eine Basis aus drei binären Ausrichtern h₁, h₂, h₃ und genau einem beweglichen Generator φ₀ + zφ₁.
- §3, die zwölf Modelle mit gemeinsamem Träger: Hier liegen u und v beide über U. Daraus ergibt sich auf X/S ein Isomorphismus nach (A ⊗ F₂³) ⊕ A/⟨U⟩. Ist die zweite bewegliche Auswertung abhängig, entsteht eine skalare Abbildung E/E_Y → A/⟨U⟩. Sie ist surjektiv, aber jede aktive Ω-Klasse hat das Bild null; das ist der Widerspruch. Dabei geht ein, dass am Punkt U nur das Nulllabel erlaubt ist; das kontrolliert das Programm.
- §4: Ist sie unabhängig, bleibt eine Normalform mit 18 Bits. Unter allen 262 143 Formen haben 5 463 eine reine Hülle vom Rang ≥ 21. Keine davon erreicht die volle Ausgabe 33; das Maximum ist 31.
- §5, die acht übrigen Modelle: Sie kommen nur bei κ₀ = 8, j = 12 vor. Im Einerquotienten ist bei keiner der 120 Achtermengen jeder Schlüssel realisierbar.
- **Sieben Zeilen fallen ganz. 60 Zeilen und 2 731 Signaturen bleiben.** Die Schranke R(⟨3,2,11⟩) ≥ 55 wird für den Ausschluss nicht gebraucht.

**Nachgerechnet (Begleitchat).** `run.sh` (9 s): alle sechs Dateien gleich. Die drei Eingänge sind byte-gleich mit dem Register des Vorberichts.

**Einordnung.** Mit den Klassen 11 bis 14 sind Fables Klassen ohne starre Fünferfarbe vollständig erledigt, wenn sich die vier Dot-Berichte halten. Für die Gegenlesung gilt:
- Sie muss vor allem §1 prüfen, den Koeffizientenvergleich der binären Labeltupel über F = F₂(z).
- Ebenso §3.1, die Ausrichtung der Ω-Endpunkte an U.
- Außerdem die Exaktheit der Rangformel (5), die als Vorfilter dient.

Die Werkzeuge aus §§1 und 3–5 gehen in die Bestandsaufnahme der Werkzeuge ein. Folgeauftrag an Dot: seine Schlüsselzählung auf Fables Klassen 1 bis 10 (`auftrag-chatgpt-13-3-schluesselzaehlung-fuenferklassen.md`). Dort haben mehrere Klassen zwei Farben mit t = 2.

## Dot, Upload: `chatgpt-13-3-schluesselzaehlung-fuenferklassen.md` (22.12.2026)

Antwort auf `auftrag-chatgpt-13-3-schluesselzaehlung-fuenferklassen.md`. Bericht und Prüfer liegen unter `chatgpt-13-3-schluesselzaehlung-fuenferklassen/`, der Lauf in `begleitchat-lauf-13-3-schluesselzaehlung-fuenferklassen.txt`.

**Ergebnis (übernommen). Fables Klassen 1 bis 10 sind leer.** Zusammen mit Klasse 14 und den Klassen 11 bis 13 ist damit das Register von π′ = 4 leer. Im Einzelnen:
- §1: Der lokale DP ist um eine zusätzliche reine Relation erweitert, d = β − w ∈ {0, 1}, mit einem Tensortest an jedem Ausgabezustand.
- §2: Die Klassen 2, 4, 5 und 8 fallen an der Schlüsselkapazität. Die Klassen 1, 3 und 6 fallen am erweiterten DP zusammen mit den Querkanälen. Bei Klasse 1 ist dafür die dritte Rechtsrelation nötig.
- §§3–6: Von den Klassen 7, 9 und 10 bleiben 148 Modelle, alle mit σ(e_i) = (P_i∧U) ⊗ γ.
  - Klasse 7 hat β_max = 9 und bekommt einen eigenen Schluss auf σ ≠ 0 über Lemma S.
  - Neu ist das **Auswertungsträger-Lemma**: Eine Spannrechnung über alle lokal möglichen Rollen findet v₁ und v₂ ohne gemeinsame Paketwerte.
  - Die Abhängigkeitsalternative fällt an Rang 2 (0 oder 1 in allen 444 Fällen).
  - Für die unabhängige Alternative ist der Elf-Spalten-Test am Punkt U gelockert. Kein Fall erreicht 33, das Maximum ist 32.
- Opus' Bedingungen N1 bis N6 (Klassen 1 und 2, d = 2) werden dabei nicht gebraucht.

**Nachgerechnet (Begleitchat).** `run.sh` (52 s): alle elf Dateien gleich. Der Eingang ist byte-gleich mit dem Register aus K13.

**Einordnung.** Damit ist π′ = 4 bis auf die Gegenlesung erledigt. Die Kette K14 → E13 → K13 → F5 ist ganz von Dot und nicht gegengelesen. Ihr Abschluss ist das Ende eines Abschnitts. Die gebündelte Gegenlesung geht deshalb jetzt hinaus, in zwei parallelen Teilen, jeweils mit eigener, unabhängiger Nachrechnung:
- `auftrag-gegenlesung-13-3-pi-vier-zaehlung.md`: lokale Modelle, Kapazität, Querkanäle;
- `auftrag-gegenlesung-13-3-pi-vier-struktur.md`: Keil, Farbhüllen, Auswertungsträger, Elf-Spalten-Normalform.

Folgeauftrag an Dot: π′ = 3, Nebentupel (0,1,1) und (1,1,1) (`auftrag-chatgpt-13-3-pi-drei-nebentupel.md`). Den Zweig (0,0,1) bearbeitet Opus.

## Opus, Pull Request 1921: `opus-13-3-gleichheitsfaelle.md` (22.12.2026)

Antwort auf `auftrag-opus-13-3-gleichheitsfaelle.md` (S2). Programme unter `opus-13-3-gleichheitsfaelle/`, gescheiterte SAT-Läufe in `versuche/V-O133-gleichheitsfaelle-sat.md`, Stichprobe in `begleitchat-lauf-13-3-gleichheitsfaelle.txt`.

**Ergebnis (übernommen).** Für die Klassen 8 bis 10 mit ŵ = 8 gelten (G1) bis (G5). Unter einer vermuteten Normalform (NF) gilt:
- w = 8 ist leer (von Hand).
- w = 7 ist leer, nachgerechnet mit zwei unabhängigen Implementierungen.
- w = 6 bleibt offen.

Klasse 3 ist nicht erreicht.

**Nachgerechnet (Begleitchat, Stichprobe).** Der Teil w = 7 in C und in Python stimmt, 0 Überlebende.

**Einordnung.** Dots F5 überholt diesen Bericht für die Klassen 3 und 8 bis 10, wenn die Kette trägt. Er bleibt wertvoll als unabhängige Teilbestätigung (w = 7, w = 8). Er wird nicht weiterverfolgt, solange die Gegenlesung läuft.

## Opus, Pull Request 1924: `gegenlesung-13-3-pi-vier-zaehlung.md` (22.12.2026)

Antwort auf `auftrag-gegenlesung-13-3-pi-vier-zaehlung.md`. Opus hat eigene Programme geschrieben und Dots Code weder benutzt noch gelesen. Programme liegen unter `gegenlesung-13-3-pi-vier-zaehlung/`, der Lauf in `begleitchat-lauf-gegenlesung-13-3-pi-vier-zaehlung.txt`.

**Urteil (übernommen).** Alle fünf Prüfpunkte tragen, **keine Lücke**.
- **P1:** Ein Endzustand des DP muss mit höchstens w Stellen erreichbar sein, nicht mit β. Gemessen sind Tiefen bis 4 bei w ≥ 7, das trägt.
- **P2:** Die Klassen 1 und 3 hängen an der Kanalschranke aus PV §3 (gegengelesen), und zwar je Kanal einzeln. Der Klassenquotient allein ließe dort je 76 Modelle stehen.
- **Modellzahlen:** Alle stimmen mit eigenem Code überein (F5 §2, E13 §§2–3, K14 §3). Dazu kommen 550 Vergleiche über alle sechs Farbreihenfolgen und die Registerzuordnung in allen vier Registern.
- **Robust:** Der Ausschluss hält auch ohne Kapazität (nur acht verschiedene Schlüssel) und ohne t = 0 als Eingang.
- **Ergebnis:** Allein durch den Zählteil fallen die Klassen 1 bis 6, 8, 11, 12 und **14**. Klasse 14 braucht also den Normalenschluss aus K14 §§4–5 gar nicht. Den Strukturteil brauchen noch die Klassen 7, 9, 10 (4 + 4 + 256 Modelle) und der Rest von 13 (52 Modelle, Muster (2,1,0)).

**Teil 2 (vermutet).**
- V1: Der Normalenpunkt wird nur noch für die Reste von 9, 10 und 13 gebraucht.
- V2: Die Reste von 9 und 10 liegen im Gleichheitsfall von Satz 4. Fables Slot-Normalform könnte sie ohne Auswertungsträger leeren.
- V3: Zeilenweise gilt C ≥ 16 − κ₀. Damit fallen schon im Zählteil 244 von 283 Signaturen der Klasse 7, 349 von 412 der Klasse 9 und 168 von 362 der Klasse 13.

**Nachgerechnet (Begleitchat).** `run.sh` (38 s): alle acht Ausgaben gleich.

**Einordnung.** Der Zählteil der Kette trägt. In `stand.yml` ist K14 jetzt als gegengelesen geführt. Die Klassen 7, 9, 10 und 13 warten auf die Gegenlesung des Strukturteils. V2 ist eine mögliche zweite, unabhängige Route für 9 und 10. Ob sie gebraucht wird, entscheidet die Strukturgegenlesung.

## Opus, Pull Request 1926: `gegenlesung-13-3-pi-vier-struktur.md` (22.12.2026)

Antwort auf `auftrag-gegenlesung-13-3-pi-vier-struktur.md`. Opus hat eigene Programme geschrieben und Dots Code weder benutzt noch gelesen. Programme liegen unter `gegenlesung-13-3-pi-vier-struktur/`, der Lauf in `begleitchat-lauf-gegenlesung-13-3-pi-vier-struktur.txt`.

**Urteil (übernommen).** **Keine Lücke.** Die Prüfpunkte 1–4, 6 und 7 tragen, 5 und 8 tragen mit Präzisierung.
- **P1:** Die Linearkombination im Trägerlemma gilt für jede wirkliche Basis. Bei d = 1 ist das feste k nötig; die Vergröberung „k je Rolle“ würde in 24 von 28 Systemen scheitern.
- **P2:** „Produktspann mindestens sechs“ folgt aus R(⟨3,2,1⟩) = 6. Ohne diesen Schritt blieben 480 Belegungen.
- **P3:** K13 §5 braucht von E13 §4 nur die Labelunabhängigkeit. Ohne sie bliebe je Modell eine Achtermenge.
- Alle Zahlen hat Opus mit eigenem Code wiedergefunden, auch beide Histogramme der 18-Bit-Normalform. Eine zweite, getrennt geschriebene Python-Fassung prüft jede 101. Form.
- **Wo die Last liegt:**
  - In F5 trägt die Untergrenze 21 aus der Direktheit. Ohne sie erreicht der gelockerte U-Test bei 80 640 Formen den Rang 33.
  - Der strenge Test von K13 bleibt dagegen bei jeder Form unter 32.
- **Ergebnis:** Unter Annahme des Zählteils fallen die Klassen 7, 9, 10, 13 und 14.

**Zusammen mit `gegenlesung-13-3-pi-vier-zaehlung.md`** (#1924) ist damit die ganze Kette K14 → E13 → K13 → F5 gegengelesen. **Das Register von π′ = 4 ist leer.** In `stand.yml` sind die vier Ergebnisse als gegengelesen geführt. Den Status setzt Justus.

**Teil 2 (vermutet), wichtig für π′ = 3:**
- Der gelockerte U-Test trägt nur, wenn der Bildrang mindestens 21 ist. Bei einem Paket allein gäbe die Direktheit nur 19.
- Bei einem Paket ist U nur bis auf U ↦ U + P festgelegt.
- Bei u = 1 ist k_H = 12 nicht von selbst gesichert.
- Der Einerquotient wird bei einem Paket enger.

## Dot, Upload: `chatgpt-13-3-pi-drei-nebentupel.md` (22.12.2026)

Antwort auf `auftrag-chatgpt-13-3-pi-drei-nebentupel.md`. Dot erreichte die Auftragsdatei noch nicht (HTTP 404), weil der Pull Request 1923 zu der Zeit nicht gemergt war. Er arbeitete nach dem Text im Chat, der mit der Datei übereinstimmt. Bericht und Prüfer liegen unter `chatgpt-13-3-pi-drei-nebentupel/`, der Lauf in `begleitchat-lauf-13-3-pi-drei-nebentupel.txt`.

**Ergebnis (übernommen).**
- **§1, Klassenraum für ein Paket mit Zusatzgenerator:** Die Klassen werden durch das Bit b und n₀, n₁, n₂ modulo E₀ beschrieben, mit dim E₀ = 23.
- **§2, Farbspann:** Es gilt 3ŵ − β ≥ 16. In der fehlenden Y-Farbe gilt nur ≥ 15.
- **§4.1, neuer Satz:** Bei vollständiger farbweiser Ausrichtung kann der Auswertungsrang nicht genau 3n − 1 sein. Das gilt allgemein, unabhängig von m und π′. Daraus folgen k_H = 12 und Kerngerade K auch bei u = 1, außerdem Rang neun der drei Konstanten.
- **§5, ausgerichteter Binärzweig:** Er fällt in beiden Nebentupeln. Die Fano-Relationen werden gemeinsam gehalten. Der gesättigte Viererschnitt S ergibt dim E′ ≤ 24 < 27.
- **§§6–7:** Von u = 0 fallen 100 der 140 Modelle über Auswertungsträger und Stift. Dabei gilt die Direktheit ΣD_c mit Rang 27, weil ein Paket und ein Zusatz-Y zusammen Σd_c = 5 ergeben.
- **§8:** Die Fünferbild-Prüfung lässt 24 der restlichen 40 Modelle stehen.
- **Rest:**
  - (0,1,1), also u = 0: 66 Zeilen, 149 Signaturen;
  - (1,1,1), also u = 1: 5 Zeilen, 8 Signaturen, alle mit κ₀ = 9.

**Nachgerechnet (Begleitchat).** Der Eingang stimmt mit dem Register `chatgpt-13-3-pi-drei/refs/rest.jsonl` überein, eingeschränkt auf die beiden Tupel (111 Zeilen). Das Ergebnis des Laufs steht in der Lauf-Datei.

**Einordnung.**
- Der Satz §4.1 ist ein neues allgemeines Werkzeug und gehört ins Werkzeugblatt.
- Dots Direktheit mit Rang 27 widerspricht Opus' Bedenken aus #1926, Teil 2 nicht. Opus rechnete mit einem Paket ohne Zusatzgenerator (Σ = 25). Dot hat bei u = 0 zusätzlich das einzelne Y. Bei der späteren Gegenlesung von π′ = 3 ist trotzdem Σd_c = 5 je Modell zu prüfen.
- **Folgeauftrag an Dot:** der Rest von (1,1,1) (`auftrag-chatgpt-13-3-pi-drei-eins-eins-eins.md`).
- Der Rest von (0,1,1) mit 66 Zeilen wartet, bis Opus' Zweig (0,0,1) zurück ist. Dann wird entschieden, ob Dot ihn übernimmt oder Fable einen neuen Ansatz bekommt.

## Dot, Upload: `chatgpt-13-3-pi-drei-eins-eins-eins.md` (22.12.2026)

Antwort auf `auftrag-chatgpt-13-3-pi-drei-eins-eins-eins.md`. Bericht und Prüfer liegen unter `chatgpt-13-3-pi-drei-eins-eins-eins/`, der Lauf in `begleitchat-lauf-13-3-pi-drei-eins-eins-eins.txt`.

**Ergebnis (übernommen). Das Nebentupel (1,1,1) bei π′ = 3 ist leer:** 5 Zeilen, 8 Signaturen, 20 Modelle.
- **Warnung (b):** Der Rang neun der drei Konstanten folgt aus dem Satz zur Kodimension eins (N3 §4.1). k_H = 12 wird dafür nicht vorausgesetzt. Es gilt 2 ≤ dim Z ≤ 4.
- **Warnung (a):** Σ dim D_c ist 27 oder 28. Für dim D^E gilt die Untergrenze L_D = 23 + Rang der beweglichen Keile, also 27 oder 28. Im Bild ergibt das Rang ≥ 21, auch bei dim Z = 2. Der gelockerte U-Test von π′ = 4 wird nicht benutzt.
- **Fünfertest:** Er koppelt den Schlüsseltest, das Inaktivenbudget (IN, IP, IC), die Farbhüllen, den vollen Kreuzspann und Norm plus b in derselben Bildform. Übrig bleiben 64 Bildformen in vier Modellen, alle mit dim Z = 4 und ker J = 0. Erst dort ist k_H = 12 erzwungen.
- **Neuer Hebel (§5):** ein Funktional f mit f(D^E) = 0 und f ≠ 0 auf ker Ψ. Dazu kommen zwei Punktträger U_c ⊗ J(v_c) ∈ B_c^E, die f töten muss. Die vollständige Normalform hat 553 Mio. Kandidaten.
  - Ohne die Punktträger bleiben 16 384 Formen.
  - Mit beiden Punktträgern bleibt keine.
  - Ein zweiter, gelockerter Lauf zieht die Punktträger vor und lässt den Farbhüllenfilter weg. Auch er endet bei 0.

**Nachgerechnet (Begleitchat).** Die Eingänge sind byte-gleich mit `chatgpt-13-3-pi-drei-nebentupel/ref/final/final-1.jsonl` und `pencilout/contract-1.jsonl`. Das Ergebnis des Laufs steht in der Lauf-Datei.

**Einordnung.** Bei π′ = 3 bleiben damit (0,1,1) mit 66 Zeilen und (0,0,1) bei Opus. Der Annullator-Hebel ist neu und rechnerisch schwer: über 500 Mio. Formen. Er gehört in die spätere Gegenlesung von π′ = 3, mit eigener Nachrechnung.

Folgeauftrag an Dot: der Rest von (0,1,1) (`auftrag-chatgpt-13-3-pi-drei-null-eins-eins.md`). Ursprünglich wollte ich die Rückkehr von Opus' Zweig (0,0,1) abwarten. Der neue Hebel passt aber unmittelbar auf die 24 Bildtypen von (0,1,1). Fable bleibt in Reserve, falls Dot dort hängen bleibt.

## Dot, Upload: `chatgpt-13-3-pi-drei-null-eins-eins.md` (22.12.2026)

Antwort auf `auftrag-chatgpt-13-3-pi-drei-null-eins-eins.md`. Bericht und Prüfer liegen unter `chatgpt-13-3-pi-drei-null-eins-eins/`, der Lauf in `begleitchat-lauf-13-3-pi-drei-null-eins-eins.txt`.

**Ergebnis (übernommen).** **63 der 66 Zeilen von (0,1,1) fallen.**
- §1: In allen 24 Modellen gilt Σ dim D_c = dim D^E = 27, die Farbhüllen sind also direkt. Das zusätzliche Y belegt die b-Klasse. Der Zielrang ist 16, nicht 17 wie bei (1,1,1).
- §2.1: Der Annullator-Hebel aus (1,1,1) entscheidet hier allein nicht. ker Ψ hat Rang 25, man bräuchte zwei Funktionale. Die Negativkontrolle `hyper_pilot` zeigt das.
- §3: der skalare Inaktivenhyperplan J_all mit genau einem äußeren Punkt U. Es bleiben 46 Zeilen. Der Neunerrand fällt.
- §4, exakte Klassenquotienten:
  - In der fehlenden Farbe erzwingt Gleichheit E/E₀ ≅ F₂b ⊕ (A⊗Ŵ₂)/B₂. Es bleiben 33 Zeilen.
  - In den beiden sichtbaren Farben gilt (A⊗W_c)/B_c, mit Punktbudgets. Es bleiben 27 Zeilen.
- §5, gemeinsamer Quotient nach den wirklichen inaktiven Rechten: Für 1 464 Aufträge werden alle Kernräume aufgezählt, zusammen mit einem simultanen Test aller drei Klassenränge und des vollen Produktspanns. 26 Quotienten bleiben, in 23 Konfigurationen. Jede ist mit einem Direktprüfer belegt.
- **Rest:** drei Zeilen, ein Symmetrietyp: κ₀ = 6, 7, 8. Hängestelle (§6.1) ist die gemeinsame Rekonstruktion der reinen Punktgruppen im gespaltenen Bild. Die Hebungsprobe `lift.py` schließt nichts aus.

**Nachgerechnet (Begleitchat).** Die vier Eingänge sind byte-gleich mit dem Paket `chatgpt-13-3-pi-drei-nebentupel/ref/`. Das Ergebnis des Laufs steht in der Lauf-Datei.

**Einordnung.** Bei π′ = 3 bleiben damit diese drei Zeilen und der Zweig (0,0,1) bei Opus. Folgeauftrag an Dot: exakte Hebung der drei Zeilen (`auftrag-chatgpt-13-3-pi-drei-null-eins-eins-hebung.md`). Die Gegenlesung von π′ = 3 kommt gebündelt, wenn (0,0,1) und die Hebung zurück sind.

## Dot, Upload: `chatgpt-13-3-pi-drei-null-eins-eins-hebung.md` (22.12.2026)

Antwort auf `auftrag-chatgpt-13-3-pi-drei-null-eins-eins-hebung.md`. Bericht und Prüfer liegen unter `chatgpt-13-3-pi-drei-null-eins-eins-hebung/`, der Lauf in `begleitchat-lauf-13-3-pi-drei-null-eins-eins-hebung.txt`.

**Ergebnis (übernommen). Die drei letzten Zeilen fallen, damit ist (0,1,1) leer.**
- **(H1):** Der Relationsraum der inaktiven Ω ist genau K₀ × 0 ⊕ 0 × K₁ ⊕ diag K₂. Die Dimensionen sind in allen drei Zeilen scharf.
- **κ₀ = 6 und 7:** Es gibt Koordinatenfunktionale f_i nach (H4). Die Träger v und w lassen sich in keiner der 23 Abbildungen darstellen.
- **κ₀ = 8:**
  - Mit (H7) bleiben 49 · 2¹⁶ Multiplikatorfälle.
  - Im Bild d = 3 scheitert schon die bewegliche Parität. Im Bild d = 4 bleiben je Konfiguration 1 216 Fälle.
  - In jedem dieser Fälle sitzen beide Träger auf einer einzigen linken Matrix. Daraus folgt dim(V ∩ (A ⊗ M)³) ≥ 8.
  - Lemma S erlaubt mit R_F₂(⟨3,2,9⟩) ≥ 45 höchstens 7, das ist der Widerspruch. Die 45 stehen in Lean unter `paket-k5-k7`, nicht nach Abschnitt 5 geprüft. Mit B-045 gilt 45 über jedem Körper.

**Nachgerechnet (Begleitchat).** `run.sh` (4 s): alle Referenzdateien gleich, die Literalkontrolle ebenso. Die Eingänge sind byte-gleich mit dem Vorbericht.

**Einordnung.**
- Bei π′ = 3 ist damit nur noch (0,0,1) offen, bei Opus.
- Der Schluss braucht nur die 45 bei Breite neun, nicht die 55. Dazu passt Folgeauftrag `auftrag-chatgpt-13-3-ohne-fuenfundfuenfzig.md`: Wo braucht die 13.3-Kette noch 50, 55 oder 60, und lassen sich diese Stellen ersetzen? Gelingt das, hinge m = 13 über F₂ nicht mehr an E₁₁ (11,21).

## Dot, Upload: `chatgpt-13-3-ohne-fuenfundfuenfzig.md` (22.12.2026)

Antwort auf `auftrag-chatgpt-13-3-ohne-fuenfundfuenfzig.md`. Bericht und Prüfer liegen unter `chatgpt-13-3-ohne-fuenfundfuenfzig/`, der Lauf in `begleitchat-lauf-13-3-ohne-fuenfundfuenfzig.txt`.

**Ergebnis (übernommen). Atlas aller Stellen, an denen die 13.3-Kette 45, 50, 55 oder 60 benutzt (§6).**
- **Ersetzt:**
  - PV §4: Ein 53er widerspricht der 54. Ein 54er hat höchstens 13 Ω, das widerspricht A₁₁ bzw. der frühen E₁₁-Reduktion auf mindestens 14 Ω. Der letzte E₁₁-Datensatz (11,21) wird nicht gebraucht.
  - E13 §5, K13, F5: Hier reicht die Rang-21-Obstruktion.
  - P1 §6 und P2R §5: Ein zusätzlicher nichtreiner Pfad widerspricht schon f₂ ≤ 4.
  - Nullendpunkte in PR und ST: Aggregatlemma §2.3.
- **Neu:**
  - Summenrang-Satz S24 (§2.1): Im binär ausgerichteten Zweig gilt Rang F = 24. Daraus folgen f₁ ≤ 1 und f₂ ≤ 3 ohne 55 und 60.
  - Der reine 60er-Quotient in P3 §4.1 folgt ohne die 60 (§2.2).
- **Korrektur an A28 der Bestandsaufnahme:** In P3 §5 ist Kerndimension elf gemeint, nicht Restbreite elf. Dort gehen nur die Ränge 15, 11 und 6 ein.
- **Nicht ersetzt:** die allgemeine Punktdirektheit über f₁ ≤ 1 aus der 60. Sie steht am Anfang der Kette (SK §2.2, FA §6.2, P1 §5, P2R §2) und kommt vor der binären Ausrichtung. Ein lineares Gegenmodell zeigt, dass die bloße Direktheit der Farbhüllen sie nicht liefert (§4). Damit hängt m = 13 weiter transitiv über C₁₂ an E₁₁.

**Nachgerechnet (Begleitchat).** `run.sh` (14 s): alle drei Ausgaben gleich. Die mitgegebenen Eingangsprogramme sind die Repo-Fassungen; sie unterscheiden sich nur durch einen Zeilenumbruch am Dateiende.

**Einordnung.** Damit ist der Rest auf eine einzige Strukturfrage geschrumpft. Zwei Wege führen weiter, und sie ergänzen sich:
- Dot leitet die Punktdirektheit ohne die 60 her (`auftrag-chatgpt-13-3-punktdirektheit.md`).
- Opus bringt E₁₁ (11,21) in Lean (`opus-lean-e11-elf`), dann trägt die 55 und mit C₁₂ die 60.

## Dot, Upload: `chatgpt-13-3-punktdirektheit.md` (22.12.2026)

Das ist die Antwort auf `auftrag-chatgpt-13-3-punktdirektheit.md`. Dot hat nichts gerechnet und kein ZIP mitgeliefert. Den Abgleich der zitierten Programmzeilen enthält `begleitchat-lauf-13-3-punktdirektheit.txt`.

**Ergebnis (übernommen):**
- **Satz P, H-Vererbung.**
  - Ist f(U) ≥ 2 für eine binäre rechte Linie U, so verschwindet jede generische H-Abbildung auf U.
  - Der Produktspann-Quotient nach U hat dann denselben H-Raum, mit n′ = n und k_H′ = k_H.
  - Der Beweis ist kurz: P∧T(r) = Q∧T(r) = 0 mit P, Q unabhängig.
- **Länge und Profil des Quotienten.**
  - Lemma S mit 59 ergibt f(U) = 2. Der Quotient ist ein echter binärer 59er.
  - Mit n′ = 4 lassen DIM und 2g ≤ d+e nur B₁₂ oder C₁₂ zu.
  - B₁₂ fällt mit Lemma F (dim H′P₂ = 24 > 23).
  - A₁₂ tritt auf diesem Weg gar nicht auf.
- **Abhängigkeit der C₁₂-Fallbeweise (Nr. 1–8).** Dot führt sie auf ihre Rang-Eingänge zurück:
  - B4 bei j = 1 wird durch die Punktsumme 18 ersetzt, die Opus schon gerechnet hat;
  - die guten Pfade brauchen nur den Rang 11 der Breite zwei;
  - der Labeltest braucht nur die 45;
  - der „E₁₁-Hebel“ geht nur als Methode ein, nicht als Nichtexistenz von E₁₁.
- **Folgerung:** f(U) ≤ 1 gilt ohne die 55 und die 60, bedingt auf die C₁₂-Fallbeweise. Die beiden Grad-eins-Lifts von Nr. 2 (`lift.cpp`, `tl_fast.cpp`) bleiben als Rechenbelege nötig.

**Abgeglichen (Begleitchat):**
- Alle zitierten Filterzeilen (j1-Lauf Z. 141, gemeinsamer Lift, Atomreste, Nr. 1-Rest, singuläre Projektion) stehen so auf `main`.
- Die Grad-0/1-Tabelle ist gleich `opus-c12-j1-lauf.md`.

**Einordnung.** Mit dem Atlas zusammen wäre die 13.3-Kette frei von der 55 und der 60, und m = 13 hinge nicht mehr an E₁₁ (11,21). Das ist zugleich die stärkste und die heikelste Behauptung dieses Strangs. Die Gegenlesung `auftrag-opus-gegenlesung-ohne-fuenfundfuenfzig-und-sechzig.md` bündelt Atlas und Punktdirektheit.

Vorbehalte, die die Gegenlesung beantworten muss:
- C₁₂ trägt jetzt die ganze Last. Seine Front 9 (`lift.cpp`, `tl_fast.cpp`) ist nicht neu gebaut.
- Die Aussage „C₁₂ braucht die Nichtexistenz von E₁₁ nicht“ widerspricht der bisherigen Darstellung in `lage-n2m.md` §3.

Das Lagebild bleibt unverändert, bis die Gegenlesung zurück ist.

## Opus, #1939: `opus-13-3-pi-drei-quotient.md` (22.12.2026)

**Ergebnis (übernommen):** Der Zweig π′ = 3, (0,0,1) fällt über eine Farbbilanz.
- Lemma K gibt je Farbe E = E₀ + A⊗Ŵ_c + ein Vektor je unsichtbarem Einzel-Y. Daraus folgen β₀ ≥ 5 und β₁, β₂ ≥ 8.
- In der Kollisionsfarbe mit α ≠ 0 gilt dim D_c ≥ 11 (erschöpfend), also β_c ≥ 10.
- Zusammen 23 > β = 22.
- Der vom Auftrag vorgeschlagene 60er-Quotient wird nicht gebraucht; Lemma S ist dort nicht eng.
- Nebenbefund: Das Minimum in GK §5 ist 11, nicht 12. Das ändert nichts.

**Nachgerechnet (Begleitchat):** `run.sh` mit `verfahren/` aus dem Repo, drei von drei Ausgaben gleich, 166 s.

**Einordnung:** Damit sind alle drei Nebentupel bei π′ = 3 leer: (1,1,1) und (0,1,1) nach Dot, (0,0,1) nach Opus. Opus nimmt f₁ ≤ 1 noch über die 60. Nach der Punktdirektheit und ihrer Gegenlesung (#1942) gilt f₁ ≤ 1 auch ohne die 60.

## Opus, #1942: Gegenlesung „13.3 ohne die 55 und die 60“ (22.12.2026)

**Urteil (übernommen):** trägt mit Vorbehalten.
- Satz P, H_v^map ≅ H, die Vererbung in beide Richtungen, der 59er-Quotient, nur C₁₂ (B₁₂ fällt mit 24 > 23), S24 und die Punktsumme 18 tragen.
- Präzisierungen:
  - Die 59 Stellen des Quotienten sind eine Teilmenge der ursprünglichen 64 mit projizierter Rechter; deshalb bleiben die linken Faktoren binär.
  - PV §4 stützt sich auf Astra §6, erster Absatz. Das ist Prosa und nicht gegengelesen.
  - Der 60er-Quotient in P3 §4.1 darf in späteren Schritten nicht als optimales Verfahren behandelt werden.
- Korrektur: Die Eingangsliste muss R(⟨3,2,1⟩) = 6 und R(⟨3,2,2⟩) = 11 ausdrücklich führen.
- Die C₁₂-Fallbeweise sind auf ihre Abhängigkeit geprüft, nicht auf ihre Richtigkeit.

Teil 2 (vermutet):
- Kürzerer Weg über k_H: Bei f(⟨r⟩) ≥ 2 liegt r im gemeinsamen H-Kern. Aus k_H = 13 folgte f₁ ≤ 1 ohne C₁₂.
- Satz P für Ebenen.
- Astra §6 gegenlesen und Satz P an echten Hopcroft–Kerr-Verfahren nachrechnen.

**Nachgerechnet (Begleitchat):** `atlas-nachlauf.sh` und `j1-nachlauf.sh` laufen gleich; `ausgabe-j1-voll.txt` ist reproduziert.

**Zum Vorbehalt der Rang 11:** Die Fundstelle fehlt nicht. Es gibt `stand.yml` r-223 (⟨2,2,3⟩ = 11 über jedem Körper, Marke Literatur: Alekseyev, Shitov über Yang §2) und `lit/WACHE.md` Z. 169. Der Eingang ist Literatur, nicht im Projekt geprüft.

**Lage im Zweig g = 0, θ ≥ 1 des Profils 13.3 (Begleitchat, vermutet):**
- Nach `stand.yml` liegt π′ zwischen 1 und 5.
- π′ = 1, 2, 4 und 5 sind leer, π′ = 4 gegengelesen.
- π′ = 3 ist jetzt in allen drei Nebentupeln leer.
- Damit wäre der einzige offene Zweig von 13.3 leer, und R_F₂(⟨3,2,13⟩) = 65 wäre hergeleitet, als Prosa mit Programmen.

Vorher muss Folgendes gegengelesen sein:
- Dots π′ = 3 mit Astra §6: `auftrag-opus-gegenlesung-13-3-pi-drei.md`;
- Opus' (0,0,1): `auftrag-chatgpt-gegenlesung-13-3-pi-drei-null-null-eins.md`.

Weiterhin nicht neu gebaut sind die C₁₂-Programme `lift.cpp` und `tl_fast.cpp` (Front 9).

`r-3213` und das Lagebild bleiben bis dahin unverändert.

## Dot, Upload: `chatgpt-gegenlesung-13-3-pi-drei-null-null-eins.md` (22.12.2026)

Gegenlesung von Opus' Ausschluss π′ = 3, (0,0,1). Das ZIP liegt unter `chatgpt-gegenlesung-13-3-pi-drei-null-null-eins/`, der Lauf in `begleitchat-lauf-gegenlesung-13-3-pi-drei-null-null-eins.txt`.

**Urteil (übernommen):** trägt, ohne ergebnisändernde Lücke.
- Anschluss, Lemma K, β₀ ≥ 5 und β₁, β₂ ≥ 8, Normalenpreis 11 und die Bilanz 23 > 22 tragen.
- Präzisierungen:
  - K1: Unsichtbare Zusatzvektoren werden je Farbe höchstens einmal gebraucht; die Korrektur gilt für N(Y₀).
  - K2: α kann von der Darstellung abhängen. Geprüft wird, dass nicht beide Kollisionsfarben eine Darstellung mit α = 0 haben.
- Der Normalenpreis 11 ist zusätzlich von Hand hergeleitet (9 ≤ 2 dim Ũ). Dots eigener Prüfer reproduziert das Minimum und genau 192 864 Minimaltupel, mit einem anderen Verfahren als Opus.
- **K3 (neu, hergeleitet):** Die einzige Stelle, an der f₁ ≤ 1 eingeht, lässt sich durch die 59 (B-040) ersetzen. Bei α = 0 in beiden Farben verlieren D₁ und D₂ im Linienschnitt nach ⟨k⟩ je zwei Dimensionen. Daraus folgt ein binärer 58er-Quotient, Widerspruch zu 59. Dieser Zweig braucht damit weder die 60 noch die Punktdirektheit noch C₁₂.

**Nachgerechnet (Begleitchat):** Die elf Originaldateien im ZIP sind mit `main` byte-gleich. Das Ergebnis von `run.sh` steht in der Lauf-Datei.

**Einordnung:** Damit ist (0,0,1) gegengelesen. K3 ist neu und selbst nicht gegengelesen. Er entlastet diesen Zweig, ändert aber nichts an der Lage der übrigen Kette, die über PD und C₁₂ läuft. Offen bleibt die Gegenlesung von Dots π′ = 3 (Nebentupel, (1,1,1), (0,1,1)) und Astra §6. Den Auftrag dazu hat Opus.

## Opus, #1947: Gegenlesung von Dots π′ = 3 und Astra §6 (22.12.2026)

**Urteil (übernommen):** trägt unter den übernommenen Eingängen.
- Ohne Korrektur.
- Drei Präzisierungen:
  - P1: Bei `normal.py` und k = 2 ist nur der Fall k = 1 maßgeblich, weil K eine Gerade ist.
  - P2: f₁ ≤ 1 geht in N3 genau einmal ein, an der Kerngeraden K = ker ℰ. E111, N011 und HB brauchen f₁ nicht.
  - P3: zur Hebung.
- Astra §6, erster Absatz, trägt: |Ω| ≥ 14 folgt aus Astra §§1–3 und dem Annullatorverbot in §4.
- Drei Vorbehalte:
  - V1: Die Registerregeln von D3 §§5–6 und ihre Programme sind nicht gegengelesen.
  - V2: Die Filterkaskaden von N3 sind nur nachlaufen gelassen.
  - V3: `hyper.cpp` in E111 ist nicht unabhängig nachgebaut.
- Eigener Nachbau des Eingangsregisters (111 Zeilen, 388 925 Signaturen), des Abgaberegisters (66 Zeilen) und der Hebung, ohne Abweichung.
- Teil 2 (vermutet):
  - H1 könnte in allen 78 Zeilen mit D_in = κ₀ + j gelten.
  - Atlas S24 könnte im Binärzweig PD ersetzen.
  - Für (0,1,1) könnte ein Paar von Annullator-Funktionalen alles in einem Lauf erledigen.

**Nachgerechnet (Begleitchat):** `run.sh` mit beiden Nachbauten, Ausgaben gleich.

**Lage (Begleitchat, vermutet):** Im offenen Zweig g = 0, θ ≥ 1 des Profils 13.3 sind jetzt alle π′ = 1 bis 5 leer, und jeder Teil ist von einem anderen Modell gegengelesen.
- π′ = 3: (0,0,1) durch Dot, (1,1,1) und (0,1,1) durch Opus.
- Die Kette braucht weder die 55 noch die 60 (Opus #1942, Vorbehalte dort).

Damit wäre R_F₂(⟨3,2,13⟩) = 65 hergeleitet, als Prosa mit Programmen. Was die Kette noch nicht trägt, sind die offenen Vorbehalte:
- die Registerregeln von D3 §§5–6 (V1);
- die C₁₂-Fallbeweise, darunter die zwei Lifts `lift.cpp` und `tl_fast.cpp`, die nie neu gebaut wurden;
- Lemma D und die Paarzahl aus SK §2.1, beide Prosa.

Bevor `r-3213` (F₂) oder das Lagebild etwas Neues sagen, sollten diese Stellen gegengelesen oder nachgebaut sein. Die Entscheidung trifft Justus.

## Abschlussaufträge für m = 13 über F₂ (22.12.2026)

**Korrektur zum vorigen Eintrag:** Die Paarzahl aus SK §2.1 ist schon gegengelesen (`gegenlesung-paarzahl.md`). Offen sind nur noch:
- die Registerregeln von D3 §§5–6;
- Lemma D;
- die zwei Grad-eins-Lifts von C₁₂ Nr. 2.

Aufträge:
- `auftrag-opus-gegenlesung-register-und-lemma-d.md`: Registerregeln und Lemma D.
- `erkundung/a10-a12/auftrag-opus-nachbau-c12-lifts.md`: unabhängiger Nachbau der Lifts. Er geht an Opus und nicht an Dot, weil die Programme von ChatGPT stammen.

Beide laufen unabhängig voneinander.

## Opus, #1952: Gegenlesung der Registerregeln von D3 und von Lemma D (22.12.2026)

**Urteil (übernommen):** D3 §§5–6 und Lemma D tragen ohne Korrektur (vier Präzisierungen P1–P4).
- Den Breite-eins-Ausschluss hat Opus mit einem anderen Verfahren neu gebaut: 339 Pfadräume, keiner mit Y-Dreierpaket.
- Bei π′ = 3 schließen tatsächlich diese Regeln Zeilen aus:
  - die Budgets aus SK §2.2;
  - die b = 1-Regeln aus B2;
  - die dichten Schnitte j = 10 bis 12;
  - der markierte Neuner.
- Lemma D stammt aus FA §8 (Frobenius-Dreh): u ≥ 3n − k_H. Es braucht nur Brent, binäre linke Faktoren, Charakteristik 2 und den bewegten Rahmen. Weder die 55 noch die 60, die Punktdirektheit, C₁₂ oder Lemma S gehen ein. Nachgerechnet an sechs Verfahren in je elf Rahmen.

**Nachgerechnet (Begleitchat):** Opus' drei Skripte laufen gleich (60 s).

**Lage:** Von den Vorbehalten zu m = 13 über F₂ bleibt nur der Nachbau der zwei C₁₂-Lifts (`opus-nachbau-c12-lifts`).

## Lean E₁₁, #1940 (direkt gemergt, 22.12.2026)

Opus `opus-lean-e11-elf`: Fall (11,21) mit u = 2 teilweise in Lean. Actions grün in allen 19 Paketen.
- In Lean: formale Relationen, dim D = 5, die symmetrische Matrix, Rang zwei ausgeschlossen.
- Offen: der Rest von Rang drei und Schritt 2(b).

Für m = 13 ist E₁₁ nach #1942 nicht mehr nötig, für ⟨3,2,11⟩ selbst bleibt es der offene Fall.

## Opus, #1956: unabhängiger Nachbau der C₁₂-Lifts (22.12.2026)

**Urteil (übernommen):**
- **Fall 1 (Nr. 2, Einzelatom, Grad eins): trägt.** 27 Seeds, kein Treffer, auch in der zweiten Normierung. Normalform, 414 Produkte und Seeds sind aus der Prosa nachgerechnet.
- **Fall 2 (Nr. 2, Dreieratom, Grad eins): trägt mit Korrektur einer Nebenangabe.** 126 Seeds, kein Treffer, in beiden Normierungen. „Ausgaberang höchstens 10“ gilt nur über die Blätter der Originalsuche; gültige volle Belegungen erreichen 11. Der Abstand zu 15 bleibt.
- Der Prüfer ist aus der Prosa gebaut; den Originalcode hat Opus erst zum Vergleich gelesen. Übernommen ist nur der Projektionsschritt: Matrixraum ⟨160, 1⟩ und die Koeffizientenpaare.
- Teil 2 (vermutet):
  - Der Projektionsschritt ist der einzige rechnerische Eingang ohne Nachbau.
  - Lemma S könnte die Lifts stark verkleinern.
  - Kein Zustand kommt in die Nähe von Rang 15.

**Nachgerechnet (Begleitchat):** Stichprobenmodus (Fall 1 ganz, Fall 2 mit 21 Seeds, Kontrollen, Zeugen), alle 52 Seed-Zeilen gleich, kein Treffer. Den vollen Lauf über 126 Seeds hat Opus abgelegt; ich habe ihn nicht wiederholt.

**Lage m = 13 über F₂ (Begleitchat, vermutet):** Die drei Vorbehalte aus der Gegenlesung #1947 sind abgearbeitet:
- Registerregeln und Lemma D: #1952;
- Paarzahl: GP;
- C₁₂-Lifts: #1956.

Offen bleibt der Projektionsschritt der beiden Lifts, also `projection.cpp` und `trio.cpp` mit Astras Orbitgeneratoren. Er ist gelesen und nachgelaufen, aber nicht nachgebaut. Damit ist R_F₂(⟨3,2,13⟩) = 65 hergeleitet, als Prosa mit Programmen und ohne Lean. Ob und wie `r-3213` und das Lagebild das zeigen, entscheidet Justus.

## Opus, #1962: Gegenlesung des A₁₃-Restfalls (22.12.2026)

**Urteil (übernommen):** trägt, bedingt auf die übernommenen Eingänge (Opus §1.6, Astra §§2–3).
- Der Quotientenschluss 4 > 3 trägt.
- Der endliche Test ist vollständig und unabhängig nachgebaut.
- Weder der Restfall noch sein Anschluss brauchen die 55, die 60 oder E₁₁.

**Nachgerechnet (Begleitchat):** `run.sh` läuft durch: Dots Prüfer gibt eine zeichengleiche Ausgabe, der Nachbau läuft mit allen H.

**Formfehler:** Der Bericht verlinkt `pruefer-lauf.log`, `nachbau.log` und `nachbau-allH.log`, die im PR fehlen. `run.sh` erzeugt sie neu.

**Lage m = 13 über F₂:** Damit ist auch der A₁₃-Restfall gegengelesen. Offen bleibt nur der Projektionsschritt der C₁₂-Lifts (nur nachgelaufen). Nichts davon ist in Lean.

## Dot, Upload: Gegenlesung der Lage bei m = 14 (22.12.2026)

`erkundung/char2-allgemein/chatgpt-gegenlesung-m14-lage.md` mit ZIP. Der Lauf ist gleich (`begleitchat-lauf-gegenlesung-m14-lage.txt`).

**Urteil (übernommen):** Die zentralen Sätze und die Zahlen tragen.
- Die Profilliste ist unabhängig nachgerechnet und kurz hergeleitet: nach s = 0 gilt g = 0 und d + e ≤ 2.
- f₁ ≤ 1 in 14.7/14.8 ohne die 65, mit einem kurzen DIM-Schluss ohne Zählung.
- Satz P′ trägt über jedem Körper; die Adm-Zählung ist dual nachgebaut (21 bzw. 105 Fälle mit Adm = 1).
- f₂ ≤ 3 gilt bedingt auf den C₁₂-Ausschluss.

**Korrekturen und Präzisierungen:**
- K1: K5 (k₀ ≤ m) hat jetzt einen direkten Ergänzungsbeweis aus dem Ausschluss straffer 69er.
- K2: A1–A6 gelten nur bei π′ = 1. Bei 14.3 sind π′ = 1, 2 nicht automatisch ausgeschlossen.
- K3/K4: Die Paarzahl bei d = 2 läuft über die rahmenfreie Variante; zusätzlich gilt u ≤ d_Ω + q.
- K6: Der 13er-Abstand bei π′ = 5 war zwei, nicht eins.
- **K7:** Bei 14.3 ist ker ℰ eine Ebene, keine Gerade. Die Nichtnull-Fallabdeckung aus 13.3 ist deshalb neu zu leisten. Die Bilanzen 24 = 24 und 28 = 28 sind bedingte Proben.

**Teil 2 (vermutet):**
- Rangabschälung am gemeinsamen Fehlerkanal bei n = 5, d = 1.
- Bei 14.3 eine zusätzliche Hüllendimension im Ebenenschnitt.
- Gleichzeitig d = 1 und eine maximal inaktive Paarbasis bei 14.7/14.8.

**Einordnung:** Die Klasse {14.7, 14.8} bleibt der richtige erste Angriff. 14.3 ist schwerer als gedacht, wegen π′ = 1, 2 und der Kernebene. Der nächste Auftrag (Klasse 14.7/14.8) wartet auf Opus' Gegenlesung von typ-3000/4001, weil K5 an deren straffem Ausschluss hängt.

## Opus, #1967: Gegenlesung typ-3000/4001 bei m = 14 (23.12.2026)

`erkundung/char2-allgemein/opus-gegenlesung-typ-3000-4001.md`. Alle Programme sind nachgelaufen und gleich, auch `rahmen.py` bis Budget 18.

**Urteil (übernommen): trägt mit Korrektur.**
- 14.1, 14.2 und der Zweig θ = 0 von 14.3 fallen.
- Die Zählungen sind unabhängig nachgebaut: der markierte Einrelationentest (alle 35 Dreiermengen H) und der Kapazitätstest bis Budget 18.
- Der einzige n = 3-Filter in `mark14.py` greift bei m = 14 nie. Ohne ihn ist die Ausgabe zeichengleich, also gilt der Ausschluss auch für 14.2.
- **Korrektur, und sie wiegt mehr als ein Fehler:** S1 bei j = 2, 3 braucht nicht die 60 und die 55. Es genügen B-040 (59, 54) und der abstrakte Ausschluss straffer 59er und 54er (Astras Abstieg, [gg: Helium #1699]). Der straffe Zweig bei 14 hängt damit nicht an E₁₁, C₁₂ oder an der 55, 60 und 65.
- Vier kleine Textkorrekturen (1.7) ändern das Ergebnis nicht.

**Teil 2 (vermutet):**
1. R₂(12) = 60 hängt nicht an E₁₁. A₁₂ fällt nach der Rahmenbrücke abstrakt; C₁₂ braucht nach #1942 weder 55 noch 60. Nicht geprüft: Rahmenbrücke bei m = 12 und die C₁₂-Kette in dieser Hinsicht.
2. θ fällt unter Rechtsprojektion nicht (θ′ ≤ θ ist hergeleitet). E₁₁ wäre bei f₃ nur nötig, wenn ein kritischer 54er-Quotient θ′ ≥ 1 hat.
3. Bei m = 15 braucht S1 ebenso keine 55, 60 oder 65.

**Einordnung:** Vermutung 1 wäre ein echter Knoten. Dann hinge im F₂-Strang nur noch die 55 an E₁₁, nicht mehr die 60. Bei m = 14 bleiben 14.3 (θ ≥ 1), 14.7 und 14.8.

## Dot, Upload ohne Auftrag: zweiter Rahmen und Frobenius-Endpunkte (23.12.2026)

`erkundung/char2-allgemein/chatgpt-zweiter-rahmen-frobenius.md` mit ZIP. Der Lauf ist gleich: zehn Kontrollläufe, Rückgabecode 0.
- Frobenius-Schritt im zweiten Rahmen: Q ∩ ε⁻⁴Q = 0. Daraus folgen 2s′ ≤ m und 4i′ ≤ m. Fünfstufige Ketten gibt es nicht, vierstufige sind nicht ausgeschlossen.
- **Neuer Satz:** i′ ≤ j_Ω ≤ max(0, b_Ω − 3). Dabei ist b_Ω die Dimension der linearen Relationen der rechten Ω-Faktoren. Also folgt aus b_Ω ≤ 3, dass I′ = 0. Das erklärt I′ = 0 in den vier Sparblöcken (dort ist b_Ω = 2).
- 4i′ ≤ m − rank L_v, mit einer neuen gemischten Abbildung.
- Bedingt auf farbunabhängiges H gilt bei 14.7: k_H = 14 ⇒ I′ = 0, k_H = 13 ⇒ i′ ≤ 1. Bei 14.8 nur mit kleinem Ω-Budget.
- Offen ist Ziel B: rank(B_t : t ∈ Ω) ≥ 12 + u + d_Ω + q. Daraus würde der direkte Ausschluss vierstufiger Ketten folgen.
- Nicht gegengelesen. Die Gegenlesung wird gebündelt, sobald die Antwort zu 14.7 zurück ist.

## Dot, Auftrag chatgpt-14-7-ziel-b: Profil 14.7 (23.12.2026)

`erkundung/char2-allgemein/chatgpt-14-7-ziel-b.md` mit ZIP. Der Lauf ist gleich. Ein Ausschluss von 14.7 ist nicht erreicht; Dot hat nach drei Ansätzen nach der Abbruchregel abgebrochen.
- **Ansatz 1:** Der Frobenius-Raum der linearen H-Relationen hat bei ρ ≤ 2 keine lineare Syzygie. Damit fallen die gesättigten Hilfstupel, drei von fünf. Es bleiben k_H = 14 und d_Ω = q = 1, mit u = 1 (R1) oder u = 2 (R2).
- **Ansatz 2:**
  - Der konstante Transporterteil H₀ hat 3·dim H₀ unabhängige rechte Formen, also 3c ≤ m und c ≤ 4. Ein ganz farbunabhängiges H ist bei 14.7 damit unmöglich, und der bedingte Weg aus Dots Frobenius-Bericht §4 greift dort nicht.
  - Im Rest ist R eindeutig. Neben R P₂ gibt es genau eine zusätzliche Kubikrelation T.
  - In R1 muss der tatsächliche erste Fehler T benutzen. Den reinen R P₂-Teil schließt der lokale E₁₁-Mechanismus aus, nach Dot ohne die 55.
- **Ansatz 3:** π′ ≥ 2 in der ganzen Klasse n = 5. Die Resttafel hat die Zeilen R1a, R1b, R1c (Ω = 18) und R2 (Ω = 19). Ziel B verlangt dort rechte Ränge ≥ 15 bzw. ≥ 16; die sind nicht hergeleitet.
- **Nächster Angriff (vermutet):** R1a oder R2. Der gemeinsame Fehlerkanal modulo H₀ soll T gleichzeitig mit den beiden Defektklassen erzwingen.
- **Einordnung:** 14.7 ist deutlich enger geworden, aber nicht geschlossen. Gebündelte Gegenlesung beider Dot-Berichte an Opus: `auftrag-opus-gegenlesung-frobenius-ziel-b.md`.

## Opus, #1973: Gegenlesung von Dots zweitem Rahmen und Profil 14.7 (23.12.2026)

`erkundung/char2-allgemein/opus-gegenlesung-frobenius-ziel-b.md`. Der Lauf ist gleich: beide Dot-Prüfer und `gegen.py`.
- **Urteil: Beide Berichte tragen.** Fehler in der Mathematik gibt es keine. Die fünf Korrekturen betreffen Belegart und Verweise.
- F §4 ist für die ganze Klasse {14.7, 14.8} gegenstandslos, auch nicht mit H₀ zu retten.
- Z §2.3 benutzt weder die 55 noch die Nichtexistenz von E₁₁.
- **Teil 2 (vermutet):**
  1. Ziel B über den konstanten Teil: rank{B_t} ≥ rank{A_t ⊗ η_t} ist hergeleitet; dass dieser Rang die Schwellen 15 und 16 erreicht, ist vermutet.
  2. In R1 bestimmt der erste Fehler die Kubikklasse T. Der nächste Ausschluss liegt eher in einer Trägertafel mit T als in Ziel B.
  3. R1a, R1b, R2 lassen sich in der Paarbasis einheitlich behandeln.

## Opus, #1974: Hängt die 60 an E₁₁? (23.12.2026)

`erkundung/a10-a12/opus-gegenlesung-m12-ohne-e11.md`. Der Nachlauf (alle sechs Teile) ist unten im LOG-Eintrag vermerkt.
- **Urteil: trägt mit Korrektur. R₂(12) = 60 hängt weder an E₁₁ noch an der 55 noch an Lemma S mit k = 11.**
  - A₁₂ fällt über die Rahmenbrücke und AS §§3–6. Fables Weg über Satz 3 wird nicht gebraucht.
  - C₁₂ braucht zwei Ersetzungen: K5e (Restbreite zwei statt eins) und K5f (Schranke 18 bei j = 1 statt der 55).
  - Gebraucht werden nur R(9) ≥ 45, R(2) = 11, R(1) = 6, B-040 und B-043.
- **Vorbehalte:**
  - V1: Ein C₁₂-Teilfall schließt mit demselben Beweismuster wie E₁₁ §§3–5. Hätte jenes einen Fehler, wäre der Teilfall neu zu prüfen.
  - V2: Der Projektionsschritt ist nur nachgelaufen.
  - V4: Die `.out`-Dateien von Nr. 1 Rest fehlen wegen `.gitignore`; das widerspricht der Lesenotiz a10-a12, Z. 850.
- **Teil 2:** Lage §3 lösen (ist im Nachtrag 23.12. geschehen); Lean-Satz „60 ≤ R, falls A₁₂ und C₁₂ fallen“ ohne `NoProfile11`; gezielte Gegenlesung des Absatzes L = 21, u = 1, ℓ₀ = 1 in Hebel §3.

## Opus, #1972: Lean, binärer Nullpunkt (23.12.2026)

`erkundung/char2-allgemein/opus-lean-e11-binaerer-punkt.md`. Der Build in Actions ist grün.
- Lokales Modell, Teilerschluss und Widerspruch beim binären Nullpunkt stehen. Die Festigkeit der Matrix N (Astra Schritt 2(b)) ist nur als Annahme `IsConstMat` eingebaut.
- Rang drei ist damit bis auf diese eine Annahme geschlossen. Astra §5 ist nicht begonnen.

## Dot, Upload: Kopplungspreis und Steigung 44/9 über F₂ (23.12.2026)

`erkundung/char2-allgemein/chatgpt-f2-kopplungspreis-44-9.md`. Der Prüfer stand im Text; ich habe ihn als `pruefer.py` herausgelöst, er ist nachgelaufen und gleich.
- **Behauptet ist über F₂: 9R ≥ 44m + 1 für jedes m, also Steigung ≥ 44/9.** Bisher stand dort 327/67 [gg].
- Der Schritt über Fable hinaus: ρ_H ≤ u_S (Frobenius-Dreh, Lemma D mit u_S statt u) zusammen mit den Lean-Sätzen u_S + ν ≤ d + q und q ≤ g + d. Fable hatte dafür ρ_H = 0 angenommen.
- Ohne Rang kleinerer Breite, ohne E₁₁, C₁₂, A₁₃.
- §§3–6 verschärfen nur endlich:
  - Syzygienfreiheit für jedes ρ_H;
  - R ≥ 5m − max(⌊2m/19⌋, ⌊(m − 2)/9⌋), um eins besser als bisher ab etwa m = 27;
  - ein einziger Rand bei m = 9k + 2.
- **Einordnung:** Das hebt die asymptotische Untergrenze über F₂ von 327/67 ≈ 4,8806 auf 44/9 ≈ 4,8889. Der Abstand zu 54/11, der oberen Schranke bei Körpern mit mindestens drei Elementen, wäre dann 2/99. Die neue Schranke gilt nur über F₂. Sie ist nicht gegengelesen. Gegenlesung an Opus vergeben (`auftrag-opus-gegenlesung-kopplungspreis.md`), zuerst §2.

## Opus, #1977: Gegenlesung der Steigung 44/9 (23.12.2026)

`erkundung/char2-allgemein/opus-gegenlesung-kopplungspreis.md`. Der Lauf ist gleich.
- **Urteil: trägt.** Unter den Eingängen gilt 9·R_{F₂}(⟨3,2,m⟩) ≥ 44m für jedes m.
- Das fehlende Glied bei Fable war eine obere Schranke für ρ_H. Sie lautet ρ_H ≤ u_S ≤ d + q ≤ g + 2d.
- Die Lean-Eingänge passen: `uS_add_nu_le` braucht nur Moves und Scaled, `qOm_le` nur Scaled.
- Der binäre Rahmen steht nicht im Hauptbaum. Er steht in `paket-lemma-f` (`binary_moving_frame`), und dieses Paket ist ungeprüft.
- Das „+1“ braucht den Null-Defekt-Satz.
- **Teil 2 (vermutet):**
  1. Lean ist auf vorhandenen Sätzen machbar. Es fehlen vier Bausteine: ℛ als Kern, die Frobenius-Abbildung nach USp, das Verschwinden auf Y und die Injektivität über `diag_injective`. Umfang etwa wie `BinaryFrameBridge.lean`, dazu die Portierung von `paket-lemma-f`.
  2. Die Aussage gilt wohl für jedes Verfahren in Charakteristik 2 mit binären α bis auf Skalare und Basiswechsel.
  3. Für eine Steigung über 44/9 genügt ein mit k wachsender Preis in den Randprofilen g = 0, d = 1, ρ_H = 1.

## Dot, Upload: freie Nahthebung bei Breite 31 (23.12.2026)

`erkundung/moonshots/3215-binaer/chatgpt-3231-nahthebung.md` mit Prüfer. Der Lauf ist gleich. Ziel war R_F₂(⟨3,2,31⟩) ≤ 153; damit fiele die binäre obere Steigung unter 79/16.
- **Graphform des Nahtproblems:** Bei festen privaten Spannen W₁ ⊕ W₂ gibt es keinen 153er. Getestet sind alle 390 optimalen 15er-Schnitte, mit frei gewählten Naht- und Ausgabewerten. Der Grund: Jeder Schnitt hat ein Kapazitätsbudget von genau 77, und die Nahtrelationen verschwinden.
- **Neuer Weg:** die privaten Spannen selbst verändern. Ein Suchpilot fand einen neuen 75er mit 78 reinen Koordinatendimensionen; das Faktorzeugnis besteht den Brent-Test. Zwei Kopien davon geben aber ebenfalls keinen 153er (Nahtdimension null, gebraucht drei).
- Der Suchpilot ist bewusst unvollständig. Nicht gegengelesen.
- Im Bericht stimmt eine Ordnerangabe nicht: Er nennt `pruefer/`, die Eingaben sind aber byte-gleich mit `naht-pruefer/`.
- **Einordnung:** Die obere Seite über F₂ bleibt bei 79/16. Der Bericht liefert einen genauen Vortest: Ein neuer privater Spann braucht mehr als 77 Koordinatendimensionen und eine nichtverschwindende Nahtrelation.

## Dot, Upload: R_F₂(⟨3,2,19⟩) = 94 über den Kopplungspreis (23.12.2026)

`erkundung/char2-allgemein/chatgpt-m19-f2-kopplungspreis-abschluss.md` mit Prüfer. Der Lauf ist gleich (3 s).
- **§1:** Mit d > 0 ⇒ m ≥ 9k + 2 fällt der ganze positive Defektfall bei m = 19 auf einen Schlag, auch die 39 Hilfstupel des alten zweiten Profils. Übrig bleibt nur das straffe Profil (2, 0, 0, 0, 3, 6).
- **§§2–4:** Das straffe Profil fällt über einen neuen, vom alten Tupellauf unabhängigen Bildraumtest. Der augmentierte Rang ist höchstens 20, gebraucht werden 21.
- **Behauptet: R_F₂(⟨3,2,19⟩) = 94**, ohne exakte Ränge kleinerer Breite. Nicht gegengelesen; Auftrag `opus-gegenlesung-m19-abschluss`.
- **Einordnung:** Das wäre der erste exakte F₂-Wert jenseits von 16 und ein starker Kandidat für den F₂-Eintrag. In Lean dürfte er billiger sein als 60 oder 65: Kopplungspreis, Null-Defekt-Satz und ein endlicher Test.

## Opus, #1983: Lean-Machbarkeit des F₂-Eintrags (23.12.2026)

`erkundung/lean-machbarkeit/opus-machbarkeit-f2-eintrag.md`.
- 60 und 65 kosten in Lean eine Größenordnung mehr als 50 und 55: etwa 20–55 Sitzungen für die 60, weitere 50–120 für die 65.
- Engpass sind die Suchprogramme der Klassen II und III, also der C₁₂-Kette und des π′-Atlas von 13.3. Sie gehen nicht direkt in den Kern.
- Vorschlag in Fassungen: 44/9, 50 und 55 zuerst (9–18 Sitzungen), 60 und 65 später.
- m = 19 und Dots Architektur waren beim Schreiben noch nicht berücksichtigt.

## Opus, #1985: Gegenlesung von R_F₂(⟨3,2,19⟩) = 94 (23.12.2026)

`erkundung/char2-allgemein/opus-gegenlesung-m19-abschluss.md`. Der Lauf ist gleich (Rust-Nachbau, 41 s).
- **Urteil: trägt.** R_F₂(⟨3,2,19⟩) = 94, ohne exakte Ränge kleinerer Breite. Der Test ist in Rust nachgebaut, und auch das volle Sechsermodell ohne Bildreduktion erreicht höchstens Rang 20.
- Formaler Mangel: Dots `image.out` und `profiles.out` fehlten im Repo. Ursache war `.gitignore` (`*.out`). Das betraf auch weitere Ablagen; mit dieser Ablage sind alle 50 Referenzdateien nachgetragen.
- **Teil 2 (vermutet):**
  1. Außer 19 gibt die Kette mit der heutigen Obergrenze keine neue Breite. 79, 84 und 89 bei 16–18 folgen damit aber ohne Profiltest.
  2. Der Bildrang folgt vermutlich der Schranke 4j − 4. Ein Handbeweis davon würde den Test ersetzen.
  3. Für Lean genügt ein Zertifikat je GL₃-Bahn, das sind etwa 8 000.

## Dot, Auftrag chatgpt-f2-architektur: Beweisarchitektur (23.12.2026)

`erkundung/char2-allgemein/chatgpt-f2-architektur.md` mit ZIP. Der Lauf ist gleich.
- **Restliste:** Nach Kopplungspreis, Null-Defekt-Satz und Koszul bleiben für m = 10–15 und 19 nur 1, 2, 2, 3, 5, 5 und 1 Profile, alle mit g = 0.
- **Neu, der H-Quadrikpreis (G3):** Bei k = 1 und d + e ≤ 2 gilt ρ_H ≤ 1, und bei ρ_H = 1 ist der quadratische H-Kern R·P₁. Damit entfallen C₁₂ Nr. 6 und 7 sowie k_H = 12, 13 bei 14.8 und 15.10.
- **Neu, der partielle Quadriklift:** B₀ ist binär mit dim B₀ = h*. Das ist ein Abstieg auch bei HP₂ ≠ S.
- **Neu, das Festigkeitslemma:** Feste W_P an Punkten mit ℓ_P = 0. `IsConstMat` wäre eine Instanz davon.
- **Neu, ein kurzer A₁₀-Weg:** Bildraum mit Matroid-Farbtest; alle 324 Vollranglisten fallen.
- **Was bleibt:** C₁₂ Nr. 1–5 und 8, die π′-Kette von 13.3 sowie die Reste von 14 und 15.
- **Lean-Reihenfolge laut Dot:** zuerst Arithmetik und (G3), dann Abstieg und Festigkeit, die Fallmaschine zuletzt.
- **Einordnung:** Nicht gegengelesen; Auftrag `opus-gegenlesung-f2-architektur`. Der Weg zu den 60 wird dadurch etwas kürzer, die Größenordnung aus #1983 ändert sich aber noch nicht.

## Dot, Zwischenstand zu A₁₀–A₁₂ über jedem Körper (23.12.2026, nur im Chat)

Von Justus aus dem Dot-Chat weitergegeben, noch kein Bericht.
- Der straffe H-Raum und seine quadratischen Relationen lassen sich auch ohne Binarität über dem Grundkörper wählen.
- Bei A₁₀ erzwingt eine Knotenrechnung eine Wiederholung der H-Richtung, wenn alle Ω-Pfade reine Dreipunktträger sind.
- In jedem straffen A-Profil ist der Rang der rechten Ω-Paare höchstens m − 1, ohne S^(1) = J. Daraus folgen zwei gemeinsame Relationen.
- In den beiden tatsächlichen Pappus-64ern fallen damit alle H-erhaltenden Ω-Quotienten auf m = 10, 11 und 12.
- Das ist noch kein Ausschluss, aber eine deutliche Eingrenzung.

## Dot, Auftrag chatgpt-a-profile-allgemein: A₁₀–A₁₂ über jedem Körper (23.12.2026)

`erkundung/char2-allgemein/chatgpt-a-profile-allgemein.md` mit ZIP. Der Lauf ist gleich, die Eingaben sind byte-gleich mit den Pappus-Dateien im Repo. Kein Ausschluss; Dot hat nach drei Ansätzen nach der Abbruchregel abgebrochen.
- **Körperunabhängig:** Der straffe H-Raum und der ganze quadratische Relationsraum lassen sich über dem Grundkörper wählen. Der Abstieg funktioniert also ohne Binarität.
- **Neu:** Der rechte Ω-Paarrang ist höchstens m − 1, und es gibt mindestens zwei gemeinsame Pfadrelationen, ohne S^(1) = J. Bei primitiver Matrix gilt ein Grad-(j+2)-Preis.
- **Neu bei A₁₀ (L = 18, reine Dreipunktpfade):** Jede gemeinsame Relationsebene braucht ein lokales proportionales H-Paar. Die Teilklasse ohne ein solches Paar fällt, über jedem Körper und ohne Annahme über die Wurzelzahl.
- **Pappus-Kontrolle:** Die echten 64er über F₃ und F₄ haben genau solche lokalen Wiederholungen. Kein H-erhaltender Ω-Quotient fällt auf 10–12.
- **B₁₀:** #1418 deckt Charakteristik zwei ab und ist frei-modular, nicht binär. Für 2 ≠ 0 gibt es die ältere Fall-2-Kette. #1418 ist weiterhin nicht gegengelesen.
- **Rest:** A₁₀ mit lokalen H-Paaren (Paarklassen zusammen mit der Kompatibilitätskubik), unreine und nichtinzidente Pfade, L = 17 in Charakteristik zwei, A₁₁ und A₁₂.
- **Einordnung:** solide Teilfortschritte, aber noch kein Weg zu R(⟨3,2,10⟩) = 50 über jedem Körper. Nicht gegengelesen.

## Dot, Nachtrag: Kurzbeweis Bildrang ≤ 4j − 4 bei m = 19 (23.12.2026)

`erkundung/char2-allgemein/chatgpt-m19-bildrang-kurzbeweis.md`. Den Regressionstest aus §5 habe ich herausgelöst; er ist nachgelaufen und gleich (2, 42, 0).
- Er beweist Opus' Vermutung aus #1985, Teil 2 Punkt 2, von Hand.
- **Fano-Parität:** Jede skalare Quadrik hat an den sieben Punkten eine gerade Summe. Die Wand W₀ wird von Q_* = (X₀², X₁², X₂²) erzeugt.
- **Linienpreis:** Auf einer Geraden ist die formale Eichung genau eine Summenbedingung. Jede Nichtwandkoordinate steht auf vier Geraden zur Verfügung, jede aktive Gerade kostet eine Dimension.
- **Ohne Wand:** Gemischter Rang drei erzwingt mindestens vier aktive Geraden, über die Zwei-Linien-Identität N + N′ = P × Q(P).
- **Folge:** Der Rang ist höchstens j + 14 ≤ 20. Damit ist der endliche Test bei m = 19 ohne Aufzählung erledigt.
- **Einordnung:** Für Lean ein großer Gewinn, denn statt etwa 8 000 Bahnzertifikaten genügen vier kleine Lemmata. Der Beweis ist nicht gegengelesen. Opus wird ihn bei der Formalisierung ohnehin Schritt für Schritt prüfen.

## Fable: Randtyp und Steigung 885/181 über F₂ (#1992, 23.12.2026)

`erkundung/moonshots/claude/fable-randtyp-steigung.md`. Programme nachgelaufen (siehe `begleitchat-lauf-randtyp.txt`).
- **Satz 1:** dim K₂(H) ≤ 7D + 5u − 3μ₀ ≤ 12(g + d + q) ≤ 24(g + d). Daraus 20m ≥ 181k + g + 60e, also 181·R ≥ 885·m. Die Steigung liegt um 1/1629 über 44/9.
- **Randtyp:** g = e = 0, d = 1, ρ_H = 1 fällt für k ≥ 23. Eine neue Untergrenze gibt es erst ab m = 209.
- **Hindernis:** die Konstante β = 24. β = 6 ist die Grenze der Technik und gäbe 93/19. Am meisten verspricht, Dots (G3) zu verallgemeinern; dafür ist der Auftrag `chatgpt-quadrikpreis-allgemein` abgelegt.
- **Einordnung:** Der Gewinn ist klein. Der Kernschritt ließ sich nicht an echten Kernvektoren nachrechnen, weil kein Testverfahren eine quadratische H-Relation hat. Nicht gegengelesen; Auftrag `opus-gegenlesung-fable-randtyp`.

## Opus: Gegenlesung der F₂-Architektur (#1994, 23.12.2026)

`erkundung/char2-allgemein/opus-gegenlesung-f2-architektur.md`. Gesamturteil: trägt mit einer Präzisierung.
- Restliste, H-Quadrikpreis (G1)–(G3), partieller Quadriklift und der neue A₁₀-Weg tragen. Den A₁₀-Weg hat Opus mit anderer Eichung unabhängig nachgebaut: 324 Vollranglisten, keine besteht den Farbtest.
- **Präzisierung:** Das Festigkeitslemma ist richtig. `IsConstMat` ist aber nur im Sinn „es gibt ein binäres N“ eine Instanz. Die Lean-Empfehlung ist durch #1986 überholt.

## Dot: Kurze Endtests für E₁₁ (23.12.2026)

`erkundung/char2-allgemein/chatgpt-e11-endtests-kurz.md`, Prüfer nachgelaufen und gleich.
- **§5.1:** Die Projektion auf die drei rechten Koordinaten j, b, c braucht drei unabhängige Zielvektoren. Die zulässigen Produkte spannen nach 27 expliziten Zertifikaten (je zwei 12-Bit-Zeilen) höchstens zwei Dimensionen auf. Damit entfallen 117 Paare, der Normalentest und 48 Pfadebenen.
- **§6:** Bei X-Rang ≤ 2 sind die Momente unabhängig, außer alle Rahmen liegen auf einer festen binären Fano-Geraden (Normalenpolynom vom Grad null). Beide Flachlisten (651 und 1834) entfallen.
- **Bleibt:** die vorgelagerte Reduktion aus Astra §5 bis zur Rang-zwei-Relation, die Multiplizitätsrechnung in §6 und die Schlussrechnung aus `chatgpt-e11-f2-letzter-datensatz.md`.
- **Einordnung:** Für Lean ein klarer Gewinn, denn statt großer Listen genügen 27 kleine decide-Sätze und ein Handbeweis. Nicht gegengelesen. Nach Justus' Regel liest Opus gegen, nicht Dot. Das soll gebündelt mit dem Lean-Auftrag `opus-lean-e11-rang-eins` oder dessen Folgeauftrag geschehen.

## Opus: E₁₁ Rang eins in Lean (#1995, 23.12.2026)

`erkundung/char2-allgemein/opus-lean-e11-rang-eins.md`. Astra §5 Absätze 1–4 stehen in Lean: genau ein binärer Nullpunkt C, C ≠ p₀, und die Normalform j = X·h₁ = Y·h₂. Ohne `sorry`, nur Standardachsen, 21 Jobs grün.
- Offen sind §5.1, §6 und der Endsatz. Opus kannte Dots kurze Endtests noch nicht. Der Folgeauftrag `opus-lean-e11-endtests` nimmt sie.

## Opus: m = 19 in Lean, Teile (#1997, 23.12.2026)

`erkundung/char2-allgemein/opus-lean-m19.md`. Es stehen (NS), (K+), die Schranke (B), 44m + 2 ≤ 9R ab m = 20, das Profil (2,0,0,0,3,6) und Dots Fano-Bildrang ≤ 4j − 4. Dots Kurzbeweis hat Opus beim Nachbau ohne Fehler gefunden.
- **Abweichung:** (K+) geht in Lean ohne dΩ.
- **Offen:** die straffe Lage, also Dimensionsanschluss, β-Erweiterung von `BinaryFrame`, binärer Abstieg, Punktkerne und augmentierte Zeilen. Nach Opus sind Abstieg und Zeilen je mindestens so groß wie das ganze bisherige Paket.

## Dot: allgemeiner H-Quadrikpreis (23.12.2026)

`erkundung/char2-allgemein/chatgpt-quadrikpreis-allgemein.md`. Prüfer nachgelaufen; die Zertifikate habe ich unabhängig nachgerechnet.
- **Satz Q:** 7K ≤ 91D + 17u − 72ρ. Der Kern ist der gemeinsame Normalenkanal der Fehler E und E′. Mit einer dritten Richtung ℓ kostet der nichtnormale Teil drei statt sechs Auswertungen.
- **Steigung:** 3027/619 ≈ 4,89015 mit Fables Satz 1, ohne ihn 3819/781 ≈ 4,88988. Die erste neue Untergrenze liegt bei m = 173.
- **Einordnung:** β_eff = 96/7, nicht 6. Der Zugewinn gegenüber 885/181 ist 72/112039. Die Ecke der Relaxation (ρ = 2/3, t = 0) hängt jetzt an den Rängen von Φ, Ξ und η. Nicht gegengelesen.

## Opus: Gegenlesung von Fables Randtyp-Steigung (#1998, 23.12.2026)

`erkundung/moonshots/claude/opus-gegenlesung-fable-randtyp.md`. Gesamturteil: trägt. Prüfpunkt 4 trägt mit Korrektur.
- Satz 1, der Paarraum D₁ und 181·R ≥ 885·m tragen. Die Kette ist an 688 Rahmen nachgerechnet, mit eigener Körperarithmetik.
- **Korrektur:** Hebel 3 bringt β nahe 6 nur für c ≤ 3. Allgemein gilt m/k ≥ 9 + 3/(2c), denn der schlechteste Fall ist ρ_H = 0.
- **Decke:** 93/19 ist die Grenze der Zeilen I1 und I2 überhaupt. Die Profile mit d = 0 und 2m = 19k erfüllen alle heutigen Zeilen. Wer weiter will, braucht eine neue Zeile auch für d = 0.
- **Kernschritt:** Er ist nur hergeleitet. Kein bekanntes Verfahren hat eine quadratische H-Relation. Opus empfiehlt, ihn durch Lean zu sichern; geschätzter Umfang wie `SlopePairSpace.lean`.

## Opus: Gegenlesung des Quadrikpreises (#2002, 23.12.2026)

`erkundung/char2-allgemein/opus-gegenlesung-quadrikpreis.md`. Gesamturteil: trägt. Alle vier Prüfpunkte tragen.
- **Nebenbefund:** (Q2) allein gibt mit t ≥ 0 und ρ ≥ 0 schon 91·R ≥ 445·m (≈ 4,89011). Das ist nur 3,5·10⁻⁵ unter 3027/619 und braucht weder Fables Satz 1 noch die Elimination von t.
- **Teil 2:** Einzelne Hebel an (Q2) bringen höchstens 4,89041. Für mehr braucht man eine gemeinsame Verbesserung an der Ecke t = 0. Wer etwas absichern will, fängt in Lean mit (Q2) an.

## Opus: m = 19 straff in Lean, Teil (#2003, 23.12.2026)

`erkundung/char2-allgemein/opus-lean-m19-straff.md`. Verschlankung (a): HP₃ ⊆ SP₁ gibt im straffen Fall Gleichheit statt Widerspruch, erzwingt aber H = ⊕_P H_P⁰ (`point_kernels_tight`). (b): Die β-Erweiterung ist nötig, aber klein, und gebaut. (c): `image_rank_six` braucht den vollen Abstieg.
- Offen sind der binäre Abstieg und die augmentierten Zeilen. Opus vermutet, dass der Abstieg kleiner ausfällt, wenn er als Rang-Invarianz unter Körpererweiterung geschrieben wird.

## Opus: E₁₁-Endtests in Lean (#2004, 23.12.2026)

`erkundung/char2-allgemein/opus-lean-e11-endtests.md`. Beide Endtests stehen als abstrakte Kernsätze; Dots Tabelle stimmt für alle 162 Saaten.
- **Lücke:** `BinaryFrame` hält nur die α-Seite binär. Dots §2, Astras §5.1 und die Schlussrechnung brauchen binäre rechte Formen. `BinaryFrameAB` aus #2003 liefert genau diese Erweiterung. Der Folgeauftrag `opus-lean-e11-anschluss` soll prüfen, ob sie reicht.
- Der Zweig u ≤ 1 hängt vermutlich nicht an der β-Seite.

## Dot: Büschel der H-Räume bei 14.7 (23.12.2026)

`erkundung/char2-allgemein/chatgpt-bueschel-14-7.md`. Prüfer nachgelaufen und gleich.
- **Neu:** der rohe Relationslift (Satz B) aus dem festen Ausgabekern, der Spezialfarbensatz (§1.1) an jeder nichtbinären inneren Farbe und der Paarpreis ≤ 24 im Rang-drei-Fall.
- **Ergebnis:** R1a, R1b und R1c fallen ganz. Bei R2 fällt der Rang-zwei-Zweig über eine Spezialisierung auf F₄. Offen bleibt R2 mit Rang drei in drei Gradmustern.
- **Einordnung:** Das ist der größte Schritt bei 14.7 seit Ziel B. Nicht gegengelesen. Die Gegenlesung kommt gebündelt mit R2 an Opus.

## Dot: R2 von 14.7 (23.12.2026)

`erkundung/char2-allgemein/chatgpt-bueschel-r2.md`. Prüfer nachgelaufen und gleich.
- **Kern:** der alternierende Kern S_alt des gemeinsamen binären Koeffizientenspanns V. Weil alle Kontraktionen e_i × G im 17-dimensionalen Ausgaberaum liegen, gibt jeder zusätzliche Kernvektor Zeilenrelationen vom Rang ≤ 2, gegen den Rang drei der einzigen H-Relation.
- **h = 6:** Der Quotiententest auf einem zweidimensionalen Relationsraum ist vollständig über alle 2825 Unterräume von F₂⁶ gerechnet und schließt mit den 25 Graphpaaren alles aus.
- **h = 7:** Die erweiterte Normalendecodierung (9) lässt höchstens eine Rang-eins-Gerade zu; gebraucht würden zwei.
- **Einordnung:** 14.7 fällt damit ganz, wenn beide Büschelberichte tragen. Bei m = 14 bleiben 14.3 (θ ≥ 1) und 14.8. Nicht gegengelesen.

## Dot: 14.8 mit dem Büschelansatz (23.12.2026)

`erkundung/char2-allgemein/chatgpt-14-8-bueschel.md`. Prüfer nachgelaufen und gleich; er läuft nur mit bash.
- **Rang zwei:** Er fällt für alle 16 Hilfstupel. Statt 1774 Quotienten genügen zwei universelle Spannrechnungen über F₄: Die zulässigen Zielrichtungen bilden nur eine F₄-Gerade, gebraucht wird Dimension drei.
- **D = 2:** Der neue Syzygienpreis j(ℒ) ≤ 0, 1, 3 für dim ℒ = 2, 3, 4 gilt bei eindeutiger Relation vom Rang drei mit Kubikkern RP₂. Er erzwingt c = 5, also fallen die sechs Tupel mit D = 2.
- **β ≥ 25:** Jeder solche Spann hat einen Vertreter mit d ≤ 1 und fällt damit, sofern der Ausschluss von 14.7 trägt.
- **Offen:** zehn Rang-drei-Tupel mit D = 3, 4. Dort fehlt der eine Normalenplatz, der R2 schloss.
- Nicht gegengelesen.

## Opus: Gegenlesung der Büschelberichte zu 14.7 (#2010, 23.12.2026)

`erkundung/char2-allgemein/opus-gegenlesung-bueschel-14-7.md`. Fünf Prüfpunkte tragen, R §§1–2 trägt mit Korrektur. Gesamturteil: 14.7 fällt unter den übernommenen Eingängen.
- **Ergänzungen:** K1: K35a an fester Farbe folgt aus Lemma F, nicht aus dem Lean-Satz. K2: R §2.2 gilt im Sinn der W*-Räume, nicht kanalweise.
- Alle Zählungen hat Opus mit eigener Kodierung nachgebaut; sie stimmen.
- **Teil 2:** Relationslift und Normalendecodierung sind breitenunabhängig und könnten als allgemeines Lemma die C₁₂-Analysen verkürzen. Die Spezialfarbe ist profilgebunden und für 14.8 und C₁₂ neu zu rechnen. Der alternierende Kern ist der stärkste Kandidat für 14.8.

## Opus: E₁₁-Anschluss in Lean (#2007, 23.12.2026)

`erkundung/char2-allgemein/opus-lean-e11-anschluss.md`. Die β-Lücke war Buchführung: Mit `BinaryFrameAB` sind die rechten Pfade binär. Es stehen die Reduktion `eleven_rank_of_noE11AB` und Astra §5.1 bis `second_par`. Offen sind die Festigkeit von B (nach Opus ein bis zwei Rechenblöcke), die Koordinaten, Dot §2.1 am Algorithmus und der Zweig u ≤ 1. Für u ≤ 1 fehlt Astras §6 noch ganz.

## Opus: binärer Abstieg bei m = 19 (#2008, 23.12.2026)

`erkundung/char2-allgemein/opus-lean-m19-abstieg.md`. `binary_descent_m19` liefert sechs binäre Lösungen, deren Bilder eine Basis von H sind. Der allgemeine Satz `BinaryDescentRank` (Rang und Basis unter Körpererweiterung) ist auch für E₁₁ nutzbar. K_P ⊗ F = H_P⁰ ist offen und streicht die Wand nicht ganz. Offen sind das τ-System, die binären Punktkerne und die augmentierten Zeilen.

## Dot: 14.8 am 24-Paar-Rand (23.12.2026)

`erkundung/char2-allgemein/chatgpt-14-8-rest.md`. Prüfer nachgelaufen und gleich.
- **Ergebnis:** (2,1,1) fällt bei β = 24 in maximaler Paarbasis. Das Werkzeug ist ein gemeinsamer Normalen- und Brent-Lift: Alle Ω-Produkte müssen auf denselben Wert v_* abgestimmt sein. Dafür bräuchte man drei zusätzliche Y-Klassen, der Rand lässt aber nur zwei zu.
- **Offen:** β ≤ 23. Eine gelockerte Probe mit drei beliebigen Y-Klassen lässt alle 2477 Modelle durch. Die Hängestelle ist die gleichzeitige Auswahl der Paar- und Dreierblöcke.
- Bei β = 24 bleiben noch (2,1,2) und (2,1,3). Von den zehn Tupeln ist keines ganz geschlossen. Nicht gegengelesen.

## Dot: 14.8, Tupel (2,1,1) bei 23 und 22 Paaren (23.12.2026)

`erkundung/char2-allgemein/chatgpt-14-8-bloecke.md`. Prüfer nachgelaufen und gleich.
- Die Blockbilanz lässt nur (P, C, S) = (24,0,2), (23,1,1), (22,2,0) zu. Den ersten Fall hat R erledigt.
- **23 Paare:** Der gemeinsame Kandidatenschnitt über alle gewöhnlichen Punkte lässt keinen der 61 Schlüssel übrig.
- **22 Paare:** Eine Lage überlebt den lokalen Paarpreis. Sie fällt erst am gemeinsamen Fano-Label-Lift: Alle sieben Punkte müssen dieselbe Verschiebung in I³ tragen. Die Negativkontrolle `--control` zeigt, dass genau diese Bedingung den Ausschluss trägt.
- **Einordnung:** (2,1,1) fällt ganz, neun Tupel bleiben. Die Rechnung ist umfangreich. Gegenlesung jetzt gebündelt mit D und R.

## Opus: E₁₁ u = 2 in Lean (#2012) und m = 19 bedingt (#2013), 23.12.2026

- **#2012:** Der Fall u = 2 von E₁₁ steht in Lean (`u_two_false`). Offen sind u ≤ 1 und die Fallunterscheidung nach k_H (`hbin` in `E11Kubik`, `SyzU` für k_H = 10). Opus fragte, ob die Prosa u ≤ 1 schließt. Das tut sie: Dots letzter Datensatz beantwortet die offene Frage aus Astra §7 und ist in #1720 und #1733 gegengelesen.
- **#2013:** Der Endsatz 94 steht bedingt auf `∀ X, ¬ BinTight X`. Der Syzygienraum ist jetzt Kern einer binären Matrix, und die 21 Ω-Zeilen sind binär unabhängig. Opus vermutet, dass `BinTight` ohne Y-Daten zu schwach ist.

## Dot: 14.8, (2,1,2) und (2,1,3) (23.12.2026)

`erkundung/char2-allgemein/chatgpt-14-8-u-zwei.md`. Prüfer nachgelaufen und gleich.
- **Neu:** der feste Rohsyzygienraum K₁ mit dim K₁ ≤ j(ℒ) + j(U), auch bei Y-Fehler. Er erzwingt bei u = 2 ein lineares Büschel ohne festes ξ, bei u = 3 einen Sechserraum. Dazu kommt der Mehrreferenzlift, bei dem alle Reste im selben u-dimensionalen Ausgabekern liegen.
- **Ergebnis:** (2,1,2) fällt bei 24 + Einzel und bei 23 + Dreier, (2,1,3) im linearen und im quadratischen Zweig. Den quadratischen Zweig hat ein zweiter, unabhängig kodierter Prüfer bestätigt.
- **Rest:** sieben Tupel, (1,2,u) und (2,2,u). Nicht gegengelesen.

## Opus: Gegenlesung der ersten drei 14.8-Berichte (#2016, 23.12.2026)

`erkundung/char2-allgemein/opus-gegenlesung-14-8-teil.md`. Gesamturteil: kein mathematischer Fehler. Ergänzungen: K1 (Belegart der Spezialfarbe), K2 (dim V_Y = 26 in Bl §3.4 unvollständig begründet, die Aussage stimmt). `global --full` hat Opus über alle 61 Schlüssel nachgerechnet; die Reduktion auf Bahnvertreter ist damit überflüssig.
- **Teil 2:** Der Fano-Label-Lift lässt sich höchstens auf (2,1,·) übertragen. Für (1,2,u) und (2,2,u) braucht es neues Werkzeug. Der F₄-Spanntest ist breitenunabhängig, vielleicht auch bei 15.9 und 15.10. Der Multiplikationssatz gilt in jedem Profil mit straffem Kubikkern.

## Opus: E₁₁ bedingt auf NoE11U1 (#2017) und m = 19 binäre Hälfte (#2018), 23.12.2026

- **#2017:** 55 folgt in Lean aus `NoE11U1`. Es fehlen die vier Schritte aus Dots letztem Datensatz §§3–5. Opus vermutet, dass Dots §5 die Multiplizitätsrechnung von Astra §6 ganz ersetzt.
- **#2018:** `not_binTightY` steht basisfrei. 94 folgt, sobald die Daten jedes Algorithmus `BinTightY` erfüllen; der größte Teil davon ist `LocGen`.

## Dot: 14.8, (1,2,u) (23.12.2026)

`erkundung/char2-allgemein/chatgpt-14-8-d-eins.md`. Prüfer nachgelaufen und gleich.
- **Neu:** Ohne C_Y = S_Y gibt es lokal nur 23 reine τ-Richtungen, aber eine einzige quer liegende Y-Relation, und die trifft alle sieben Punkte (Y3). Jeder lokale Pfadraum verliert dadurch im Punktquotienten eine Dimension. Dazu kommt der volle 18er-Ausgabelift (O18), der die fehlende Normalendimension als Koordinate behält.
- **Ergebnis:** (1,2,1) und (1,2,2) fallen am gekoppelten Punktkostentest, (1,2,3) schon am Ausgabelift und im quadratischen Zweig.
- **Rest bei 14.8:** (2,2,u), u = 1 bis 4. Nicht gegengelesen.

## Opus: Endsätze 55 (#2022) und 94 (#2021) in Lean, 23.12.2026

- **#2022:** `YangBounds.E11DotSchluss.eleven_rank : 55 ≤ tensorRank (ZMod 2) 3 2 11`. Opus brauchte die Lokalisierung an P₀ nicht, die klassenweise Auswertung genügt. Der Endsatz stützt sich auf 52 Module unter `erkundung/` mit 2953 Sätzen, alle nur mit Standardachsen. Opus vermutet, dass sich die Module zeichengleich nach `lean/YangBounds/` portieren lassen.
- **#2021:** `YangBounds.Slope.Binary.rank_m19 : 94 ≤ tensorRank (ZMod 2) 3 2 19`. Alle vier Felder von `BinTightY` stehen für die Daten eines Algorithmus.
- Beides ist ungeprüft. Den Status setzt Justus.

## Opus: Gegenlesung von UZ und DE (#2023, 23.12.2026)

Beide Berichte tragen. Die Begründung in UZ §3.2 ist zu ersetzen (K1), die Aussage stimmt. (2,1,·) und (1,2,·) fallen. Bei 14.8 bleibt (2,2,·).

## Dot: 14.8, D = 4 (23.12.2026)

`erkundung/char2-allgemein/chatgpt-14-8-d-vier.md`. Prüfer nachgelaufen und gleich.
- **Neu:** der Sättigungssatz dim V_sat ≤ 8 (1784 F₄-Muster), der Nullfarbensatz und „drei lineare Syzygien in U ⇒ höchstens eine feste Normalsyzygie“.
- **Ergebnis:** (2,2,4) fällt. Bei u = 4 ist Y rein, und der letzte Siebenerraum scheitert am Punkt 7.
- **Offen:** (2,2,1), (2,2,2), (2,2,3). Nicht gegengelesen.

## Opus: Lean-Plan, 14.3 mit θ ≥ 1 und m = 15 (#2026–#2028, 23.12.2026)

- **Lean-Plan:** Die Reihenfolge in Lean ist 55 → 60 → 65 → 70 → 75. Die Pakete können trotzdem parallel entstehen, weil Ränge kleinerer Breite als Hypothesen eingehen. Mit exakten Rängen gibt Lemma S direkt f₁ ≤ 1, ohne Satz P.
  - Größter Kostenblock der 60 ist C₁₂ mit 17–30 Sitzungen.
  - Größtes Risiko der 65 ist 13.3 bei π′ = 3, wo kein Umbau der Programme bekannt ist.
- **14.3:** Bei m = 14 ist der Kern von ℰ eine Ebene statt einer Geraden. Dadurch sind billige Kollisionen in zwei oder drei Farben zugleich möglich, und die Schlupf-0-Stellen der 13.3-Kette werden offen. Büschel, Sättigung und Nullfarbensatz greifen dort nicht, weil θ = 1 rein binär ist.
- **m = 15:** Die Restliste stimmt mit der Architekturkarte überein. Jedes straffe binäre 74er-Verfahren fällt. Die 70 wird nur für f₁ bei 15.3 und bei 15.9/15.10 mit k_H = 14 gebraucht. Eine Lösung von 14.3 und 14.8 nützt also doppelt.

## Fable: Sechzehner-Satz (#2033, 24.12.2026)

- **Ergebnis:** Nicht erreicht. Die Frage lautet in Profilzahlen h* + 2g + 3(d + e) ≥ 8k.
- **Neu und für jedes binäre Verfahren:**
  - 2k gewichtete Ω-Relationen.
  - Das Flaggenlemma.
  - Im straffen Fall: h* ≥ b_Ω ≥ 2k + 2l − e_tot.
  - Eine Preisbilanz, nach der jede Relation höchstens zehn Gruppen braucht, und der „Keim“.
- **Teilsatz G:** Kein straffes punktdirektes 5m − 1 für m ≤ 13. Eingänge sind nur die Ränge bis zur Breite 9.
- **Hängestellen:**
  - Paare mit höchstens einem Keim (m = 14, 15).
  - Fehlende Punktdirektheit.
  - Nicht straffe Verfahren, bei denen fast alles fehlt.
  - Additivität für k ≥ 2.
- **Vermutung (V-h) h* ≥ 2k:** Sie würde E₁₁, C₁₂, 14.7, 14.8, 15.9 und 15.10 ersetzen, aber nicht 13.3, 14.3 und 15.3.

## Dot: A₂-Netze und Jordan-Pilot; Codex: 14.8 (24.12.2026)

- **Bestätigung über zwei Wege:** Codex und Dot finden unabhängig dieselben h = 7-Normalformen, c = 3 mit zwei linearen Richtungen und c = 4 mit einer quadratischen Geraden. Das ist eine gute Bestätigung über zwei Modellfamilien, aber keine Gegenlesung.
- **Dots Schranke:** dim K₁ ≤ 2 aus projektiver Keilfestigkeit. Bei dim K₁ ≥ 2 verträgt ein fester Skalar Brent nicht.
- **Jordan-Pilot:** Er findet keine Lücke. Er zeigt aber, dass Ausschluss-Banner Mutationen überleben und dass der NS-Test auf den bekannten Verfahren leer läuft. Künftige Prüfer sollen deshalb Gegenproben enthalten.

Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz des Begleitchats: Breite 17 (⟨3,2,17⟩), Dots Angriffsauswahl und M17a über F₂

Grundlage: `opus-m17-defekt.md` (Profile M17a, M17b, M17c bei Länge 83). Alle Berichte unten sind Uploads von Justus aus einem eigenen Dot-Chat, ohne Auftragsdatei im Repo, Lesestand jeweils `df6ce8c` oder `main`.

## Dot: `chatgpt-n2m-angriffsauswahl.md` mit Pilot unter `chatgpt-n2m-angriffsauswahl/` (20.12.2026)

**Ergebnis (übernommen).**
- Vergleich der Breiten 15, 17 und 25. Dots Wahl: Breite 17 (83–84 über jedem Körper), Angriff auf die untere Seite 83. Ein 83er gäbe mit dem 40er bei 8 auch 123 bei 25.
- Pilot oben: Der Schnitt des binären 89ers (m = 18) auf eine Spalte gibt bestenfalls 85, faserweise vollständig über 994 Repräsentanten. Keine Verkürzung des binären 84ers durch einen Austausch in einem Linksfenster bis Dimension drei.
- Vorgeschlagener nächster Schritt: M17a bei (k, L) = (15, 26) über F₂.

**Nachgerechnet (Begleitchat).** Die Eingaben sind gleich den Repo-Dateien (`catalog18.json` ist inhaltlich `katalog-export/bausteine/3x2x18-r89-gf2-binaryTerms18.json`; `cutbase.py` ist `3215-binaer/pruefer/cut.py` mit einer Leerzeile mehr). `pilot.py`, `small17.py` und `verify.py` (Brent, 85er an 10 404, Eingänge an 10 404 und 22 500 Koeffizienten) laufen, alle Ausgaben zeichengleich.

## Dot: `chatgpt-m17a-fano-kanaele.md` mit Prüfer unter `chatgpt-m17a-fano-kanaele/` (20.12.2026)

**Ergebnis (übernommen).**
- Im binären M17a bei (15, 26) gilt D_Ω = G′ mit Dimension zwei. Die geplante Abkürzung D_Ω = 0 ist damit unmöglich.
- S_Y = C_Y, beide zerfallen in die sieben Fano-Blöcke; der Fehlerträger auf Y sitzt in höchstens 2 − u Blöcken.
- Die Ω-Normalen haben in C/C_H Rang mindestens 5 + γ.
- Kein Ausschluss, kein 83er.

**Nachgerechnet (Begleitchat).** `fano.py` läuft, Ausgabe gleich `lauf.txt` (Fano-Ränge und die endliche Plausibilitätskontrolle). `profile_m17.py` ist bis auf eine Leerzeile am Dateiende gleich der Repo-Datei unter `opus-m17-defekt/` (in einer früheren Fassung dieser Notiz stand fälschlich „byte-gleich“).

## Dot: `chatgpt-m17a-normalentraeger.md` mit Prüfer unter `chatgpt-m17a-normalentraeger/` (20.12.2026)

**Ergebnis (übernommen).**
- Bei u = 2 fällt (B, a_b) = (3, 1): Die sieben Normalenklassen müssen zusammen mindestens sechs effektive Trägerdimensionen liefern, D kann unter dem Normalenquotienten nicht invariant sein.
- Von den 26 Hilfstupeln mit u = 2 bleiben 20; die 30 mit u < 2 sind nicht neu geprüft.
- Nächster enger Rest: u = 2, B = 3, R = 0, a_b = 0.

**Nachgerechnet (Begleitchat).** `normalen.py` läuft, Ausgabe gleich `lauf.txt`.

## Einordnung

Neue Front unten bei Breite 17. Dots Herleitungen stützen sich auf mehrere übernommene Prosa-Eingänge (Opus M17, Restprofile 9–11, Mischrang). Die Programme prüfen Ränge und Tupelfilter, nicht die Herleitungen. Gegenlesung erst gebündelt, wenn M17a geschlossen oder festgefahren ist.

## Dot: `chatgpt-m17a-rest.md` mit Prüfer unter `chatgpt-m17a-rest/` (20.12.2026)

Auftrag `auftrag-chatgpt-m17a-rest.md`, Lesestand `c713fda`.

**Ergebnis (übernommen).**
- Neues Lemma B + R ≤ 2 im Teilzweig u = 2, w = 0. Zwei Schritte: Die ersten Richtungsfehler haben für jede gute Richtung denselben Kern K (§2, über ein Büschel von Rang-eins-Abbildungen und L1); im gemeinsamen Kern verschwindet auch ψ (§3, über den zweiten Fehler einer gemischten Koszul-Syzygie, w = N₀x in Charakteristik 2).
- Damit fallen (B, R, a_b) = (3, 0, 0) und (2, 1, 1), je sechs Hilfstupel.
- Von den 26 Hilfstupeln mit u = 2 bleiben acht: vier mit (2, 0, 0), vier mit (2, 0, 1). Dort ist u_μ = T u_λ mit T ∈ GL(U); der neue Beweis trifft diese Gruppen nicht. Die 30 Tupel mit u < 2 sind weiter nicht behandelt.

**Nachgerechnet (Begleitchat).** `pruefer.py` läuft, Ausgabe gleich `ausgabe.txt` (Tupelfilter 26 → 20 → 8; Koordinatenidentität (4) auf 16 384 Belegungen über F₄). `profile_m17.py` ist bis auf eine Leerzeile am Dateiende gleich der Repo-Datei. Das Programm prüft Zählung und eine Termidentität, nicht die Herleitung.

**Einordnung.** Guter Fortschritt in einer Sitzung. M17a hat jetzt bei u = 2 noch acht Hilfstupel, dazu 30 mit u < 2; M17b (bedingt) und M17c bleiben offen. Gegenlesung der vier M17a-Berichte gebündelt, wenn der Zweig u = 2 zu ist oder hängt.

## Dot: `chatgpt-m17-f2-abschluss.md` mit Prüfer unter `chatgpt-m17-f2-abschluss/` (21.12.2026)

Upload ohne Auftragsdatei, Lesestand `6f1fc4d`.

**Ergebnis (übernommen, ungeprüft).**
- Lemma: Die drei Fano-Kubiken F_ij(X) = X_i X_j (X_i + X_j) verschwinden auf binären Rang-eins-Faktoren und liefern auf Ω bis auf Stellenfaktoren die Normalen. Ihre W-Multiplikate liegen in S ∩ F^Ω (W P₃ ⊂ J P₁ = S). Daraus 3s − w ≤ u_S ≤ g + 2d.
- M17a, M17b und M17c verletzen das (6 ≤ 2, 8 ≤ 2, 11 oder 12 ≤ 3) und fallen zugleich, ohne Hilfstupel. Mit B-040 und B-043 folgt R_{F₂}(⟨3,2,17⟩) = 84, bedingt auf die übernommenen Rahmen- und Profileingänge.
- Ersetzt die drei früheren M17a-Berichte und den bedingten M17b-Ausschluss. Gilt nur für binäre Faktoren, nicht für Charakteristik 2 allgemein.

**Nachgerechnet (Begleitchat).** `schlusspruefer.py` läuft, Ausgabe gleich `schlussausgabe.txt`: Identität (1) über F₄ und F₈ (512 Fälle), Opus-Tupel 124, 72 und 3351, in jeder Zelle untere Schranke größer als obere. Die Identität (1) habe ich zusätzlich von Hand an den vier Fällen geprüft. Das Programm prüft weder die Einbettung W P₃ ⊂ S noch die Normalenskalierung.

**Einordnung.** Falls das trägt, ist es ein neuer exakter Rang über F₂ und ein mögliches allgemeines Werkzeug. Das Argument ist aber auffällig kurz, und es stützt sich auf Opus' ungegengelesenen Profilfilter. Gegenlesung an Fable vergeben (`auftrag-fable-gegenlesung-m17-abschluss.md`), mit einer Gegenprobe des Lemmas an echten binären Verfahren.

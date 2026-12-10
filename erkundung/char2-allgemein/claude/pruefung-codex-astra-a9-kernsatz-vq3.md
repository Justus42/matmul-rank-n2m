Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu `codex-astra-a9-kernsatz-vq3.md`

Lesenotiz des Begleitchats, keine Prüfung nach Abschnitt 5. Gelesen: der Bericht ganz (GPT 6.2 Astra in Codex, PR #912). `search.cpp` habe ich mit `g++ -std=c++17 -O3` übersetzt und für 2, 4, 8 und 16 laufen lassen; den Code habe ich nicht gelesen. `symbolic.py` nicht ausgeführt.

## Was der Bericht liefert

**übernommen (Quelle)** —
- **System:** VQ3 als Polynomsystem über 𝔽₂, je Karte 46 + 4m Unbekannte und 339 + s Gleichungen (Beispiel: 110 Unbekannte, 354 Gleichungen). Die Karten unterscheiden sich in Blocklage und Markierungszuordnung. Mindestens ein dreifach markierter Punkt ist erzwungen.
- **Symbolisch:** Auf einer Karte mit Dreifachpunkt hat über 𝔽₂(t) schon die Vereinigung der vier Bilder A_{n_H}U_H einen nichtverschwindenden 4×4-Minor. Das schließt die offene Teilmenge dieser Karte aus, auf der der Minor nicht verschwindet. Kein globaler Ausschluss.
- **Endliche Körper:** Über GF(2) und GF(4) gibt es keine zulässige Viererauswahl. Über GF(8) erfüllt vollständig keine Konfiguration VQ2. Über GF(16) erfüllen in einer Stichprobe von einer Million 126 Konfigurationen VQ2, deren gemeinsamer Pfadrang aber 6 bis 8 beträgt statt 3.
- **Reichweite:** nur die erste Zeile der Gruppe A (VN6, leere gemeinsame Markierungsmenge) und dort nur Teilfälle. Kernsatz A ist nicht entschieden.

## Was ich nachgeprüft habe

**gerechnet (Programm)** — Die Endkörpersuche lief bei mir mit denselben Zählungen: GF(2) und GF(4) ohne zulässige Viererauswahl; GF(8) 612 / 536 988 / 450 744 / 0; GF(16) 1 000 000 / 931 142 / 126, Pfadränge 6 (8-mal), 7 (105-mal), 8 (13-mal); Laufzeit rund 21 Sekunden.

## Einordnung

**hergeleitet (Prosa)** — Der wichtigste Befund liegt vor der Liftabbildung. Schon die Bedingung, dass die vier dreidimensionalen Räume A_{n_H}U_H alle gleich im K sind, scheitert in allen gefundenen Kandidaten deutlich: Ihre Vereinigung hat Rang 6 bis 8, nicht 3. Diese Bedingung steht auch in der Wegdatei als fehlende Aussage zu VN6. Die Liftabbildung (Kernsatz A) war damit für VQ3 gar nicht der Engpass. Ein Prosaangriff sollte die Gleichheit der vier Pfadräume zum Ziel haben, nicht den Lift.

**offen** —
- Endliche Körper geben nur Hinweise. GF(16) ist eine Stichprobe einer Karte (genau ein kollineares Tripel, vier verschiedene Projektionsbilder).
- Der Nullort des Minors, andere Karten, wiederholte Projektionsbilder und Doppelpunktlagen sind offen.
- Vorschlag für den nächsten Schritt, an ChatGPT mit einem Ziel: Zeige für VN6 mit leerer Markierungsmenge, dass die vier Räume A_{n_H}U_H nicht alle gleich sein können, oder grenze die Konfigurationen ein, in denen sie es sind. Die Zahlen hier dienen als Plausibilitätsprüfung.

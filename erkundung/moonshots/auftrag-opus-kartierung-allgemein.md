Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort high): Kartierung der allgemeinen Werkzeuge über F₂

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lies `CLAUDE.md`.

## Zweck

Bei ⟨3,2,m⟩ über F₂ werden die Profile 13.3, 14.3, 14.8 und 15.x seit Tagen Zweig für Zweig geschlossen. Dabei entstehen immer wieder Werkzeuge, die nicht an einem m hängen. Justus' Leitlinie: **Bei ähnlichem Lean-Aufwand ist der allgemeinere oder elegantere Beweis zu bevorzugen.** Ein menschlicher Mathematiker soll mit den Ergebnissen etwas anfangen können, und Folgeforschung soll darauf aufbauen können.

Gesucht ist deshalb keine neue Mathematik, sondern eine Karte:
- Welche allgemeinen Sätze gibt es?
- Welcher Einzelzweig ist eine Instanz welchen Satzes?
- Wo fehlt nur ein Parameter, damit ein Satz mehrere Zweige oder mehrere m auf einmal schließt?

## Material

Alles in `erkundung/`. Die Fundstellen und Gegenlesungen stehen in `erkundung/stand.yml`.
- **Dot** (`char2-allgemein/`):
  - Sätze A und B (`chatgpt-14-3-acht.md`);
  - Satz C (`chatgpt-14-3-ueberschuss.md`);
  - die labelkorrigierte Kontraktion und der Codepreis (Mindestgewicht 7) in `chatgpt-14-3-h4.md`;
  - Satz D mit Mindestgewicht 9 und Binarität bei θ = 1 (`chatgpt-14-3-h5.md`);
  - das Ein-Normalen-Lemma (`chatgpt-m15-k0-zwei.md`).
- **Fable:**
  - Lemma P und Satz Z (`char2-allgemein/fable-m15-q-merkmal.md`);
  - Kernsatz N1, Netz N2, Submodularität N4, Gradidentität N5, Sparblöcke N8 und Paarungsformel N9 (`moonshots/claude/fable-sechzehner-eins.md`).
- **Opus:**
  - Ergänzungslemma (`opus-14-3-h3.md`);
  - Varianten von A und B (`opus-14-3-normalen.md`);
  - Kopplung mit gemeinsamem μ (`opus-14-8-kopplung.md`);
  - Rangschranke Satz R (`opus-m15-qp-farben.md`);
  - V-h-Reduktion (`moonshots/claude/opus-vh-ersparnis-eins.md`);
  - straffe Seite S1–S4, Satz G, theta-Karte (`moonshots/claude/opus-sechzehner-*.md`).
- **Ältere Rahmenlemmata:** Lemma F, DIM, Lemma S, q ≤ g + d, ε ≤ g + 2d, σ ≤ d + p, Kubik-Lemma bei m = 17, Kopplungspreis 44/9.
- **Die Gegenlesungen** (`opus-gegenlesung-dot-*.md`, `antigravity-gegenlesung-14-8.md`) mit ihren Präzisierungen.

## Aufgabe

1. **Katalog:** Liste jedes allgemeine Werkzeug mit genauer Aussage, Voraussetzungen, Geltungsbereich (welche m, welche θ, binär oder nicht), Stand (hergeleitet, nachgerechnet, gegengelesen) und Fundstelle. Führe Dubletten zusammen; manche Werkzeuge sind unter verschiedenen Namen dasselbe, etwa Mindestgewicht 7 und 9 oder Normalenpreis und Satz A.
2. **Zuordnung:** Für jeden entschiedenen Zweig von 13.3, 14.3, 14.8, 15.9 und 15.10: Welche Werkzeuge schließen ihn? Ist der Schluss eine reine Instanz eines allgemeinen Satzes, oder steckt fallspezifische Arbeit darin (welche)?
3. **Lücken mit Hebel:** Wo würde ein fehlender Parameter oder eine Verallgemeinerung mehrere Zweige oder mehrere m zugleich schließen? Beispiele: A/B mit Direktheitsdefekt, Satz D für alle m, Satz C ohne „alle aktiven Ω in L“. Ordne die Vorschläge nach dem Verhältnis von geschätztem Nutzen zu Aufwand, auch in Lean (nach `lean-machbarkeit/opus-lean-sechzehner.md`).
4. **Offene Zweige:** Prüfe für jeden noch offenen Zweig (14.3 H4 außen, H5, H6; die Qp- und übrigen Zeilen bei 15.9 und 15.10; 15.3), welches Werkzeug am nächsten dran ist.
5. **Gerüst für den F₂-Eintrag:** Skizziere in einer halben Seite, wie ein Beweis für R₂ = 5m bei 12 bis 15 aus diesen Werkzeugen aufgebaut wäre, wenn man auf Allgemeinheit setzt.

Keine neuen Beweise ausführen. Vermutungen sind als vermutet gekennzeichnet.

## Lieferung

- Genau eine Datei `erkundung/moonshots/claude/opus-kartierung-allgemein.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“
- Am Anfang eine Tafel der Werkzeuge, am Ende die Hebelliste.
- Kennzeichne jede Aussage als hergeleitet, übernommen oder vermutet.
- Eigener Zweig, Pull Request an `main`. Der Titel beginnt mit `opus-kartierung-allgemein` und enthält keine Ziffern, Zahlwörter oder Urteile.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
- Keine Fremdmodelle.

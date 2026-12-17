Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Antigravity (Gemini 4 Neon, Reasoning high): Vor-Scan der Ideensammlung

Repo: github.com/Justus42/matmul-rank-n2m (Stand `main`). Nenne den Commit im Bericht.

## Zweck

`erkundung/ideensammlung.md` sammelt seit dem 10.12. Ansätze, die in einem Lauf entstanden und nicht weiterverfolgt wurden. Seitdem hat sich viel geändert. Gesucht ist eine Sichtung: Was davon ist erledigt oder überholt, was ist jetzt verfolgbar, was bleibt geparkt?

## Lies

- `CLAUDE.md`;
- `erkundung/ideensammlung.md` vollständig;
- zum Abgleich mit dem heutigen Stand:
  - `erkundung/LANDKARTE.md`;
  - `erkundung/stand.yml`, Abschnitte `ergebnisse`, `straenge` und `auftraege`;
  - die Dateiliste von `versuche/`.

Einzelne Berichte liest du nur, wenn eine Idee ohne sie nicht einzuordnen ist.

**Lage, damit du gewichten kannst:**
- Hauptbereich ist B+, also R(⟨n,p,m⟩) ≥ (n+p)m + n über jedem Körper (`erkundung/format-npm/`).
- Nebenher läuft Bündel A, die A-Familie bei ⟨3,2,m⟩ mit A₉, A₁₀, A₁₁ (`erkundung/char2-allgemein/`).
- Die Steigung über endlichen Körpern und binäres ⟨3,3,4⟩ sind geparkt.

## Je Idee (je Aufzählungspunkt der Ideensammlung)

Ordne genau eine Klasse zu, mit einem Satz Begründung und, wo möglich, einem Dateiverweis:
- **erledigt oder überholt:** durch welches Ergebnis oder welche Datei;
- **jetzt verfolgbar:** nenne den kleinsten ersten Schritt, das passende Modell (Opus für Routine und Gegenlesung, ChatGPT für eng geschnittene Beweisschritte, Fable für neue Ideen, Antigravity für Lesungen) und den Aufwand (klein, mittel, groß). Gib außerdem an, ob die Idee B+ oder Bündel A dient;
- **geparkt:** woran es hängt;
- **nicht verfolgen:** warum.

Zum Schluss: die drei Ideen mit dem besten Verhältnis von Nutzen zu Aufwand, in einer Reihenfolge, mit Begründung.

## Nicht

- keine neue Mathematik, keine Beweisversuche;
- keine Aufträge ausformulieren;
- keine Änderung der Ideensammlung selbst.

**Abbruchregel:** Ist eine Idee nach dem Abgleich mit LANDKARTE und `stand.yml` nicht einzuordnen, markiere sie „offen (nicht einzuordnen)“ und geh weiter.

## Form

- Ergebnisdatei `erkundung/antigravity-vorscan-ideensammlung.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“
- Zuerst die drei Empfehlungen, dann eine Tabelle: Abschnitt, Idee (Stichwort), Klasse, Begründung, erster Schritt.
- Schreib die Datei selbst ins Repo, auf eigenem Branch von `main`, und öffne einen eigenen Pull Request an `main`. Titel ohne Urteil. Ändere keine anderen Dateien.

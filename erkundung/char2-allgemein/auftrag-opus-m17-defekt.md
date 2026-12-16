Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5): R(⟨3,2,17⟩) = 84 über jedem Körper? Profile bei m = 17 mit x = 7

Repo: github.com/Justus42/matmul-rank-n2m. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 15). Regel 1 gilt wie die Ausnahme für Prüfer: Lies nur `CLAUDE.md`, die unten genannten Dateien und `versuche/`, nicht `PROTOKOLL.md`, `STATUS.md` oder `LOG.md`.

## Lage

Über jedem Körper gilt 83 ≤ R(⟨3,2,17⟩) ≤ 84:
- unten aus 5R ≥ 24m + 7 (B-040, geprüft), also 415/5 = 83;
- oben aus R ≤ 5m − ⌊m/16⌋ (B-043, geprüft).

Auszuschließen ist also eine Zerlegung der Länge 83, das heißt Überschuss x = 5r − 24m = 7. Gelingt das, gilt **R(⟨3,2,17⟩) = 84 über jedem Körper**, ein neuer exakter Wert.

Hinweise, alle ungeprüft:
- **x ≡ m (mod 5).** Deshalb kommt x = 7 nur bei m ≡ 2 (mod 5) vor. Ab m = 27 ist der Fall durch 34R ≥ 165m (B-043) erledigt. „5R ≥ 24m + 8 für alle m ≥ 8“ zerfällt damit in die Fälle m = 10, 11, 12, 17 und 22 (Begleitchat, `erkundung/char2-allgemein/begleitchat-lesenotiz-a10-nachbau-landkarte.md`, Nachtrag 17.12., 0:30).
- **Gemini behauptet,** dass es bei x ≤ 7 oberhalb von m = 12 kein A-Profil (g = d = e = 0) gibt, wegen 4m ≤ 9x und 5 | (m − x) (`erkundung/char2-allgemein/gemini-m10-12-nebenanalyse.md`, Teil 3). **Das ist nicht nachgerechnet.** Stimmt es, bleiben bei m = 17 nur Profile mit positivem Defekt.

## Quellen für den Rahmen

Profile (v, g, d, e, h*, n, s), bewegter Rahmen und die Bilanzen:
- `erkundung/char2-allgemein/chatgpt-restprofile.md`, Restliste und Ausschluss bei m = 20, 21, 26 mit „x ≤ 6“-Rahmen;
- `erkundung/char2-allgemein/chatgpt-restprofile-15-16.md` §0;
- `erkundung/char2-allgemein/chatgpt-restprofile-9-11.md`;
- `erkundung/chatgpt-m12-defektreduktion.md`, Defektreduktion bei x = 7 und m = 12, das nächste Vorbild.

Neue Werkzeuge für Profile mit positivem Defekt, ungeprüft:
- `erkundung/char2-allgemein/chatgpt-m10-12-quotientenangriff.md`: Lemma 1, (M), (K), Prolongationsfilter (P), (P2), (P4);
- `erkundung/char2-allgemein/chatgpt-b11-mischrang-folgeangriff.md`: Kanal-Lemma.

Bei m = 17 lassen sich als Kleinbreiten-Eingänge benutzen:
- R(8) = 40 (B-038, geprüft);
- R(9) = 45 (Lean in der Erkundung, ungeprüft);
- die Untergrenzen aus B-040 und B-043 für die übrigen Breiten;
- R(16) = 79 (B-043).

Jeder Eingang wird mit seinem Status genannt.

## Frage

1. **Profilliste bei (m, x) = (17, 7).** Leite aus dem Rahmen der Quellen alle zulässigen Profile her, in beiden Charakteristikklassen (2 ≠ 0 und Charakteristik 2), mit einem Skript, das die ganzzahligen Bedingungen aufzählt. Prüfe dabei Geminis Behauptung, dass kein A-Profil vorkommt. Gib an, welche Bilanz das A-Profil ausschließt.
2. **Ausschluss.** Schließe die verbleibenden Profile aus, so weit es geht. Den Weg wählst du selbst. Naheliegend sind:
   - die Filter und Sättigungen aus `chatgpt-restprofile.md`, die bei m = 20, 21 und 26 trugen;
   - die Kopplungsbudgets (K) mit den Kleinbreiten-Eingängen;
   - das Kanal-Lemma.
   
   Jeder Schritt ist als hergeleitet, übernommen, vermutet oder offen gekennzeichnet. Wo ein übernommenes Werkzeug ungeprüft ist, sag es.
3. **Wenn Zeit bleibt:** Was ändert sich bei (m, x) = (22, 7)? Nur die Profilliste und eine kurze Einschätzung.

Wenn du nicht durchkommst, liefere eine ehrliche Lagekarte:
- Welche Profile fallen, mit welchem Argument?
- Woran hängt der Rest?
- Wie viele Runden schätzt du?

Ein Profil, das alle notwendigen Bedingungen erfüllt, ist ebenfalls ein wertvolles Ergebnis. Dann ist zu fragen, ob es zu einem echten Verfahren der Länge 83 passen könnte.

## Regeln

- Keine Fremdmodelle, keine Subagenten. Rechenblöcke höchstens 30 Minuten.
- Keine Suche nach Verfahren.
- Gescheiterte Ansätze kommen nach `versuche/`.
- Höchstens zwei Sitzungsstunden. Ein weiterer Lauf setzt mit derselben Datei fort.

## Form

Bericht `erkundung/char2-allgemein/opus-m17-defekt.md`, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Skripte unter `erkundung/char2-allgemein/opus-m17-defekt/`. Eigener Branch von `main`, Pull Request an `main`, Titel ohne Ziffern und ohne Urteil.

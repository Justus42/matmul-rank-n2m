Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code: berichtigte Palomar-YAML für B-043 bereitlegen (Entwurf)

Repo: github.com/Justus42/matmul-rank-n2m. Lesestand: aktueller `main`; nenne den Commit im PR.

**Leseregel außerhalb der Stufen:** Regel 1 von `CLAUDE.md` gilt für dich wie die Ausnahme für Prüfer, also nur `CLAUDE.md` und die Leseliste unten, nicht `PROTOKOLL.md`, `STATUS.md`, `LOG.md`. Die Regeln 3 und 4 von `CLAUDE.md` gelten hier nicht. Im Übrigen gilt `CLAUDE.md` (Regeln 5, 6, 9, 10, 11, 15). Regel 9 heißt hier: Du reichst nichts bei Palomar ein und rufst kein Formular auf.

**Ausnahme für diesen Auftrag (Justus, 15.12.2026):** Du darfst genau eine Datei unter `lean/` ändern: `lean/palomarPappus/formalization.yaml`. Alles andere unter `lean/` bleibt unverändert.

**Leseliste:**
- `lean/palomarPappus/formalization.yaml` (die eingereichte Fassung, Einreichungs-Commit `0599b77`)
- `erkundung/stufe16/yaml-korrektur/formalization.yaml` (die vorbereitete Berichtigung)
- `erkundung/stufe16/s16-07-auftrag-yaml-kuerzung.md` und `erkundung/stufe16/s16-08-auftrag-laufangaben.md` (Grenzen von Palomar und Zweck der Berichtigung)
- `lean/prosa/s16_06_schlusslauf.md` (Lauf-IDs auf `bebced2`)

**Ziel:** Eine berichtigte `lean/palomarPappus/formalization.yaml`, die sowohl für eine neue Einreichung als auch für eine neue Version eines bestehenden Eintrags taugt und auf jedem künftigen Commit von `main` wahr bleibt, solange `lean/` und die vier Workflows des Eintrags unverändert sind.

**Schritte:**
1. Übernimm `erkundung/stufe16/yaml-korrektur/formalization.yaml` nach `lean/palomarPappus/formalization.yaml`.
2. Berichtige den Satz, nach dem „everything under .github/“ gegenüber `bebced2` byte-gleich ist. Er stimmt nicht mehr: Seit `bebced2` sind `.github/workflows/erkundung-n2n.yml` und `.github/workflows/stand-pruefen.yml` dazugekommen. Prüfe mit `git diff bebced2 HEAD -- .github/ lean/ lakefile* lake-manifest.json lean-toolchain` selbst nach, was sich geändert hat, und schreibe den Satz so, dass er genau das sagt: alle `.lean`-Dateien, Lake-Konfiguration, Manifest, Toolchain und die vier Workflows des Eintrags (Lean-Bau, Zweitlauf, Comparator, Zweitlauf B-016; nenne die Dateinamen) byte-gleich; hinzugekommen sind nur Workflows für Dateien unter `erkundung/`, die den Eintrag nicht bauen.
3. Prüfe die ganze Datei auf weitere Sätze, die einen bestimmten Einreichungs-Commit, eine künftige Nachtragung oder einen Stand voraussetzen, der heute nicht mehr gilt. Berichtige nur solche Sätze; sonst keine inhaltlichen Änderungen am Text.
4. Prüfe Palomars Grenzen wie in S16-07 (`project.description` höchstens 10 000 Zeichen, jede Rolle höchstens 200 Zeichen) und dass die Datei gültiges YAML ist. Gib die Zeichenzahlen im PR-Text an.
5. Lass die vier Workflows des Eintrags auf deinem Zweig laufen (Push genügt, wenn sie bei Push auslösen; sonst sage, dass sie nicht gelaufen sind) und nenne die Lauf-IDs und Ergebnisse im PR-Text, nicht in der YAML.

**Abbruchregel:** Eine Sitzung, ein Rechenblock. Findest du einen Widerspruch zwischen YAML und Repo, den du nicht mit einem Satz berichtigen kannst, aufhören und ihn im PR-Text beschreiben.

**Form:** Eigener Zweig von `main`, Pull Request an `main` **als Entwurf (draft)**. Titel ohne Ziffern und ohne Urteil. Im PR-Text: Liste jeder geänderten Zeile mit altem und neuem Wortlaut, Ergebnis von `git diff` aus Schritt 2, Zeichenzahlen, Workflow-Läufe. Justus mergt nur, wenn eine neue Einreichung oder eine neue Version nötig wird.

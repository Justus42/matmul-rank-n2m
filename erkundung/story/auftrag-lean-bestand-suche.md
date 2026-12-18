Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag: vorhandenen Lean-Code für die teuren Bausteine von „plus zwei“ suchen

Für Claude Code (Sonnet oder Opus, Effort medium) oder ChatGPT. Repo: github.com/Justus42/matmul-rank-n2m. Lesestand ist der Kopf von `main`. Nenne den Commit.

Lies `CLAUDE.md` (Regeln 3, 10, 11; Lizenzregel: Protokoll Abschnitt 11.3). Kein eigener Lean-Code, nur Suche und Einordnung.

## Ziel

`erkundung/story/opus-gesamtdarstellung-plus-zwei.md` schätzt 12 000–27 000 neue Lean-Zeilen. Am teuersten sind:
- Segre-Varietät, projektiver Dimensionssatz, determinantielle Orte (Tabelle R2, R3, R8, R9);
- Kneser linear nach Mirandola–Zémor, arXiv:1501.06419, Satz 3.3 (R7);
- Profil-Buchhaltung und Restlisten (R13).

Finde vorhandene Lean-4-Formalisierungen, die diese Bausteine oder Teile davon liefern, Stand Dezember 2026.

## Wo suchen

- Mathlib (aktueller Stand, auch offene Pull Requests);
- Google bzw. Google DeepMind: Lean-Formalisierungen aus Dezember 2026 (Repos und Veröffentlichungen), formal-conjectures;
- Lean-Code zu Tensorrang und Matrixmultiplikation: Tsyganov–Parkina–Samsonov–Rakhuba (arXiv:2609.22054), Ivanov, Tomar, Rudich–Rousseau (arXiv:2610.01639), Wang, Einträge im Palomar Registry;
- sonstige GitHub-Repos zu Segre, Sekantenvarietäten, Kneser-Sätzen in Körpererweiterungen, Determinantenvarietäten.

## Je Fund

Link, Datei und Name des Satzes, Lean- und Mathlib-Version, Lizenz, welcher Baustein (R-Nummer) und wie weit er abgedeckt ist, geschätzte Ersparnis. Ein Nichtfund ist kein Beleg, dass es nichts gibt. Erfinde keine Funde.

## Form

Eine Datei `erkundung/story/lean-bestand-suche.md`, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“, oben eine Tabelle (Baustein, Fund, Lizenz, Abdeckung, Ersparnis). Claude Code: eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil und ohne Zahlen. ChatGPT: Datei an Justus.

Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus): Gegenlesung von Astras Bericht „astra-lean-kuerzung“

Auftragsnummer: `opus-gegenlesung-astra-lean-kuerzung`. Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lies zuerst `CLAUDE.md`. Ändere nur deine Zieldatei. Rechenblöcke höchstens 30 Minuten.

## Gegenstand

`erkundung/moonshots/astra-lean-kuerzung.md` mit Ordner `astra-lean-kuerzung/` (Autor Astra, OpenAI). Der Bericht schlägt Hebel vor, die den Lean-Aufwand für R₂(⟨3,2,14⟩) ≥ 70 kürzen. Bezug ist die Wegdatei `erkundung/weg-siebzig.md`. Am wichtigsten, in dieser Reihenfolge:

1. **§1, J9 mit zwei Auswertungen:** eine binäre Herleitung von 7n ≤ 2R über eine quadratische Erweiterung F₄, ohne die Lesart Hopcroft–Kerr. Trägt sie, dann entfällt R1, der letzte offene Punkt der Restliste (Wegdatei §3.2; `erkundung/char2-allgemein/antigravity-restliste-siebzig.md`, #2253). Prüfe das Argument Zeile für Zeile, auch die Folgerungen 11, 32, 35 und die Transposition ⟨3,2,2⟩ ≅ ⟨2,2,3⟩.
2. **§1, gemeinsame Reduktion und starke Induktion** über das kleinste Gegenbeispiel mit `lemmaS`: Ersetzt sie wirklich die Eingänge 55, 60 und 65, soweit diese nur die Schnittgrenze liefern?
3. **§§3–5, fünf einfache Träger und vier Referenzbits für B40/B41:** Ersetzen sie E51, die entsprechenden OHS-Läufe und E47? Prüfe die Vollständigkeit der Trägertypen und die Eingänge, die Astra nennt.
4. **§2:** Für die 1890 φ-Räume genügen Annullatoren vom Grad 1 und Gegenrichtungen vom Grad 2; Bezug B19, B21, B22 und E31.
5. **§7, Teilsatz bei m = 15:** nur Teil 1, kein Urteil über den Sechzehner-Satz.
6. **§6, die Schätzung:** nur kurz, ob die Pakete zu den Hebeln passen.

## Teil 1: Urteil (zuerst und vollständig)

- Je Gegenstand: trägt, trägt mit Präzisierung, trägt nicht. Bei „trägt nicht“ die genaue Stelle.
- Lass `run.sh` laufen (Rückgabecode, Laufzeit, Referenz). Das Skript liest `erkundung/char2-allgemein/chatgpt-methodenpilot-hermite/phi-spaces.txt`, also aus dem vollen Repo starten.

Am Ende eine Zeile: Entfällt R1? Welche Blätter der Wegdatei lassen sich danach mit Astras Hebeln formal kürzer fassen?

## Teil 2: Was sich ergibt (höchstens drei vermutete Punkte)

Keine ausgeführten Beweise.

## Lieferung

- Datei `erkundung/moonshots/opus-gegenlesung-astra-lean-kuerzung.md`, eigener Zweig, Pull Request gegen `main`. Der Titel beginnt mit der Auftragsnummer.
- Kennzeichnung [H], [N], [Ü], [V]. In Urteilsspalten nur „trägt“, „trägt mit Präzisierung“, „trägt nicht“. Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.

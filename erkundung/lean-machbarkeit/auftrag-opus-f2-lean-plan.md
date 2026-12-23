Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort high): Lean-Plan für den F₂-Eintrag, m = 10 bis 19

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lies zuerst `CLAUDE.md` und `versuche/`.

## Lage

Justus will die ganze F₂-Geschichte in einem einzigen Eintrag: R₂(⟨3,2,m⟩) für m = 10 bis 19, also 50, 55, 60, 65, 70, 75, 79, 84, 89, 94, dazu die Steigung 44/9. Möglichst alles soll in Lean stehen.

Schon in Lean, alles unter `erkundung/` und ungeprüft:
- 44/9 (#1984).
- 50: `ten_rank_ge_50`.
- 55: `erkundung/char2-allgemein/lean/paket-e11-rang-drei/`, Endsatz `eleven_rank` (#2022).
- 84, 89: #1811, #1805.
- 94: `paket-m19`, Endsatz `rank_m19` (#2021).
- 79 gilt über jedem Körper (B-043).

Auf Papier:
- 60: gegengelesen, unabhängig von E₁₁ (`f2-m12-ohne-e11`).
- 65: `f2-m13-gesamt`.

Offen, laufend in anderen Aufträgen:
- 70: 14.3 mit θ ≥ 1 und drei Tupel von 14.8.
- 75: 15.1, 15.3, 15.9, 15.10.

Grundlagen für den Plan:
- `erkundung/lean-machbarkeit/opus-machbarkeit-f2-eintrag.md` (#1983). Die Schätzung dort: 60 in 20–55 Sitzungen, 65 in weiteren 50–120. Sie ist älter als die Lean-Pakete zu 55 und 94.
- `erkundung/char2-allgemein/chatgpt-f2-architektur.md` mit Gegenlesung `opus-gegenlesung-f2-architektur.md`.
- Die Berichte zu den Paketen e11 und m19 in `erkundung/char2-allgemein/` (opus-lean-…).

## Ziel

**Ein neuer, belastbarer Lean-Plan für 60, 65, 70 und 75, der auf dem aufbaut, was jetzt in Lean steht.** Konkret:
1. **Abhängigkeitskarte:** Welche Sätze braucht jeder Wert von 50 bis 94 (Induktion über m, Lemma S, Rahmenbrücke, Kopplungspreis, Satz P, C₁₂-Lifts, Suchprogramme)? Was davon steht in Lean, was in gegengelesener Prosa, was nur in Programmen? Als Tafel.
2. **Wiederverwendung:** Welche Module der Pakete e11 und m19 tragen für 60 bis 75 (BinaryFrame, Abstieg, Bildräume, Kopplungspreis)? Wo führen die kürzeren Wege aus Dots Architekturkarte zu weniger Lean?
3. **Programme:** Welche Suchprogramme (Klassen II und III aus #1983, C₁₂-Lifts, Register von 13.3) müssen in Lean nachgebaut oder zertifiziert werden? Wie geht das jeweils (`decide`, Zertifikat mit Prüfer, Umgehung)?
4. **Arbeitspakete:** Schneide den Plan in Pakete von je ein bis drei Sitzungen und nenne die Abhängigkeiten zwischen ihnen. Was kann parallel laufen? Gib eine neue Schätzung der Sitzungen je Wert.
5. **Erste Aufträge:** Die ersten drei bis fünf Pakete, die sofort und parallel starten können, so genau, dass der Begleitchat sie direkt als Aufträge abschreiben kann (Ziel, Dateien, Endsatz, Abbruchregel).

## Form und Rahmen

- Kennzeichne jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet.
- Schreib keinen neuen Lean-Code. Kleine Proben, etwa ob ein Modul baut oder wie groß ein Zertifikat wird, sind erlaubt.
- Rechenblöcke höchstens 30 Minuten, insgesamt höchstens vier Stunden.
- Lieferung: genau eine Datei `erkundung/lean-machbarkeit/opus-f2-lean-plan.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“
- Eigener Zweig von `main`, Pull Request an `main`, Titel ohne Ziffern, Zahlwörter und Urteil.
- Keine Statuswörter außer „vermutet“. Keine Fremdmodelle.

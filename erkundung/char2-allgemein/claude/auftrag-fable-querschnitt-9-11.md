Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Fable: Querschnitt der offenen Fälle m = 9, 10, 11

Modell: Claude Fable 5.2 in Claude Code, Aufwand hoch. Einzelne Sitzung außerhalb der Stufen, nicht der Orchestrator. Keine Subagenten, keine Fremdmodelle. Rückfragen an Justus.

Ergebnisdatei `erkundung/char2-allgemein/claude/fable-querschnitt-9-11.md`, Pull Request an `main`. Titel ohne Ziffern, Zahlwörter und Urteil.

## Lage

**übernommen (Quelle)** — Ziel ist Yang + 1, also 24m + 7 ≤ 5R, für m = 9, 10, 11. Für m ≥ 12 liegt es in Lean vor, außer m = 16 in Charakteristik 2.

Offen sind die Restprofile. Die ersten beiden Spalten zeigen, in welcher Charakteristik der Fall auftritt.

| Fall | Charakteristik ≠ 2 | Charakteristik 2 | Offener Rest |
|---|---|---|---|
| A₉ | — | ja | u_Ω = 7: ρ = 1 mit t ≥ 2 und regulärer defekter Gerade; ρ = 2, 3 mit nicht kollinearem K |
| A₁₀ | ja | ja | ganz |
| A₁₁ | ja | ja | ganz |
| E₁₁ | ja | ja | Δ_A ≥ 2 (Δ_A ≤ 1 fällt) |
| B₁₀, B₁₁ | — | ja | Δ_A ≥ 3 (Δ_A = 2 fällt; bei 3 scheitert die Sättigung an u = 1) |
| C₁₁ | — | ja | Δ_A ≥ 3 |

Bisher wurde jeder Fall einzeln angegangen. Die erfolgreichen Werkzeuge waren allgemein:
- Diagonalkern und Dreieckszeuge in Charakteristik 2;
- Gram-Form des Split-Flattening-Überschusses.

Beide wirken auch in den Steigungsrechnungen. Die Steigung 402/83 über jedem Körper liegt in Lean vor; ihr Engpass ist der Term 4ν in R43 (s ≤ t + 3κ + 4ν) und Q19 (B + R ≤ 2g + 4d − ν).

## Aufgabe

Kein Fall soll hier geschlossen werden. Gesucht sind gemeinsame Strukturen und übertragbare Lemmata.

1. **Strukturkarte.** Stelle für jeden offenen Rest dieselben Kenngrößen nebeneinander:
   - Profil und Defekte;
   - welche Ungleichung gerade nicht reicht und um wie viel;
   - die Rolle von Ω und Y;
   - die Eigenwert- oder Inzidenzstruktur;
   - der Gram-Überschuss.

   Wo ist es dieselbe Engstelle in verschiedener Verkleidung? Ein Beispiel: Die nichtinzidente Kopplung bei A₉ und die Sättigung bei u = 1 in B₁₀/B₁₁ könnten dieselbe Lücke sein.
2. **Lemma-Kandidaten.** Formuliere höchstens drei Lemmata, die je mindestens zwei Reste treffen. Für jedes gibst du an:
   - die genaue Aussage;
   - welche Reste es schließen oder verkleinern würde und um wie viel;
   - einen Beweisansatz oder ein ausdrückliches „offen“.
3. **Transfertest.** Prüfe für jeden Kandidaten, was er in der Steigungsrechnung bewirken würde: ob er R43, Q19 oder die Abrechnung (C8) → (C1) verbessert, und auf welche Steigung. Ein Kandidat ohne jede Wirkung auf die Steigung ist nicht wertlos, wird aber so gekennzeichnet.
4. **Prüfbare Kleinstfälle.** Lässt sich ein Kandidat an einem kleinen endlichen Beispiel testen, etwa über GF(2) oder GF(4)? Dann ein Skript mit Rohausgabe. Ein Gegenbeispiel ist ein Befund.

## Lies

- `CLAUDE.md`, `versuche/` (gescheiterte Ansätze; nicht wiederholen)
- `erkundung/char2-allgemein/chatgpt-restprofile-9-11.md` (ganz)
- `erkundung/char2-allgemein/chatgpt-a-familie-9-11.md` §0 bis §3
- `erkundung/char2-allgemein/chatgpt-a9-uomega7-defektgerade.md`
- `erkundung/char2-allgemein/claude/fable-a9-interpolation.md` und `claude/chatgpt-gegenlesung-fable-a9.md`
- `erkundung/char2-allgemein/chatgpt-e11-deltaA-eins-gram.md`
- `erkundung/char2-allgemein/chatgpt-b10-b11-deltaA-zwei-gram.md`
- `erkundung/char2-allgemein/chatgpt-c16-char2-abschluss.md` §0 (Dreieckszeuge, als Muster eines übertragbaren Werkzeugs)
- `erkundung/steigung-150-31/quadratisch/claudecode-606-char2.md` §2.3 und `chatgpt-gegenlesung-r43.md` §0, §4 bis §6

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `erkundung/lage-n2m.md`.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**; die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Skripte mit Rohausgabe im Anhang.
- Höchstens drei Rechenblöcke zu je 30 Minuten. Gescheiterte Ansätze zusätzlich unter `versuche/` mit Grund.

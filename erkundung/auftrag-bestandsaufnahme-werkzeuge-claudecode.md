Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code: Bestandsaufnahme der Werkzeuge für m = 9 bis 11

Modell: Claude Opus in Claude Code. Einzelne Sitzung außerhalb der Stufen, nicht der Orchestrator. Keine Subagenten, keine Fremdmodelle, kein Rechenblock nötig. Rückfragen an Justus. Ein gleichlautender Auftrag geht parallel an ChatGPT (`auftrag-bestandsaufnahme-werkzeuge-chatgpt.md`); arbeite unabhängig.

Ergebnis: Bericht `erkundung/bestandsaufnahme-werkzeuge-claudecode.md`, Pull Request an `main`. Titel ohne Ziffern, Zahlwörter und Urteil.

## Zweck

Am 09.12.2026 zeigte sich zweimal, dass ein Werkzeug schon im Repo lag, aber nicht auf ein offenes Teilproblem angewandt war: die Außenkapazität aus `char2-allgemein/chatgpt-a9-uomega7-defektgerade.md` §5 (hätte einen A₉-Fall sofort ausgeschlossen) und das Spektralbudget aus `char2-allgemein/claude/fable-gegenlesung-a10.md` (deckt bei A₉ den Fall u_Ω ≤ 6). Gesucht sind weitere solche Übertragungen.

## Offene Teilprobleme (Zielliste)

1. **A₉, ρ = 3, r ≤ 6** (zwanzig Tripel (r, t, e); bei e = 2 nur r ≤ 5). Werkzeugstand: `char2-allgemein/claude/chatgpt-a9-zwei-defekte-eine-ausnahme.md` §2.
2. **A₉, ρ = 3, r = 7** — nur Gegenlesung offen; nicht Ziel dieser Suche.
3. **A₁₀** in beiden Charakteristiken (u_Ω ∈ {8, 9}, Dreipunkt-Kern, Z7).
4. **B₁₀, B₁₁, C₁₁** in Charakteristik 2; **A₁₁, E₁₁** in beiden Charakteristiken.
5. **Steigung 5, K₀ bei Δ_A = 0:** eine obere Schranke für die Inzidenz je Rang-eins-Term in der kleinsten Basis (`steigung-fuenf/pruefung-claudecode-gruppenkosten.md`).

## Vorgehen

Durchsuche das ganze Repo (`erkundung/`, `behauptungen/`, `lean/` nur nach Satznamen, `archiv/` nur bei Bedarf). Erfasse Lemmata, Ungleichungen, Kapazitäts- und Kostenrechnungen, Normalformen, Ausschlussargumente und Rechenwerkzeuge. Für jedes: Wortlaut kurz, Fundstelle (Datei und Abschnitt), Voraussetzungen (Körper, Charakteristik, Fall), Prüfstand (gegengelesen von wem, in Lean, oder nur Prosa), und auf welches Teilproblem der Zielliste es nach seinen Voraussetzungen anwendbar wäre, wo es bisher nicht angewandt ist.

**Abbruchregel:** höchstens zwanzig Kandidaten, nach erwartetem Nutzen geordnet; Werkzeuge, die schon auf das jeweilige Teilproblem angewandt sind, nicht aufführen. Kein Herleiten, keine Rechnung; nur Fundstelle, Voraussetzung, Ziel und ein Satz zum ersten prüfbaren Schritt.

## Lies

Freie Suche im Repo. Als Wegweiser erlaubt: `erkundung/lage-n2m.md`, `erkundung/begleitchat-uebergabe.md`, `STATUS.md`, die Lesenotizen `pruefung-*.md`. `PROTOKOLL.md` nur Abschnitt 5 zum Verständnis der Prüfstände.

## Form

Deutsch. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Eine Tabelle: Rang, Werkzeug, Fundstelle, Voraussetzungen, Prüfstand, Ziel aus der Liste, erster Schritt. Darunter höchstens fünf Sätze zu den drei besten Kandidaten. Offenlegen, welche Ordner durchsucht wurden und welche nicht.

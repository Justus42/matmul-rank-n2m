Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: Bestandsaufnahme der Werkzeuge für m = 9 bis 11

Ergebnis als neue Datei `bestandsaufnahme-werkzeuge-chatgpt.md`; Justus legt sie unter `erkundung/` ab. Neuer Chat. Lies im Repo `Justus42/matmul-rank-n2m`, Zweig `main`, und nenne den Commit. Ein gleichlautender Auftrag geht parallel an Claude Code; arbeite unabhängig.

## Zweck

Am 09.12.2026 zeigte sich zweimal, dass ein Werkzeug schon im Repo lag, aber nicht auf ein offenes Teilproblem angewandt war: die Außenkapazität aus `erkundung/char2-allgemein/chatgpt-a9-uomega7-defektgerade.md` §5 und das Spektralbudget aus `erkundung/char2-allgemein/claude/fable-gegenlesung-a10.md`. Gesucht sind weitere solche Übertragungen.

## Offene Teilprobleme (Zielliste)

1. **A₉, ρ = 3, r ≤ 6** (zwanzig Tripel (r, t, e); bei e = 2 nur r ≤ 5). Werkzeugstand: `erkundung/char2-allgemein/claude/chatgpt-a9-zwei-defekte-eine-ausnahme.md` §2.
2. **A₁₀** in beiden Charakteristiken.
3. **B₁₀, B₁₁, C₁₁** in Charakteristik 2; **A₁₁, E₁₁** in beiden Charakteristiken.
4. **Steigung 5, K₀ bei Δ_A = 0:** obere Schranke für die Inzidenz je Rang-eins-Term in der kleinsten Basis (`erkundung/steigung-fuenf/pruefung-claudecode-gruppenkosten.md`).

## Ein Ziel

**Finde Werkzeuge im Repo, die nach ihren Voraussetzungen auf ein Teilproblem der Liste passen, dort aber noch nicht angewandt sind.**

Vorgehen: Beginne mit den Wegweisern (`erkundung/lage-n2m.md`, `erkundung/begleitchat-uebergabe.md`), folge den dort genannten Dateien und lies von jeder nur Kopf, Ergebnis und Tabellen, nicht die ganze Herleitung. Für jedes Werkzeug: Wortlaut kurz, Fundstelle (Datei und Abschnitt), Voraussetzungen (Körper, Charakteristik, Fall), Prüfstand (gegengelesen von wem, in Lean, oder nur Prosa), Ziel aus der Liste und ein Satz zum ersten prüfbaren Schritt.

**Abbruchregel:** höchstens fünfzehn Kandidaten, nach erwartetem Nutzen geordnet; höchstens etwa vierzig gelesene Dateien. Kein Herleiten, keine Rechnung. Werkzeuge, die schon auf das jeweilige Teilproblem angewandt sind, nicht aufführen.

## Lies

Wegweiser wie oben, dann frei im Repo. Nicht öffnen: `LOG.md`, `pruefvermerke/`.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Eine Tabelle: Rang, Werkzeug, Fundstelle, Voraussetzungen, Prüfstand, Ziel, erster Schritt.
- Darunter höchstens fünf Sätze zu den drei besten Kandidaten.
- Offenlegen, welche Dateien gelesen wurden.

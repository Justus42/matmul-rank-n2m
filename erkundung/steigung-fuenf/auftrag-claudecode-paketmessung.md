Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Sonnet): Paketmessung zum Lift-Kernlemma

Außerhalb der Stufen. Für dich gilt Regel 1 von `CLAUDE.md` wie die Ausnahme für Prüfer: Du liest nur `CLAUDE.md` und die Leseliste, nicht `PROTOKOLL.md`, `STATUS.md` oder `LOG.md`. Die Regeln 3 und 4 gelten hier nicht; Abgabe siehe unten. Keine Subagenten, keine Fremdmodelle.

## Leseliste

- `erkundung/steigung-fuenf/chatgpt-moonshot-operatorstarrheit-I.md` (kurz MI): §§1–4 für die Begriffe. Anhang A ist das Programm, das du erweiterst.
- `erkundung/steigung-fuenf/claude/fable-moonshot-lift-kernlemma.md` (kurz FB): §2.1 für 𝔥₂, §2.2 (P2) für τ_w und §2.5 für die Testfälle.
- `verfahren/3x2x5-r25-hk71.json` bis `verfahren/3x2x8-r40-hk71.json`: die HK-Daten. Für HK3 die ersten 15 Terme und die ersten 3 Spalten von `3x2x6-r30-hk71.json`, wie in MI.

## Ziel

Ein Programm, das für jedes Verfahren aus der Liste unten exakt über Q die folgenden Größen ausgibt. Jedes Verfahren wird vorher über alle Brent-Gleichungen geprüft, wie in MI Anhang A.

1. die Größen aus MI: ℓ, u, d, η, dim R, rk 𝓛_f, h, dim G_∞ und h₂ = dim G₂;
2. **𝔥₂ nach FB §2.1:** die Dimension des Raums der Polynomvektoren v(t) vom Grad ≤ 2 mit D(t)·v(t) ∈ R[t]. Dabei ist D(t) = diag((f₀ + t·f₁)(c_ω^A)). Gleichwertig: die kubischen Kurven ρ(e) in R mit n̄_ω | ρ_ω. Prüfe, dass h₂ ≤ 𝔥₂ gilt, und bei d = 0 Gleichheit;
3. für jede Basisrelation von R: die Größe des Trägers und die Zahl der verschiedenen Richtungen [c_ω^A] im Träger;
4. die Vektoren k_ω = M_{n_ω} e_ω ∈ D, ausgegeben ist nur ihr Rang;
5. für G_∞ ≠ 0: ob τ_w injektiv ist, also ob (H_∞⊗w) ∩ D = 0 (FB, P2).

## Verfahren

- HK3, HK5, HK6, HK7, HK8, dazu HK8⊕HK8, die HK8-Mischung aus MI und HK8⊕naiv1, wie in MI.
- **Testfall η > 0 (FB §2.5, Punkt 2):** HK8 ⊕ „zeilenverdrehtes naiv1“, m = 9, r = 46. Der naive Summand benutzt je Zeile i von A eine eigene Basis von F^{1×2}: {(1,0),(0,1)}, {(1,1),(1,−1)} und {(1,2),(1,3)}, jeweils mit den dualen Spalten. Erwartung laut FB: η = 2, d = 1, u = 7, G_∞ = 1, τ_w injektiv, h = h₂ = 0.
- **Testfall B_f ≠ 0 (FB §2.5, Punkt 3):** HK8 ⊕ naiv1, wobei für den zweiten inneren Index die A-Basis (e₁, e₂, e₁+e₂+e₃) statt (e₁, e₂, e₃) benutzt wird. Erwartung: η = 0, d = 3, h₂ = 0, rang B_f > 0.

Weicht ein Testfall von der Erwartung ab, ist das ein Befund und kein Fehler. Melde ihn genau. Ist eine Konstruktion nicht Brent-gültig, korrigiere sie so, dass sie zur Beschreibung in FB passt, und dokumentiere die Korrektur.

Zusatz: Prüfe für jedes f, das du benutzt, dass der Nenner f(c_ω^A) ≠ 0 ist, wie in MI. Unzulässige f verwirfst du und nimmst ein anderes. Die Ergebnisse müssen für zwei verschiedene zulässige Paare (f₀, f₁) gleich sein.

## Ablage

- Programm: `erkundung/steigung-fuenf/claudecode-paketmessung.py` (Python 3, SymPy, Code englisch).
- Bericht: `erkundung/steigung-fuenf/claudecode-paketmessung.md` (Deutsch, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“), mit einer Tabelle aller Größen je Verfahren, der unveränderten Rohausgabe und je einem Satz zu den Testfällen.
- Absätze tragen die Marke „gerechnet (Programm)“ oder „offen“. Keine Folgerungen über allgemeine Verfahren.

## Grenzen

- Jeder Rechenblock dauert höchstens 30 Minuten.
- Ist ein Verfahren zu langsam, lass es weg und vermerke das.
- Keine Beweise, keine weiteren Verfahren.
- Nach dem Öffnen des Pull Requests endet die Sitzung.

## Abgabe

Öffne einen Pull Request an `main` mit nur den beiden Dateien. PR-Titel und Commit-Betreff sind gleich, ohne Ziffern, Zahlwörter und Urteil, etwa „Paketmessung zum Lift-Kernlemma“. Lesenotiz und LOG schreibt der Begleitchat.

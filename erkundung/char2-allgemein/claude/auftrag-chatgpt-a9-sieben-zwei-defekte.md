Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: A₉ bei ρ = 3, sieben Λ-Geraden und mindestens zwei defekte Geraden

Ergebnis als neue Datei `chatgpt-a9-sieben-zwei-defekte.md`; Justus legt sie unter `erkundung/char2-allgemein/claude/` ab. Am besten im Chat von `chatgpt-a9-sieben-eins-zwei.md`. Lies im Repo `Justus42/matmul-rank-n2m`, Zweig `main`, und nenne den Commit.

## Lage

**übernommen (Quelle)** —
- **LR (`chatgpt-a9-lambda-rho3.md`) mit Opus-Gegenlesung:** Bei ρ = 3 gilt r ≤ 7 und R ∩ F^Λ = 0; bei r = 7 ist R → F^{Ω∖Λ} ein Isomorphismus, also gibt es zu jeder Vorgabe auf den drei Geraden außerhalb Λ genau eine Relation. Der Übertrag mit A_{n_H}^{−1} auf eine defekte Gerade H (LR4 bis LR9) ist gegengelesen.
- **Dein Bericht `chatgpt-a9-sieben-eins-zwei.md`:** (7,1,2) und allgemein zwei Ausnahmegeraden mit r ≥ 6 sind durch die Außenkapazität ausgeschlossen (SZ5 bis SZ8, Gegenlesung beauftragt). Für die Einheitsrelationen: Deckung von mindestens |K| − 1 Punkten von K für eine Defekt-Einheitsrelation (SZ2), mindestens fünf aktive Λ-Geraden je Ausnahme-Einheitsrelation (SZ4, noch nicht gegengelesen).
- Offen mit r = 7 sind (7,2,1) und (7,3,0). Bei ρ = 3 sind defekte Geraden regulär und unmarkiert, d_L ≤ 5 ohne untere Schranke; K meidet jede defekte Gerade.

## Ein Ziel

**Schließe r = 7 bei ρ = 3 mit t ≥ 2 aus, also (7,2,1) und (7,3,0), oder nenne genau, woran es scheitert.** Zwei Teilfragen:

1. **(7,3,0).** Drei defekte Geraden H₁, H₂, H₃, keine Ausnahmegerade, R ≅ F³ mit den drei Defekt-Einheitsrelationen. Ansatzpunkte: SZ2 für jede der drei (Deckung von K durch aktive Λ-Markierungen); der Übertrag LR4 bis LR9 für jedes H_j, nun mit einer Relation, die genau einen Defektkoeffizienten hat statt einer reinen Λ-Relation; die Kosten der drei defekten Geraden und ihrer Schnittblöcke im Budget dim V = 17; die Lage von K (meidet alle H_j; AS |K| ≥ 6). Gesucht ist ein Widerspruch oder der kleinste Teilfall (etwa nach den d_{H_j} oder nach gemeinsamen Schnittpunkten), an dem es scheitert.
2. **(7,2,1).** Nur wenn Teilfrage 1 schließt oder ihr Argument die Ausnahmegerade nicht braucht: Überträgt sich das Argument, mit der Ausnahme-Einheitsrelation (SZ3, SZ4) an Stelle der dritten Defekt-Einheitsrelation?

**Abbruchregel:** Schließt Teilfrage 1 nicht, höre dort auf. Liefere dann den Zwischenstand, den genau fehlenden Satz und den kleinsten Teilfall. Keine Profil-für-Profil-Arbeit, keine Rechnung; ein endliches System, das eine Rechnung entscheiden könnte, nur aufschreiben.

## Lies

- `CLAUDE.md`
- `erkundung/char2-allgemein/claude/chatgpt-a9-sieben-eins-zwei.md` (ganz)
- `erkundung/char2-allgemein/claude/chatgpt-a9-lambda-rho3.md` (ganz)
- `erkundung/char2-allgemein/claude/opus-gegenlesung-a9-lambda-rho3.md` (Übersicht, §3 bis §6)
- `erkundung/char2-allgemein/claude/chatgpt-a9-rho3-ersatz.md` §1 bis §3
- `erkundung/char2-allgemein/chatgpt-a9-uomega7-defektgerade.md` §2 bis §5
- bei Bedarf: `erkundung/char2-allgemein/openrouter/astra-a9-rho3.md`

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, die Übergaben.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**. Die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Am Anfang ein Urteil in drei Sätzen.
- Charakteristik-2-Stellen markieren.
- Höchstens etwa 6 Seiten.

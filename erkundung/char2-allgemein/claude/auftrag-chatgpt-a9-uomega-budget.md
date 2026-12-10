Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: Spektralbudget bei A₉ für allgemeines u_Ω

Ergebnis als neue Datei `chatgpt-a9-uomega-budget.md`; Justus legt sie unter `erkundung/char2-allgemein/claude/` ab. Im Chat von `chatgpt-a9-lean-bruecke.md`. Lies im Repo `Justus42/matmul-rank-n2m`, Zweig `main`, und nenne den Commit. Nimm dir volle Denkzeit.

## Lage

**übernommen (Quelle)** — Deine Brücke leitet den Rahmen von A₉ in Charakteristik 2 aus Lean-Satzköpfen her: 𝒱 = ker tr, Blöcke X_P, T und N blocktreu, Begleitmatrizen, B, D = ker B ⊆ ker π₀, also u_Ω ≤ 8 − dim D. u_Ω = 8 schließt DQ §2 aus. Offen ist u_Ω ≤ 6. Für A₁₀ (2 ≠ 0) leitet `chatgpt-a10-ungerade.md` §2.3–§2.4 das Spektralbudget her: Σδ_β ≥ 2m − u_Ω und m_β ≥ 3δ_β (Fable-Querschnitt K3). Bei m = 9 und |Y| = 34 ergäbe das 3u_Ω − 20 ≥ 0, also u_Ω ≥ 7. Für A₉ gibt es davon nur einen einzeiligen Übertrag.

## Ein Ziel

**Leite für A₉ in Charakteristik 2 und allgemeines u_Ω die beiden Ungleichungen Σδ_β ≥ 2m − u_Ω und m_β ≥ 3δ_β her und folgere daraus u_Ω ≥ 7, oder zeige, an welcher Stelle der Übertrag scheitert.**

1. **Übertrag.** Gehe die Herleitung von (9) bis (14) in A₁₀ §2.3–§2.4 Schritt für Schritt durch. Was gilt bei A₉ unverändert, was ändert sich durch 2 = 0 (Frobenius-Relation statt gemischter Relationen, kein G₀)? Benutze den Rahmen deiner Brücke und definiere δ_β, m_β dort.
2. **Folgerung.** Setze |Y| = 34 ein. Prüfe, ob dabei irgendwo u_Ω = 7 oder dim D = 1 stillschweigend vorausgesetzt wird.

**Abbruchregel:** Scheitert ein Schritt und lässt er sich nicht in einer halben Seite reparieren, benenne ihn genau und höre dort auf. Keine Rechnung im Fall u_Ω = 7 selbst, kein Lean.

## Lies

- `CLAUDE.md`
- `erkundung/char2-allgemein/claude/chatgpt-a9-lean-bruecke.md` (ganz)
- `erkundung/char2-allgemein/chatgpt-a10-ungerade.md` (§0, §2.2–§2.4)
- `erkundung/char2-allgemein/claude/fable-querschnitt-9-11.md` (Aussage K3)
- `erkundung/char2-allgemein/chatgpt-a9-uomega7-defektgerade.md` (§1, §2)

Nicht öffnen: `pruefung-*.md`, `notiz-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, die Übergaben.

## Form

Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Marken **übernommen (Quelle)**, **hergeleitet (Prosa)**, **offen**. Nicht „bewiesen“, „gelöst“. Höchstens etwa 4 Seiten.

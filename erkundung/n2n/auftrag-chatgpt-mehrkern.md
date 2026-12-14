Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: Zweikernbarriere für s-dimensionale Kerne bei ⟨4,2,m⟩

Repo (nur lesen): github.com/Justus42/matmul-rank-n2m, Lesestand 15189db19744b97ee5f3eb3ea46ead7b5cf815df. Lies `erkundung/n2n/chatgpt-n4-abstieg.md` (deine Vorarbeit, §1 und §3) und `erkundung/n2n/begleitchat-lesenotiz-n4-abstieg.md`. Die Gegenlesung durch Antigravity (Neon) hat §3 bestätigt: (QS) gilt für jedes m, (I1) trägt auch in Charakteristik 2, (K5) und dim ℬ′ = 6 bei δ = 0, ρ = 4 tragen.

**Ziel (nur eins, Beweis):** Eine untere Schranke für dim(𝒜 ⊙ b(D)) als Funktion von s = dim D ≥ 2, also für den Spann der Bilder b(E_y(X)) über alle y ∈ D.

**Warum:** (P7) gibt 7 bei s = 2. Gilt allgemein dim(𝒜 ⊙ b(D)) ≥ f(s) mit f(s) > (3s + 7)/2 (also etwa f(s) = 3s + 1 oder 2s + 3), dann fällt bei Länge 6m + 1 der ganze Zweig δ = 0 für alle m ≥ 6. Denn dort ist s = m − ρ, 3ρ ≤ m + 7, und 𝒜 ⊙ b(D) ⊆ ℬ mit dim ℬ = m (bzw. die Verkürzung (V)).

**Teilfragen (höchstens zwei):**

1. **Mehrkernlemma.** Beweise eine Schranke f(s) mit Hilfe der Linearität von y ↦ E_y und von (QS) für mehrere Multiplikatoren. Die bloße Paarschranke (I1) reicht nicht: Vier-dimensionale Räume, die sich paarweise in einer Geraden schneiden, können alle in einem 7-dimensionalen Raum liegen. Nenne f(s) und prüfe, ob f(s) > (3s + 7)/2 für die nötigen s gilt.
2. **Nur wenn Teilfrage 1 ein f liefert, das nicht reicht:** Für welche (m, ρ) bei δ = 0 schließt dein f trotzdem aus? Eine Zeile Rechnung je Fall, keine Tabelle über m = 12 hinaus.

**Abbruchregel:** Liefert Teilfrage 1 nach dem ersten Ansatz nichts über f(s) ≥ s + 5 hinaus, gib den Zwischenstand mit der offenen Stelle ab und lass Teilfrage 2 weg. Kein Zweig δ ≥ 1, kein Abstieg, keine Rechnersuche, kein Lean, keine Arbeit an m = 5.

**Form:** Markdown-Datei `erkundung/n2n/chatgpt-n4-mehrkern.md`. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Absätze markiert als „hergeleitet“, „übernommen (Quelle)“ oder „offen“; Quellen mit Commit bzw. Abrufdatum. Keine Kontaktaufnahme, keine Einreichung.

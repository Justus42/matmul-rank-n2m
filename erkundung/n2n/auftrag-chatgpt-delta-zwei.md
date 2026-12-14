Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: die δ = 2-Familie bei ⟨4,2,m⟩

Repo (nur lesen): github.com/Justus42/matmul-rank-n2m, Lesestand c7b415b3b269912d850a78155d1576f09b93c52c. Lies `erkundung/n2n/begleitchat-lesenotiz-n4-fastgleichheit.md` (Abschnitte „Büschelschranke für δ“ und „Stand“), `erkundung/n2n/chatgpt-n4-fastgleichheit.md` (deine Vorarbeit) und `erkundung/n2n/chatgpt-n4-gleichheitsfall-delta.md` (§3, Matrixbüschel).

**Lage:** Der Begleitchat hat aus (MP) eine Büschelschranke abgeleitet: q = l − ρ ≤ 2ρ − δ, mit (1) und (S) also δ ≤ 2. Bei δ = 2 gilt jede Ungleichung mit Gleichheit: l = 3ρ − 2, h = 3ρ + 1, Gleichheit in (S), rk C_i = ρ − dim B_i(N/D), im C₂ ∩ im C₃ = 0, B₂(N/D) ∩ B₃(N/D) = 0. Die verbleibenden Profile (ρ, 3ρ − 2, 3ρ + 1, 2) ziehen sich durch alle m ≥ 6, bei m = 6 bis 8 mit dim D ≤ 1, ab m = 9 mit dim D ≥ m − 9.

**Ziel (nur eins, Beweis):** Schließe bei Länge 6m + 1 für alle m ≥ 6 jedes Profil mit δ = 2 aus, ohne Annahme an dim D.

**Teilfragen (höchstens zwei):**

1. **Büschelschranke prüfen.** Ist die Herleitung q ≤ 2ρ − δ in der Lesenotiz richtig? Ein Satz Urteil, bei einer Lücke die Stelle. Trägt sie nicht, hör hier auf.
2. **Ausschluss.** Nutze die Gleichheiten zusammen mit (MP) (auch C_iA_iB_i = 0 und höhere Koeffizienten), (C), dem Stern und, wo dim D ≥ 2, H-Kern und (Qshort). Beweis oder genau benannte erste Stelle, die nicht trägt. Ein Ausschluss nur für ρ = 3 (Profil (3, 7, 10, 2)) ist ein brauchbares Teilergebnis.

**Abbruchregel:** Schließt Teilfrage 2 nicht nach dem ersten Ansatz, liefere den Zwischenstand mit der offenen Stelle. Kein δ ≤ 1, kein Abstieg, keine Rechnersuche, kein Lean, keine Arbeit an m = 5.

**Form:** Markdown-Datei `erkundung/n2n/chatgpt-n4-delta-zwei.md`. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Absätze markiert als „hergeleitet“, „übernommen (Quelle)“ oder „offen“; Quellen mit Commit bzw. Abrufdatum. Keine Kontaktaufnahme, keine Einreichung.

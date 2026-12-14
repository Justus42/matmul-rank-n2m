Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: kleine Kerne bei ⟨4,2,6⟩ und ⟨4,2,7⟩

Repo (nur lesen): github.com/Justus42/matmul-rank-n2m, Lesestand b32be3ca7369f6f32ef480d1afa28cfb6d3e86c8. Lies `erkundung/n2n/begleitchat-lesenotiz-n4-delta-zwei.md` (Abschnitt „Stand“), `erkundung/n2n/chatgpt-n4-delta-zwei.md` (deine Vorarbeit, §§1 bis 3), `erkundung/n2n/chatgpt-n4-gleichheitsfall-delta.md` (§3) und `erkundung/chatgpt-425-geschlossene-beweisfassung.md` (§§6 und 7, Sätze Z, A, B, C).

**Lage:** Bei Länge 6m + 1 gilt δ ≤ 1. Für m = 6 und 7 bleiben fünf Zahlenprofile (ρ, l, h, δ), alle mit δ = 1 und dim D = 1: bei m = 6 (3, 5, 8, 1), (3, 6, 9, 1), (3, 7, 9, 1), (3, 7, 10, 1), bei m = 7 (4, 8, 11, 1). Bei dim D = 1 greifen (P_s), H-Kern und (Qshort) nicht. Verfügbar sind das Matrixbüschel (MP) für jede Kombination von f₂, f₃ (einschließlich C₂B₃ + C₃B₂ = 0), die Defektbilanz, (S_y) und (QS) für das eine y ∈ D, (C) für y ∈ D, sowie die Sätze B und C der ⟨4,2,5⟩-Fassung, die dort genau den Fall ρ = 3, δ = 1, dim D = 1 bzw. dim D ≥ 1 behandeln.

**Ziel (nur eins, Beweis):** Schließe diese fünf Profile aus.

**Teilfragen (höchstens zwei):**

1. **Ausschluss.** Übertrage, was von den Sätzen B und C auf m = 6, 7 trägt, oder nutze die neuen Büschelrelationen. Beweis oder genau benannte erste Stelle, die nicht trägt. Ein Ausschluss nur für m = 7 oder nur für ρ = 3 ist ein brauchbares Teilergebnis.
2. **Nur wenn Teilfrage 1 scheitert:** Welche Struktur hätte ein Verfahren in einem der fünf Profile (Lage von D, Rang der C_i, B_i)? Eine kurze Normalform je Profil.

**Abbruchregel:** Schließt Teilfrage 1 nicht, liefere den Zwischenstand mit der offenen Stelle und geh zu Teilfrage 2. Schließt auch Teilfrage 2 nicht nach dem ersten Ansatz, liefere den Zwischenstand. Kein m ≥ 8, kein Abstieg, keine Rechnersuche, kein Lean, keine Arbeit an m = 5.

**Form:** Markdown-Datei `erkundung/n2n/chatgpt-n4-kleine-kerne.md`. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Absätze markiert als „hergeleitet“, „übernommen (Quelle)“ oder „offen“; Quellen mit Commit bzw. Abrufdatum. Keine Kontaktaufnahme, keine Einreichung.

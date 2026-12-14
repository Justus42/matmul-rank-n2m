Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: Fast-Gleichheitsfall dim D = m − 6 bei ⟨4,2,m⟩

Repo (nur lesen): github.com/Justus42/matmul-rank-n2m, Lesestand 393177cbb8ae7d4f8089bcbbb333a00f2cc8d39c. Lies `erkundung/n2n/chatgpt-n4-gleichheitsfall-delta.md` (deine Vorarbeit), `erkundung/n2n/chatgpt-n4-gleichheitsfamilie.md` (§§2 bis 3) und `erkundung/n2n/begleitchat-lesenotiz-n4-gleichheitsfall-delta.md` (Abschnitt „Stand nach diesem Schritt“).

**Lage:** Der Gleichheitsfall dim D = m − 5 ist für m ≥ 7 ausgeschlossen. Ab m = 8 liegt der größte Teil des Rests bei dim D = m − 6, also dim U = 6 für U = Y/D; dort hat 𝒜 ⊙ b(D) in ℬ nach (P_s) höchstens Kodimension 1. Häufigste Profile: ρ = 3, δ = 2 und ρ = 4, δ = 1. Allgemein gültig bleiben (C), H-Kern (dim ker H̃ = 18 − h), (Qshort), (S_t) und das Matrixbüschel (MP) mit t ≤ ρ. Was fehlt, ist (Gspan): U ist nur noch bis auf höchstens eine Dimension von den G_i(D) und dem Bild von D aufgespannt.

**Ziel (nur eins, Beweis):** Schließe für m ≥ 8 alle Profile bei Länge 6m + 1 aus, in denen dim D = m − 6 gilt.

**Teilfragen (höchstens zwei):**

1. **Ausschluss.** Ersetze (Gspan) durch die Aussage mit Kodimension höchstens 1 und übertrage (SS), den H-Kern und den Büschelschluss. Beweis oder genau benannte erste Stelle, die nicht trägt. Ein Ausschluss nur für ρ = 3, δ = 2 oder nur für ρ = 4, δ = 1 ist ein brauchbares Teilergebnis.
2. **Nur wenn Teilfrage 1 scheitert:** Welche Zahlenwerte (ρ, δ, l, h, t, q) lässt die abgeschwächte Fassung zu? Eine Zeile je Fall.

**Abbruchregel:** Schließt Teilfrage 1 nicht, liefere den Zwischenstand mit der offenen Stelle und geh zu Teilfrage 2. Schließt auch Teilfrage 2 nicht nach dem ersten Ansatz, liefere den Zwischenstand. Keine Profile mit dim D ≤ m − 7, keine kleinen Kerne bei m = 6, 7, kein Abstieg, keine Rechnersuche, kein Lean, keine Arbeit an m = 5.

**Form:** Markdown-Datei `erkundung/n2n/chatgpt-n4-fastgleichheit.md`. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Absätze markiert als „hergeleitet“, „übernommen (Quelle)“ oder „offen“; Quellen mit Commit bzw. Abrufdatum. Keine Kontaktaufnahme, keine Einreichung.

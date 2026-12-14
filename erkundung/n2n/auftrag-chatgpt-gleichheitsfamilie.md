Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: Gleichheitsfamilie ρ = 5, δ = 0 bei ⟨4,2,m⟩

Repo (nur lesen): github.com/Justus42/matmul-rank-n2m, Lesestand fef2a9f83e1770a636088250ce1951c0042231ac. Lies `erkundung/n2n/chatgpt-n4-mehrkern.md` (deine Vorarbeit), `erkundung/n2n/begleitchat-lesenotiz-n4-mehrkern.md` (Abschnitt „Neue Schnittstelle“), `erkundung/n2n/chatgpt-n4-abstieg.md` (§1) und `erkundung/chatgpt-425-geschlossene-beweisfassung.md` (§§2 bis 4, insbesondere die polare Rückkehridentität (R) und die Brent-Gleichungen (Br)).

**Lage:** Bei Länge 6m + 1, δ = 0 und ρ = 5 (möglich ab m = 8) ist s = dim D = m − 5, und aus (P_s) folgt die Gleichheit 𝒜 ⊙ b(D) = ℬ, also Y = Σ_{y∈D} E_y(X). Dein Polynommodell zeigt, dass (SN), (S_y), Linearität und (QS) diese Gleichheit zulassen. Ein Widerspruch muss also aus (R) mit dem Ausgabekanal W, aus den Brent-Gleichungen oder aus Yangs Gleichung (1) und der Sternabschätzung (S) kommen.

**Ziel (nur eins, Beweis):** Schließe für alle m ≥ 8 die Profile mit δ = 0 und ρ = 5 bei Länge 6m + 1 aus.

**Teilfragen (höchstens zwei):**

1. **Ausschluss.** Nutze die Gleichheit 𝒜 ⊙ b(D) = ℬ zusammen mit (R) (wende W auf Produkte μ_y ⊙ a(x) ⊙ b(y′) oder deren Ableitungen an) oder mit (1) und (S). Beweis oder genau benannte erste Stelle, die nicht trägt. Ein Ausschluss nur für m = 8 (Profil (ρ, l, h, δ) = (5, 9, 12, 0)) ist ein brauchbares Teilergebnis.
2. **Nur wenn Teilfrage 1 scheitert:** Welche Bedingung müsste ein Ausgabekanal W erfüllen, damit das Polynommodell aus §3 deiner Vorarbeit (mit s = 3, m = 8) die Identitäten (8) und (R) der Gesamtfassung erfüllt? Ist sie erfüllbar? Rechnung nur symbolisch.

**Abbruchregel:** Schließt Teilfrage 1 nicht, liefere den Zwischenstand mit der offenen Stelle und geh zu Teilfrage 2. Schließt auch Teilfrage 2 nicht nach dem ersten Ansatz, liefere den Zwischenstand. Kein Zweig δ ≥ 1, kein ρ ≥ 6, kein Abstieg, keine Rechnersuche, kein Lean, keine Arbeit an m = 5.

**Form:** Markdown-Datei `erkundung/n2n/chatgpt-n4-gleichheitsfamilie.md`. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Absätze markiert als „hergeleitet“, „übernommen (Quelle)“ oder „offen“; Quellen mit Commit bzw. Abrufdatum. Keine Kontaktaufnahme, keine Einreichung.

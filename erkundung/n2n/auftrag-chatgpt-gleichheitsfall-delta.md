Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: Gleichheitsfall dim D = m − 5 bei δ ≥ 1, ⟨4,2,m⟩

Repo (nur lesen): github.com/Justus42/matmul-rank-n2m, Lesestand 35fe5c91c758b76c8e3741d798ccfb9edee06f4d. Lies `erkundung/n2n/chatgpt-n4-gleichheitsfamilie.md` (deine Vorarbeit), `erkundung/n2n/begleitchat-lesenotiz-n4-gleichheitsfamilie.md` (Abschnitt „Übertragung auf andere Profile“) und `erkundung/chatgpt-425-geschlossene-beweisfassung.md` (§3, Definition von δ und D).

**Lage:** Nach (K5) gilt s = dim D ≤ m − 5. Bei s = m − 5 folgt aus (P_s) die Gleichheit 𝒜 ⊙ b(D) = ℬ, also wie in deiner Vorarbeit (G) und dim U = 5 für U = Y/D. Ab m = 7 ist ein großer Teil der verbliebenen Profile bei Länge 6m + 1 so ein Gleichheitsfall (bei m = 8 neun von fünfzehn), aber mit δ ≥ 1 (vor allem ρ = 3, δ = 1, wo s = m − 5 erzwungen ist). Kopplung (C), H-Kern-Lemma und (Qshort) gelten unverändert. Was fehlt: Bei δ ≥ 1 ist D nicht der Kern von F₁, also ist f₁ auf U nicht injektiv; genau das benutzt dein Fall m = 8.

**Ziel (nur eins, Beweis):** Schließe für m ≥ 7 alle Profile bei Länge 6m + 1 aus, in denen dim D = m − 5 und δ ≥ 1 gilt.

**Teilfragen (höchstens zwei):**

1. **Ausschluss.** Übertrage dein Argument aus §§2 bis 4 (Kopplung, innerer Kern, Stern modulo I) auf den Fall δ ≥ 1 mit dim U = 5. Beweis oder genau benannte erste Stelle, die nicht trägt. Ein Ausschluss nur für ρ = 3, δ = 1 ist ein brauchbares Teilergebnis.
2. **Nur wenn Teilfrage 1 scheitert:** Welche zusätzliche Größe (etwa der Rang von f₁ auf U, die Lage von N = ker F₁ zu D) müsste man kennen, und welche Werte lässt (1, S) dafür zu?

**Abbruchregel:** Schließt Teilfrage 1 nicht, liefere den Zwischenstand mit der offenen Stelle und geh zu Teilfrage 2. Schließt auch Teilfrage 2 nicht nach dem ersten Ansatz, liefere den Zwischenstand. Keine Profile mit dim D < m − 5, kein Abstieg, keine Rechnersuche, kein Lean, keine Arbeit an m = 5.

**Form:** Markdown-Datei `erkundung/n2n/chatgpt-n4-gleichheitsfall-delta.md`. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Absätze markiert als „hergeleitet“, „übernommen (Quelle)“ oder „offen“; Quellen mit Commit bzw. Abrufdatum. Keine Kontaktaufnahme, keine Einreichung.

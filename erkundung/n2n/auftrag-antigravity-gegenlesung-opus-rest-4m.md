Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Antigravity (Gemini 4 Hydrogen, Reasoning hoch): Gegenlesung der Opus-Restberichte zu ⟨4,2,8⟩ und ⟨4,2,9⟩

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies zuerst `CLAUDE.md` (Regeln 3, 5, 6, 9, 11).

## Gegenstand

Gegenstand sind drei Berichte von Claude Code (Opus) unter `erkundung/n2n/`: `opus-rest-4m-m9.md`, `opus-rest-4m-runde2.md` und `opus-rest-4m-runde3.md`. Sie schließen in Prosa aus:

- bei m = 9: (6,10,15,1,1), (6,10,15,1,2), (6,11,16,1,1) und (6,11,16,1,2) ganz, bei (7,11,16,0,2) die Zweige q = 5 und q = 7 sowie Teile von q = 6;
- bei m = 8: die Zweige q = 4 von (6,8,13,0,2), (6,10,15,1,0) und (6,10,15,1,1).

Prüfe jeden Ausschluss. Besonders:

1. `opus-rest-4m-m9.md` §2, **HH9**: Hülle R⁺, ρ ≤ ρ⁺ ≤ ρ + e, Gleichheitsfall bei ρ⁺ = 7 und Übertragung in die echte Auswertung.
2. Ebenda §3, **GL**: Dualisierungsschritt und Halbstetigkeit auf Gr(2, k⁴).
3. Ebenda §4, **KZ**: Scheibeninjektivität, Kommutationsbilanz, Syzygienschranke, Fall l = 10, d = 19 (Pfaff-Form, auch in Charakteristik 2). Die Rechenkontrolle über GF(2) und GF(3) in §6 ersetzt keinen Beweis.
4. Ebenda §5.1, **AG9**: die Übertragung von 4210 Schlupf eins §3.3 auf m = 9.
5. `opus-rest-4m-runde2.md` §3, **SJ** und Folgerung **PR**. Beide hast du schon nachgerechnet (`antigravity-rest-4m-m8-rho6.md` §1); prüfe hier nur ihren Einsatz in §§4–5.
6. `opus-rest-4m-runde3.md` §2 und §3: **WZ**, **BT**, die Hüllenfassung von PR (e ≥ 3) und der Ausschluss in den Zweigen γ = 0 und γ = 1 mit dim S = 2.

Die dort als übernommen und gegengelesen gekennzeichneten Eingänge (Familie, 4210–4215, Pakete A8 und A9) sind nicht Gegenstand. Lies keine Dateien mit dem Präfix `begleitchat-` und keine anderen Gegenlesungen dieser drei Berichte; deine Lesung soll unabhängig sein.

## Form

Arbeite in Teilschritten, in der Reihenfolge der Prüfpunkte. Schreibe deinen Bericht selbst als `erkundung/n2n/antigravity-gegenlesung-opus-rest-4m.md` ins Repo; erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“

Der Bericht enthält ein Gesamturteil und je Prüfpunkt ein Urteil: trägt, trägt mit Reparatur oder Lücke. Nenne jeweils die erste Lücke und, wo möglich, eine Reparatur. Am Ende steht eine Tabelle der Zustände, die nach deiner Lesung geschlossen sind.

Arbeite auf einem eigenen Branch von `main` und öffne einen Pull Request an `main`, mit einem Titel ohne Urteil. Ändere keine anderen Dateien. Keine Mails, keine Posts, keine Einreichung.

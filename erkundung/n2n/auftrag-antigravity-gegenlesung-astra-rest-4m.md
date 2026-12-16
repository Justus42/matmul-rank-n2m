Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Antigravity (Gemini 4 Hydrogen, Reasoning hoch): unabhängige Gegenlesung Astra, Reste ⟨4,2,8⟩ und ⟨4,2,9⟩

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies zuerst `CLAUDE.md` (Regeln 3, 5, 6, 9, 11).

## Gegenstand

Der Bericht `erkundung/n2n/codex-astra-rest-4m.md` (Codex, Astra 6.3) behauptet in sehr knapper Prosa, dass die sieben letzten offenen Zustände bei ⟨4,2,8⟩ und ⟨4,2,9⟩ fallen. Damit wäre R ≥ 6m + 3 auch für m = 8 und m = 9 hergeleitet. Prüfe streng und schreibe jede knappe Stelle aus.

Prüfpunkte:

1. **§2.1:** Symmetrie der Rückkehr auf allen Zeilen, konstante Vielfache λ_t, Zerlegung (2), gleiche Q_t, (3) und dim ker E ≤ 2 über B4, auch in Charakteristik 2.
2. **§2.2:** Gelten die Voraussetzungen von §2.1 in allen vier Fällen?
3. **§3:** die Fälle dim S = 1 und dim S = 2 bei (7,11,16,0,2), dazu der Anstieg des Paarrangs auf 7.
4. **§4.1:** das Zähllemma samt Geometrie der Schnittpunkte.
5. **§4.2:** (6,10,15,1,s), insbesondere e ≤ 2, g = 14 − e und die Fälle d = 4, 5, 6.
6. **§5:** (7,10,16,0,1), insbesondere die rationale Faserabbildung vom Grad ≤ 1, die beiden Alternativen und die Endzählungen.
7. Die Programme unter `erkundung/n2n/codex-astra-rest-4m/`: Was testen sie?

Die Eingänge, die Astra übernimmt, stammen aus `antigravity-rest-4m-m8*.md` und `opus-rest-4m-*.md`. Deine eigene Gegenlesung `antigravity-gegenlesung-opus-rest-4m.md` darfst du benutzen. Lies keine Dateien mit dem Präfix `begleitchat-` und keine andere Gegenlesung von `codex-astra-rest-4m.md`. Deine Lesung soll unabhängig sein.

## Form

Arbeite in Teilschritten, in der Reihenfolge der Prüfpunkte. Schreibe deinen Bericht selbst als `erkundung/n2n/antigravity-gegenlesung-astra-rest-4m.md` ins Repo. Die erste Zeile lautet „Außerhalb der Stufen, ungeprüft, kein Status.“

Der Bericht beginnt mit einem Gesamturteil. Danach folgt je Prüfpunkt ein Urteil (trägt, trägt mit Reparatur oder Lücke) mit der ersten Lücke. Am Ende steht eine Tabelle der Zustände, die nach deiner Lesung noch offen sind.

Lege einen eigenen Branch von `main` an und öffne einen Pull Request an `main`, mit einem Titel ohne Urteil. Ändere keine anderen Dateien. Keine Mails, keine Posts, keine Einreichung.

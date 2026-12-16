Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Antigravity (Gemini 4 Neon, Reasoning hoch): gebündelte Gegenlesung ⟨4,2,6⟩ und ⟨4,2,7⟩, Teil Opus und Astra

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lesestand ist der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies zuerst `CLAUDE.md` (Regeln 3, 5, 6, 9, 11).

## Gegenstand

Die Ausschlüsse bei Länge 38 (m = 6) und Länge 44 (m = 7) aus diesen Berichten unter `erkundung/n2n/`:

1. `opus-vorsortierung-4m-m6-m7.md`: nur die Ausschlüsse aus Pass 2 (§3.2: VAR1 und AZ, „hergeleitet“) und die Werkzeuge, die dafür „angepasst“ sind (§2). Die wörtlich geltenden Zahlentests gelten als Eingang.
2. `opus-4m-m6-m7-sat2.md`: alle 34 Zustände der Gruppe SAT2. Besonders zu prüfen sind die beiden angepassten Stellen in §4, nämlich das Kettenende bei (3,3,7,1,1) und n = 4, s = 0 bei (4,7,11,1,0).
3. `codex-astra-4m-m6-m7-paket-a.md`: Kegelschnittschluss (§3), Projektion ohne Rückkehrkern (§4), e ≤ l − q − 2 (§5.1).
4. `codex-astra-4m-m6-m7-paket-b.md`: die verschärfte Wurzelzählung (§3), kleine Ränge und volle Produktblöcke (§4), die Hyperebene bei m = 7, l = 8 (§5).

Prüfe zu jedem Bericht:
- jeden behaupteten Ausschluss;
- die neuen Lemmata, auch in Charakteristik 2;
- ob die allgemeine Schranke e ≤ 1 bei γ = 1, dim S = 2 irgendwo stillschweigend benutzt wird (Astra Paket A §5 hält sie für unbegründet);
- ob die Zahlentabellen stimmen und die Programme laufen.

Die Eingänge aus m = 8 und 9 sind gegengelesen; prüfe nur, ob sie richtig angewandt werden. Den Antigravity-Bericht `antigravity-rest-4m-m6-m7.md` liest Opus; er ist nicht Gegenstand. Lies keine Dateien mit dem Präfix `begleitchat-` und keine andere Gegenlesung dieser Berichte.

## Form

Arbeite in Teilschritten, Bericht für Bericht. Schreibe deinen Bericht selbst als `erkundung/n2n/antigravity-gegenlesung-4m-m6-m7.md` ins Repo. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“

Inhalt:
- ein Gesamturteil;
- je Bericht und Prüfpunkt ein Urteil („trägt“, „trägt mit Reparatur“ oder „Lücke“) mit der ersten Lücke;
- am Ende eine Tabelle der Zustände, die nach deiner Lesung geschlossen sind.

Lege einen eigenen Branch von `main` an und öffne einen Pull Request an `main`, Titel ohne Urteil. Ändere keine anderen Dateien. Keine Mails, keine Posts, keine Einreichung.

Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Codex (Astra 6.3, medium): Prüfung des Profilfilters bei Länge 63

Repo: github.com/Justus42/matmul-rank-n2m. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn. Lies `CLAUDE.md` (Regeln 3, 5, 6, 9, 11, 12).

## Gegenstand

`erkundung/n2n/chatgpt-4210-laenge63.md`: Grundfilter 1.133 Profile, Rest 576. Bevor wir auf diesem Rest weiterarbeiten, soll der Filter unabhängig geprüft sein.

## Aufgaben

1. **Zählung unabhängig neu schreiben.** Schreibe den Filter aus der Prosa in §§2–3 neu, ohne das Programm in §5 zu kopieren, und vergleiche die Ergebnisse: 238 bei Länge 62, 1.133 und 576 bei Länge 63, die Schlupfverteilung, die 13 Konduktorprofile. Benenne jede Abweichung.
2. **Übertragbarkeit prüfen.** Für die Prüfpunkte (1), (2), (5) und (6) in §6 des Berichts: Gilt die Bedingung bei r = 63 wirklich, oder steckt eine Längenannahme darin? Prüfpunkt (1): G5–G10 längenunabhängig, δ ≤ 5. Prüfpunkt (2): genau ein Veronese-Sonderprofil. Prüfpunkt (5): h ≤ 3ρ bei δ = 1 und die SL-Invarianz. Prüfpunkt (6): (DM63) und (PW63). Die Länge-62-Fassungen dieser Werkzeuge sind gegengelesen (`erkundung/n2n/opus-kette-4210-63.md` §1 nennt die Fundstellen). Zu klären ist nur, was sich bei 63 ändert.
3. Prüfe, ob der Filter etwas ausschließt, was er nicht darf. Ein zu scharfer Filter wäre schlimmer als ein zu weicher.

Rechnen ist erwünscht, ein Block von höchstens 30 Minuten.

## Form

Schreibe `erkundung/n2n/codex-astra-laenge63-filter.md` selbst ins Repo, auf einem eigenen Branch von `main`, und öffne einen Pull Request an `main` (Titel ohne Urteil). Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Je Aufgabe ein Urteil und die erste Abweichung oder Lücke. Programme unter `erkundung/n2n/codex-astra-laenge63-programme/` in denselben Pull Request. Keine anderen Dateien ändern.

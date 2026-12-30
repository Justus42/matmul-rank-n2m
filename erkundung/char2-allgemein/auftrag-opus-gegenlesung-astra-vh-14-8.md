Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus): Gegenlesung von Astras Brücke zwischen 14.8 in (V-h) und der älteren 14.8-Kette

Auftragsnummer: `opus-gegenlesung-astra-vh-14-8`. Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lies zuerst `CLAUDE.md`. Ändere nur deine Zieldatei.

## Gegenstand

`erkundung/moonshots/astra-vh-14-8.md` mit Prüferordner `erkundung/moonshots/astra-vh-14-8/` (vom Begleitchat nachgelaufen, nicht gegengelesen).

Astra behauptet: Die Hängestellen H1 und H3 aus deinem Bericht `erkundung/char2-allgemein/opus-vh-14-8.md` fallen bei a_Ω = 3, 4. Das gilt **bedingt auf die ältere 14.8-Kette** vom 23. bis 25.12. (`chatgpt-14-8-*.md`, `codex-14-8-schluss.md`, `opus-14-8-*.md`). Diese Kette ist gegengelesen (`opus-gegenlesung-14-8-teil.md`, `opus-gegenlesung-14-8-zwei.md`, `antigravity-gegenlesung-14-8.md`), aber mit offenen Eingängen (DV §2, §6.3, §8.2, codex-14-8-schluss §2). Die Brücke ist die Übersetzung in Astras §5: H(v) = M_s, H₀ = M₀, V_H = T, h = 5 + j, c = n₀, D = a_Ω.

Zum Vergleich: dein Bericht `opus-vh-14-8-injektiv.md` (H2, nicht gegengelesen). Er findet Überlebende der linearen Tests mit Gegenmodellen.

## Teil 1: Urteil (zuerst und vollständig)

Prüfe diese Punkte. Gib je Punkt ein Urteil: trägt, trägt mit Präzisierung, trägt nicht. Bei „trägt nicht“ nenne die genaue Stelle.

- (a) Die Übersetzung in §5: Beschreiben die (V-h)-Lage bei 14.8 und die Lage der älteren Kette wirklich dasselbe Objekt? Gilt die Zuordnung der Tupel (d_Ω, q_Ω, u) vollständig?
- (b) §§1–2: Bedingung b ≥ 27 − a_Ω − ε und die Rangtafel; die Reduktion der Preis-1-Bahnen auf zwei Modelle.
- (c) §§3–4: Punktzerlegung bei a_Ω = 4, die zweite Ausgaberelation, der Ausschluss der sechs Restinstanzen.
- (d) H3 in §5: j ≤ dim ev_v K₁ und der Fall D = 4.
- (e) **H2:** Deckt die ältere Kette über die Tupelzuordnung auch den injektiven Fall ab, für den du Überlebende mit Gegenmodellen gefunden hast? Wenn ja: Wo scheitern deine Gegenmodelle aus `opus-vh-14-8-injektiv.md` E6 in der älteren Kette? Wenn nein: Was fehlt?
- (f) Welche offenen Eingänge der älteren Kette (DV §2, §6.3, §8.2, codex §2) trägt Astras Schluss weiter? Sind sie inzwischen geschlossen?
- (g) Prüferordner: `run.sh` laufen lassen, Rückgabecode, Laufzeit, Referenzen gleich, Gegenproben.

Am Ende eine Zeile: Ist 14.8 bei a_Ω = 3, 4 nach deinem Urteil **bedingt auf die ältere Kette** vollständig ausgeschlossen, und welche Voraussetzungen bleiben?

## Teil 2: Was sich ergibt (höchstens drei vermutete Punkte)

Neue Ideen, übersehene Werkzeuge oder nächste Fragen. Keine ausgeführten Beweise.

## Lieferung

- Datei `erkundung/char2-allgemein/opus-gegenlesung-astra-vh-14-8.md`, eigener Zweig, Pull Request gegen `main`. Der Titel beginnt mit der Auftragsnummer.
- Kennzeichnung [H], [N], [Ü], [V].
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.

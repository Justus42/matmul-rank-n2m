Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5): Gegenlesung der beiden ⟨5,2,5⟩-Restberichte (T und V)

Repo: github.com/Justus42/matmul-rank-n2m, Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 9, 11).

## Gegenstand

- `erkundung/n2n/chatgpt-525-rest-t.md`: Sieben der elf T-Profile fallen (06, 07, 35, 48, 49, 50, 64). Offen bleiben 10, 52 und 63; ID 21 bleibt nur in Charakteristik 2.
- `erkundung/n2n/chatgpt-525-rest-v.md`: 76 und 79 fallen. Offen bleiben 71, 75, 78, 80, 81 und 82, jeweils mit eingeschränkten Zweigen.

Prüfe die Punkte aus §5 beider Berichte, besonders:

- **T:** (PQS) mit (PR) für bewegte Rückkehrräume, auch in Charakteristik 2; (SL5) mit Sylvester-Schluss und Irreduzibilität; (CR) und der Schritt von (PAIR+) zu einer konstanten rechteckigen Rückkehr in §2.4; (RK1); (SLQ) mit dem Korrekturterm der stabilen Konduktorlinie und der Injektivität von α in §3.4; (CF); die Reduktion von ID 21 auf (INS), ohne Ableitung über eine inseparable Erweiterung.
- **V:** (C23) und (CONE) für beliebige konstante Oberräume, darunter die Unabhängigkeit der drei Koeffiziententensoren und die rechte Fassung von (CONE=) in Charakteristik 2; die Schlüsse für ID 75 und 78 im Verhältnis zur Reparatur in deiner Gegenlesung `erkundung/n2n/opus-gegenlesung-525-werkzeuge.md` §2.4; (C-STAR) und (C-PW).

Lass beide Zählprogramme laufen. Prüfe, dass jede Ausschlussregel einer bewiesenen Aussage entspricht, und rechne die gemeinsame Restliste aus.

## Form

Datei `erkundung/n2n/opus-gegenlesung-525-rest-tv.md`. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Ein Gesamturteil je Bericht und je Prüfpunkt die erste Lücke mit Reparatur, falls nötig. Am Ende die gemeinsame Restliste (ID, Zweige Δ/γ, Körperbedingung). Rechnen erlaubt, ein Block von höchstens 30 Minuten. Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil. Keine Änderung an anderen Dateien.

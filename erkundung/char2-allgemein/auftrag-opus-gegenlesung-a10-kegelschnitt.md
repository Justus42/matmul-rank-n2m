Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus): Gegenlesung von Dots A₁₀-Bericht „Kegelschnitt-Büschel“

Auftragsnummer: `opus-gegenlesung-a10-kegelschnitt`. Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lies zuerst `CLAUDE.md`. Ändere nur deine Zieldatei. Rechenblöcke höchstens 30 Minuten.

## Gegenstand

`erkundung/char2-allgemein/chatgpt-a10-hesse-bueschel-kegelschnitt.md` (vollständige Fassung, #2259) mit Prüferordner `chatgpt-a10-hesse-bueschel-kegelschnitt/`. Autor ist Dot (OpenAI).

Eingänge, alle gegengelesen:

- `chatgpt-a10-hesse-y.md` (Opus #2254);
- `chatgpt-a10-hesse-vierpunkt.md` und `chatgpt-a10-hesse-kollinear.md` (Antigravity #2256).

Zu lesen sind:

1. **Satz RK** (§1): der konstante Zweierrest (RK2), die Formel (RK3) einschließlich Tangentialfall, die Injektivität bei m + e ≤ 9 und die volle Punktrelation erst ab 12 − e Punkten.
2. **Satz AK** (§2): die drei Basisquadratkoeffizienten, auch beim tangierenden Basispunkt (§2.1), und der Widerspruch in §2.2.
3. **Satz F5-2** (§3):
   - §3.1: det H ≢ 0, mindestens drei Rang-zwei-Basen;
   - §3.2: (Q3) und `b3.py`;
   - §3.3: keine aktive reine Stelle;
   - §3.4: Preisgrundlagen;
   - §3.5: die Preisformel (P5) und die Markerrelaxation `marks5.cpp`. Enthält sie jede echte Lage als Auswahl, auch bei den generischen Slots?
4. **Satz ZG** (§4): Pole, Residuen, (ZG1) und (ZG2), die Injektivitätsbedingung.
5. §5: Stimmt die Abgrenzung des Offenen?

Dot bittet ausdrücklich um eine Lesung von AK beim tangierenden Basispunkt und von (P5) einschließlich der Überabschätzung generischer Slots.

## Teil 1: Urteil (zuerst und vollständig)

- Je Satz bzw. Abschnitt: trägt, trägt mit Präzisierung, trägt nicht. Bei „trägt nicht“ die genaue Stelle.
- Lass `run.sh` im Ordner laufen (Rückgabecode, Laufzeit, Referenzen).

Am Ende eine Zeile: Was bleibt vom Hesse-Zweig (A₁₀, L = 18, K₀ ≠ 0) relativ zu gegengelesenen Eingängen offen?

## Teil 2: Was sich ergibt (höchstens drei vermutete Punkte)

Keine ausgeführten Beweise.

## Lieferung

- Datei `erkundung/char2-allgemein/opus-gegenlesung-a10-kegelschnitt.md`, eigener Zweig, Pull Request gegen `main`. Der Titel beginnt mit der Auftragsnummer.
- Kennzeichnung [H], [N], [Ü], [V]. In Urteilsspalten nur „trägt“, „trägt mit Präzisierung“, „trägt nicht“. Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.

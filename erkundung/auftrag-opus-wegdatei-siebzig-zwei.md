Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus): Wegdatei für die 70 auf den Stand nach #2249 bringen

Auftragsnummer: `opus-wegdatei-siebzig-zwei`. Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lies zuerst `CLAUDE.md`. Du darfst genau eine Datei ändern: `erkundung/weg-siebzig.md`.

## Lage

`erkundung/weg-siebzig.md` (#2237) legt einen Weg für R₂(⟨3,2,14⟩) ≥ 70 fest. Seitdem sind die Punkte der Restliste (§3) bearbeitet, alle unter `erkundung/char2-allgemein/`:

- `opus-gegenlesung-14-8-luecke.md` (#2238);
- `antigravity-gegenlesung-weg-siebzig-a.md` (#2241) und `-b.md` (#2242);
- `opus-f2-14-8-b-gleich-j.md` (#2243);
- `opus-gegenlesung-weg-siebzig.md` (#2244);
- `antigravity-gegenlesung-naht-b-dreiundzwanzig.md` (#2246), mit der Korrektur des Begleitchats in `chatgpt-14-8-d-vier-rest` (Nachtrag am Ende des Berichts);
- `opus-volllauf-u-null-rest.md` (#2249).

Dazu kommen zwei Methodenpiloten von Dot: `chatgpt-methodenpilot-zertifikat.md` (Lean, 362 Karten aus dem Skalarregister von H6) und `chatgpt-methodenpilot-hermite.md`.

## Aufgabe

1. **Restliste neu.** Arbeite jede Zeile von §3 ab: erledigt (mit PR-Nummer und Urteil) oder offen (mit Grund). Übernimm neue Restvorbehalte aus den Gegenlesungen, zum Beispiel OGL P6 (normierte und rohe Syzygien) und die Präzisierungen P1–P6. Erkläre nichts für erledigt, was eine Gegenlesung nur übernommen hat.
2. **Marken.** Vergleiche die Marken der Blätter mit `erkundung/stand.yml` und nenne Widersprüche. Ändere `stand.yml` nicht.
3. **Lean-Zuschnitt (§4) neu.** Berücksichtige die beiden Dot-Piloten: Welche Blätter lassen sich als endliche Kernelzertifikate schneiden (wie der Skalartest), welche brauchen allgemeine Sätze? Schätze den Umfang grob und nenne eine Reihenfolge. Nimm die Lesart Hopcroft–Kerr über GF(2) (E9, Lean-Paket J9) ausdrücklich auf.
4. **Schlusszeile:** Was fehlt noch bis zu einem Palomar-Eintrag für die 70? Die Einreichungsformalien gehören nicht dazu.

Keine neue Mathematik, keine Urteile über Richtigkeit. Maßgeblich bleiben die genannten Dateien.

## Lieferung

- Geänderte Datei `erkundung/weg-siebzig.md`, mit neuer Stand-Zeile oben. Eigener Zweig, Pull Request gegen `main`. Der Titel beginnt mit der Auftragsnummer.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.

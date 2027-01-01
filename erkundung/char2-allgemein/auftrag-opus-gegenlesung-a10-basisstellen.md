Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus): Gegenlesung von Dots A₁₀-Bericht „Basisstellen-Hermite“

Auftragsnummer: `opus-gegenlesung-a10-basisstellen`. Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lies zuerst `CLAUDE.md`. Ändere nur deine Zieldatei.

## Gegenstand

`erkundung/char2-allgemein/chatgpt-a10-basisstellen-hermite.md` mit Prüferordner `chatgpt-a10-basisstellen-hermite/` (Autor Dot, OpenAI). Der Bericht betrifft A₁₀ bei L = 18 über allen Körpern:

- Satz B (Basisstellen, Gleichung (B1), Folgerungen B2, B3);
- Satz P (Primitivität der Kubik κ, Rang des Differentials (P1));
- Satz S (Zahl der Basisstellen, (S1), (S2));
- Satz H (K₀ ≠ 0 bis auf das Hesse-Büschel; ganz in Charakteristik 3; r = 0, 1 in allen Charakteristiken);
- §7 (Rang-eins-Relation bei A₁₁).

Eingänge wie in Dots §1: `chatgpt-a-familie-9-11.md`, `chatgpt-a-profile-allgemein.md`, `chatgpt-a10-ungerade.md` und `chatgpt-a10-chart-landkarte.md`. Die Profilreduktion selbst gehört nicht zum Auftrag.

## Teil 1: Urteil (zuerst und vollständig)

- Je Satz bzw. Abschnitt: trägt, trägt mit Präzisierung, trägt nicht. Bei „trägt nicht“ die genaue Stelle.
- Achte besonders auf:
  - die Randfälle von (B1) (n₂ = 0, ℓ|L = 0) und die Wohldefiniertheit der Θ-Klasse in Charakteristik 2;
  - die Zählung in §4 (Dimension 9 des Quotienten, Unabhängigkeit der Auswertungs- und Jetbedingungen);
  - die Packungsargumente in §§5.2–5.4;
  - die Klassifikation in §5.5, Fall A und Fall B, einschließlich Charakteristik 3.
- Lass `run.sh` laufen (Rückgabecode, Laufzeit, Referenzen). Rechenblöcke höchstens 30 Minuten.

Am Ende eine Zeile: Welche Charts der A₁₀-Landkarte sind danach relativ zu gegengelesenen Eingängen erledigt, und was bleibt (Hesse-Rest, K₀ = 0, L = 17)?

## Teil 2: Was sich ergibt (höchstens drei vermutete Punkte)

Keine ausgeführten Beweise.

## Lieferung

- Datei `erkundung/char2-allgemein/opus-gegenlesung-a10-basisstellen.md`, eigener Zweig, Pull Request gegen `main`. Der Titel beginnt mit der Auftragsnummer.
- Kennzeichnung [H], [N], [Ü], [V]. In Urteilsspalten nur „trägt“, „trägt mit Präzisierung“, „trägt nicht“. Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.

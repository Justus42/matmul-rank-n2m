Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus): Trägt die Frobenius-Sättigung in (V-h)?

Auftragsnummer: `opus-vh-frobenius`. Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lies zuerst `CLAUDE.md`.

## Lage

- (V-h) ist laut `erkundung/lean-machbarkeit/opus-lean-sechzehner.md` §4 der größte Einzelhebel für Lean.
  - Klasse k = 1, g = 0, θ = 0 mit Profilen E₁₁, C₁₂, 14.7, 14.8, 15.9, 15.10.
  - Ziel ist h* ≥ 2, das heißt n = n₀.
  - Astra zeigt in `erkundung/moonshots/astra-verdrehung.md` die Verdrehung (gegengelesen von Antigravity). (V-h) selbst ist offen.
- Satz FS (Frobenius-Sättigung, `chatgpt-f2-x-drei-sieben.md` §3.1) ist gegengelesen von Antigravity (#2205, trägt mit Präzisierung). Er schließt aus W(t²) = W(t), dass ein Raum ein konstanter binärer Raum ist.
- Deine Landkarte (`opus-werkzeug-transfer.md` §4.3, Rang 4) vermutet: In (V-h) gibt es keine Verdrehung, also gilt die Frobenius-Invarianz vielleicht direkt. Dann gäbe FS einen zweiten Weg zu n = n₀.

## Ziel

Ein Ziel: **Entscheide, ob FS (oder sein Frobenius-Kern) in (V-h) greift und dort n = n₀ liefert.**

- Prüfe die Voraussetzungen von FS in (V-h): reine Erzeugung, voller Koeffizientenspann, Sättigung S_U = ker Keil. Wo fehlt eine davon? Lässt sie sich in (V-h) herleiten?
- Gelingt das: Führe den Schluss bis n = n₀ für die ganze Klasse oder für so viele der sechs Profile wie möglich.
- Gelingt es nicht: Nenne die genaue Bruchstelle mit einem kleinen Gegenmodell (nicht sättigender Raum mit den (V-h)-Eigenschaften).

Eingänge: Teil VII mit der Gegenlesung #2205, Astras Bericht und seine Gegenlesung, der KM-Bericht `erkundung/moonshots/claude/opus-theta-zwei-allgemein.md` und `lage-n2m.md`. R₂(14) und R₂(15) sind keine Eingänge.

**Abbruchregel:** Gibt es nach drei Ansätzen keinen Fortschritt, benenne die Hängestelle und hör auf. Rechenblöcke höchstens 30 Minuten.

## Lieferung

- Bericht `erkundung/char2-allgemein/opus-vh-frobenius.md` mit Ergebnistafel am Anfang.
- Falls gerechnet wird: Programme und Referenzen in `erkundung/char2-allgemein/opus-vh-frobenius/`:
  - POSIX-`run.sh`, Rückgabecode 0;
  - mindestens eine Gegenprobe.
- Gescheiterte Ansätze nach `versuche/`.
- Kennzeichnung [H], [N], [Ü], [V].
- Eigener Zweig, Pull Request gegen `main`. Der Titel beginnt mit der Auftragsnummer.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.

Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5): Über welchen Körpern gelten die Obergrenzen für ⟨4,2,m⟩, m = 6 bis 10?

Repo: github.com/Justus42/matmul-rank-n2m. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 9, 10, 11, 15).

## Hintergrund

Für ⟨4,2,m⟩ gilt R ≥ 6m + 3 ab m = 8, in Prosa und gegengelesen. Bei m = 8 träfe das die Obergrenze 51 aus dem Lille-Katalog, dann wäre R(⟨4,2,8⟩) = 51. Ob die Lille-Zerlegung über **jedem** Körper gilt, ist ungeprüft. Das ist der Lesebedarf L13 in `erkundung/n2n/opus-beweisfassung-4m-geruest.md`.

In `erkundung/stand.yml` stehen bei ⟨4,2,9⟩ und ⟨4,2,10⟩ schon Körperangaben: 58 bzw. 64 bei 2 ≠ 0, 59 bzw. 65 über jedem Körper. Die Quelle dieser Angaben ist dort genannt.

## Aufgabe

1. Beschaffe für ⟨4,2,m⟩ und seine Permutationen, m = 6, 7, 8, 9, 10, die besten veröffentlichten Zerlegungen. Nimm sie aus dem Lille-Katalog (fmm.univ-lille.fr) und, wo dort nichts steht, aus anderen öffentlichen Quellen wie Flip-Graph-Repos oder AlphaEvolve. Zu erwarten sind 39, 45, 51, 58, 64.
2. Prüfe jede Zerlegung exakt gegen die Brent-Gleichungen, mit rationaler bzw. ganzzahliger Arithmetik. Bestimme:
   - den Koeffizientenring, etwa ℤ, ℤ[1/2] oder einen endlichen Körper;
   - ob die Zerlegung modulo 2 und modulo 3 gültig bleibt, mit Nennern, die dort invertierbar sind.
3. Gibt es für m = 8 keine Zerlegung mit 51 über 𝔽₂: Suche **nicht** selbst, nenne nur, was die Quellen sagen.

## Ergebnis

Je m eine Tabelle: Länge, Quelle mit Datum, Koeffizientenring, gültig mod 2 (ja/nein), gültig mod 3 (ja/nein). Daraus folgt die Körperbedingung der Obergrenze.

## Regeln

- **Fremde Daten nach Lizenzregel 11.3:** Lege fremde Zerlegungsdateien nur ab, wenn ihre Lizenz das erlaubt. Sonst lege nur URL, Abrufdatum, SHA-256 und dein eigenes Prüfskript ab.
- Keine Fremdmodelle, keine Subagenten.
- Rechenblöcke höchstens 30 Minuten.

## Form

Bericht `erkundung/n2n/opus-lille-koerper.md`, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Eigenes Prüfskript unter `erkundung/n2n/opus-lille-koerper/`. Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil.

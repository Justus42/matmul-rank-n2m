Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code: Lean-Paket 19, Bündelsatz Yang + 1 ab m = 12 und Steigung 1647/340

Modell: Opus 5.5, Aufwand hoch. Einzelne Sitzung außerhalb der Stufen, nicht der Orchestrator. Rückfragen an Justus. Keine Subagenten, keine Fremdmodelle.

Neuer Zweig von `main`. Neuer Ordner `erkundung/steigung-150-31/lean/paket-19/`.

## Stand

**übernommen (Quelle)** — `erkundung/stufe14-vorbereitung.md` §1 bis §3: Yang + 1 (24m + 7 ≤ 5R) ist für jedes m ≥ 12 über jedem Körper auf mehrere Sätze verteilt, je nach Restklasse von m modulo 5. Zwei davon liegen geprüft im Hauptbaum, nämlich B-036 `MatMulRank.lower_bound_family` und B-037 `MatMulRank.lower_bound_family3`. Die übrigen liegen in den Paketen 12, 14, 15 und 16. Die Steigung 1647/340 liegt in Paket 18.

## Ziele

1. **Satz `yang_plus_one_from_twelve`:** Für jeden Körper K und jedes m ≥ 12 gilt 24·m + 7 ≤ 5·R_K(⟨3,2,m⟩). Beweis durch Fallunterscheidung nach m mod 5 aus den Sätzen der Tabelle in §2 der Vorarbeit. Für m ≡ 2 und m ≡ 3 mod 5 gilt:
   - Mit m = 5k + 2 ist 5·(24k + 11) = 24m + 7.
   - Mit m = 5k + 3, k ≥ 2, ist 5·(24k + 16) ≥ 24m + 7.
2. **Aussagen-Datei `ChallengeBundle.lean`** nach dem Muster von `lean/MatMulRank/Challenge328.lean`. Sie enthält zwei Sätze im Namensraum `MatMulRank`:
   - `rank_three_two_yang_plus_one`, mit `(hm : 12 ≤ m)`;
   - `rank_three_two_slope_1647_340`.

   Den Wortlaut gibt die Vorarbeit §1 vor. Dazu `SolutionBundle.lean` und eine Comparator-Konfiguration mit beiden Namen in `theorem_names`.
3. **Probe:**
   - Build ohne `sorry` außerhalb der Aussagen-Datei.
   - `#print axioms` für beide Sätze, nur `propext`, `Classical.choice` und `Quot.sound`.
   - Instanzen über `ZMod 2` und `ZMod 3`.
   - Abgleich der Aussagen mit `cmp` gegen eine zweite, unabhängig getippte Fassung.
4. **Import-Abschluss:** Liste aller Dateien unter `erkundung/` und `lean/`, von denen die beiden Sätze abhängen. Erzeuge sie mit Lean oder aus den Importen, nicht von Hand. Vergleiche sie mit der Liste in §3 der Vorarbeit.

B-036 und B-037 liegen in `lean/MatMulRank/` und rechnen mit `tensorRank_eq_yangBounds`. Wie Paket 19 sie einbindet, ohne Dateien unter `lean/` zu ändern, entscheidest du. Beschreibe die Lösung im Bericht.

Gelingt ein Ziel nicht, liefere das Erreichte und beschreibe genau, wo es hängt.

## Lies

- `CLAUDE.md`, `versuche/`
- `erkundung/stufe14-vorbereitung.md`
- `erkundung/steigung-150-31/lean/paket-18/` (Bericht, Challenge- und Solution-Datei), `paket-17/bericht-17.md`, `paket-14/bericht-14.md` (Kopierliste, Build)
- `lean/MatMulRank/ChallengeFamily.lean`, `SolutionFamily.lean`, `ChallengeFamily3.lean`, `SolutionFamily3.lean`, `Challenge328.lean`
- Die Kopfsätze der genannten Sätze in den Paketen 12, 14, 15 und 16, nur so weit nötig.

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `erkundung/lage-n2m.md`.

## Regeln

- Bestehende Dateien unter `lean/` und in den Paketen 1 bis 18 nicht ändern.
- Höchstens zwei Blöcke zu je 30 Minuten.
- Commit-Betreffe und Titel ohne Ziffern, Zahlwörter und Urteil. Kein Force-Push.

## Lieferung

- Lean-Dateien und Comparator-Konfiguration in `paket-19/`, auf Englisch.
- `bericht-19.md` auf Deutsch, mit den Marken **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**. Inhalt:
  - Sätze mit Datei und Zeile;
  - Build-Befehl und Ausgabe;
  - Axiome;
  - SHA-256;
  - `cmp`;
  - Import-Abschluss.
- Pull Request an `main`. Nicht ändern: `PROTOKOLL.md`, `CLAUDE.md`, `LOG.md`, `STATUS.md`, `README.md`, `lean/`, `ergebnisse/`, `lit/`.

Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code: Restlücken von Paket 16 in Charakteristik 2

Modell: Opus 5.5, Aufwand hoch. Einzelne Sitzung außerhalb der Stufen, nicht der Orchestrator. Rückfragen an Justus. Keine Subagenten, keine Fremdmodelle.

Neuer Zweig von `main`. PR #564 ist gemergt.

## Stand

**übernommen (Quelle)** — Nach dem letzten Abschnitt von `bericht-16.md` (PR #564) liegen in `paket-16/SlopeSixteenCharTwoClose.lean` ohne `sorry`:
- `triangle_witness`;
- (A10) und `c16_w0_R0_false_of_WP1`, beide unter der Voraussetzung H ⊆ WP₁;
- (A11) unter derselben Voraussetzung;
- (A18) bis (A22) und die erste Hälfte von (A23).

Es fehlen drei Stücke.

## Ziele, in dieser Reihenfolge

1. **w = 0 ⇒ H ⊆ WP₁**, also dim WP₁ = 7 (Prosa §1.1, Abschnitt über W = w₀P₁ und (A9)). Damit werden der Ausschluss w = 0, R = 0 und (A11) voraussetzungsfrei. Geht es über das ggT-Argument der Prosa nicht, prüfe einen Weg über die vorhandenen Wachstumssätze. Gelingt es nicht, benenne den fehlenden Schritt genau.
2. **Normalformlemma §1.3 als reiner Matrixsatz** über einem Körper, nach Weg 1 der Gegenlesung §4.4. Die Folgerung „Koeffizientenspann ≥ 5“ ist eine Rangaussage über F. Der algebraische Abschluss ist nur für die Matrizen M₁, M₂ nötig. Gebraucht werden die Ranginvarianz unter Körpererweiterung und die ggT-Invarianz über ihr lineares Kriterium (Af = Bg). Daraus dann w = 0, R = 1.
3. **Y-Linien-Zweig zu Ende:** zweite Hälfte von (A23) (𝓛 = U ⊕ Y₀), dann (A24) bis (A30) mit f = 0 und dem Rangwiderspruch. Die Gegenlesung §6 nennt die passenden Bausteine (`L2_ratio_const`, `f_zero_of_sq_span` mit seiner Voraussetzung, `rank_contra_of_u_zero`). Fehlt ein Raum, baue ihn als eigene Definition mit Satz über seine Dimension.
4. **Hauptsatz über jedem Körper:** 24·16 + 7 ≤ 5·R_K(⟨3,2,16⟩), zusammengesetzt aus `lower_bound_yang_plus_one_sixteen` und dem Fall 2 = 0. Neue Challenge- und Solution-Dateien ohne `(2 : K) ≠ 0`, Aussagen-Abgleich mit `cmp`, Probe über `ZMod 2` und `ZMod 3`.

Gelingt ein Ziel nicht, liefere die erreichten Sätze und beschreibe genau, wo es hängt. Trägt ein Prosa-Schritt nicht, ist das ein Befund und wird berichtet, nicht umgangen.

## Lies

- `CLAUDE.md`
- `erkundung/steigung-150-31/lean/paket-16/bericht-16.md` (vor allem der letzte Abschnitt), `SlopeSixteenCharTwoClose.lean`; die übrigen Dateien in `paket-16/` nach Bedarf
- `erkundung/char2-allgemein/chatgpt-c16-char2-abschluss.md` §1.1, §1.3, §2.3, §2.4, §3
- `erkundung/char2-allgemein/gegenlesung-c16-char2-claude.md` §2, §4.4, §6, §7, §8

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `erkundung/lage-n2m.md`.

## Regeln

- Bestehende Dateien unter `lean/` und in den Paketen 1 bis 15 nicht ändern. In `paket-16/` vorhandene Sätze nicht abschwächen. Neue Sätze in `SlopeSixteenCharTwoClose.lean` oder einer weiteren neuen Datei.
- Build wie Paket 16. `#print axioms` für jeden neuen Hauptsatz (nur `propext`, `Classical.choice`, `Quot.sound`).
- Commit-Betreffe und Titel ohne Ziffern, Zahlwörter und Urteil. Kein Force-Push.
- Höchstens drei Blöcke zu je 30 Minuten. Nach jedem erreichten Ziel committen und pushen.

## Lieferung

- Lean-Dateien in `paket-16/` (Englisch).
- `bericht-16.md` nur ergänzen, auf Deutsch, Absätze mit den Marken „hergeleitet (Prosa)“, „übernommen (Quelle)“ oder „offen“. Inhalt: Sätze mit Datei und Zeile, Build-Befehl und Ausgabe, Axiome, SHA-256.
- Nicht ändern: `PROTOKOLL.md`, `CLAUDE.md`, `LOG.md`, `STATUS.md`, `README.md`, `lean/`, `ergebnisse/`, `lit/`.

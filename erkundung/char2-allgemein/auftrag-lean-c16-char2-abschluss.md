Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code: Abschluss von Paket 16 in Charakteristik 2

Modell: Opus 5.5, Aufwand hoch. Einzelne Sitzung außerhalb der Stufen, nicht der Orchestrator. Rückfragen an Justus. Keine Subagenten, keine Fremdmodelle.

Neuer Zweig von `main`. PR #531 ist gemergt. Liegt PR #561 noch nicht auf `main`, lies die Gegenlesung vom Zweig `claude/brave-ride-mdfwvd`.

## Stand

**übernommen (Quelle)** — Nach `bericht-16.md` ist in Lean alles bis auf diese beiden Zweige erreicht. `c16_B3_w1_Yline_of_alg` lässt genau den Y-Linien-Zweig übrig.
- Zweig w = 0 bei B = 3 (R = 0 und R = 1);
- Y-Linien-Zweig w = 1, B = 3, R = 0, ν = 1.

Die Prosa für beide steht in `chatgpt-c16-char2-abschluss.md`. Claude Code hat sie gegengelesen (`gegenlesung-c16-char2-claude.md`): Sie trägt, zwei Punkte mit Korrektur.

## Ziele, in dieser Reihenfolge

Folge dem kürzesten Weg aus der Gegenlesung §8, nicht der ursprünglichen Liste in §3 der Prosa.

1. **Klärung der Schnittstelle.** Stelle fest, für welche Vektoren die kubische Unabhängigkeit in Lean vorliegt: `degree_three_independent`, `cubic_form_zero` und alles, was dasselbe leistet. Gilt sie nur für h ∈ I, beweise die Fassung für 0 ≠ h ∈ W = V₀. Gelingt das nicht, beschreibe genau, was fehlt. Dann hat der Zweig w = 0 keinen Eingang, und das ist ein Befund.
2. **Dreieckszeuge** für den Zweig: die Einbettung 𝒟 ↪ D_E ⊆ D_H mit (A6). Die Kappen (A8), η = 0 und L = 18 werden nicht gebraucht; lass sie weg.
3. **w = 0, R = 0:** §1.1 der Prosa (Diagonalsurjektivität aus den zwei Syzygien) und (A10), also dim D_H = 21 − L. Daraus der Widerspruch 24 ≤ 22.
4. **w = 0, R = 1:** D_* = D_H, dann das Normalformlemma §1.3 **als reiner Matrixsatz** über einem Körper. Voraussetzungen:
   - M₁, M₂ mit rk[M₁|M₂] = 3;
   - primitives Kreuzprodukt;
   - unabhängige Komponenten.

   Folgerung: Koeffizientenspann ≥ 5. Der algebraische Abschluss wird nur für diese Matrizen gebraucht. Dafür brauchst du die Ranginvarianz unter Körpererweiterung und die ggT-Invarianz über ihr lineares Kriterium (Weg 1 in §4.4 der Gegenlesung). §1.1 nicht über F̄ wiederholen.
5. **Y-Linien-Zweig:** (A17) bis (A30) nach §2 der Prosa, mit q_Y ≤ ℓ = 1 über `qY_le_ell`. Untere Schranke für q_Y und `nu_le_ell` sind nicht nötig.
   - `sq_minors_independent` gilt nur für die Koordinatenrichtungen. Entweder du erweiterst sie auf zwei gute Richtungen über c_λ²h = λ₁²c₁²h + λ₂²c₂²h (Determinante (λ₁μ₂ − λ₂μ₁)²), oder du bleibst in den Koordinatenrichtungen und behandelst c₁ = 0 über `support_line_ratio`.
   - Für (A27) passt `L2_ratio_const`.
   - Von der zweiten guten Richtung wird nur c ≠ 0 auf Ω gebraucht.
6. **Hauptsatz über jedem Körper:** 24·16 + 7 ≤ 5·R_K(⟨3,2,16⟩), ohne Voraussetzung an die Charakteristik.
   - Zusammengesetzt aus `lower_bound_yang_plus_one_sixteen` (2 ≠ 0) und dem neuen Fall 2 = 0.
   - Neue Challenge- und Solution-Dateien ohne `(2 : K) ≠ 0`.
   - Aussagen-Abgleich mit `cmp`, Probe über `ZMod 2` und `ZMod 3`.

Gelingt ein Ziel nicht, liefere die erreichten Sätze und beschreibe genau, wo es hängt. Trägt ein Prosa-Schritt nicht, ist das ein Befund und wird berichtet, nicht umgangen. Jeder ausgeschlossene Zweig ist ein eigener Satz.

## Lies

- `CLAUDE.md`
- `erkundung/steigung-150-31/lean/paket-16/bericht-16.md`, `SlopeSixteen.lean`, `SlopeSixteenCharTwo.lean`, `ChallengeYangPlusOneSixteen.lean`, `SolutionYangPlusOneSixteen.lean`
- `erkundung/char2-allgemein/chatgpt-c16-char2-abschluss.md` (ganz)
- `erkundung/char2-allgemein/gegenlesung-c16-char2-claude.md`: Ergebnis in Kürze, §4.4, §6, §7, §8
- Bei Bedarf: `erkundung/char2-allgemein/chatgpt-c16.md` §0, §4; `paket-14/SlopeTwentyOne.lean` für `c_comb_Kprime`

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `erkundung/lage-n2m.md`.

## Regeln

- Bestehende Dateien unter `lean/` und in den Paketen 1 bis 15 nicht ändern. In `paket-16/` vorhandene Sätze nicht abschwächen; neue Sätze in einer neuen Datei, etwa `SlopeSixteenCharTwoClose.lean`.
- Build wie Paket 16. `#print axioms` für jeden neuen Hauptsatz (nur `propext`, `Classical.choice`, `Quot.sound`).
- Commit-Betreffe und Titel ohne Ziffern, Zahlwörter und Urteil. Kein Force-Push.
- Höchstens drei Blöcke zu je 30 Minuten. Nach jedem erreichten Ziel committen und pushen.

## Lieferung

- Lean-Dateien in `paket-16/` (Englisch).
- `bericht-16.md` nur ergänzen. Deutsch, Absätze mit den Marken „hergeleitet (Prosa)“, „übernommen (Quelle)“ oder „offen“. Inhalt: Sätze mit Datei und Zeile, Build-Befehl und Ausgabe, Axiome, SHA-256.
- Nicht ändern: `PROTOKOLL.md`, `CLAUDE.md`, `LOG.md`, `STATUS.md`, `README.md`, `lean/`, `ergebnisse/`, `lit/`.

Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code: Lean-Paket 22, Quotientenabbildung über κ und die Schranke H2 (Paket C der Rückkehrkette)

Modell: Opus 5.5, Aufwand hoch. Einzelne Sitzung außerhalb der Stufen, nicht der Orchestrator. Rückfragen an Justus. Keine Subagenten, keine Fremdmodelle.

Neuer Zweig von `main`. Neuer Ordner `erkundung/steigung-150-31/lean/paket-22/`.

## Stand

**übernommen (Quelle)** — Paket 21 (`paket-21/bericht-21.md`) liefert für f ∈ 𝒟₀ bei 2 = 0: f^♯ ∈ 𝒟₀, w(f) ∈ 𝒬₀ und w(f)^[1] + b₀·w(f) = w(f^♯). ChatGPT hat den Weg über κ statt ∇ gegengelesen (`erkundung/char2-allgemein/chatgpt-gegenlesung-bauplan.md` §2, (B3) bis (B5)). Er gibt RET (11) und H2 ohne ∇ als Abbildung.

## Ziele

Alles bei 2 = 0, über dem Rahmen von Paket 21. Bezeichnungen wie in RET (`erkundung/char2-allgemein/chatgpt-diagonalkern-2.md`) §1.1 und §2.2 bis §2.3. ℳ ist der Spann von w(𝒟₀), r_w = dim ℳ, r_H = dim(ℳ ∩ H), α die Kodimension von E₀ ∩ W in E₀.

1. **(9) punktweise:** Für h = q_z η ∈ H gilt h^[1] + b₀h = q_z η^[1] + κ(h) an jeder Stelle. Folgerung (B4): Für f ∈ 𝒟₀ mit w(f) ∈ H gilt κ(w(f)) − w(f^♯) ∈ J.
2. **H2 mit KJ als Annahme:** Setze T(h) = [κ(h)] von ℳ ∩ H nach F^r/J. Unter der Annahme KJ (h ∈ H, κ(h) ∈ J ⇒ h = 0) zeige:
   - T ist linear und injektiv, sein Bild liegt im Bild von ℳ;
   - RET (11): r_H ≤ r_w − r_H;
   - RET (12): Das Bild von 𝒬₀ in F^r/J hat Dimension höchstens 2α;
   - H2: r_H ≤ 2α.

   Die Wahl eines Urbilds f muss nicht linear in h sein (ChatGPT §2.2).
3. **KJ:** Beweise KJ nach RET §2.2 (Brent-/Θ-Trennung). Nutze, was die Bibliothek hat, etwa `c_comb_injective` (`SlopeFiberK52.lean`).

**Abbruchregel:** Die Ziele 1 und 2 gehen vor. Schließt Ziel 3 nicht im zweiten Block, liefere den Zwischenstand mit dem fehlenden Satz in Prosa. Dann bleibt KJ eine Annahme, wie RET-v in Paket 20.

## Probe

- Lokaler Bau ohne `sorry`, mit den nötigen Dateien aus den Paketen 20 und 21 (`lean-project.yml` baut nur `lean/`).
- `#print axioms` für die Sätze der Ziele 1 bis 3, nur `propext`, `Classical.choice` und `Quot.sound`.

## Lies

- `CLAUDE.md`, `versuche/`
- RET §1.1, §2.2, §2.3
- `erkundung/char2-allgemein/chatgpt-gegenlesung-bauplan.md` §2
- `erkundung/char2-allgemein/bauplan-rueckkehrkette.md` §2 und §4
- `erkundung/steigung-150-31/lean/paket-21/` (Bericht, Lean-Datei) und `paket-20/`, so weit nötig
- Kopfsätze unter `lean/YangBounds/`, so weit nötig

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `erkundung/lage-n2m.md`, die Übergaben.

## Regeln

- Bestehende Dateien unter `lean/` und in den Paketen 1 bis 21 nicht ändern. Brauchst du private Hilfssätze aus Paket 21, kopiere sie nicht noch einmal, sondern beschreibe im Bericht, welche öffentlich sein müssten.
- Höchstens zwei Blöcke zu je 30 Minuten.
- Commit-Betreffe und Titel ohne Ziffern, Zahlwörter und Urteil. Kein Force-Push.

## Lieferung

- Lean-Dateien in `paket-22/`, auf Englisch.
- `bericht-22.md` auf Deutsch, mit den Marken **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**. Inhalt:
  - Sätze mit Datei und Zeile;
  - Abweichungen von der Prosa;
  - eine Einschätzung von Paket D nach Lektüre von RET §3.1 und §3.2;
  - Build-Befehl und Ausgabe, Axiome, SHA-256.
- Pull Request an `main`. Nicht ändern: `PROTOKOLL.md`, `CLAUDE.md`, `LOG.md`, `STATUS.md`, `README.md`, `lean/`, `ergebnisse/`, `lit/`.

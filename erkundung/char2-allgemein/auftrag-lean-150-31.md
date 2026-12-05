Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code: Steigung 150/31 und eins über Yang für m ≥ 17 über jedem Körper

Modell: Opus, Aufwand hoch. Einzelne Sitzung außerhalb der Stufen, nicht der Orchestrator. Rückfragen an Justus. Keine Subagenten, keine Fremdmodelle.

## Lies

- `CLAUDE.md`
- `erkundung/char2-allgemein/chatgpt-restprofile.md` (§3 für Ziel 1 und 2, §4 für Ziel 3, Anhang A) und `pruefung-paket-13-restprofile.md`
- `erkundung/steigung-150-31/lean/paket-13/` (Vorlage, vor allem `SlopeOmega.lean` und `bericht-13.md`) und `paket-12/`

## Ziele, in dieser Reihenfolge

1. In `paket-14/`: u_i(E) ⊆ S ∩ L₀ (13), die Rangschranke 2·dim(V₀ ∩ E) ≤ b_E + min(d, 2R, 2ν) (15) und daraus s ≤ 3g + 6d. Hauptsatz über jedem Körper: 150 · m ≤ 31 · R(⟨3,2,m⟩).
2. Eins über Yang, 24m + 7 ≤ 5R(⟨3,2,m⟩), für alle m ≥ 17 mit m ≡ 0, 1 (mod 5) und m ≠ 21, über jedem Körper. Weg: die Integer-Aufzählung aus Anhang A mit den neuen Filtern, in Lean als endliche Fallprüfung für m ≤ 41 und mit 150/31 (oder 198/41) für große m.
3. Der Fall m = 21: die beiden Profile über §4 (Sättigung, Liftrechnung, Frobenius-Schritt). Gelingt das, den Satz aus 2 auf alle m ≥ 17 erweitern.

Gelingt ein Ziel nicht, liefere die erreichten Sätze und beschreibe genau, wo es hängt. Trägt ein Prosa-Schritt nicht, ist das ein Befund.

## Regeln

- Bestehende Dateien unter `lean/` und in den Paketen 1 bis 13 nicht ändern; neue Dateien nur in `paket-14/`.
- Build wie Paket 13. `#print axioms` für jeden Hauptsatz (nur `propext`, `Classical.choice`, `Quot.sound`), Challenge- und Solution-Datei je Hauptsatz, Aussagen-Abgleich, Probe über `ZMod 2`.
- Commit-Betreffe und Titel ohne Ziffern, Zahlwörter und Urteil, auch nicht „Paket vierzehn“.
- Höchstens drei Blöcke zu je 30 Minuten.

## Lieferung

- Lean-Dateien in `paket-14/` (Englisch), Bericht `paket-14/bericht-14.md` (Deutsch, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“, Absätze mit den Marken „hergeleitet (Prosa)“, „übernommen (Quelle)“ oder „offen“): Sätze mit Datei und Zeile, Build-Befehl und Ausgabe, Axiome, SHA-256.
- Ein Zweig, ein Pull Request an `main`. Nicht ändern: `PROTOKOLL.md`, `CLAUDE.md`, `LOG.md`, `STATUS.md`, `README.md`, `lean/`, `ergebnisse/`, `lit/`.

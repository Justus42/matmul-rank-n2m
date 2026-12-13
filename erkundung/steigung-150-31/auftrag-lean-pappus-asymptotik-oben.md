Außerhalb der Stufen, ungeprüft, kein Status.

# Lean-Auftrag: obere Steigung 123/25 auch in Charakteristik 2

Repo: github.com/Justus42/matmul-rank-n2m, Ausgangsstand `main` (mit `PappusAsymptotic.lean` aus #1037).

Ziel: neue Datei `erkundung/steigung-150-31/lean/paket-pappus/PappusAsymptoticUpper.lean`, Namensraum `MatMulRank.Pappus`, importiert `PappusAsymptotic`:

1. `theorem rankSlope_upper (K : Type u) [Field K] (h : ∃ a : K, a ≠ 0 ∧ a ≠ 1) : rankSlope K ≤ 123 / 25` (wie der zweite Teil von `rankSlope_bounds`, ohne `(2 : K) ≠ 0`; Baustein `rank25_upper_of_third`).
2. `theorem rankSlope_bounds_all (K : Type u) [Field K] (h : ∃ a : K, a ≠ 0 ∧ a ≠ 1) : 626 / 129 ≤ rankSlope K ∧ rankSlope K ≤ 123 / 25` (untere Hälfte aus `lower_bound_slope_626_129_all`, Paket `paket-626-129`; liegt das noch nicht auf `main`, dann mit 558/115).

Bedingungen: kein `sorry`, kein `native_decide`, nur Standardaxiome (`#print axioms` im Bericht und im Actions-Log), Actions grün, Modul in `erkundung/steigung-150-31/lean/paket-a9-module.txt`. Nicht ändern: `lean/`, `lakefile.toml`, `lake-manifest.json`, `PROTOKOLL.md`, `CLAUDE.md`, `ergebnisse/`, `lit/`, vorhandene Paketdateien außer der Modulliste.

Abbruchregel: Ist das nicht in kurzer Zeit grün, liefere den Stand und die Fehlermeldung.

Lieferung: Lean-Datei, Bericht `erkundung/steigung-150-31/lean/paket-pappus/bericht-pappus-asymptotik-oben.md` (erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“, Satzköpfe, Axiomausgabe, Actions-Link), ein Pull Request an `main`. Titel gleich Commit-Betreff, ohne Ziffern, Zahlwörter und Urteile.

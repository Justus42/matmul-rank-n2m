Außerhalb der Stufen, ungeprüft, kein Status.

# Lean-Auftrag (Codex): ⟨3,2,18⟩ mit 89 Produkten und die Familienschranke 5m − ⌊m/16⌋

**Repo:** github.com/Justus42/matmul-rank-n2m. Ausgangsstand: `main` nach dem Merge von PR #1028.

## Ziel (nur dieses)

Im Paket `erkundung/steigung-150-31/lean/paket-pappus/`, Namensraum `MatMulRank.Pappus`:

```lean
theorem rank18_upper (K : Type*) [Field K] :
    tensorRank K 3 2 18 ≤ 89

theorem upper_bound_floor16 (K : Type*) [Field K] (m : ℕ) (hm : 3 ≤ m) :
    tensorRank K 3 2 m ≤ 5 * m - m / 16
```

## Vorgehen

1. **Binärer 89er:** Formalisiere `erkundung/steigung-fuenf/pappus/3x2x18-r89-gf2.json` (SHA-256 `897a422d743c5c7c8e47ee56c9c4a01886feb95a6eba30bc49d374340a80d71c`, Koeffizienten in F₂) genau nach dem Muster von `PappusBinary16.lean` (`polyOps [1]`, `poly_sound`, `checkInputs` mit `decide +kernel`). Daraus folgt `tensorRank K 3 2 18 ≤ 89` für `[CharP K 2]`. Erzeuge die Daten per Skript aus dem JSON und gleiche sie im Bericht per Skript Eintrag für Eintrag ab.
2. **`rank18_upper` für jeden Körper:**
   - Charakteristik 2: aus Schritt 1.
   - Sonst: `upper_bound_floor13` mit m = 18 (5 · 18 − 1 = 89). Ein Körper ohne Element ≠ 0, 1 hat Charakteristik 2, landet also im ersten Fall.
3. **`upper_bound_floor16`:**
   - Gibt es ein Element ≠ 0, 1: aus `upper_bound_floor13`, weil m / 13 ≥ m / 16.
   - Sonst ist der Körper binär. Starke Induktion: für 3 ≤ m ≤ 15 `hopcroft_kerr`; für m = 16, 17, 18 `rank16`, `rank17_upper` und Schritt 1; ab m ≥ 19 `rank_add_columns` mit 16 + (m − 16), denn (m − 16) / 16 = m / 16 − 1.
   - Wenn es einfacher ist, darf der Beweis auch ohne Fallunterscheidung laufen, mit `rank16`, `rank17_upper` bzw. `upper_bound_floor13` und `rank18_upper` als Basen.
4. Trage die neuen Module in `erkundung/steigung-150-31/lean/paket-a9-module.txt` ein (Abschnitt „Paket Pappus“).

## Bedingungen

- Kein `sorry`, kein `native_decide`, nur Standardaxiome: `#print axioms` für beide Sätze im Bericht und im Actions-Log.
- Die Actions-Läufe auf dem PR-Zweig sind grün.
- Nicht ändern: `lean/`, `lakefile.toml`, `lake-manifest.json`, `PROTOKOLL.md`, `CLAUDE.md`, `ergebnisse/`, `lit/` sowie die vorhandenen Pappus-Dateien (außer der Modulliste).
- **Abbruchregel:** Scheitert die Kernel-Prüfung des 89ers auch nach Aufteilung, liefere den Zwischenstand mit der scheiternden Teilliste. Scheitert nur die Induktion, liefere `rank18_upper` allein und beschreibe die Lücke. Keine anderen Breiten oder Körper, keine weiteren Folgerungen.

## Lieferung

- Lean-Dateien und Erzeugungsskript, Bericht `erkundung/steigung-150-31/lean/paket-pappus/bericht-pappus-b89.md`. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“, Absatzmarken, nie „bewiesen“. Der Bericht enthält die Satzköpfe wörtlich, die Ausgabe von `#print axioms`, die Actions-Links und den Datenabgleich mit dem JSON.
- Ein Pull Request an `main`. Titel und Commit-Betreff sind gleich und enthalten keine Ziffern, keine Zahlwörter und kein Urteil.

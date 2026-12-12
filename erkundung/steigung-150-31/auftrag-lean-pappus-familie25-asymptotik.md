Außerhalb der Stufen, ungeprüft, kein Status.

# Lean-Auftrag (Codex): Familienschranke mit dem 25er, einheitliche Untergrenze, Asymptotik

**Repo:** github.com/Justus42/matmul-rank-n2m. Ausgangsstand: `main` nach dem Merge von PR #1034.

## Ziel

Im Paket `erkundung/steigung-150-31/lean/paket-pappus/` (eine neue Datei, z. B. `PappusAsymptotic.lean`), Namensraum `MatMulRank.Pappus`. Drei Teile, in dieser Reihenfolge:

**1. Familienschranke**

```lean
theorem upper_bound_floor25 {K : Type*} [Field K] (h : ∃ a : K, a ≠ 0 ∧ a ≠ 1)
    (m : ℕ) (hm : 3 ≤ m) : tensorRank K 3 2 m ≤ 5 * m - (2 * m) / 25
```

Bausteine: `hopcroft_kerr`, `rank13_of_third`, `rank14_of_third`, `ranks_of_third` (15, 16), `rank25_upper_of_third` und `rank_add_columns`. Beweisvorlage: `erkundung/steigung-fuenf/pappus/chatgpt-familienschranke-25.md`, mit starker Induktion im Schritt 25 und den Basisfällen 3 bis 27 aus der dortigen Tabelle; Form wie `PappusFloor13.lean`.

**2. Einheitliche Untergrenze über jedem Körper**

```lean
theorem lower_bound_slope_558_115_all (K : Type u) [Field K] (m : ℕ) :
    558 * m ≤ 115 * tensorRank K 3 2 m
```

Fallunterscheidung nach der Charakteristik: `lower_bound_slope_558_115` für Charakteristik 2, sonst `lower_bound_slope_1626_335`, denn 1626 · 115 = 186 990 > 186 930 = 558 · 335.

**3. Asymptotik**

Mit `Subadditive` aus Mathlib (Fekete):

- Für jeden Körper existiert der Grenzwert λ_K = lim R(m)/m in ℝ.
- Mit 2 ≠ 0 und einem Element ≠ 0, 1 gilt 1626/335 ≤ λ_K ≤ 123/25.
- Für jeden Körper gilt 558/115 ≤ λ_K.

Die genaue Form der Sätze wählst du selbst, zum Beispiel über `Filter.Tendsto` und `nhds`. Sie muss im Bericht wörtlich stehen und darf keine Zusatzannahmen enthalten außer den genannten Körperbedingungen. Die Subadditivität kommt aus `rank_add_columns`.

## Bedingungen

- Kein `sorry`, kein `native_decide`, nur Standardaxiome: `#print axioms` für alle neuen Hauptsätze im Bericht und im Actions-Log.
- Die Actions-Läufe sind grün.
- Neue Module in `erkundung/steigung-150-31/lean/paket-a9-module.txt` eintragen.
- Nicht ändern: `lean/`, `lakefile.toml`, `lake-manifest.json`, `PROTOKOLL.md`, `CLAUDE.md`, `ergebnisse/`, `lit/` und die vorhandenen Pappus-Dateien (außer der Modulliste).
- **Abbruchregel:** Teil 3 ist optional. Wird er aufwendig (Mathlib-Schnittstelle, Grenzwert über ℝ), liefere die Teile 1 und 2 allein und beschreibe, woran Teil 3 hängt. Keine anderen Breiten, keine neuen Zertifikate.

## Lieferung

- Lean-Datei(en), Bericht `erkundung/steigung-150-31/lean/paket-pappus/bericht-pappus-familie25.md`. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“, Absatzmarken, nie „bewiesen“. Der Bericht enthält die Satzköpfe wörtlich, die Ausgabe von `#print axioms` und die Actions-Links.
- Ein Pull Request an `main`. Titel und Commit-Betreff sind gleich und enthalten keine Ziffern, keine Zahlwörter und kein Urteil.

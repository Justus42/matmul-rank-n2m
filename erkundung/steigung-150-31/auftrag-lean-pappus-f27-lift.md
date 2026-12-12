Außerhalb der Stufen, ungeprüft, kein Status.

# Lean-Auftrag (Codex): ⟨3,2,25⟩ mit 123 Produkten über jedem Körper ≠ F₂

**Repo:** github.com/Justus42/matmul-rank-n2m. Ausgangsstand: `main` (mit #1031 und #1032).

## Ziel (nur dieses)

Im Paket `erkundung/steigung-150-31/lean/paket-pappus/`, Namensraum `MatMulRank.Pappus`:

```lean
theorem rank25_upper_of_third (K : Type*) [Field K] (h : ∃ a : K, a ≠ 0 ∧ a ≠ 1) :
    tensorRank K 3 2 25 ≤ 123

theorem rank25_bounds_of_third (K : Type*) [Field K] (h : ∃ a : K, a ≠ 0 ∧ a ≠ 1) :
    122 ≤ tensorRank K 3 2 25 ∧ tensorRank K 3 2 25 ≤ 123
```

## Zertifikate (alle unter `erkundung/steigung-fuenf/pappus/`)

| Datei | Ring | SHA-256 | Vorlage im Paket |
|---|---|---|---|
| `3x2x25-r123-q-f27.json` | ℚ; u, v ganzzahlig, w in (1/6)ℤ | `be13184f457cafe379fc9c19ce80c1af3c26d719c43be213c201dda8598f76d2` | `PappusDyadic.lean` (`qOps`), angepasst an den Nenner 6 |
| `3x2x25-r123-f2t-f27.json` | F₂(t), gemeinsamer Nenner t²(t+1)² | `906050142ce4e91b1533f5c527f7faa5b00af8cf202e2d1d776106b2866fcf99` | `PappusPolynomial.lean` / `PappusRank13.lean` (`polyOps`, `poly_sound`) |
| `3x2x25-r123-gf3-f27.json` | GF(3) | `fbf63db2760c9a8452690fcb2ce9978a78e01c0e7250d56ead5a5a927ddd5c35` | `PappusThree.lean` (`gf3Ops`, `three_cast_sound`) |

## Vorgehen

1. Drei Datendateien per Skript aus den JSONs erzeugen. Im Bericht für jede Datei per Skript nachweisen, dass die Daten Eintrag für Eintrag mit dem JSON übereinstimmen. Die Kernel-Prüfung jeweils mit `decide +kernel`, bei Bedarf in Teillisten aufgeteilt.
2. **Für (6 : K) ≠ 0:** eine Arithmetik über `Int` wie `qOps`, die den Faktor 6 in w trägt, mit einem `Sound`-Lemma unter `(2 : K) ≠ 0` und `(3 : K) ≠ 0`.
3. **Charakteristik 2 mit Element a ≠ 0, 1:** `polyOps` mit dem Nennerpolynom t²(t+1)² und `poly_sound` bei t = a, wie beim 64er.
4. **Charakteristik 3:** `gf3Ops` und `three_cast_sound` (`[CharP K 3]`).
5. **Zusammenführen** wie in `rank13_of_third` (Fallunterscheidung nach `ringChar`). Die Untergrenze 122 kommt aus `yang_plus_one_from_twelve` wie in `rank25_bounds_char11`. Die vorhandenen Sätze `rank25_upper_char11` und `rank25_bounds_char11` bleiben unverändert.
6. Neue Module in `erkundung/steigung-150-31/lean/paket-a9-module.txt` eintragen (Abschnitt „Paket Pappus“).

## Bedingungen

- Kein `sorry`, kein `native_decide`, nur Standardaxiome: `#print axioms` für beide Zielsätze im Bericht und im Actions-Log.
- Die Actions-Läufe auf dem PR-Zweig sind grün.
- Nicht ändern: `lean/`, `lakefile.toml`, `lake-manifest.json`, `PROTOKOLL.md`, `CLAUDE.md`, `ergebnisse/`, `lit/` und die vorhandenen Pappus-Dateien (außer der Modulliste).
- **Abbruchregel:** Scheitert einer der drei Zweige, liefere die beiden anderen als eigene Sätze mit passender Körperbedingung (z. B. `(6 : K) ≠ 0`, `[CharP K 3]`, `[CharP K 2]` mit a ≠ 0, 1) und beschreibe den scheiternden Zweig: Teilliste, Fehlermeldung, Laufzeit. Keine anderen Breiten, keine Familienschranke.

## Lieferung

- Lean-Dateien und Erzeugungsskripte, Bericht `erkundung/steigung-150-31/lean/paket-pappus/bericht-pappus-f27-lift.md`. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“, Absatzmarken, nie „bewiesen“. Der Bericht enthält die Satzköpfe wörtlich, die Ausgabe von `#print axioms`, die Actions-Links und den Datenabgleich mit allen drei JSONs.
- Ein Pull Request an `main`. Titel und Commit-Betreff sind gleich und enthalten keine Ziffern, keine Zahlwörter und kein Urteil.

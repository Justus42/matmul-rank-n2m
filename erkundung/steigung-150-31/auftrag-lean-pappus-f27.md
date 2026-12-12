Außerhalb der Stufen, ungeprüft, kein Status.

# Lean-Auftrag (Codex): ⟨3,2,25⟩ mit 123 Produkten in Charakteristik 11

**Repo:** github.com/Justus42/matmul-rank-n2m. Ausgangsstand: `main` am Commit, den die Nachricht von Justus nennt.

## Ziel (nur dieses)

Formalisiere im Paket `erkundung/steigung-150-31/lean/paket-pappus/` das explizite Verfahren `erkundung/steigung-fuenf/pappus/3x2x25-r123-gf11-f27.json` (SHA-256 `1f4037fbe8cf7978a3522817564cc1ec8aa60d0a567775a738330fbac955f8cc`, Koeffizienten in GF(11)). Die Zielsätze im Namensraum `MatMulRank.Pappus`:

```lean
theorem rank25_upper_char11 (K : Type*) [Field K] [CharP K 11] :
    tensorRank K 3 2 25 ≤ 123

theorem rank25_bounds_char11 (K : Type*) [Field K] [CharP K 11] :
    122 ≤ tensorRank K 3 2 25 ∧ tensorRank K 3 2 25 ≤ 123
```

Die Untergrenze kommt aus dem vorhandenen `yang_plus_one_from_twelve` (wie in `PappusRank13.lean`, Schritt mit `omega`). Weitere Sätze sind nicht verlangt.

## Vorgehen (Vorlage: Charakteristik 3)

Gehe so vor wie bei `PappusThree.lean`, `PappusThreeSmall.lean`, `PappusThreeLarge.lean` und `PappusCheck.lean`:

1. `gf11Ops : Arithmetic Nat` (Basis 11, Test `x % 11 == b.toNat`), dazu `eleven_sound` über `ZMod 11` und `eleven_cast_sound` für `[CharP K 11]` über `ZMod.castHom`, genau wie `three_sound` und `three_cast_sound`.
2. Eine Datendatei, zum Beispiel `PappusData25.lean`, mit den 123 Termen in der Kodierung `Term` aus `PappusCheck.lean`. Erzeuge sie mit einem Skript aus dem JSON und lege das Skript in das Paket. Prüfe im Bericht per Skript, dass die Lean-Daten Eintrag für Eintrag mit dem JSON übereinstimmen.
3. `check gf11Ops 25 terms25 = true := by decide +kernel`. Es sind 300 Einheitenpaare mit je 75 Ausgabeeinträgen, also 22 500 Identitäten (beim 13er waren es 6084). Ist das für einen Kernel-Aufruf zu groß, teile die Prüfung in Teillisten auf, zum Beispiel nach Zeilenindex. Die Gesamtaussage muss dann aus den Teilen folgen.
4. `algorithm terms25 (eleven_cast_sound K) check25` ergibt `BilinearAlgorithm K 3 2 25 123`, daraus die beiden Zielsätze.
5. Trage die neuen Module in `erkundung/steigung-150-31/lean/paket-a9-module.txt` ein (Abschnitt „Paket Pappus“), damit der Workflow `erkundung-pakete.yml` sie baut.

## Bedingungen

- Kein `sorry`, kein `native_decide`, keine neuen Axiome. `#print axioms` für beide Zielsätze ergibt nur die Standardaxiome (`propext`, `Classical.choice`, `Quot.sound`).
- Die Actions-Läufe auf dem PR-Zweig sind grün.
- Nicht ändern: `lean/`, `lakefile.toml`, `lake-manifest.json`, `PROTOKOLL.md`, `CLAUDE.md`, `ergebnisse/`, `lit/` sowie die vorhandenen Pappus-Dateien (außer den Modul-Eintrag in der Modulliste).
- **Abbruchregel:** Baut die Kernel-Prüfung auch nach der Aufteilung nicht innerhalb der Grenzen des Workflows, liefere den Zwischenstand. Nenne die Teilliste, die scheitert, und die gemessene Laufzeit. Lean-Arbeit an anderen Breiten oder Körpern gehört nicht zu diesem Auftrag.

## Lieferung

- Lean-Dateien und Erzeugungsskript im Paket `paket-pappus`, dazu der Bericht `erkundung/steigung-150-31/lean/paket-pappus/bericht-pappus-f27.md`. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“, Absatzmarken, nie „bewiesen“. Der Bericht nennt die Satzköpfe wörtlich, die Ausgabe von `#print axioms`, die Links zu den Actions-Läufen und den Abgleich der Daten mit dem JSON.
- Ein Pull Request an `main`. Titel und Commit-Betreff sind gleich und enthalten keine Ziffern, keine Zahlwörter und kein Urteil.

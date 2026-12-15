Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5): Vom Einzelformat zur Familie — R(⟨4,2,m⟩) ≥ 6m + 3 für m ≥ m₀?

Repo: github.com/Justus42/matmul-rank-n2m, Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 9, 11, 15).

## Lage

- R(⟨4,2,m⟩) ≥ 6m + 2 für m ≥ 10 über jedem Körper (Yang + 1, Lean in der Erkundung, `n4_rank_ge`).
- R(⟨4,2,10⟩) ≥ 63 = 6m + 3 über jedem Körper, gegengelesen. Die Kette G1–G22 steht in `erkundung/n2n/opus-kette-4210-63.md`, dein eigener Bericht.
- R(⟨4,2,5⟩) = 32 = 6m + 2 bei 2 ≠ 0. Bei m = 5 gilt Yang + 2 also nicht.

## Frage

Wie weit trägt die Methode von m = 10 auf andere m? Kein Beweis verlangt, sondern eine belastbare Bestandsaufnahme:

1. **m-Abhängigkeit der Kette.** Welche Glieder G1–G22 hängen von m ab, und wie? Welche gelten wörtlich für jedes m (oder jedes m ≥ m₁), welche brauchen eine neue Rechnung, und welche hängen an konkreten Zahlen von m = 10 (Profilwerte, Budgets, Tabellen)?
2. **Profilfilter für Länge 6m + 2.** Verallgemeinere den Zahlenfilter (Länge 62 §5, Moonshot 4210 §5, dein `filter63.py` als Vorlage) auf m und zähle für m = 6, …, 14 die Profile nach Yang-Schlupf. Prüfe zur Kontrolle, dass bei m = 10 die 238 (139/75/24) herauskommen. Wende danach die Ausschlüsse an, die nur von (ρ, l, h, δ, s, Δ, η₁, η₂, γ) abhängen und nach Punkt 1 für dieses m gelten. Wie viele Profile bleiben je m?
3. **Obergrenzen.** Welche besten bekannten Obergrenzen für ⟨2,4,m⟩ bzw. ⟨4,2,m⟩ gibt es für m = 5, …, 14 (Lille-Katalog fmm.univ-lille.fr, AlphaEvolve, Hopcroft–Kerr)? Wo die Obergrenze 6m + 2 ist, scheidet m aus. Wo sie 6m + 3 ist, wäre der Rang mit Yang + 2 exakt.
4. **Einschätzung.** Für welche m lohnt sich eine Wiederholung der Kette, und wie groß wäre der Aufwand? Gibt es ein m₀, ab dem eine einheitliche Fassung plausibel ist?

## Rahmen

Rechnen erlaubt, Blöcke zu je höchstens 30 Minuten, höchstens zwei. Kein Lean, kein Fremdmodell. Keine Suche nach Verfahren.

## Form

Datei `erkundung/n2n/opus-familie-4m-yang2.md`. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Am Anfang eine Tabelle je m: Obergrenze, Zahl der Profile nach Filter, Rest nach den übertragbaren Ausschlüssen, Einschätzung. Programme unter `erkundung/n2n/opus-familie-4m-programme/` in denselben Pull Request. Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil. Keine Änderung an anderen Dateien.

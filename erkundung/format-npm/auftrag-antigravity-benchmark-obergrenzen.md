Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Antigravity (Gemini 4 Neon, Reasoning high): Benchmark der besten bekannten Obergrenzen für p ≥ 3 und n ≥ 4

Repo: github.com/Justus42/matmul-rank-n2m (Stand `main`). Nenne den Commit im Bericht.

## Zweck

Vorarbeit für eine spätere Erkundung: Gibt es ein Pappus-artiges Konstruktionsprinzip, das bei p ≥ 3 oder n ≥ 4 unter den bekannten Stand kommt? Dafür brauchen wir zuerst die Messlatte. Dieser Auftrag sucht und konstruiert nichts, er liest nur ab.

## Gesucht

Die besten bekannten **Obergrenzen** für den Tensorrang (nicht den Randrang) dieser Formate. Der Rang ist invariant unter jeder Vertauschung der drei Formatzahlen, ⟨4,2,m⟩ und ⟨2,4,m⟩ sind also dasselbe.
- ⟨4,2,m⟩, ⟨3,3,m⟩, ⟨4,3,m⟩, ⟨4,4,m⟩, ⟨5,3,m⟩, ⟨6,3,m⟩;
- für jedes m, das die Quellen abdecken, bis etwa m = 30.

Je Eintrag: Wert, Koeffizientenbereich bzw. Körperbedingung (ℤ, ℚ, Charakteristik ≠ 2, nur 𝔽₂ usw.), Quelle mit Link und Datum.

## Quellen, mindestens

- Sedoglavics Tabelle (fmm.univ-lille.fr);
- Leaps in Bounds (GitHub-Repo des Projekts);
- MMC, `solven-eu/matmulcatalog`;
- Perminov, `dronperminov/FastMatrixMultiplication` (`docs/ranks.md`);
- die AlphaEvolve-Ergebnisse von Google DeepMind;
- Kauers und Moosbauer (Flip-Graphen);
- unser eigener Katalog: `erkundung/stand.yml`, Abschnitt `raenge`, und Eintrag `n425` (⟨4,2,5⟩ ≤ 32 bei 2 ≠ 0, in Lean).

## Auswertung

1. **Beste Steigung je Format und Körperklasse:** Aus Verfahren für m₁ und m₂ entsteht eines für m₁ + m₂ (Blockzerlegung). Gib je Format das kleinste R(m)/m aus den Tabellen an, mit dem m, an dem es erreicht wird.
2. **Vergleich mit unseren Untergrenzen,** als Tabelle mit der Lücke je Format:
   - ⟨4,2,m⟩ ≥ 6m + 3 (m ≥ 11);
   - ⟨3,3,m⟩ ≥ 6m + 2 (m ≥ 5), 6m + 3 (m ≥ 148);
   - ⟨4,4,m⟩ ≥ 8m + 4 (m ≥ 5);
   - ⟨6,3,m⟩ ≥ 9m + 6 (m ≥ 6);
   - allgemein (n+p)m + n − 1 (Stapleton + 1).

   Die Untergrenzen stehen in `erkundung/stand.yml`, Abschnitt `ergebnisse`.
3. Wo die Quellen sich widersprechen, nenne beide Werte.

## Nicht

- keine eigenen Suchen oder Konstruktionen;
- keine Bewertung, ob eine Konstruktion möglich ist;
- keine Kontaktaufnahme, keine Pull Requests oder Issues an fremde Repos.

**Abbruchregel:** nach den genannten Quellen. Was nicht erreichbar war, nennst du.

## Form

- Ergebnisdatei `erkundung/format-npm/antigravity-benchmark-obergrenzen.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“
- Zuerst die Tabelle aus Punkt 2, dann die Einzelwerte.
- Markiere jeden Absatz als „übernommen (Quelle)“, „hergeleitet“ oder „offen“.
- Schreib die Datei selbst ins Repo, auf eigenem Branch von `main`, und öffne einen eigenen Pull Request an `main`. Titel ohne Urteil. Ändere keine anderen Dateien.

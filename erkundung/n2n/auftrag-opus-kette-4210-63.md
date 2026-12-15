Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5): Kettenprüfung R(⟨4,2,10⟩) ≥ 63

Repo: github.com/Justus42/matmul-rank-n2m, Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 9, 11) und in `erkundung/LANDKARTE.md` den Strang 5, Absatz „Offen“ (Grad 2, Länge 62).

## Frage

Sollte `erkundung/n2n/chatgpt-4210-rest6-kopplung.md` tragen (die Gegenlesung läuft getrennt), folgt dann R_K(⟨4,2,10⟩) ≥ 63 über jedem Körper K? Gesucht ist keine Gegenlesung der einzelnen Glieder. Gesucht ist die **Kette selbst**:

1. Stelle alle Glieder vom Anfang (eine Zerlegung der Länge 62, generische Normalisierung) bis zum letzten Profil zusammen. Nenne für jedes Glied seine Aussage, die Fundstelle und den Lesestand nach der Landkarte (gegengelesen von wem, oder nicht).
2. Prüfe die **Schnittstellen**: Passt die Ausgabe jedes Glieds wörtlich zu dem, was das nächste voraussetzt? Achte auf Normalform, Körpererweiterung, generische Wahlen, Profilgrößen (ρ, l, h, δ, s, Δ, η₁, η₂, γ) und Fallunterscheidungen. Gibt es einen Fall, den kein Glied behandelt? Dazu gehören Länge unter 62, Nullterme, der Zweig D₀ ≠ 0, Profile außerhalb des 238er-Filters und Schlupf über 2.
3. Benenne jedes Glied, das bisher niemand außer seinem Autor gelesen hat. Die Landkarte nennt (Vel) und Lemma 1; prüfe, ob das alle sind und wo sie stehen. Lies diese Glieder selbst gegen.

## Rahmen

Kein Lean, kein Fremdmodell. Rechnen erlaubt, ein Block von höchstens 30 Minuten.

## Form

Datei `erkundung/n2n/opus-kette-4210-63.md`. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Am Anfang eine Tabelle der Glieder (Aussage, Datei, gelesen von, Schnittstelle in Ordnung ja/nein). Danach jede Lücke mit Reparaturvorschlag, dann die Gegenlesung der ungelesenen Glieder. Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil. Keine Änderung an anderen Dateien.

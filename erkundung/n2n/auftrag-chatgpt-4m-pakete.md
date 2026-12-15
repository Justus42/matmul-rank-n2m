Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: ein Paket der Restprofile für ⟨4,2,8⟩ oder ⟨4,2,9⟩ bei Länge 6m + 2

Repo (nur lesen): github.com/Justus42/matmul-rank-n2m.

Dieser Auftrag gilt für genau **ein Paket**. Welches, steht in der Nachricht, mit der du ihn bekommst (A8-1 bis A8-4, A9-1 bis A9-4).

## Ziel (eines)

Schließe die Profile deines Pakets bei Länge 6m + 2 über jedem Körper aus, oder zeige genau, welche Lage übrig bleibt. Fallen eines Tages alle Pakete eines m, folgt R(⟨4,2,m⟩) ≥ 6m + 3. Bei m = 8 wäre das der exakte Rang 51.

## Lage

- Die Pakete und ihre Profile stehen in `erkundung/n2n/opus-restlisten-4m-klein.md` §4, die Zustände und Tests je Profil in `erkundung/n2n/opus-restlisten-4m-klein-programme/tabellen.md`. Dort steht auch, welches vorhandene Muster zu einem Profil passt und welche Profile ein neues Werkzeug brauchen.
- Werkzeuge mit Gegenlesung: `chatgpt-4211-rest.md`, `chatgpt-4212-rest.md`, `chatgpt-4213-rest.md`, `chatgpt-4214-rest.md` (alle gegengelesen durch Opus), dazu Familie und 4215 mit ihren Gegenlesungen. Bei m ≤ 9 ist D₀ = 0 nach (QS). Die Untergrenze 6m + 2 liegt in Lean vor (`n4_rank_ge_six`).
- Für Profile mit passendem Muster: Schreibe die m-Fassung vollständig aus, mit allen Zahlen. Achte auf Randfälle, die bei m ≥ 11 nicht vorkamen: ρ = 3, d_pair = 0, kleine n, Rangblock ρ − 2 ∈ {1, 2, 3} bei der Bildebene.
- Für Profile ohne Muster: Versuche ein neues Argument und nenne genau, welche Lage übrig bleibt.
- Neue Bausteine aus den ersten vier Paketen (noch nicht gegengelesen, Gegenlesung läuft), Dateien `chatgpt-4m-paket-a8-3.md`, `-a8-4.md`, `-a9-3.md`, `-a9-4.md`:
  - Teilkernargument mit (P7) (A9-4 §6, A8-4 §5): Ist der Relationsraum der beiden Sterne modulo I klein, liegt ein zweidimensionaler Teilraum D′ ⊆ D ganz in π⁻¹(M_*); dann gilt m − t ≥ dim D′ + 5. Wirkt ohne Sättigung und für jedes Δ.
  - Rangschranke l − ρ ≤ 2(ρ − 2) bei δ = 2 auch für j = 2 (A9-4 §5, A8-4 §4).
  - Kurzkettenbarriere bei n = 5, κ = 2 (A8-3 §6.2).
  - VZ und (CS) bei Δ = 1 mit Budgetdefekt (A8-3 §6.1).
  - Für konstantes R_z (A9-1): Wurzel-Starrheit 4ρ ≥ 3m + δ + [j > 0] (§3), und bei s = 2 die Injektivität (Q20) mit 4s ≤ m, also m + l ≥ 20, im Randfall m + l = 20 die Kommutationsschranke h ≥ 18 bei m = 9 (§4).
- **Ergänzung der Pakete:** Bei Profilen mit Schlupf 1, deren Zustand Δ = 0 in A8-1 bzw. A9-1 liegt, gehört der Zweig Δ = 1 ausdrücklich zu A8-2 bzw. A9-2, auch wenn das Profil dort nicht aufgelistet ist. Das sind bei m = 9 (7,11,16,0,2) und bei m = 8 (6,8,13,0,2), (6,9,14,0,2), (6,10,15,0,2), (6,10,15,1,0), (6,10,15,1,1).

## Form und Abbruch

Ein Bericht als Markdown-Datei zum Herunterladen, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Eine Tabelle aller Profile des Pakets mit Zustand, Werkzeug und Ergebnis. Kennzeichne jede Aussage mit hergeleitet, übernommen (mit Quelle) oder offen. Höchstens zwei Ansätze je Profil. Brich ab, wenn sie ohne Ausschluss enden. Keine Repo-Änderung, keine Kontaktaufnahme, keine Einreichung.

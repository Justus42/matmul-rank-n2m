Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Moonshot): R(⟨4,2,5⟩) in Charakteristik 2

Repo: github.com/Justus42/matmul-rank-n2m (öffentlich, nur lesen). Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn.

## Lage

- Untergrenze 32 über jedem Körper, in Lean (`erkundung/n2n/lean/paket-425/C425End.lean`, Satz `n425_rank_ge_final`).
- Obergrenze 32 für jeden Körper mit 2 ≠ 0, in Lean (`erkundung/n2n/lean/paket-425-obergrenze/`, AlphaEvolve-Verfahren mit Koeffizienten ±1/2). Also R = 32 dort.
- In Charakteristik 2 ist die beste bekannte Obergrenze 33 (Kauers–Moosbauer, Flip-Graph über 𝔽₂; Angabe aus der Literaturwache des Projekts, nicht von dir geprüft).

## Lies

- `erkundung/chatgpt-425-geschlossene-beweisfassung.md` (der Beweis für ≥ 32 bei Länge 31)
- `erkundung/n2n/lean/paket-425-obergrenze/bericht.md` und `scheme-2x4x5-r32.json` (das 32er-Verfahren)
- `erkundung/claude-425-pruefung/bericht.md` §3a (Profil des 32er-Verfahrens)

## Ziel (eines)

Gilt R_K(⟨4,2,5⟩) ≥ 33 für jeden Körper der Charakteristik 2? Jede Zerlegung der Länge 32 hat dann eine Profilstruktur wie in der Beweisfassung, nur mit einem Produkt mehr. Gesucht ist die Stelle, an der Charakteristik 2 eine solche Zerlegung verbietet, die bei 2 ≠ 0 möglich ist. Ein Anhaltspunkt: Wozu braucht das AlphaEvolve-Verfahren die 1/2? Welche Struktur (etwa eine symmetrische oder alternierende Form, eine Spur, eine Halbierung) steckt dahinter, und lässt sich zeigen, dass jede Zerlegung der Länge 32 diese Struktur haben muss?

Ein Teilergebnis zählt auch: welche Profile der Länge 32 in Charakteristik 2 ausgeschlossen sind und welche übrig bleiben, oder warum ein Verfahren der Länge 32 über 𝔽₄ oder einem größeren Körper der Charakteristik 2 denkbar bleibt.

## Abbruchregel

Höchstens zwei Ansätze, dann Zwischenstand mit dem genauen Punkt, an dem es hängt. Keine Rechnersuche nach Verfahren.

## Form

Markdown-Datei `chatgpt-425-char2.md` zum Herunterladen. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Ergebnis zuerst, jeder Absatz markiert als „hergeleitet“, „übernommen (Quelle)“ oder „offen“. Am Ende die Stellen, die eine Gegenlesung prüfen sollte. Keine Repo-Änderung, keine Kontaktaufnahme, keine Einreichung.

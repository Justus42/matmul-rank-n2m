Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu Lean-Paket D (`erkundung/steigung-150-31/lean/paket-a9-d/`, PR #939)

Lesenotiz des Begleitchats, keine Prüfung nach Abschnitt 5. Gelesen: die Rückmeldung von Claude Code, die Dateiliste und der Stand der Actions. Den Lean-Code habe ich nicht gelesen.

**übernommen (Quelle)** — Zwei neue Dateien, beide ohne `sorry`:

- **`RigidRowD.lean`, Nr. 8 (838 Zeilen):** dim V = 17, die z_s spannen V auf, die Zeilenauswertung ist bijektiv von Dual V nach S, T und N sind eindeutig, und auf Ω gilt die Büschelgleichung.
- **`RigidBlockD.lean`, Nr. 9 (654 Zeilen):** V ist innere direkte Summe der Blöcke X P, mit P₀ = 1, G P ⊆ (P^[2])^⊥ und 1 ≤ dim G P ≤ 2. T und N erhalten die Blöcke. Es gibt eine durch Y indizierte Eigenbasis von V × V, auch bei mehrfachen β.

98 neue Sätze, höchstens die drei Standardaxiome.

Abweichungen von den Köpfen, ohne Abschwächung:

- `row_model` braucht den Zeugen `hf`; die Form ohne f heißt `exists_row_model`.
- `block_model` nimmt `hA` und liefert die Aussagen-Struktur `BlockModel R`.
- Charakteristik 2 wird für die Wohldefiniertheit von T und für das Vorzeichen von p gebraucht.

**hergeleitet (Prosa)** — Beide Actions-Läufe des PR sind grün, also auch der Paket-Workflow. Damit kompiliert Paket D unabhängig vom Autor. Das Paket ist mit rund 1.500 Zeilen das größte bisher und liegt über der Schätzung des Bauplans (360–600). Für die Gesamtschätzung heißt das: eher am oberen Rand, also rund 6.000 Zeilen, wenn das Verhältnis hält. Das erste als riskant eingestufte Paket ging ohne offene Köpfe durch.

**offen** — Ob die Lean-Aussagen genau das sagen, was die Wegdatei braucht, prüft erst die spätere Aussagen-Datei.

Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5): ⟨3,3,m⟩ ≥ 6m + 2 in Lean (Erkundung), Etappe 1: die Hälfte g ≤ 2

Repo: github.com/Justus42/matmul-rank-n2m. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 9, 11, 15).

## Hintergrund

Fable hat R_K(⟨3,3,m⟩) ≥ 6m + 2 für jeden Körper und m ≥ 7 hergeleitet (`erkundung/fable-333-plus-eins.md`). Neon hat die Herleitung gegengelesen: trägt (`erkundung/antigravity-gegenlesung-333.md`). Der Satz soll später zusammen mit Yang + 1 und Stapleton + 1 eingereicht werden, als „plus eins überall“ (`erkundung/stufe17-protokollentwurf.md`).

Fable schlägt in §9 eine billige erste Etappe vor: die Hälfte g ≤ 2 allein, ganz im generischen Körper.

## Ziel: Etappe 1

1. **Probe d = a = 2.** Tragen die vorhandenen Dateien von `erkundung/format-npm/lean/paket-stapleton/` den Fall n = p = 3, also d = a = 2? Gemeint sind Normalform, Budget, Dualinklusion, generischer Punkt und gewichtete Quadriken. Fable fand `3 ≤ d` nur in `PlusOneExclusion.lean`, durch Textsuche. Bestätige das durch einen Bau mit eingesetztem d = 2. Was braucht eine Anpassung?
2. **Die Bilanz (Bil)** aus Fable §3: g + 2ε₁ + 2ε₂ + t₁ = 4e. Dazu gehören (Bu), die volle Dualinklusion (N) und (Z2). Wo möglich, nimm die vorhandenen Sätze (`mul_budget_num`, `dual_budget_num`, `dual_inclusion`, `master_inequality`).
3. **Die Kette und (MAC2)** aus Fable §4.1–4.2 und **(AS) in jedem Grad** aus §4.3, in jeder Charakteristik. Für Grad 2 zeigt `quadric_injective` das Muster. Die Macaulay-Schranke wird nach Fable für (MAC2) nicht gebraucht.
4. **Der Satz der Hälfte g ≤ 2** aus §6.1: Bei e ≤ 1 und g ≤ 2 gibt es für m ≥ 6 keine Zerlegung, am generischen Punkt, mit lauter von null verschiedenen linken Formen. Die Arithmetik geht mit `omega` bzw. `nlinarith`.

Lemma A, Lemma B und die Hälfte g ∈ {3,4} sind Etappe 2, nicht dieser Lauf.

## Regeln

- **Ablage:** Neue Dateien kommen unter `erkundung/format-npm/lean/paket-stapleton/`, mit Namen `ThreeThree…lean`, und werden an `paket-stapleton-module.txt` angehängt. So bleibt der Workflow unverändert.
- Ändere keine fertige Datei des Pakets, außer um sie zu ergänzen. Braucht eine Datei für d = 2 eine Änderung, beschreibe sie im Bericht und lege eine Ergänzung daneben.
- Jede Datei beginnt mit `module`, höchstens 10 000 Zeilen.
- Kein `sorry`, kein `native_decide`, keine eigenen Axiome.
- Bau in Actions.
- Ändere keine Datei unter `lean/`.
- Fremde Lean-Bibliotheken (PaperLib u. a.) werden nicht eingebunden.
- Höchstens zwei Sitzungsstunden. Reicht das nicht, liefere den Stand. Ein weiterer Lauf mit derselben Datei setzt fort.

## Form

Neuer Bericht `erkundung/format-npm/lean/paket-stapleton/bericht-333.md` mit:
- Lesestand;
- Ergebnis der Probe d = 2;
- neuen Dateien;
- `#print axioms`;
- Bauweg und Actions-Lauf;
- Stand;
- Schätzung für Etappe 2 (Lemma A, Lemma B, Hälfte g ∈ {3,4}, Endsatz).

Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil.

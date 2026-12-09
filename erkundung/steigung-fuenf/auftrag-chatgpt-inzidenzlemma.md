Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: lokale Identität und Inzidenzzählung bei Δ_A = 0

Ergebnis als neue Datei `chatgpt-inzidenzlemma.md`; Justus legt sie unter `erkundung/steigung-fuenf/` ab. Am besten im Chat von `chatgpt-zweitmeinung-steigung.md`. Lies im Repo `Justus42/matmul-rank-n2m`, Zweig `main`, und nenne den Commit.

## Lage

**übernommen (Quelle)** —
- **Fable** (`claude/fable-gemeinsame-groesse.md` §5): lokale Identität (L_u) je Kernindex u, charakteristikfrei, mit M_{s,u} = B_u C_s A_u. Bisher nicht gegengelesen.
- **Claude Code** (`claudecode-hk-inzidenzen.md`), an allen 24 vorhandenen Verfahren mit Δ_A = 0: I_M(s) = I_A(s) ∩ I_B(s) für jeden Rang-eins-Term s (I_A: x_s ∈ im A_u; I_B: Zeilenraum von B_s im Zeilenraum von B_u; I_M: M_{s,u} ≠ 0); |I_M| ∈ {1, 2}; genau sechs Terme je Kernindex; bei r = 5m je zur Hälfte Inzidenz 1 und 2.
- **Zählung** (Lesenotiz `pruefung-claudecode-hk-inzidenzen.md`): (L_u) ist eine Zerlegung von T = ⟨2,2,2⟩ − tr ⊗ tr ⊗ I₂, zurückgezogen längs der surjektiven Abbildungen φ ↦ φA_u, ψ ↦ B_uψ; also mindestens sechs Terme mit M_{s,u} ≠ 0 je u, ohne weitere Annahme, und Σ_s |I_M(s)| ≥ 6ℓ. Bei Δ_A = 0 gibt es 6m − 2ℓ Rang-eins-Terme. Aus |I_M| ≤ 2 folgt ℓ ≤ 6m/5, also r ≥ 24m/5 (die bekannte Schranke); K₀ (ℓ ≤ m) ist gleichwertig mit einem Mittelwert von |I_M| höchstens 3/2. HK liegt genau auf 3/2.

## Ein Ziel

**Mache die Zählung tragfähig: erst (L_u) und |I_M| ≤ 2, dann der Mittelwert 3/2.** Zwei Teilfragen:

1. **Grundlage.** Leite (L_u) aus den Brent-Gleichungen bei Δ_A = 0 her (Fables Fassung prüfen, auch mit Rang-zwei-B_s). Zeige dann (I) M_{s,u} = 0 für u ∉ I_A(s) ∩ I_B(s) oder eine Fassung auf Ebene der Unterraumrahmen (bei b₂ = 1 gilt (I) nur nach Zusammenfassen eines Paares), und (II) |I_M(s)| ≤ 2. Die Folgerung r ≥ 24m/5 bei Δ_A = 0 ist der Prüfstein: Sie muss herauskommen, und sie darf nicht mehr liefern, als die Literatur kennt, ohne dass der Grund sichtbar ist.
2. **Mittelwert 3/2.** Nur wenn Teilfrage 1 schließt: Gibt es zu jedem Term der Inzidenz 2 einen eigenen Term der Inzidenz 1, oder eine andere Bilanz, die Σ_s |I_M(s)| ≤ (3/2)(6m − 2ℓ) erzwingt? Ansatzpunkte: die (V2)-Paare mit Etiketten (i,k), (k,i) und gleichem Bildpunkt; die Diagonalform von M_{s,u} in (w_i, w_k); die Kürze der Zerlegungen von T (sechs ist minimal; was wissen wir über die Gestalt kürzester Zerlegungen?).

**Abbruchregel:** Schließt Teilfrage 1 nicht, höre dort auf und nenne den genau fehlenden Satz. Ist (II) falsch (Gegenbeispiel aus den Blockgleichungen), liefere es. Nur Prosa, keine Rechnung; eine endliche Rechnung, die dein Argument prüfen könnte, nur aufschreiben.

## Lies

- `CLAUDE.md`
- `erkundung/steigung-fuenf/claude/fable-gemeinsame-groesse.md` §1, §2, §5
- `erkundung/steigung-fuenf/claudecode-hk-inzidenzen.md` (Auf einen Blick, §2, §4, §6, §7)
- `erkundung/steigung-fuenf/begleitdatei-konik-rahmen.md` §2, §3, §7
- `erkundung/claudecode-traeger-deltaA0.md` (Vermutungen V1, V2)
- bei Bedarf: `erkundung/literatur/deep-research-korang-zwei.md` (Yang, Tsyganov et al.)

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, die Übergaben.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**. Die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Am Anfang ein Urteil in drei Sätzen.
- Charakteristik und |K| markieren, wo sie eingehen.
- Höchstens etwa 6 Seiten.
